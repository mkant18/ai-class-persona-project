import io
import json
import tempfile
import threading
import unittest
import unittest.mock
from contextlib import redirect_stderr, redirect_stdout
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from scripts import chamber_stress as stress
from scripts.chamber_gateway import GatewayError
from scripts.local_provider import LocalOpenAIAdapter, canonical_local_route
from scripts.provider_adapters import canonical_route, create_adapter

ROOT = Path(__file__).resolve().parents[1]


def filled_packet():
    packet = stress.packet_template()
    packet['duty_statement'] = 'In every world the professional duty stays with licensed lawyers.'
    for key in stress.WORLDS:
        packet['worlds'][key] = {'title': 'World ' + key, 'text': 'Neutral description of world ' + key + '.'}
    packet['evidence_sheet'] = 'S1 shows something. It does not show more.'
    return packet


class FakeServer(BaseHTTPRequestHandler):
    reply = {}
    requests = []

    def log_message(self, *args):
        pass

    def do_GET(self):
        self._send({'data': [{'id': 'qwen3:14b'}, {'id': 'llama3.1:8b'}]})

    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers['Content-Length'])))
        FakeServer.requests.append(body)
        self._send(FakeServer.reply(body))

    def _send(self, value):
        data = json.dumps(value).encode()
        self.send_response(200)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Content-Length', str(len(data)))
        self.end_headers()
        self.wfile.write(data)


def completion(body, content='## World A\nBest case from my lens ...', finish='stop', model=None, usage=None):
    return {'model': model or body['model'], 'choices': [{'message': {'role': 'assistant', 'content': content},
                                                          'finish_reason': finish}],
            'usage': usage or {'prompt_tokens': 3000, 'completion_tokens': 900}}


class LocalAdapterTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = ThreadingHTTPServer(('127.0.0.1', 0), FakeServer)
        threading.Thread(target=cls.server.serve_forever, daemon=True).start()
        cls.endpoint = 'http://127.0.0.1:%d/v1' % cls.server.server_address[1]

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()

    def setUp(self):
        FakeServer.requests = []
        FakeServer.reply = completion

    def adapter(self, **settings):
        return LocalOpenAIAdapter(stress.local_route(self.endpoint, 'qwen3:14b', timeout_seconds=5, settings=settings))

    def test_single_fresh_message_with_settings(self):
        text, receipt = self.adapter(temperature=0.2, seed=7).complete('hello')
        self.assertIn('Best case', text)
        sent = FakeServer.requests[0]
        self.assertEqual(sent['messages'], [{'role': 'user', 'content': 'hello'}])
        self.assertEqual((sent['temperature'], sent['seed'], sent['stream']), (0.2, 7, False))
        self.adapter(reasoning_effort='none').complete('hi')
        self.assertEqual(FakeServer.requests[-1]['reasoning_effort'], 'none')
        self.assertNotIn('tools', sent)
        self.assertEqual(receipt['model'], 'qwen3:14b')
        self.assertTrue(receipt['loopback'])
        self.assertEqual(receipt['usage'], {'input_tokens': 3000, 'output_tokens': 900, 'cost_microusd': 0})

    def test_lists_models(self):
        self.assertEqual(self.adapter().list_models(), ['llama3.1:8b', 'qwen3:14b'])

    def test_rejects_truncated_wrong_model_and_tool_calls(self):
        FakeServer.reply = lambda body: completion(body, finish='length')
        with self.assertRaisesRegex(GatewayError, 'output token limit'):
            self.adapter().complete('x')
        FakeServer.reply = lambda body: completion(body, model='other')
        with self.assertRaisesRegex(GatewayError, 'answered as model'):
            self.adapter().complete('x')
        FakeServer.reply = lambda body: {'model': body['model'], 'choices': [{'message': {
            'content': '', 'tool_calls': [{'id': 1}]}, 'finish_reason': 'stop'}]}
        with self.assertRaisesRegex(GatewayError, 'tool-free'):
            self.adapter().complete('x')

    def test_think_block_split_from_answer(self):
        FakeServer.reply = lambda body: completion(body, content='<think>plan</think>\n\nMemo text')
        text, receipt = self.adapter().complete('x')
        self.assertEqual(text, 'Memo text')
        self.assertEqual(receipt['reasoning_text'], 'plan')
        def ollama_reasoning(body):  # Ollama returns thinking in message.reasoning
            reply = completion(body, content='Memo text')
            reply['choices'][0]['message']['reasoning'] = 'thought'
            return reply
        FakeServer.reply = ollama_reasoning
        text, receipt = self.adapter().complete('x')
        self.assertEqual((text, receipt['reasoning_text']), ('Memo text', 'thought'))

    def test_unreachable_server(self):
        adapter = LocalOpenAIAdapter(stress.local_route('http://127.0.0.1:9/v1', 'm', timeout_seconds=2))
        with self.assertRaisesRegex(GatewayError, 'unreachable'):
            adapter.complete('x')

    def test_route_validation(self):
        base = stress.local_route(self.endpoint, 'm')
        for change in ({'endpoint': 'http://127.0.0.1:1/api'}, {'endpoint': 'http://u:p@host/v1'},
                       {'endpoint': 'file:///v1'}, {'auth_class': 'chatgpt'}, {'model': 'latest'},
                       {'settings': {'temperature': 9}}, {'settings': {'num_ctx': 4}},
                       {'settings': {'reasoning_effort': 'max'}}):
            with self.subTest(change=change), self.assertRaises(GatewayError):
                canonical_local_route({**base, **change})
        with self.assertRaises(GatewayError):
            canonical_local_route({**base, 'adapter': 'codex'})
        with self.assertRaises(GatewayError):  # the reviewed route checker still refuses local routes
            canonical_route(base)
        with self.assertRaises(GatewayError):
            create_adapter(base)


class StressRunTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)
        self.packet = self.dir / 'packet.json'
        self.packet.write_text(json.dumps(filled_packet()), encoding='utf-8')

    def tearDown(self):
        self.tmp.cleanup()

    def test_rotation_matches_outline_and_prompt_is_identical(self):
        people = stress.personas(ROOT)
        self.assertEqual(len(people), 9)
        orders = {p['slug']: p['order'] for p in people}
        self.assertEqual(orders, stress.ROTATION)
        outline = (ROOT / stress.PLAN).read_text(encoding='utf-8')
        self.assertIn(stress.PROMPT_TEMPLATE, outline.replace('\n', ' '))
        packet = filled_packet()
        prompt = stress.build_prompt(next(p for p in people if p['slug'] == 'power-critics'), packet)
        self.assertLess(prompt.index('World C:'), prompt.index('World A:'))
        self.assertLess(prompt.index('World A:'), prompt.index('World B:'))
        tails = {stress.build_prompt(p, packet).split('## Instructions\n\n')[1].replace(p['name'], 'X') for p in people}
        self.assertEqual(len(tails), 1)
        for p in people:
            self.assertNotIn('ballot', stress.build_prompt(p, packet).split('## Instructions')[1].casefold())

    def test_placeholder_packet_refused(self):
        self.packet.write_text(json.dumps(stress.packet_template()), encoding='utf-8')
        with self.assertRaisesRegex(ValueError, 'TODO'):
            stress.load_packet(self.packet)

    def test_fake_run_saves_nine_memos_without_overwrite(self):
        out = self.dir / 'run'
        manifest = stress.run(self.packet, out, stress.fake_route(), log=lambda _: None)
        self.assertEqual(manifest['mode'], 'non-voting-stress-test-v1')
        self.assertEqual(len(list((out / 'round1').glob('*.md'))), 9)
        self.assertEqual(len(list((out / 'prompts').glob('*.txt'))), 9)
        receipt = json.loads((out / 'receipts' / 'builders.json').read_text(encoding='utf-8'))
        self.assertEqual(receipt['world_order'], 'ABC')
        self.assertIn('Methods', receipt['review_flags']['missing_headings'])
        with self.assertRaises(FileExistsError):
            stress.run(self.packet, out, stress.fake_route(), log=lambda _: None)

    def test_prompts_only_then_resume_and_changed_inputs_refused(self):
        out = self.dir / 'run'
        stress.run(self.packet, out, stress.fake_route(), prompts_only=True, log=lambda _: None)
        self.assertFalse((out / 'round1').exists())
        stress.run(self.packet, out, stress.fake_route(), resume=True, log=lambda _: None)
        self.assertEqual(len(list((out / 'round1').glob('*.md'))), 9)
        changed = filled_packet()
        changed['evidence_sheet'] += ' Edited later.'
        self.packet.write_text(json.dumps(changed), encoding='utf-8')
        with self.assertRaisesRegex(ValueError, 'resume refused'):
            stress.run(self.packet, out, stress.fake_route(), resume=True, log=lambda _: None)

    def test_failure_recorded_and_not_retried(self):
        out = self.dir / 'run'
        calls = []

        class Failing:
            def complete(self, prompt):
                calls.append(prompt)
                raise GatewayError('local model server unreachable')

        with self.assertRaises(GatewayError):
            stress.run(self.packet, out, stress.fake_route(), adapter_factory=lambda r: Failing(), log=lambda _: None)
        self.assertTrue((out / 'failures' / 'builders.json').exists())
        with self.assertRaisesRegex(RuntimeError, 'failed earlier'):
            stress.run(self.packet, out, stress.fake_route(), resume=True, log=lambda _: None)
        self.assertEqual(len(calls), 1)

    def test_local_is_default_and_resolution_order(self):
        resolve = stress.local_settings_from
        self.assertEqual(resolve(None, None, environ={}, config={'local_llm_endpoint': 'http://127.0.0.1:1234/v1',
                                                                'local_llm_model': 'm1'}),
                         ('http://127.0.0.1:1234/v1', 'm1'))
        self.assertEqual(resolve(None, None, environ={'CHAMBER_LOCAL_ENDPOINT': 'http://h/v1', 'CHAMBER_LOCAL_MODEL': 'm2'},
                                 config={'local_llm_endpoint': 'x', 'local_llm_model': 'y'}), ('http://h/v1', 'm2'))
        self.assertEqual(resolve('http://f/v1', 'm3', environ={'CHAMBER_LOCAL_MODEL': 'm2'}, config={}),
                         ('http://f/v1', 'm3'))
        self.assertEqual(resolve(None, None, environ={}, config={}),
                         ('http://127.0.0.1:11434/v1', 'qwen4-35b-a3b-abliterated:iq4_xs'))

    def test_review_flags_and_truncation_warning(self):
        flags = stress.review_flags('World B is more plausible than World A; I would vote for it, 70% likely.')
        self.assertIn('probability or likelihood word', flags)
        self.assertIn('percentage', flags)
        self.assertIn('ranking or vote', flags)
        self.assertIn('comparison between worlds', flags)
        self.assertIsNotNone(stress._truncation_warning('x' * 40000, {'usage': {'input_tokens': 2048}}))
        self.assertIsNone(stress._truncation_warning('x' * 40000, {'usage': {'input_tokens': 9000}}))

    def test_cli_init_and_argument_checks(self):
        target = self.dir / 'new-packet.json'
        with redirect_stdout(io.StringIO()):
            self.assertEqual(stress.main(['init-packet', str(target)]), 0)
        self.assertIn('TODO', target.read_text(encoding='utf-8'))
        with redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
            stress.main(['run', '--packet', str(self.packet), '--output', str(self.dir / 'o'), '--backend', 'codex',
                         '--model', 'x'])


if __name__ == '__main__':
    unittest.main()
