import json
import http.client
import sys
import threading
import tempfile
import unittest
import urllib.error
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from unittest.mock import Mock
from urllib.parse import urlsplit

from scripts.chamber_gateway import GatewayError
from scripts.provider_adapters import (
    ClaudeCandidateAdapter,
    CodexAdapter,
    FakeAdapter,
    OpenRouterAdapter,
    bounded_subprocess_runner,
    canonical_route,
    create_adapter,
)

ROOT = Path(__file__).resolve().parents[1]


def route(adapter="fake", status="test-double", **extra):
    value = {
        "route_id": "fixture-a/initial",
        "adapter": adapter,
        "model": "fixture-model",
        "auth_class": "none" if adapter == "fake" else "chatgpt" if adapter == "codex" else "candidate",
        "status": status,
        "limits": {"input_bytes": 10000, "output_bytes": 10000, "output_tokens": 100,
                   "context_tokens": 200, "timeout_seconds": 2, "max_cost_microusd": 0},
    }
    value.update(extra)
    return value


class FakeResponse:
    def __init__(self, body):
        self.body = body

    def __enter__(self):
        return self

    def __exit__(self, *_):
        return False

    def read(self, size=-1):
        return self.body[:size]


class LoopbackResponse:
    def __init__(self, response, connection):
        self.response = response
        self.connection = connection

    def __enter__(self):
        return self

    def __exit__(self, *_):
        self.connection.close()

    def read(self, size=-1):
        return self.response.read(size)


class LoopbackTransport:
    """Test-only mapping from the fixed production URL to an in-process server."""
    def __init__(self, port):
        self.port = port

    def open(self, request, timeout):
        self.timeout = timeout
        self.requested_url = request.full_url
        self.captured_auth = request.get_header("Authorization")
        parsed = urlsplit(request.full_url)
        connection = http.client.HTTPConnection("127.0.0.1", self.port, timeout=timeout)
        connection.request("POST", parsed.path, body=request.data,
                           headers={"Content-Type": "application/json"})
        return LoopbackResponse(connection.getresponse(), connection)


class ProviderAdapterTests(unittest.TestCase):
    def test_bounded_runner_preserves_utf8_input_and_discards_stderr(self):
        with tempfile.TemporaryDirectory(dir=ROOT / ".chamber-runtime") as cwd:
            code = "import sys; data=sys.stdin.buffer.read(); sys.stdout.buffer.write(data+b'\\n'); sys.stderr.write('private')"
            result = bounded_subprocess_runner([sys.executable, "-c", code], input="café ⚖",
                                               cwd=cwd, timeout=3, env={})
        self.assertEqual(result.stdout, "café ⚖\n")
        self.assertIsNone(result.stderr)
        self.assertEqual(result.returncode, 0)

    def test_bounded_runner_enforces_frame_total_stdin_and_deadline_limits(self):
        with tempfile.TemporaryDirectory(dir=ROOT / ".chamber-runtime") as cwd:
            with self.assertRaisesRegex(GatewayError, "frame limit"):
                bounded_subprocess_runner([sys.executable, "-c", "import sys; sys.stdout.write('x'*20); sys.stdout.flush()"],
                                          input="", cwd=cwd, timeout=3, env={}, frame_limit=8, total_limit=100)
            with self.assertRaisesRegex(GatewayError, "output limit"):
                bounded_subprocess_runner([sys.executable, "-c", "import sys; sys.stdout.write('123456789\\n123456789\\n'); sys.stdout.flush()"],
                                          input="", cwd=cwd, timeout=3, env={}, frame_limit=16, total_limit=12)
            with self.assertRaisesRegex(GatewayError, "stdin limit"):
                bounded_subprocess_runner([sys.executable, "-c", "pass"], input="long", cwd=cwd,
                                          timeout=3, env={}, stdin_limit=3)
            with self.assertRaisesRegex(GatewayError, "timed out"):
                bounded_subprocess_runner([sys.executable, "-c", "import time; time.sleep(5)"], input="",
                                          cwd=cwd, timeout=0.1, env={})

    def test_fake_route_is_deterministic_and_receipted(self):
        adapter = create_adapter(route())
        self.assertIsInstance(adapter, FakeAdapter)
        text, receipt = adapter.complete("synthetic prompt")
        self.assertEqual(json.loads(text), {"body": "SYNTHETIC[fixture-a/initial]"})
        self.assertNotIn("synthetic prompt", text)
        self.assertEqual(receipt["termination"], "stop")
        self.assertEqual(receipt["usage"], {"output_tokens": 0, "cost_microusd": 0})
        self.assertEqual(receipt["route_sha256"], canonical_route(route())[1])

    def test_factory_fails_closed_for_live_candidates(self):
        for provider_route in (
            route("openrouter", "candidate", model="org/model", upstream="provider"),
            route("codex", "candidate", model="gpt-6-sol"),
            route("claude", "candidate", model="claude-model"),
        ):
            with self.subTest(provider=provider_route["adapter"]), self.assertRaises(GatewayError):
                create_adapter(provider_route)

    def test_routes_reject_unknown_fields_bad_bounds_and_aliases(self):
        invalid = route(extra_field="forbidden")
        with self.assertRaises(GatewayError):
            canonical_route(invalid)
        for value in (0, 2.5, float("nan"), float("inf"), True):
            invalid = route()
            invalid["limits"]["input_bytes"] = value
            with self.assertRaises(GatewayError):
                canonical_route(invalid)
        for model in ("auto", "latest", "org/model:free", "org/model:nitro", "org/model:floor", "org/model~"): 
            with self.subTest(model=model), self.assertRaises(GatewayError):
                OpenRouterAdapter(route("openrouter", "candidate", model=model, upstream="provider"), "secret", opener=lambda *_a, **_k: None)

    def test_openrouter_http_status_timeout_and_output_bounds_fail_closed(self):
        for status in (401, 403, 429):
            def reject(*_args, _status=status, **_kwargs):
                raise urllib.error.HTTPError("https://ignored", _status, "private detail", {}, None)
            adapter = OpenRouterAdapter(route("openrouter", "candidate", model="org/model", upstream="provider"), "secret", opener=reject)
            with self.subTest(status=status), self.assertRaisesRegex(GatewayError, f"HTTP {status}"):
                adapter.complete("prompt")
        def timeout(*_args, **_kwargs):
            raise TimeoutError("private timeout detail")
        adapter = OpenRouterAdapter(route("openrouter", "candidate", model="org/model", upstream="provider"), "secret", opener=timeout)
        with self.assertRaises(GatewayError) as caught:
            adapter.complete("prompt")
        self.assertNotIn("private", str(caught.exception))
        response = {"model": "org/model", "provider": "provider", "choices": [
            {"finish_reason": "stop", "message": {"content": "x" * 10001}}]}
        adapter = OpenRouterAdapter(route("openrouter", "candidate", model="org/model", upstream="provider"), "secret",
                                    opener=lambda *_a, **_k: FakeResponse(json.dumps(response).encode()))
        with self.assertRaisesRegex(GatewayError, "output byte limit"):
            adapter.complete("prompt")

    def test_openrouter_response_transport_truncation_is_rejected(self):
        adapter = OpenRouterAdapter(route("openrouter", "candidate", model="org/model", upstream="provider"), "secret",
                                    opener=lambda *_a, **_k: FakeResponse(b"{" * 4_000_001))
        with self.assertRaisesRegex(GatewayError, "transport limit"):
            adapter.complete("prompt")

    def test_openrouter_request_is_fixed_and_output_route_checked(self):
        captured = {}
        answer = {"model": "org/model", "provider": "Provider",
                  "choices": [{"finish_reason": "stop", "message": {"content": "café", "tool_calls": None}}],
                  "usage": {"prompt_tokens": 2, "completion_tokens": 1, "total_tokens": 3, "cost": 0.000002,
                            "prompt_tokens_details": {"cached_tokens": 0}, "completion_tokens_details": {"reasoning_tokens": 0}}}
        class Handler(BaseHTTPRequestHandler):
            def do_POST(self):
                captured["path"] = self.path
                captured["payload"] = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
                response = json.dumps(answer).encode()
                self.send_response(200)
                self.send_header("Content-Length", str(len(response)))
                self.end_headers()
                self.wfile.write(response)
            def log_message(self, *_args):
                pass
        server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        opener = LoopbackTransport(server.server_port)
        adapter = OpenRouterAdapter(route("openrouter", "candidate", model="org/model", upstream="provider"),
                                    "runtime-only-secret", opener=opener)
        try:
            text, receipt = adapter.complete("café question")
        finally:
            server.shutdown()
            server.server_close()
            thread.join(timeout=2)
        self.assertEqual(text, "café")
        self.assertEqual(opener.requested_url, "https://openrouter.ai/api/v1/chat/completions")
        self.assertEqual(opener.captured_auth, "Bearer runtime-only-secret")
        self.assertEqual(captured["path"], "/api/v1/chat/completions")
        self.assertEqual(captured["payload"]["messages"][0]["content"], "café question")
        self.assertEqual(captured["payload"]["provider"], {"only": ["provider"], "order": ["provider"], "allow_fallbacks": False,
                            "require_parameters": True, "data_collection": "deny", "zdr": True})
        self.assertEqual(captured["payload"]["tools"], [])
        self.assertEqual(captured["payload"]["tool_choice"], "none")
        self.assertEqual(captured["payload"]["stream"], False)
        self.assertEqual(opener.timeout, 2)
        self.assertEqual(receipt["usage"], {"input_tokens": 2, "output_tokens": 1, "cost_microusd": 2})
        self.assertNotIn("runtime-only-secret", repr(receipt))

    def test_openrouter_refuses_tool_route_usage_and_sanitizes_http_errors(self):
        bad_answers = [
            {"model": "org/model", "provider": "provider", "choices": [{"finish_reason": "tool_calls", "message": {"content": "x", "tool_calls": [{"id": "x"}]}}]},
            {"model": "other/model", "provider": "provider", "choices": [{"finish_reason": "stop", "message": {"content": "x"}}]},
            {"model": "org/model", "provider": "provider", "choices": [{"finish_reason": "stop", "message": {"content": "x"}}], "usage": {"cost": -1}},
        ]
        for response in bad_answers:
            adapter = OpenRouterAdapter(route("openrouter", "candidate", model="org/model", upstream="provider"),
                                        "secret", opener=lambda *_args, **_kwargs: FakeResponse(json.dumps(response).encode()))
            with self.assertRaisesRegex(GatewayError, "route or text validation"):
                adapter.complete("prompt")
        def forbidden(*_args, **_kwargs):
            raise RuntimeError("secret leaked in low-level detail")
        adapter = OpenRouterAdapter(route("openrouter", "candidate", model="org/model", upstream="provider"),
                                    "secret", opener=forbidden)
        with self.assertRaises(GatewayError) as caught:
            adapter.complete("prompt")
        self.assertNotIn("secret", str(caught.exception))
        self.assertNotIn("leaked", str(caught.exception))

    def test_claude_candidate_builds_fresh_restricted_invocation_and_validates_transcript(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / ".chamber-runtime"
            root.mkdir()
            cli = Path(tmp) / "claude.exe"
            cli.write_text("stub", encoding="utf-8")
            captured = {}
            events = [
                {"type": "system", "subtype": "init", "model": "claude-model", "tools": [], "mcp_servers": []},
                {"type": "result", "subtype": "success", "is_error": False, "result": "fixture text", "usage": {"input_tokens": 4, "output_tokens": 3}},
            ]
            def runner(args, **kwargs):
                captured.update({"args": args, **kwargs})
                return Mock(returncode=0, stdout="\n".join(json.dumps(e) for e in events), stderr="sensitive")
            adapter = ClaudeCandidateAdapter(route("claude", "candidate", model="claude-model"),
                                             cli=cli, runtime_root=root, runner=runner)
            text, receipt = adapter.complete("prompt")
            self.assertEqual(text, "fixture text")
            self.assertEqual(receipt["termination"], "stop")
            args = captured["args"]
            for flag in ("--safe-mode", "--restricted", "--strict-mcp-config", "--no-session-persistence", "--no-chrome"):
                self.assertIn(flag, args)
            self.assertEqual(args[args.index("--tools") + 1], "")
            self.assertEqual(args[args.index("--model") + 1], "claude-model")
            self.assertTrue(str(captured["cwd"]).startswith(str(root)))
            self.assertNotIn("OPENROUTER_API_KEY", captured["env"])
            self.assertNotIn("sensitive", str(receipt))

    def test_claude_refuses_nonempty_tool_surface_or_wrong_model(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / ".chamber-runtime"
            root.mkdir()
            cli = Path(tmp) / "claude.exe"
            cli.write_text("stub", encoding="utf-8")
            for tools, model in ((["Bash"], "claude-model"), ([], "other")):
                events = [{"type": "system", "subtype": "init", "model": model, "tools": tools, "mcp_servers": []},
                          {"type": "result", "subtype": "success", "result": "no"}]
                adapter = ClaudeCandidateAdapter(route("claude", "candidate", model="claude-model"),
                                                 cli=cli, runtime_root=root,
                                                 runner=lambda *_a, **_k: Mock(returncode=0, stdout="\n".join(map(json.dumps, events)), stderr=""))
                with self.assertRaises(GatewayError):
                    adapter.complete("prompt")

    def test_codex_wraps_existing_native_gateway_without_claiming_token_cap(self):
        gateway = Mock()
        gateway._CATALOG_HASH = "hash"
        gateway.complete.return_value = ("complete", {"provider": "openai", "model": "gpt-6-sol", "auth": "chatgpt",
            "tools": 0, "instructionSources": 0, "freshThread": True, "catalogSha256": "hash", "completionStatus": "completed"})
        adapter = CodexAdapter(route("codex", "candidate", model="gpt-6-sol"), gateway=gateway)
        text, receipt = adapter.complete("prompt")
        self.assertEqual(text, "complete")
        self.assertIn("unavailable", receipt["token_limit"])
        self.assertIsNone(receipt["usage"])

    def test_codex_rejects_inconsistent_gateway_receipt(self):
        gateway = Mock()
        gateway._CATALOG_HASH = "hash"
        gateway.complete.return_value = ("text", {"provider": "openai", "model": "wrong", "auth": "chatgpt",
            "tools": 0, "instructionSources": 0, "freshThread": True, "catalogSha256": "hash", "completionStatus": "completed"})
        adapter = CodexAdapter(route("codex", "candidate", model="gpt-6-sol"), gateway=gateway)
        with self.assertRaisesRegex(GatewayError, "did not validate"):
            adapter.complete("prompt")


if __name__ == "__main__":
    unittest.main()
