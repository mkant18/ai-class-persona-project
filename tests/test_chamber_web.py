"""Real loopback HTTP contract tests; injected runner never creates a provider."""
from __future__ import annotations

import copy
import hashlib
import http.client
import io
import json
import os
from pathlib import Path
import tempfile
import threading
import time
import unittest
from contextlib import redirect_stderr
from unittest.mock import Mock, patch
from urllib.parse import urlsplit

from scripts.agent_contract import prepare_bundle
from scripts.chamber_web import ROOT, ResearchDesk, make_server


def write_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value), encoding="utf-8")


class FakeProvider:
    def __init__(self):
        self.admissions = 0

    def admit(self, route, manifest=None):
        self.admissions += 1

    def factory(self, route):
        raise AssertionError("HTTP contract tests must never construct an adapter")

    def status(self):
        return {"ready": True, "model": "test-only", "status": "injected", "reason": "HTTP fixture only"}


class ControlledRunner:
    def __init__(self):
        self.calls = []
        self.entered = threading.Event()
        self.release = threading.Event()
        self.finished = threading.Event()
        self.finish_state = "complete"

    def __call__(self, output, **kwargs):
        self.calls.append((output, kwargs))
        output.mkdir(parents=True, exist_ok=True)
        write_json(output / "live-run.json", {"fixture": True})
        write_json(output / "status.json", {"state": "running", "phase": "initial", "completed_stages": 0, "attempts": []})
        self.entered.set()
        if not self.release.wait(10):
            raise RuntimeError("Test runner release was not signalled")
        if self.finish_state == "complete":
            write_json(output / "result.json", {"phase": "closed", "tally": {"answer": "candidate-test", "denominator": 9}})
            write_json(output / "export.json", {"events": [{"id": 1, "actor": "justice-test", "body": "EXACT_TEST_OUTPUT"}]})
            write_json(output / "status.json", {"state": "complete", "phase": "closed", "completed_stages": 90, "attempts": []})
        else:
            write_json(output / "status.json", {"state": "blocked", "phase": "initial", "completed_stages": 0,
                       "attempts": [{"attempt_id": "test-attempt", "stage": "initial", "state": self.finish_state}]})
        self.finished.set()


class WebHTTPTests(unittest.TestCase):
    def setUp(self):
        runtime = ROOT / ".chamber-runtime"
        runtime.mkdir(exist_ok=True)
        self.temp = tempfile.TemporaryDirectory(prefix="web-http-test-", dir=runtime)
        self.path = Path(self.temp.name) / "desk"
        self.provider = FakeProvider()
        self.runner = ControlledRunner()
        self.cookie = None
        self.server = None
        self.server_thread = None
        self.native = patch("scripts.chamber_web.QualifiedProvider", side_effect=AssertionError("Native provider constructed by HTTP fixture"))
        self.native.start()
        self.addCleanup(self.native.stop)
        self.addCleanup(self.temp.cleanup)
        self.addCleanup(self.stop)
        self.start()

    def start(self):
        self.server = make_server(self.path, provider=self.provider, runner=self.runner, load_archive=False)
        self.server_thread = threading.Thread(target=self.server.serve_forever, kwargs={"poll_interval": .02}, daemon=True)
        self.server_thread.start()
        self.origin = f"http://127.0.0.1:{self.server.server_port}"

    def stop(self):
        self.runner.release.set()
        if self.server is not None:
            deadline = time.monotonic() + 3
            while self.server.desk.active is not None and time.monotonic() < deadline:
                self.runner.finished.wait(.01)
            self.server.shutdown()
            self.server.server_close()
            self.server.desk.close()
            self.server_thread.join(timeout=2)
            self.server = None

    def request(self, path, method="GET", payload=None, *, auth=True, headers=None, raw=None):
        request_headers = {}
        if auth and self.cookie:
            request_headers["Cookie"] = self.cookie
        if method == "POST":
            request_headers.update({"Origin": self.origin, "X-Chamber-Request": "1", "Content-Type": "application/json"})
        if headers:
            request_headers.update(headers)
            request_headers = {key: value for key, value in request_headers.items() if value is not None}
        body = raw if raw is not None else json.dumps(payload).encode() if payload is not None else None
        connection = http.client.HTTPConnection("127.0.0.1", self.server.server_port, timeout=3)
        try:
            connection.request(method, path, body=body, headers=request_headers)
            response = connection.getresponse()
            content = response.read()
            return response.status, dict(response.getheaders()), content
        finally:
            connection.close()

    def login(self):
        status, headers, body = self.request(urlsplit(self.server.launch_url).path, auth=False)
        self.assertEqual(303, status)
        self.assertEqual("/", headers["Location"])
        self.assertIn("HttpOnly", headers["Set-Cookie"])
        self.assertIn("SameSite=Strict", headers["Set-Cookie"])
        self.cookie = headers["Set-Cookie"].split(";", 1)[0]
        return headers

    @staticmethod
    def payload(request_id="request-test-0001"):
        return {"question": "Test fixture question; no inference", "sources": [
            {"title": "Test source", "url": "https://example.invalid/source", "read_scope": "excerpt",
             "text": "HTTP_FIXTURE_INPUT_ONLY"}], "acknowledge_non_secure": True, "request_id": request_id}

    def create(self, payload=None):
        status, _, body = self.request("/api/runs", "POST", payload or self.payload())
        self.assertEqual(202, status, body)
        self.assertTrue(self.runner.entered.wait(2))
        return json.loads(body)["id"]

    def test_gateway_code_reaches_http_without_private_details(self):
        from scripts.chamber_gateway import GatewayError
        def fail(output, **kwargs):
            write_json(output / 'status.json', {'state': 'blocked', 'phase': 'initial',
                       'completed_stages': 0, 'attempts': [{'state': 'unknown'}]})
            self.runner.entered.set()
            raise GatewayError('SECRET provider text', code='usageLimitExceeded')
        self.server.desk.runner = fail
        self.login()
        ident = self.create()
        deadline = time.monotonic() + 3
        while self.server.desk.active is not None and time.monotonic() < deadline:
            time.sleep(.01)
        status, _, body = self.request('/api/runs/' + ident)
        self.assertEqual(status, 200)
        detail = json.loads(body)
        self.assertIn('usageLimitExceeded', detail['error'])
        self.assertIn('Never replay an unknown call', detail['error'])
        self.assertNotIn('SECRET', body.decode())
        self.assertFalse(detail['can_resume'])

    def wait_idle(self):
        self.runner.release.set()
        self.assertTrue(self.runner.finished.wait(3))
        deadline = time.monotonic() + 2
        while self.server.desk.active is not None and time.monotonic() < deadline:
            threading.Event().wait(.005)
        self.assertIsNone(self.server.desk.active)

    def test_authentication_host_csrf_and_sensitive_routes(self):
        for path in ("/api/state", "/api/historical-packet", "/library/index.html", "/api/runs/live-" + "0" * 32):
            self.assertEqual(401, self.request(path, auth=False)[0], path)
        self.assertEqual(401, self.request("/api/runs", "POST", self.payload(), auth=False)[0])
        self.login()
        for headers in ({"Host": "evil.example"}, {"Origin": "https://evil.example"}, {"Origin": None}, {"X-Chamber-Request": None}):
            self.assertEqual(403, self.request("/api/runs", "POST", self.payload(), headers=headers)[0], headers)
        self.assertEqual(403, self.request("/api/state", headers={"Host": "localhost"})[0])
        self.assertEqual(401, self.request("/api/state", headers={"Cookie": "chamber_session=wrong"})[0])
        status, headers, body = self.request("/api/state")
        self.assertEqual(200, status)
        self.assertEqual("no-store", headers["Cache-Control"])
        self.assertEqual("no-referrer", headers["Referrer-Policy"])
        self.assertNotIn(self.cookie.split("=", 1)[1].encode(), body)
        self.assertNotIn(urlsplit(self.server.launch_url).path.encode(), body)
        self.assertEqual([], self.runner.calls)

    def test_http_entry_runs_real_supervisor_runoff_with_injected_text_only_provider(self):
        from scripts.chamber_live import run_live
        from tests.test_chamber_live import InjectedProvider
        calls = []
        self.server.desk.runner = run_live
        self.provider.factory = lambda route: InjectedProvider(route, calls, deadlock=True, near_limits=True)
        self.login()
        status, _, body = self.request('/api/runs', 'POST', self.payload('runoff-http-entry-1'))
        self.assertEqual(status, 202, body)
        ident = json.loads(body)['id']
        # Near-limit transcripts are fsynced at every stage; Windows runs passed
        # 85 stages at 90 seconds. Keep the complete 99-stage capacity check.
        deadline = time.monotonic() + 180
        while self.server.desk.active is not None and time.monotonic() < deadline:
            threading.Event().wait(.05)
        self.assertIsNone(self.server.desk.active)
        status, _, body = self.request('/api/runs/' + ident)
        self.assertEqual(status, 200)
        record = json.loads(body)
        self.assertEqual((record['state'], record['phase'], len(calls)), ('complete', 'closed', 99), body)
        self.assertEqual(record['tally']['ballot_round'], 2)
        self.assertEqual(len([e for e in record['events'] if e['kind'] == 'tally']), 2)
        self.assertEqual(len([e for e in record['events'] if e['kind'] == 'brief']), 9)
        self.assertEqual(sorted(e['body']['kind'] for e in record['events'] if e['kind'] == 'brief'),
                         ['separate'] * 8 + ['winning'])
        saved = json.loads((self.path / 'runs' / ident / 'export.json').read_text(encoding='utf-8'))
        self.assertEqual(record['events'], saved['events'])
        self.assertLessEqual(max(len(prompt.encode('utf-8')) for prompt in calls), 262144)

    def test_launch_exchange_does_not_log_and_restart_revokes_capabilities(self):
        launch = urlsplit(self.server.launch_url).path
        captured = io.StringIO()
        with redirect_stderr(captured):
            self.login()
            status, headers, _ = self.request(launch, auth=False)
        self.assertNotIn(launch, captured.getvalue())
        self.assertNotIn(self.cookie, captured.getvalue())
        self.assertEqual(303, status, "The local launcher deliberately supports reopening this session")
        self.assertIn(self.cookie, headers["Set-Cookie"])
        old_cookie = self.cookie
        self.stop()
        self.start()
        self.assertEqual(401, self.request(launch, auth=False)[0])
        self.assertEqual(401, self.request("/api/state", headers={"Cookie": old_cookie})[0])
        self.login()
        self.assertNotEqual(old_cookie, self.cookie)

    def test_invalid_cookie_returns_401_without_request_crash(self):
        # Cookie's octal escape decodes to a non-ASCII value in SimpleCookie.
        status, _, _ = self.request("/api/state", headers={"Cookie": 'chamber_session="\\377"'}, auth=False)
        self.assertEqual(401, status)

    def test_library_is_authenticated_allowlisted_and_confined(self):
        allowed = self.path / "reader" / "index.html"
        allowed.parent.mkdir()
        allowed.write_text("EXACT_ALLOWED_READER", encoding="utf-8")
        secret = self.path / "private.json"
        secret.write_text("PRIVATE_MARKER_NEVER_SERVE", encoding="utf-8")
        self.server.desk.library["/library/index.html"] = allowed
        self.assertEqual(401, self.request("/library/index.html", auth=False)[0])
        self.login()
        self.assertEqual(b"EXACT_ALLOWED_READER", self.request("/library/index.html")[2])
        for path in ("/library/../private.json", "/library/%2e%2e/private.json", "/library/%252e%252e/private.json",
                     "/library/%2e%2e%5cprivate.json", "/.chamber-runtime/local.json", "/launch.json", "/.git/config"):
            status, _, body = self.request(path)
            self.assertEqual(404, status, path)
            self.assertNotIn(b"PRIVATE_MARKER_NEVER_SERVE", body)

    def test_post_requires_explicit_choice_valid_sources_and_json(self):
        self.login()
        for choice in (False, None, 1, "true"):
            payload = self.payload()
            payload["acknowledge_non_secure"] = choice
            self.assertEqual(400, self.request("/api/runs", "POST", payload)[0])
        for mutation in ({"sources": []}, {"question": ""}, {"request_id": "../secret"}, {"sources": ["invalid"]}):
            payload = self.payload() | mutation
            self.assertEqual(400, self.request("/api/runs", "POST", payload)[0])
        self.assertEqual(415, self.request("/api/runs", "POST", self.payload(), headers={"Content-Type": "text/plain"})[0])
        self.assertEqual(400, self.request("/api/runs", "POST", raw=b"{")[0])
        self.assertEqual(400, self.request("/api/runs", "POST", raw=b"x" * 100001)[0])
        self.assertEqual([], self.runner.calls)

    def test_duplicate_start_preserves_identity_and_dispatches_once(self):
        self.login()
        ident = self.create()
        first = copy.deepcopy(self.runner.calls)
        status, _, body = self.request("/api/runs", "POST", self.payload())
        self.assertEqual((202, {"id": ident}), (status, json.loads(body)))
        changed = self.payload() | {"question": "Changed question"}
        self.assertEqual(409, self.request("/api/runs", "POST", changed)[0])
        self.assertEqual(409, self.request("/api/runs", "POST", self.payload("different-request-0002"))[0])
        self.assertEqual(len(first), len(self.runner.calls))
        self.assertEqual(1, len(self.runner.calls))
        kwargs = self.runner.calls[0][1]
        self.assertIs(kwargs["non_secure"], True)
        self.assertIs(kwargs["resume"], False)
        self.assertEqual("https://example.invalid/source", kwargs["sources"][0]["locator"])

    def test_only_terminal_outputs_are_exposed_and_survive_restart(self):
        self.login()
        ident = self.create()
        output = self.path / "runs" / ident
        write_json(output / "export.json", {"events": [{"body": "SEALED_PREMATURE_EXPORT"}]})
        status, _, body = self.request("/api/runs/" + ident)
        self.assertEqual(200, status)
        self.assertEqual([], json.loads(body)["events"])
        self.assertNotIn(b"SEALED_PREMATURE_EXPORT", body)
        self.wait_idle()
        actual = json.loads(self.request("/api/runs/" + ident)[2])
        self.assertEqual("complete", actual["state"])
        self.assertEqual("EXACT_TEST_OUTPUT", actual["events"][0]["body"])
        self.assertFalse(actual["can_resume"])
        self.stop()
        self.start()
        self.login()
        restored = json.loads(self.request("/api/runs/" + ident)[2])
        self.assertEqual(actual["events"], restored["events"])
        self.assertEqual(actual["sources"], restored["sources"])
        self.assertEqual(1, len(self.runner.calls))
        self.assertEqual(202, self.request("/api/runs", "POST", self.payload())[0])
        self.assertEqual(1, len(self.runner.calls))

    def test_unknown_outcome_cannot_resume(self):
        self.login()
        self.runner.finish_state = "unknown"
        ident = self.create()
        self.wait_idle()
        detail = json.loads(self.request("/api/runs/" + ident)[2])
        self.assertFalse(detail["can_resume"])
        self.assertEqual([], detail["events"])
        self.assertEqual(409, self.request("/api/runs/" + ident + "/resume", "POST", {"request_id": "resume-test-0001"})[0])
        self.assertEqual(1, len(self.runner.calls))

    def audit_record(self, ident):
        return {'schema_version': 1, 'run_id': ident,
                'export_sha256': hashlib.sha256((self.path / 'runs' / ident / 'export.json').read_bytes()).hexdigest(),
                'status': 'content-rejected', 'reason': 'Clipped output <script>not executable</script>; original text retained.',
                'recorded_at_utc': '2026-11-24T23:00:00Z', 'recorded_by': 'coordinator'}

    def test_content_audit_is_external_hash_bound_and_preserves_original_bytes(self):
        self.login()
        ident = self.create()
        self.wait_idle()
        output = self.path / 'runs' / ident
        originals = {p.name: p.read_bytes() for p in output.iterdir() if p.is_file()}
        before = json.loads(self.request('/api/runs/' + ident)[2])
        self.assertIsNone(before['content_audit'], 'No audit must not imply approval')
        audit = self.audit_record(ident)
        write_json(self.path / 'audits' / (ident + '.json'), audit)
        after = json.loads(self.request('/api/runs/' + ident)[2])
        self.assertEqual(audit, after['content_audit'])
        self.assertEqual('complete', after['state'])
        self.assertEqual(before['events'], after['events'])
        state = json.loads(self.request('/api/state')[2])
        self.assertEqual(audit, state['runs'][0]['content_audit'])
        self.assertEqual(originals, {p.name: p.read_bytes() for p in output.iterdir() if p.is_file()})
        self.assertEqual(404, self.request('/api/runs/' + ident + '/audit', 'POST', audit)[0])
        self.assertEqual(1, len(self.runner.calls))

    def test_invalid_or_stale_content_audit_stays_visible_without_echoing_untrusted_note(self):
        self.login()
        ident = self.create()
        self.wait_idle()
        output = self.path / 'runs' / ident
        originals = {p.name: p.read_bytes() for p in output.iterdir() if p.is_file()}
        audit = self.audit_record(ident)
        target = self.path / 'audits' / (ident + '.json')
        target.parent.mkdir()
        invalid = [audit | {'run_id': 'live-' + '0' * 32}, audit | {'export_sha256': '0' * 64},
                   audit | {'status': 'approved'}, audit | {'schema_version': True},
                   audit | {'recorded_at_utc': '2026-11-24T23:00:00'}, audit | {'recorded_by': 'Michael'},
                   audit | {'reason': ''}, audit | {'reason': 'x' * 2001}, audit | {'extra': True}]
        for value in invalid:
            with self.subTest(value=value):
                write_json(target, value)
                response, _, body = self.request('/api/runs/' + ident)
                self.assertEqual(200, response)
                warning = json.loads(body)['content_audit']
                self.assertEqual('unverified-audit', warning['status'])
                self.assertIn('Do not treat this run as accepted', warning['reason'])
                self.assertNotIn('<script>', warning['reason'])
        for value in ['{', '[' * 1200 + ']' * 1200, 'x' * 16385,
                      json.dumps(audit)[:-1] + ',"status":"content-rejected"}']:
            target.write_text(value, encoding='utf-8')
            self.assertEqual('unverified-audit', json.loads(self.request('/api/runs/' + ident)[2])['content_audit']['status'])
        self.assertEqual(originals, {p.name: p.read_bytes() for p in output.iterdir() if p.is_file()})
        self.assertEqual(1, len(self.runner.calls))

    def test_audit_symlink_is_warning_not_loaded_content(self):
        self.login()
        ident = self.create()
        self.wait_idle()
        external = Path(self.temp.name) / 'external-audit.json'
        write_json(external, self.audit_record(ident))
        target = self.path / 'audits' / (ident + '.json')
        target.parent.mkdir()
        try:
            os.symlink(external, target)
        except OSError as error:
            self.skipTest('File symlink creation unavailable: ' + str(error))
        try:
            self.assertEqual('unverified-audit', json.loads(self.request('/api/runs/' + ident)[2])['content_audit']['status'])
        finally:
            target.unlink()

    def response_handler(self):
        self.login()
        handler = object.__new__(self.server.RequestHandlerClass)
        handler.server = self.server
        handler.path = '/api/state'
        handler.headers = {'Host': f'127.0.0.1:{self.server.server_port}', 'Cookie': self.cookie}
        handler.send_response = Mock()
        handler.send_header = Mock()
        handler.end_headers = Mock()
        handler.wfile = Mock()
        handler.close_connection = False
        return handler

    def test_peer_disconnect_during_headers_or_body_does_not_send_second_response(self):
        for location in ('headers', 'body'):
            with self.subTest(location=location):
                handler = self.response_handler()
                failing = handler.end_headers if location == 'headers' else handler.wfile.write
                failing.side_effect = ConnectionAbortedError(10053, 'peer disconnected')
                handler.do_GET()
                handler.send_response.assert_called_once_with(200)
                self.assertTrue(handler.close_connection)
                self.assertEqual(0 if location == 'headers' else 1, handler.wfile.write.call_count)

    def test_real_storage_failure_still_returns_503_and_nonconnection_write_error_propagates(self):
        handler = self.response_handler()
        with patch.object(self.server.desk, 'state', side_effect=OSError('storage failed')):
            handler.do_GET()
        handler.send_response.assert_called_once_with(503)
        self.assertIn(b'Saved record unavailable', handler.wfile.write.call_args.args[0])
        handler = self.response_handler()
        handler.wfile.write.side_effect = OSError('nonconnection write failure')
        with self.assertRaises(OSError):
            handler.reply(200, {})

    def test_durable_dispatched_journal_overrides_stale_status_for_recovery(self):
        self.login()
        self.runner.finish_state = "prepared"
        ident = self.create()
        self.wait_idle()
        output = self.path / "runs" / ident
        request = json.loads((ROOT / "tests/fixtures/agent-contract/request-a1.json").read_text(encoding="utf-8"))
        dispatch, _ = prepare_bundle(request, ROOT, self.path / "test-bundle")
        from scripts.agent_contract import fingerprint
        row = {"schema_version": "1.0.0", "attempt_id": "durable-test", "state": "prepared", "dispatch": dispatch,
               "dispatch_sha256": fingerprint(dispatch), "prompt_sha256": dispatch["prompt"]["sha256"],
               "route_sha256": dispatch["route_sha256"], "operation_id": dispatch["dispatch_id"],
               "broker_request_id": dispatch["dispatch_id"], "created_at": 1,
               "deadline": 1 + dispatch["limits"]["timeout_seconds"], "session_actor": dispatch["actor_id"],
               "reservation": {"generations": 1, "output_tokens": dispatch["limits"]["output_tokens"],
                               "cost_microusd": dispatch["limits"]["max_cost_microusd"]}}
        journal = output / "supervisor/attempts.jsonl"
        journal.parent.mkdir()
        journal.write_text(json.dumps(row) + "\n" + json.dumps(row | {"state": "dispatched"}) + "\n", encoding="utf-8")
        write_json(output / "status.json", {"state": "running", "phase": "initial", "completed_stages": 0, "attempts": []})
        detail = json.loads(self.request("/api/runs/" + ident)[2])
        self.assertFalse(detail["can_resume"], "A stale status projection cannot authorize recovery of dispatched work")
        self.assertEqual(409, self.request("/api/runs/" + ident + "/resume", "POST", {"request_id": "resume-test-0001"})[0])
        self.assertEqual(1, len(self.runner.calls))

    def test_torn_durable_journal_returns_visible_error_and_stays_unchanged(self):
        self.login()
        self.runner.finish_state = "prepared"
        ident = self.create()
        self.wait_idle()
        journal = self.path / "runs" / ident / "supervisor/attempts.jsonl"
        journal.parent.mkdir()
        original = b'{"incomplete":'
        journal.write_bytes(original)
        self.assertEqual(503, self.request("/api/runs/" + ident)[0])
        self.assertEqual(409, self.request("/api/runs/" + ident + "/resume", "POST", {"request_id": "resume-test-0001"})[0])
        self.assertEqual(original, journal.read_bytes())
        self.assertEqual(1, len(self.runner.calls))

    def test_safe_interruption_requires_explicit_recovery_and_deduplicates(self):
        self.login()
        self.runner.finish_state = "prepared"
        ident = self.create()
        self.wait_idle()
        self.stop()
        self.start()
        self.login()
        self.assertEqual(1, len(self.runner.calls), "Loading the desk must not dispatch")
        detail = json.loads(self.request("/api/runs/" + ident)[2])
        self.assertTrue(detail["can_resume"])
        self.runner.finish_state = "complete"
        request = {"request_id": "resume-test-0001"}
        self.assertEqual(202, self.request("/api/runs/" + ident + "/resume", "POST", request)[0])
        deadline = time.monotonic() + 2
        while len(self.runner.calls) < 2 and time.monotonic() < deadline:
            threading.Event().wait(.005)
        self.assertEqual(2, len(self.runner.calls))
        self.assertTrue(self.runner.calls[-1][1]["resume"])
        self.assertNotIn("question", self.runner.calls[-1][1])
        self.assertEqual(202, self.request("/api/runs/" + ident + "/resume", "POST", request)[0])
        self.assertEqual(2, len(self.runner.calls))

    def test_persisted_job_without_explicit_authorization_is_rejected(self):
        self.stop()
        ident = "live-" + "0" * 32
        write_json(self.path / "jobs" / (ident + ".json"), {"id": ident, "request_id": "tampered-job-001",
                   "resume_ids": [], "payload": {"question": "UNAUTHORIZED", "sources": [], "non_secure": False}})
        with self.assertRaises((ValueError, OSError)):
            desk = ResearchDesk(self.path, provider=self.provider, runner=self.runner, load_archive=False)
            desk.close()

    def test_jobs_reparse_directory_is_rejected(self):
        self.stop()
        jobs = self.path / "jobs"
        jobs.rmdir()
        external = Path(self.temp.name) / "external-jobs"
        external.mkdir()
        try:
            os.symlink(external, jobs, target_is_directory=True)
        except OSError as error:
            self.skipTest("Directory symlink creation unavailable: " + str(error))
        try:
            with self.assertRaises((ValueError, OSError)):
                desk = ResearchDesk(self.path, provider=self.provider, runner=self.runner, load_archive=False)
                desk.close()
        finally:
            jobs.unlink()

    def test_library_file_replaced_by_symlink_is_not_served(self):
        allowed = self.path / "reader" / "index.html"
        allowed.parent.mkdir()
        target = Path(self.temp.name) / "private.txt"
        target.write_text("DO_NOT_EXPOSE_LINK_TARGET", encoding="utf-8")
        self.server.desk.library["/library/index.html"] = allowed
        try:
            os.symlink(target, allowed)
        except OSError as error:
            self.skipTest("File symlink creation unavailable: " + str(error))
        try:
            self.login()
            status, _, body = self.request("/library/index.html")
            self.assertIn(status, (403, 404, 503))
            self.assertNotIn(b"DO_NOT_EXPOSE_LINK_TARGET", body)
        finally:
            allowed.unlink()


if __name__ == "__main__":
    unittest.main()
