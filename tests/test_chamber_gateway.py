import json
import io
import os
from pathlib import Path
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

from scripts.chamber_gateway import CodexOAuthGateway, GatewayError, OAuthGateway


class GatewayTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        package = Path(self.temp.name)
        (package / "dist" / "core").mkdir(parents=True)
        (package / "dist" / "core" / "model-runtime.js").touch()
        self.gateway = OAuthGateway(package)

    def test_rejects_unpinned_model_and_empty_prompt(self):
        with self.assertRaises(GatewayError):
            OAuthGateway(self.gateway.package_dir, model="arbitrary")
        with self.assertRaises(GatewayError):
            self.gateway.complete("  ")
        with self.assertRaises(GatewayError):
            self.gateway.complete("x" * 30001)

    def test_child_environment_excludes_override_routes(self):
        with patch.dict(os.environ, {"OPENAI_API_KEY": "SECRET", "NODE_OPTIONS": "--inspect",
                                     "PI_API_KEY": "SECRET", "PATH": "safe"}):
            env = self.gateway._environment()
        self.assertEqual(env["PATH"], "safe")
        self.assertFalse({"OPENAI_API_KEY", "NODE_OPTIONS", "PI_API_KEY"} & env.keys())

    @patch("scripts.chamber_gateway.subprocess.run")
    def test_one_fresh_text_request_and_pinned_receipt(self, run):
        receipt = {"provider": "openai-codex", "model": "gpt-6-sol", "auth": "oauth",
                   "tools": 0, "api": "openai-codex-responses",
                   "endpoint": "https://chatgpt.com/backend-api", "contextMessages": 1}
        run.return_value.returncode = 0
        run.return_value.stdout = json.dumps({"text": "OK", "receipt": receipt})
        text, actual = self.gateway.complete("synthetic")
        self.assertEqual((text, actual), ("OK", receipt))
        args, kwargs = run.call_args
        payload = json.loads(kwargs["input"])
        self.assertEqual(payload["prompt"], "synthetic")
        self.assertEqual((payload["action"], payload["model"]), ("complete", "gpt-6-sol"))
        self.assertEqual(args[0][1:3], ["--input-type=module", "-e"])
        self.assertEqual(kwargs["cwd"], self.gateway.package_dir)

    @patch("scripts.chamber_gateway.subprocess.run")
    def test_no_fallback_on_failure_or_receipt_mismatch(self, run):
        run.return_value.returncode = 2
        run.return_value.stdout = '{"failure":{"status":429}}'
        with self.assertRaisesRegex(GatewayError, "quota"):
            self.gateway.complete("synthetic")
        run.return_value.returncode = 0
        run.return_value.stdout = '{"receipt":{"provider":"other","model":"gpt-6-sol","auth":"oauth","tools":0}}'
        with self.assertRaisesRegex(GatewayError, "receipt"):
            self.gateway.check()
        run.return_value.stdout = json.dumps({"receipt": {"provider": "openai-codex", "model": "gpt-6-sol",
            "auth": "oauth", "tools": 0, "api": "openai-codex-responses",
            "endpoint": "https://untrusted.invalid", "contextMessages": 1}})
        with self.assertRaisesRegex(GatewayError, "receipt"):
            self.gateway.check()
        self.assertEqual(run.call_count, 3)


class NativeGatewayTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        root = Path(self.temp.name)
        cli = root / "codex.exe"
        cli.touch()
        home = root / ".chamber-runtime" / "codex-oauth-home"
        home.mkdir(parents=True)
        self.gateway = CodexOAuthGateway(cli, home)

    @patch("scripts.chamber_gateway.subprocess.run")
    def test_native_login_required_and_competing_environment_denied(self, run):
        status = "Not logged in\n"
        def command_result(args, **_kwargs):
            if args[-1] == "--version":
                return SimpleNamespace(returncode=0, stdout="codex-cli 0.162.1\n", stderr="")
            return SimpleNamespace(returncode=0, stdout="", stderr=status)
        run.side_effect = command_result
        with self.assertRaisesRegex(GatewayError, "login required"):
            self.gateway.check()
        status = "Logged in using ChatGPT\n"
        with patch.dict(os.environ, {"OPENAI_API_KEY": "SECRET", "CODEX_HOME": "wrong",
                                     "OPENAI_BASE_URL": "https://wrong.invalid"}):
            receipt = self.gateway.check()
        self.assertEqual(receipt["auth"], "chatgpt")
        self.assertEqual(run.call_count, 4)
        self.assertEqual(run.call_args.kwargs["env"]["CODEX_HOME"], str(self.gateway.codex_home))
        self.assertNotIn("OPENAI_API_KEY", run.call_args.kwargs["env"])
        self.assertNotIn("OPENAI_BASE_URL", run.call_args.kwargs["env"])

    def test_native_args_pin_catalog_and_disable_capabilities(self):
        args = self.gateway._args()
        self.assertIn('model_provider="openai"', args)
        self.assertIn('web_search="disabled"', args)
        self.assertIn('tools.experimental_request_user_input.enabled=false', args)
        self.assertIn('orchestrator.mcp.enabled=false', args)
        self.assertIn('model_catalog_json="' + self.gateway._CATALOG.as_posix() + '"', args)
        for name in ("shell_tool", "plugins", "apps", "hooks", "deferred_executor",
                     "stable_environment_tools", "multi_agent", "code_mode"):
            self.assertEqual(args[args.index(name) - 1], "--disable")

    @patch("scripts.chamber_gateway.subprocess.run")
    def test_native_login_status_allows_diagnostic_lines_not_false_statuses(self, run):
        cases = ((0, "", "diagnostic\nLogged in using ChatGPT\n", True),
                 (0, "Logged in using ChatGPT\ndiagnostic\n", "", True),
                 (1, "", "Logged in using ChatGPT\n", False),
                 (0, "", "Not logged in\n", False),
                 (0, "", "Logged in using an API key\n", False),
                 (0, "", "diagnostic: Logged in using ChatGPT\n", False))
        for code, stdout, stderr, allowed in cases:
            with self.subTest(code=code, stdout=stdout, stderr=stderr):
                run.side_effect = [SimpleNamespace(returncode=0, stdout="codex-cli 0.162.1\n", stderr=""),
                                   SimpleNamespace(returncode=code, stdout=stdout, stderr=stderr)]
                if allowed:
                    self.assertEqual(self.gateway.check()["auth"], "chatgpt")
                else:
                    with self.assertRaisesRegex(GatewayError, "login required"):
                        self.gateway.check()

    def test_native_rejects_unpinned_model_and_empty_prompt(self):
        with self.assertRaises(GatewayError):
            CodexOAuthGateway(self.gateway.cli, self.gateway.codex_home, model="other")
        with self.assertRaises(GatewayError):
            self.gateway.complete(" ")
        with self.assertRaises(GatewayError):
            self.gateway.complete('x' * 320001)

    def test_native_usage_is_bound_to_every_thread_and_turn_and_output_limit(self):
        from unittest.mock import Mock
        config = dict(model_provider='openai', web_search='disabled', project_doc_max_bytes=0,
                      chatgpt_base_url='https://chatgpt.com/backend-api/',
                      features={name: False for name in self.gateway._DISABLED})
        account = {'type': 'chatgpt', 'email': 'synthetic@example.invalid'}
        results = [(1, {}), (2, {'account': account}), (3, {'data': [{'model': 'gpt-6-sol'}]}),
                   (4, {'config': config}), (5, {'thread': {'id': 'fixture-thread'},
                       'model': 'gpt-6-sol', 'modelProvider': 'openai', 'instructionSources': []}),
                   (7, {'account': account}), (6, {'turn': {'id': 'fixture-turn'}})]
        complete = {'method': 'turn/completed', 'params': {'threadId': 'fixture-thread', 'turn': {
            'id': 'fixture-turn', 'status': 'completed', 'items': [{'type': 'agentMessage', 'text': 'done'}]}}}
        def usage(thread='fixture-thread', turn='fixture-turn', inputs=100, outputs=8):
            return {'method': 'thread/tokenUsage/updated', 'params': {
                'threadId': thread, 'turnId': turn,
                'tokenUsage': {'last': {'inputTokens': inputs, 'outputTokens': outputs}}}}
        malformed = usage()
        malformed['params']['tokenUsage'] = ['wrong type']
        cases = [([usage()], True), ([usage(thread='another-thread')], False),
                 ([usage(turn='another-turn')], False),
                 ([usage(thread='another-thread'), usage()], False),
                 ([usage(outputs=21), usage(outputs=8)], False),
                 ([usage(inputs=True)], False), ([usage(outputs=-1)], False),
                 ([malformed], False)]
        self.gateway.output_token_limit = 20
        for events, accepted in cases:
            with self.subTest(events=events):
                frames = [{'id': key, 'result': value} for key, value in results] + events + [complete]
                process = Mock(stdin=io.StringIO(), stdout=io.StringIO(
                    '\n'.join(json.dumps(frame) for frame in frames) + '\n'))
                process.wait.return_value = 0
                with patch.object(self.gateway, 'check', return_value={'auth': 'chatgpt'}), \
                     patch('scripts.chamber_gateway.subprocess.Popen', return_value=process):
                    if accepted:
                        from scripts.agent_contract import fingerprint
                        schema = {'type': 'object', 'properties': {'body': {'type': 'string'}},
                                  'required': ['body'], 'additionalProperties': False}
                        text, receipt = self.gateway.complete('Injected parser test; no inference', output_schema=schema)
                        self.assertEqual(text, 'done')
                        self.assertEqual(receipt['usage'], {'input_tokens': 100, 'output_tokens': 8})
                        self.assertEqual(receipt['outputSchemaSha256'], fingerprint(schema))
                        self.assertIn('no hard generation token cap', receipt['tokenLimitEnforcement'])
                    else:
                        with self.assertRaises(GatewayError):
                            self.gateway.complete('Injected parser test; no inference')
                process.terminate.assert_called_once()

    def test_native_event_validation_and_transport_bounds(self):
        from unittest.mock import Mock
        config = dict(model_provider='openai', web_search='disabled', project_doc_max_bytes=0,
                      chatgpt_base_url='https://chatgpt.com/backend-api/',
                      features={name: False for name in self.gateway._DISABLED})
        account = {'type': 'chatgpt', 'email': 'synthetic@example.invalid'}
        results = [(1, {}), (2, {'account': account}), (3, {'data': [{'model': 'gpt-6-sol'}]}),
                   (4, {'config': config}), (5, {'thread': {'id': 'fixture-thread'},
                       'model': 'gpt-6-sol', 'modelProvider': 'openai', 'instructionSources': []}),
                   (7, {'account': account}), (6, {'turn': {'id': 'fixture-turn'}})]
        attacks = [
            {'method': 'item/started', 'params': {'item': {'type': 'userMessage', 'text': 'x' * 2000001}}},
            {'method': None, 'params': {}},
            {'method': 'turn/completed', 'params': []},
            {'method': 'turn/completed', 'params': {'threadId': 'fixture-thread', 'turn': 'invalid'}},
            {'method': 'turn/completed', 'params': {'threadId': 'other-thread', 'turn': {
                'id': 'fixture-turn', 'status': 'completed',
                'items': [{'type': 'agentMessage', 'text': 'wrong thread'}]}}},
            {'method': 'turn/completed', 'params': {'threadId': 'fixture-thread', 'turn': {
                'id': 'other-turn', 'status': 'completed',
                'items': [{'type': 'agentMessage', 'text': 'wrong turn'}]}}},
            {'method': 'item/started', 'params': {'item': {'type': 'commandExecution'}}},
            {'method': 'item/tool/call', 'params': {}},
            {'method': 'account/updated', 'params': {'authMode': 'chatgpt'}},
            {'method': 'model/rerouted', 'params': {}},
            {'method': 'hook/started', 'params': {}},
            {'id': 44, 'method': 'item/tool/call', 'params': {}},
        ]
        for attack in attacks:
            with self.subTest(method=attack['method']):
                frames = [{'id': key, 'result': value} for key, value in results] + [attack]
                process = Mock(stdin=io.StringIO(), stdout=io.StringIO('\n'.join(json.dumps(f) for f in frames) + '\n'))
                process.wait.return_value = 0
                with patch.object(self.gateway, 'check', return_value={'auth': 'chatgpt'}), \
                     patch('scripts.chamber_gateway.subprocess.Popen', return_value=process), \
                     self.assertRaises(GatewayError):
                    self.gateway.complete('SYNTHETIC parser test; no model call')
                process.terminate.assert_called_once()

        echo = {'method': 'item/started', 'params': {'item': {
            'type': 'userMessage', 'text': 'x' * 20000}}}
        completed = {'method': 'turn/completed', 'params': {
            'threadId': 'fixture-thread', 'turn': {'id': 'fixture-turn',
            'status': 'completed', 'items': [{'type': 'agentMessage', 'text': 'done'}]}}}
        for count, accepted in ((20, True), (801, False)):
            with self.subTest(echo_frames=count):
                frames = ([{'id': key, 'result': value} for key, value in results]
                          + [echo] * count + [completed])
                process = Mock(stdin=io.StringIO(), stdout=io.StringIO(
                    '\n'.join(json.dumps(f) for f in frames) + '\n'))
                process.wait.return_value = 0
                with patch.object(self.gateway, 'check', return_value={'auth': 'chatgpt'}), \
                     patch('scripts.chamber_gateway.subprocess.Popen', return_value=process):
                    if accepted:
                        self.assertEqual(self.gateway.complete('x' * 320000)[0], 'done')
                    else:
                        with self.assertRaisesRegex(GatewayError, 'output limit exceeded'):
                            self.gateway.complete('SYNTHETIC oversized echo test')
                process.terminate.assert_called_once()


    def test_native_errors_keep_typed_reason_and_discard_private_provider_text(self):
        from unittest.mock import Mock
        from scripts.chamber_gateway import gateway_failure
        config = dict(model_provider='openai', web_search='disabled', project_doc_max_bytes=0,
                      chatgpt_base_url='https://chatgpt.com/backend-api/',
                      features={name: False for name in self.gateway._DISABLED})
        account = {'type': 'chatgpt'}
        results = [(1, {}), (2, {'account': account}), (3, {'data': [{'model': 'gpt-6-sol'}]}),
                   (4, {'config': config}), (5, {'thread': {'id': 'fixture-thread'},
                    'model': 'gpt-6-sol', 'modelProvider': 'openai', 'instructionSources': []}),
                   (7, {'account': account}), (6, {'turn': {'id': 'fixture-turn'}})]
        for info, expected in [('usageLimitExceeded', 'usageLimitExceeded'),
                               ({'responseStreamDisconnected': {'httpStatusCode': 503}}, 'responseStreamDisconnected'),
                               ('SECRET arbitrary value', 'gateway-error')]:
            for notification in (True, False):
                with self.subTest(info=info, notification=notification):
                    error = {'message': 'SECRET token/account data', 'additionalDetails': 'SECRET', 'codexErrorInfo': info}
                    event = ({'method': 'error', 'params': {'threadId': 'fixture-thread',
                             'turnId': 'fixture-turn', 'willRetry': True, 'error': error}} if notification else
                             {'method': 'turn/completed', 'params': {'threadId': 'fixture-thread',
                              'turn': {'id': 'fixture-turn', 'status': 'failed', 'error': error, 'items': []}}})
                    frames = [{'id': key, 'result': value} for key, value in results] + [event]
                    process = Mock(stdin=io.StringIO(), stdout=io.StringIO('\n'.join(json.dumps(f) for f in frames) + '\n'))
                    process.wait.return_value = 0
                    with patch.object(self.gateway, 'check', return_value={'auth': 'chatgpt'}), \
                         patch('scripts.chamber_gateway.subprocess.Popen', return_value=process), \
                         self.assertRaises(GatewayError) as caught:
                        self.gateway.complete('Synthetic protocol error fixture; no inference')
                    diagnostic = gateway_failure(caught.exception)
                    self.assertEqual(diagnostic['code'], expected)
                    self.assertNotIn('SECRET', str(caught.exception) + json.dumps(diagnostic))
                    process.terminate.assert_called_once()



if __name__ == "__main__":
    unittest.main()
