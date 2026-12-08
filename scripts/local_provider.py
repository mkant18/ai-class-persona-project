"""Local OpenAI-compatible text route (Ollama, LM Studio, Lemonade, llama.cpp, vLLM).

NON-SECURE research seam kept apart from provider_adapters.py, so the reviewed native
Codex route and its qualification hashes are unchanged. Each call sends one user
message with no tools, so every call is a fresh context. This module does not
establish isolation or qualify a model; whoever runs the local server controls it.
"""
from __future__ import annotations

import hashlib
import json
import math
import urllib.parse
import urllib.request
from typing import Mapping

from scripts.chamber_gateway import GatewayError
from scripts.provider_adapters import _MAX_RESPONSE_BYTES, _NoRedirect

_LIMIT_KEYS = {"input_bytes", "output_bytes", "output_tokens", "context_tokens", "timeout_seconds", "max_cost_microusd"}


def canonical_local_route(route: Mapping) -> tuple[dict, str]:
    if not isinstance(route, Mapping):
        raise GatewayError("route must be an object")
    value = dict(route)
    required = {"route_id", "adapter", "model", "auth_class", "status", "limits", "endpoint"}
    if not required.issubset(value) or set(value) - (required | {"settings"}):
        raise GatewayError("local route fields missing or unexpected")
    if value["adapter"] != "local" or value["status"] != "candidate":
        raise GatewayError("local routes use adapter local and status candidate")
    for key in ("route_id", "model"):
        if not isinstance(value[key], str) or not value[key]:
            raise GatewayError("route identity and model required")
    limits = value["limits"]
    if not isinstance(limits, Mapping) or set(limits) != _LIMIT_KEYS:
        raise GatewayError("route limits missing")
    for key in _LIMIT_KEYS:
        number = limits[key]
        minimum = 0 if key == "max_cost_microusd" else 1
        if isinstance(number, bool) or not isinstance(number, int) or number < minimum:
            raise GatewayError("invalid route limits")
    _check_local_route(value)
    encoded = json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()
    return value, hashlib.sha256(encoded).hexdigest()


_REASONING_EFFORTS = ("none", "low", "medium", "high")
_LOCAL_SETTINGS = {"temperature": (0.0, 2.0), "top_p": (0.0, 1.0), "seed": (0, 2**31 - 1)}


def _check_local_route(value):
    """A local OpenAI-compatible server (Ollama, LM Studio, Lemonade, llama.cpp, vLLM)."""
    if value["auth_class"] != "none":
        raise GatewayError("local routes use auth class none")
    endpoint = value.get("endpoint")
    if not isinstance(endpoint, str):
        raise GatewayError("local route requires an explicit endpoint")
    parts = urllib.parse.urlsplit(endpoint)
    if (parts.scheme not in ("http", "https") or not parts.hostname or parts.username or parts.password
            or parts.query or parts.fragment or not parts.path.rstrip("/").endswith("/v1")):
        raise GatewayError("local endpoint must be an http(s) base URL ending in /v1, without credentials")
    model = value["model"].strip()
    if model != value["model"] or model.casefold() in {"auto", "latest", "default"}:
        raise GatewayError("local route requires an exact model name")
    settings = value.get("settings", {})
    if not isinstance(settings, Mapping) or set(settings) - set(_LOCAL_SETTINGS) - {"reasoning_effort"}:
        raise GatewayError("local settings allow only temperature, top_p, seed and reasoning_effort")
    if "reasoning_effort" in settings and settings["reasoning_effort"] not in _REASONING_EFFORTS:
        raise GatewayError("reasoning_effort must be one of " + ", ".join(_REASONING_EFFORTS))
    for key, number in settings.items():
        if key == "reasoning_effort":
            continue
        low, high = _LOCAL_SETTINGS[key]
        kinds = (int,) if key == "seed" else (int, float)
        if (isinstance(number, bool) or not isinstance(number, kinds) or not math.isfinite(number)
                or not low <= number <= high):
            raise GatewayError("invalid local setting: " + key)


def is_loopback_endpoint(endpoint):
    host = urllib.parse.urlsplit(endpoint).hostname or ""
    return host in ("localhost", "127.0.0.1", "::1")




class LocalOpenAIAdapter:
    """Single-message, tool-free call to a local OpenAI-compatible chat server.

    Each call sends exactly one user message, so every call is a fresh context.
    Nothing here establishes isolation; the server owner controls the model.
    """

    provider = "local"

    def __init__(self, route, *, opener=None):
        self.route, self.route_sha256 = canonical_local_route(route)
        self.limits = self.route["limits"]
        self.endpoint = self.route["endpoint"].rstrip("/")
        # Local servers must not be reached through a corporate or agent proxy.
        self._opener = opener or urllib.request.build_opener(urllib.request.ProxyHandler({}), _NoRedirect())

    def _post(self, path, payload):
        body = json.dumps(payload, ensure_ascii=False, separators=(",", ":")).encode()
        req = urllib.request.Request(self.endpoint + path, body, {"Content-Type": "application/json"})
        return self._read(req)

    def _read(self, req):
        try:
            open_request = getattr(self._opener, "open", self._opener)
            with open_request(req, timeout=self.limits["timeout_seconds"]) as response:
                raw = response.read(_MAX_RESPONSE_BYTES + 1)
        except Exception as exc:
            status = getattr(exc, "code", None)
            close = getattr(exc, "close", None)
            if callable(close):
                close()
            if status is not None:
                raise GatewayError(f"local model server refused the request (HTTP {status})") from None
            raise GatewayError("local model server unreachable at " + self.endpoint) from None
        if len(raw) > _MAX_RESPONSE_BYTES:
            raise GatewayError("local response exceeds transport limit")
        try:
            return json.loads(raw)
        except ValueError:
            raise GatewayError("local server returned non-JSON") from None

    def list_models(self):
        req = urllib.request.Request(self.endpoint + "/models", method="GET")
        result = self._read(req)
        try:
            return sorted(str(item["id"]) for item in result["data"])
        except (KeyError, TypeError):
            raise GatewayError("local server model list is not OpenAI-compatible") from None

    def complete(self, prompt):
        if not isinstance(prompt, str) or not prompt.strip():
            raise GatewayError("nonempty text prompt required")
        if len(prompt.encode("utf-8")) > self.limits["input_bytes"]:
            raise GatewayError("prompt exceeds route input byte limit")
        payload = {"model": self.route["model"], "messages": [{"role": "user", "content": prompt}],
                   "stream": False, "max_tokens": self.limits["output_tokens"], **self.route.get("settings", {})}
        result = self._post("/chat/completions", payload)
        try:
            choices = result["choices"]
            if not isinstance(choices, list) or len(choices) != 1:
                raise ValueError("expected one choice")
            choice = choices[0]
            message = choice["message"]
            if message.get("tool_calls") or message.get("function_call"):
                raise ValueError("tool call returned")
            finish = choice.get("finish_reason")
            content = message.get("content")
            if not isinstance(content, str):
                raise ValueError("no text content")
        except (ValueError, KeyError, TypeError, AttributeError):
            raise GatewayError("local response is not a single tool-free text completion") from None
        if finish == "length":
            raise GatewayError("local completion hit the output token limit; raise output_tokens, nothing truncated is kept")
        if finish != "stop":
            raise GatewayError(f"local completion ended with finish_reason {finish!r}")
        reasoning = message.get("reasoning_content") or message.get("reasoning")
        text, thinking = _split_thinking(content)
        if not text.strip():
            raise GatewayError("local completion has no answer text")
        if len(text.encode("utf-8")) > self.limits["output_bytes"]:
            raise GatewayError("local completion exceeds route output byte limit")
        response_model = result.get("model")
        if response_model != self.route["model"]:
            raise GatewayError(f"local server answered as model {response_model!r}, not {self.route['model']!r}")
        usage = result.get("usage")
        tokens = None
        if isinstance(usage, dict):
            tokens = {key: usage[key] for key in ("prompt_tokens", "completion_tokens")
                      if type(usage.get(key)) is int and usage[key] >= 0}
        receipt = {"route_id": self.route["route_id"], "route_sha256": self.route_sha256, "provider": self.provider,
                   "model": self.route["model"], "auth_class": "none", "termination": finish,
                   "usage": {"input_tokens": (tokens or {}).get("prompt_tokens"),
                             "output_tokens": (tokens or {}).get("completion_tokens"), "cost_microusd": 0}}
        receipt["endpoint"] = self.endpoint
        receipt["loopback"] = is_loopback_endpoint(self.endpoint)
        receipt["settings"] = dict(self.route.get("settings", {}))
        receipt["raw_content_sha256"] = hashlib.sha256(content.encode("utf-8")).hexdigest()
        if thinking or reasoning:
            receipt["reasoning_text"] = "\n\n".join(part for part in (reasoning, thinking) if part)
        return text, receipt


def _split_thinking(content):
    """Separate a leading <think>...</think> block that some local reasoning models emit."""
    stripped = content.lstrip()
    if stripped.startswith("<think>") and "</think>" in stripped:
        thinking, _, rest = stripped[len("<think>"):].partition("</think>")
        return rest.strip(), thinking.strip()
    return content, ""
