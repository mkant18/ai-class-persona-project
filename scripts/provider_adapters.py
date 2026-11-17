"""Small candidate text adapters. This module does not qualify isolation or providers."""

from __future__ import annotations

import hashlib
import json
import math
import os
import queue
import subprocess
import tempfile
import threading
import time
import urllib.request
from pathlib import Path
from typing import Mapping

from scripts.chamber_gateway import GatewayError

OPENROUTER_ENDPOINT = "https://openrouter.ai/api/v1/chat/completions"
_MAX_RESPONSE_BYTES = 4_000_000
_MAX_NATIVE_FRAME_BYTES = 1_000_000
_MAX_NATIVE_STDOUT_BYTES = 4_000_000
_MAX_NATIVE_STDIN_BYTES = 4_000_000


def bounded_subprocess_runner(args, *, input, text=True, capture_output=True, env=None,
                              cwd=None, timeout=90, check=False,
                              frame_limit=_MAX_NATIVE_FRAME_BYTES,
                              total_limit=_MAX_NATIVE_STDOUT_BYTES,
                              stdin_limit=_MAX_NATIVE_STDIN_BYTES):
    """Run one text process with byte-exact input, bounded framed stdout and a deadline."""
    if not text or not capture_output or check:
        raise GatewayError("bounded runner requires text input/output, captured stdout, and check=False")
    if not isinstance(args, (list, tuple)) or not args or any(not isinstance(arg, str) for arg in args):
        raise GatewayError("bounded runner requires an argument array")
    if any(isinstance(limit, bool) or not isinstance(limit, int) or limit < 1
           for limit in (frame_limit, total_limit, stdin_limit)):
        raise GatewayError("invalid bounded runner limits")
    if isinstance(timeout, bool) or not isinstance(timeout, (int, float)) or not math.isfinite(timeout) or timeout <= 0:
        raise GatewayError("invalid bounded runner deadline")
    if not isinstance(input, str):
        raise GatewayError("bounded runner input must be text")
    payload = input.encode("utf-8")
    if len(payload) > stdin_limit:
        raise GatewayError("bounded runner stdin limit exceeded")
    try:
        process = subprocess.Popen(list(args), stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                   stderr=subprocess.DEVNULL, cwd=cwd, env=env, shell=False)
    except OSError:
        raise GatewayError("native candidate process unavailable") from None

    incoming = queue.Queue(maxsize=2)
    def put_message(message):
        while True:
            try:
                incoming.put(message, timeout=0.1)
                return
            except queue.Full:
                if process.poll() is not None:
                    return

    def write_input():
        try:
            process.stdin.write(payload)
            process.stdin.flush()
        except (BrokenPipeError, OSError, ValueError):
            pass
        finally:
            try:
                process.stdin.close()
            except (OSError, ValueError):
                pass

    def read_frames():
        try:
            while True:
                frame = process.stdout.readline(frame_limit + 1)
                if not frame:
                    put_message(None)
                    return
                if len(frame) > frame_limit:
                    put_message(GatewayError("native candidate frame limit exceeded"))
                    return
                put_message(frame)
        except (OSError, ValueError):
            put_message(GatewayError("native candidate output unavailable"))

    writer = threading.Thread(target=write_input, daemon=True)
    reader = threading.Thread(target=read_frames, daemon=True)
    writer.start()
    reader.start()
    deadline = time.monotonic() + timeout
    output = bytearray()
    failure = None
    try:
        while True:
            remaining = deadline - time.monotonic()
            if remaining <= 0:
                failure = GatewayError("native candidate timed out")
                break
            try:
                frame = incoming.get(timeout=remaining)
            except queue.Empty:
                failure = GatewayError("native candidate timed out")
                break
            if frame is None:
                break
            if isinstance(frame, GatewayError):
                failure = frame
                break
            if len(output) + len(frame) > total_limit:
                failure = GatewayError("native candidate output limit exceeded")
                break
            output.extend(frame)
        if failure is None:
            remaining = deadline - time.monotonic()
            if remaining <= 0:
                failure = GatewayError("native candidate timed out")
            else:
                try:
                    process.wait(timeout=remaining)
                except subprocess.TimeoutExpired:
                    failure = GatewayError("native candidate timed out")
        if failure is None:
            try:
                decoded = output.decode("utf-8", errors="strict")
            except UnicodeDecodeError:
                failure = GatewayError("native candidate output is not UTF-8")
        if failure is not None:
            _stop_process(process)
            raise failure
        return subprocess.CompletedProcess(list(args), process.returncode, decoded, None)
    finally:
        if process.poll() is None:
            _stop_process(process)
        for stream in (process.stdin, process.stdout):
            try:
                stream.close()
            except (OSError, ValueError):
                pass
        writer.join(timeout=1)
        reader.join(timeout=1)


def _stop_process(process):
    if process.poll() is not None:
        return
    process.terminate()
    try:
        process.wait(timeout=1)
    except subprocess.TimeoutExpired:
        process.kill()
        try:
            process.wait(timeout=1)
        except subprocess.TimeoutExpired:
            pass


def canonical_route(route: Mapping) -> tuple[dict, str]:
    if not isinstance(route, Mapping):
        raise GatewayError("route must be an object")
    value = dict(route)
    expected = {"route_id", "adapter", "model", "auth_class", "status", "limits"}
    allowed = expected | {"upstream"}
    if not expected.issubset(value) or set(value) - allowed:
        raise GatewayError("route fields missing")
    if value["adapter"] not in {"fake", "openrouter", "codex", "claude"}:
        raise GatewayError("unsupported adapter")
    if value["status"] not in {"test-double", "candidate"}:
        raise GatewayError("invalid route status")
    limits = value["limits"]
    required = {"input_bytes", "output_bytes", "output_tokens", "context_tokens", "timeout_seconds", "max_cost_microusd"}
    if not isinstance(limits, Mapping) or set(limits) != required:
        raise GatewayError("route limits missing")
    for key in required:
        number = limits[key]
        minimum = 0 if key == "max_cost_microusd" else 1
        if isinstance(number, bool) or not isinstance(number, int) or number < minimum:
            raise GatewayError("invalid route limits")
    for key in ("route_id", "model", "auth_class"):
        if not isinstance(value[key], str) or not value[key]:
            raise GatewayError("route identity, model and auth class required")
    if value["adapter"] == "fake":
        if value["status"] != "test-double" or value["auth_class"] != "none" or "upstream" in value:
            raise GatewayError("fake routes require test-double status and no auth/upstream")
    else:
        if value["status"] != "candidate":
            raise GatewayError("live adapters require candidate status")
        if value["adapter"] == "openrouter":
            model = value["model"].casefold()
            if model in {"auto", "latest"} or any(part in model for part in
                    ("preset", "/auto", ":free", ":nitro", ":floor", "~", "latest")):
                raise GatewayError("ambiguous OpenRouter model route")
            if (not isinstance(value.get("upstream"), str) or not value["upstream"]
                    or "/" in value["upstream"]):
                raise GatewayError("OpenRouter route requires an explicit upstream")
        elif "upstream" in value:
            raise GatewayError("upstream is valid only for OpenRouter routes")
    encoded = json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()
    return value, hashlib.sha256(encoded).hexdigest()


class _Adapter:
    provider = "unknown"

    def __init__(self, route: Mapping):
        self.route, self.route_sha256 = canonical_route(route)
        self.limits = self.route["limits"]

    def _prompt(self, prompt: str) -> bytes:
        if not isinstance(prompt, str) or not prompt.strip():
            raise GatewayError("nonempty text prompt required")
        data = prompt.encode("utf-8")
        if len(data) > self.limits["input_bytes"]:
            raise GatewayError("prompt exceeds route input byte limit")
        return data

    def _receipt(self, *, usage=None, provider=None, termination="stop"):
        return {
            "route_id": self.route["route_id"],
            "route_sha256": self.route_sha256,
            "provider": provider or self.provider,
            "model": self.route["model"],
            "auth_class": self.route["auth_class"],
            "termination": termination,
            "usage": usage,
        }


class FakeAdapter(_Adapter):
    """Deterministic, local-only route useful for supervisor contract tests."""

    provider = "synthetic"

    def __init__(self, route, *, completion=None):
        super().__init__(route)
        if self.route["adapter"] != "fake":
            raise GatewayError("deterministic adapter requires fake route")
        self.completion = completion

    def complete(self, prompt):
        self._prompt(prompt)
        text = (self.completion if self.completion is not None else
                json.dumps({"body": f"SYNTHETIC[{self.route['route_id']}]"}, separators=(",", ":")))
        if len(text.encode("utf-8")) > self.limits["output_bytes"]:
            raise GatewayError("completion exceeds route output byte limit")
        return text, self._receipt(usage={"output_tokens": 0, "cost_microusd": 0})


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


class OpenRouterAdapter(_Adapter):
    provider = "openrouter"

    def __init__(self, route: Mapping, credential, *, opener=None):
        super().__init__(route)
        if not isinstance(credential, str) or not credential:
            raise GatewayError("explicit runtime credential handle required")
        self._credential = credential
        self._opener = opener or urllib.request.build_opener(urllib.request.ProxyHandler({}), _NoRedirect())

    def complete(self, prompt):
        data = self._prompt(prompt)
        payload = {
            "model": self.route["model"],
            "messages": [{"role": "user", "content": prompt}],
            "provider": {"only": [self.route["upstream"]], "order": [self.route["upstream"]], "allow_fallbacks": False,
                         "require_parameters": True, "data_collection": "deny", "zdr": True},
            "tools": [], "tool_choice": "none", "plugins": [], "transforms": [],
            "stream": False, "max_tokens": self.limits["output_tokens"],
        }
        body = json.dumps(payload, ensure_ascii=False, separators=(",", ":")).encode()
        req = urllib.request.Request(OPENROUTER_ENDPOINT, body, {
            "Authorization": "Bearer " + self._credential,
            "Content-Type": "application/json",
        })
        try:
            open_request = getattr(self._opener, "open", self._opener)
            with open_request(req, timeout=self.limits["timeout_seconds"]) as response:
                raw = response.read(_MAX_RESPONSE_BYTES + 1)
        except Exception as exc:
            status = getattr(exc, "code", None)
            close = getattr(exc, "close", None)
            if callable(close):
                close()
            if status in (401, 403, 429):
                raise GatewayError(f"OpenRouter unavailable (HTTP {status})") from None
            raise GatewayError("OpenRouter transport failed") from None
        if len(raw) > _MAX_RESPONSE_BYTES:
            raise GatewayError("OpenRouter response exceeds transport limit")
        try:
            result = json.loads(raw)
            if not isinstance(result, dict):
                raise ValueError
            choices = result["choices"]
            if len(choices) != 1:
                raise ValueError
            choice = choices[0]
            message = choice["message"]
            if choice.get("finish_reason") != "stop" or message.get("tool_calls") or message.get("function_call") or message.get("refusal"):
                raise ValueError
            content = message["content"]
            if not isinstance(content, str) or not content:
                raise ValueError
            usage = _normalize_openrouter_usage(result.get("usage"))
            response_model = result.get("model")
            route_info = result.get("provider")
            if (response_model != self.route["model"] or not isinstance(route_info, str) or
                    route_info.casefold() != self.route["upstream"].casefold()):
                raise ValueError
        except (ValueError, KeyError, TypeError, IndexError):
            raise GatewayError("OpenRouter response failed route or text validation") from None
        if len(content.encode("utf-8")) > self.limits["output_bytes"]:
            raise GatewayError("OpenRouter completion exceeds route output byte limit")
        receipt = self._receipt(usage=usage)
        receipt["upstream"] = route_info
        receipt["privacy_policy"] = "deny/zdr requested; upstream behavior unverified"
        return content, receipt


def _normalize_openrouter_usage(usage):
    if usage is None:
        return None
    if not isinstance(usage, dict):
        raise ValueError("invalid usage")
    def token_count(value):
        if isinstance(value, bool) or not isinstance(value, int) or value < 0:
            raise ValueError("invalid token usage")
        return value
    def nested_counts(value):
        if value is None:
            return
        if not isinstance(value, dict):
            raise ValueError("invalid token details")
        for count in value.values():
            token_count(count)
    input_tokens = token_count(usage["prompt_tokens"])
    output_tokens = token_count(usage["completion_tokens"])
    if "total_tokens" in usage and token_count(usage["total_tokens"]) != input_tokens + output_tokens:
        raise ValueError("inconsistent total token usage")
    nested_counts(usage.get("prompt_tokens_details"))
    nested_counts(usage.get("completion_tokens_details"))
    cost = usage.get("cost")
    cost_microusd = None
    if cost is not None:
        if isinstance(cost, bool) or not isinstance(cost, (int, float)) or not math.isfinite(cost) or cost < 0:
            raise ValueError("invalid cost")
        cost_microusd = round(cost * 1_000_000)
    return {"input_tokens": input_tokens, "output_tokens": output_tokens,
            "cost_microusd": cost_microusd}


class CodexAdapter(_Adapter):
    provider = "openai"

    def __init__(self, route, *, gateway):
        super().__init__(route)
        if self.route["model"] != "gpt-6-sol":
            raise GatewayError("native Codex model is not pinned")
        if self.route["auth_class"] != "chatgpt":
            raise GatewayError("native Codex route requires ChatGPT auth class")
        if gateway is None:
            raise GatewayError("Codex candidate requires an injected gateway in this build")
        self.gateway = gateway

    def complete(self, prompt):
        self._prompt(prompt)
        text, original = self.gateway.complete(prompt)
        if (not isinstance(text, str) or not text or not isinstance(original, dict) or original.get("provider") != "openai" or
                original.get("model") != self.route["model"] or original.get("auth") != "chatgpt" or
                original.get("tools") != 0 or original.get("instructionSources") != 0 or
                original.get("freshThread") is not True or
                original.get("catalogSha256") != getattr(self.gateway, "_CATALOG_HASH", None) or
                original.get("completionStatus") != "completed"):
            raise GatewayError("Codex candidate result or effective route did not validate")
        if len(text.encode("utf-8")) > self.limits["output_bytes"]:
            raise GatewayError("Codex completion exceeds route output byte limit")
        receipt = self._receipt(usage=None, provider=original.get("provider", self.provider))
        receipt["token_limit"] = "unavailable: native gateway does not enforce route output_tokens"
        return text, receipt


class ClaudeCandidateAdapter(_Adapter):
    """Non-bare Claude CLI candidate; flags do not establish effective isolation."""

    provider = "anthropic"

    def __init__(self, route, *, cli, runtime_root, runner):
        super().__init__(route)
        self.cli = Path(cli).resolve(strict=True)
        self.runtime_root = Path(runtime_root).resolve(strict=True)
        if not self.cli.is_file() or not self.runtime_root.is_dir():
            raise GatewayError("Claude CLI or controlled runtime root unavailable")
        if runner is None:
            raise GatewayError("Claude candidate requires an injected runner in this build")
        self.runner = runner
        self.bounded_runner = runner is bounded_subprocess_runner

    @staticmethod
    def _environment():
        allowed = ("PATH", "PATHEXT", "SYSTEMROOT", "WINDIR", "COMSPEC", "USERPROFILE",
                   "HOME", "APPDATA", "LOCALAPPDATA", "TEMP", "TMP")
        return {key: os.environ[key] for key in allowed if key in os.environ}

    def complete(self, prompt):
        self._prompt(prompt)
        settings = json.dumps({"mcpServers": {}}, separators=(",", ":"))
        args = [str(self.cli), "-p", "--safe-mode", "--restricted", "--tools", "",
                "--disallowedTools", "mcp__*", "--strict-mcp-config", "--mcp-config", settings,
                "--setting-sources", "", "--no-session-persistence", "--permission-prompts", "none",
                "--max-turns", "1", "--no-chrome", "--model", self.route["model"],
                "--output-format", "stream-json", "--verbose"]
        with tempfile.TemporaryDirectory(prefix="chamber-claude-", dir=self.runtime_root) as cwd:
            try:
                result = self.runner(args, input=prompt, text=True, capture_output=True,
                                     env=self._environment(), cwd=cwd,
                                     timeout=self.limits["timeout_seconds"], check=False)
            except (OSError, subprocess.TimeoutExpired):
                raise GatewayError("Claude candidate process failed or timed out") from None
        output = (result.stdout or "").encode("utf-8")
        if len(output) > _MAX_RESPONSE_BYTES:
            raise GatewayError("Claude candidate transport limit exceeded")
        if result.returncode:
            raise GatewayError("Claude candidate returned an error")
        try:
            events = [json.loads(line) for line in (result.stdout or "").splitlines() if line]
            if any(not isinstance(event, dict) for event in events):
                raise ValueError
            init = [event for event in events if event.get("type") == "system" and event.get("subtype") == "init"]
            finals = [event for event in events if event.get("type") == "result"]
            if (len(init) != 1 or len(finals) != 1 or any(
                    event.get("type") not in {"system", "assistant", "result"} or
                    (event.get("type") == "system" and event.get("subtype") != "init")
                    for event in events)):
                raise ValueError
            startup = init[0]
            result_event = finals[0]
            if (startup.get("model") != self.route["model"] or
                    startup.get("tools") != [] or startup.get("mcp_servers") != []):
                raise ValueError
            for event in events:
                if event.get("type") == "assistant":
                    if event.get("model") not in (None, self.route["model"]):
                        raise ValueError
                    message = event.get("message") or {}
                    blocks = message.get("content") if isinstance(message, dict) else None
                    if (not isinstance(blocks, list) or
                            any(not isinstance(block, dict) or block.get("type") != "text" or
                                not isinstance(block.get("text"), str) for block in blocks)):
                        raise ValueError
            if result_event.get("is_error") not in (None, False) or result_event.get("subtype") not in (None, "success"):
                raise ValueError
            content = result_event.get("result")
            if not isinstance(content, str) or not content:
                raise ValueError
            usage = result_event.get("usage")
            usage = _normalize_cli_usage(usage)
        except (ValueError, TypeError):
            raise GatewayError("Claude candidate transcript failed validation") from None
        if len(content.encode("utf-8")) > self.limits["output_bytes"]:
            raise GatewayError("Claude completion exceeds route output byte limit")
        receipt = self._receipt(usage=usage)
        receipt["tool_surface"] = "startup transcript reported empty; policy remains unqualified"
        receipt["cli_version"] = "unavailable in candidate transcript"
        receipt["auth_effective"] = "unobserved; declared route auth_class is not evidence"
        receipt["bounded_capture"] = ("bounded_subprocess_runner injected" if self.bounded_runner
                                      else "injected runner boundedness is caller-controlled")
        return content, receipt


def _normalize_cli_usage(usage):
    if usage is None:
        return None
    if not isinstance(usage, dict):
        raise ValueError("invalid CLI usage")
    tokens = {}
    for key in ("input_tokens", "output_tokens"):
        value = usage.get(key)
        if isinstance(value, bool) or not isinstance(value, int) or value < 0:
            raise ValueError("invalid CLI token usage")
        tokens[key] = value
    return {**tokens, "cost_microusd": None}


def create_adapter(route: Mapping):
    """Build offline fake routes only; live candidates require a future reviewed factory."""
    value, _ = canonical_route(route)
    kind = value["adapter"]
    if kind == "fake":
        if value["status"] != "test-double":
            raise GatewayError("fake adapter requires test-double status")
        return FakeAdapter(value)
    raise GatewayError("live route unavailable pending independent qualification")
