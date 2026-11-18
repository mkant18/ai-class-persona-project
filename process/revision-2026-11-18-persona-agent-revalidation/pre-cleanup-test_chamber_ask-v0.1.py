import json
import os
import tempfile
import unittest
import urllib.error
import urllib.request
from contextlib import ExitStack, redirect_stderr, redirect_stdout
from io import StringIO
from pathlib import Path
from unittest.mock import patch

from scripts import chamber_ask as ca


PLUGIN = '''from scripts.chamber_research import method
@method('toy')
def toy(q):
    return [dict(source='toy', title='T', url='https://x.example', date='2026', excerpt='raw ' + q)]
'''


class ChamberAskTests(unittest.TestCase):
    def setUp(self):
        os.chdir(ca.REPO)  # identity_digest uses repo-relative paths

    def test_evidence_builder(self):
        self.assertEqual(ca.build_evidence([]), ca.NO_EVIDENCE)
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / 'a.txt'
            f.write_text('hello', encoding='utf-8')
            self.assertIn('[S01] a.txt\nhello', ca.build_evidence([str(f)]))

    def test_run_status_and_fresh_dir(self):
        with tempfile.TemporaryDirectory() as d:
            run = Path(d) / 'r'
            case = ca.Case(run, ca.Fake('majority'), 'Q?', ca.NO_EVIDENCE, session={'provider': 'codex', 'model': None}, software_test=True, researcher=ca.fake_research)
            case.run()
            st = json.loads((run / 'status.json').read_text())
            self.assertEqual(st['state'], 'complete')
            self.assertEqual(st['tally']['denominator'], 9)
            self.assertNotIn('Position test', json.dumps(st))  # metadata only
            self.assertTrue((run / 'research' / 'log.json').is_file())
            self.assertIn('R01', json.loads((run / 'research' / 'packet.json').read_text())['packet'])
            with self.assertRaises(FileExistsError):
                ca.Case(run, ca.Fake('majority'), 'Q?', ca.NO_EVIDENCE, session={'provider': 'codex', 'model': None}, software_test=True)

    def test_research_registry_and_plugin(self):
        from scripts import chamber_research as cr
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / 'p.py').write_text(PLUGIN, encoding='utf-8')
            cr.load_plugins(d)
            try:
                packet, log = cr.run([('a', 'hello world')], methods=['toy'])
                self.assertIn('[R01] T | toy', packet)
                self.assertEqual(log['methods'], ['toy'])
                with self.assertRaises(ValueError):
                    cr.run([('a', 'q')], methods=['nope'])
            finally:
                cr.REGISTRY.pop('toy', None)

    def test_accuracy_helpers(self):
        from scripts import chamber_research as cr
        q = 'large law firm associate hiring generative AI 2026'
        junk = dict(title='LARGE | English meaning', excerpt='The meaning of large is big.')
        good = dict(title='Law firms cut associate hiring as generative AI spreads', excerpt='Large firms report fewer 2026 associate offers.')
        self.assertEqual(cr.relevance(q, junk), 0.0)
        self.assertGreaterEqual(cr.relevance(q, good), cr.MIN_RELEVANCE)
        self.assertEqual(cr._canon('https://www.Example.com/a/?utm_source=x&id=2#frag'), cr._canon('http://example.com/a?id=2'))
        text = ' '.join(['Filler sentence about nothing.'] * 80) + ' Associate hiring fell as generative AI spread at large law firms. ' + ' '.join(['More filler text here.'] * 80)
        self.assertIn('Associate hiring fell', cr.best_window(text, q))
        self.assertTrue(cr.BOILERPLATE.search('We use cookies. Accept all'))

    def test_openrouter_gateway_needs_env_key_model_and_upstream(self):
        with self.assertRaises(SystemExit):
            ca.openrouter_gateway('org/model', 'Provider', env={})
        with self.assertRaises(SystemExit):
            ca.openrouter_gateway('org/model', None, env={'OPENROUTER_API_KEY': 'k'})
        gw = ca.openrouter_gateway('org/model', 'Provider', env={'OPENROUTER_API_KEY': 'sk-secret-zzz'})
        self.assertEqual((gw.route['model'], gw.route['upstream']), ('org/model', 'Provider'))
        self.assertNotIn('sk-secret-zzz', json.dumps(gw.route))
        with self.assertRaises(Exception):  # ambiguous routes are refused by the adapter
            ca.openrouter_gateway('openrouter/auto', 'Provider', env={'OPENROUTER_API_KEY': 'k'})

    def test_case_rejects_non_software_run_before_directory_or_gateway_use(self):
        class UnusableGateway:
            def complete(self, prompt):
                raise AssertionError('gateway used')
        with tempfile.TemporaryDirectory() as d:
            run = Path(d) / 'must-not-exist'
            with self.assertRaisesRegex(ValueError, 'software-test regression fixtures only'):
                ca.Case(run, UnusableGateway(), 'Q', ca.NO_EVIDENCE,
                        session={'provider': 'codex'}, software_test=False)
            self.assertFalse(run.exists())

    def test_agent_cli_runs_and_recovers_existing_runtime(self):
        with tempfile.TemporaryDirectory() as d:
            run = Path(d) / 'agent-run'
            out = StringIO()
            err = StringIO()
            with redirect_stdout(out), redirect_stderr(err):
                self.assertEqual(ca.main(['--agent-synthetic', '--output', str(run), '--fault', 'before-tally']), 1)
                self.assertEqual(ca.main(['--agent-recover', '--output', str(run)]), 0)
            result = json.loads((run / 'result.json').read_text(encoding='utf-8'))
            self.assertEqual(result['mode'], 'deterministic-synthetic')
            self.assertEqual(result['provider_inference_calls'], 0)
            self.assertIn('closed', out.getvalue())
            self.assertIn('InjectedStop', err.getvalue())

    def test_live_and_mixed_routes_reject_before_side_effect_seams(self):
        calls = []
        with ExitStack() as stack:
            for target, name in (
                (patch.object(ca, 'select_session', side_effect=lambda *a: calls.append('session')), 'session'),
                (patch.object(ca, 'openrouter_gateway', side_effect=lambda *a: calls.append('gateway')), 'gateway'),
                (patch.object(ca, 'build_evidence', side_effect=lambda *a: calls.append('source')), 'source'),
                (patch.object(ca, 'serve', side_effect=lambda *a: calls.append('viewer')), 'viewer'),
                (patch.object(ca.webbrowser, 'open', side_effect=lambda *a: calls.append('browser')), 'browser'),
                (patch('builtins.input', side_effect=lambda *a: calls.append('input')), 'input'),
            ):
                stack.enter_context(target)
            for argv in (
                ['Question', '--provider', 'openrouter', '--model', 'org/model', '--upstream', 'Provider', '--sources', 'missing.txt', '--yes-non-secure'],
                ['--agent-synthetic', '--output', 'never-created', 'Question'],
                ['--agent-recover', '--output', 'never-created', '--provider', 'codex'],
            ):
                with self.subTest(argv=argv), redirect_stderr(StringIO()), self.assertRaises(SystemExit):
                    ca.main(argv)
        self.assertEqual(calls, [])

    def test_spend_is_accumulated(self):
        with tempfile.TemporaryDirectory() as d:
            st = ca.Status(Path(d) / 's.json', 'q', 'r', True)
            st.add_spend(1_500_000)
            st.add_spend(None)
            self.assertEqual(json.loads((Path(d) / 's.json').read_text())['spend_usd'], 1.5)

    def test_ddg_and_text_parsing(self):
        from scripts import chamber_research as cr
        self.assertEqual(cr.page_text('<nav>x</nav><p>Hi <b>there</b></p><script>bad()</script>'), 'Hi there')
        self.assertFalse(cr._safe_url('http://127.0.0.1/x') or cr._safe_url('file:///etc/passwd') or cr._safe_url('http://localhost/'))
        self.assertTrue(cr._safe_url('https://example.com/a'))

    def test_server_serves_only_two_paths(self):
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / 'status.json').write_text('{}', encoding='utf-8')
            (Path(d) / 'secret.txt').write_text('x', encoding='utf-8')
            server = ca.serve(d, 0)
            try:
                base = f'http://127.0.0.1:{server.server_address[1]}'
                self.assertEqual(urllib.request.urlopen(base + '/status.json').status, 200)
                self.assertEqual(urllib.request.urlopen(base + '/').status, 200)
                with self.assertRaises(urllib.error.HTTPError):
                    urllib.request.urlopen(base + '/secret.txt')
                req = urllib.request.Request(base + '/status.json', headers={'Host': 'evil.example'})
                with self.assertRaises(urllib.error.HTTPError):
                    urllib.request.urlopen(req)
            finally:
                server.shutdown()
                server.server_close()

    def test_short_brief_fails_closed_and_full_briefs_are_recorded(self):
        class ShortBriefs(ca.Fake):
            def complete(self, prompt):
                text, receipt = super().complete(prompt)
                if json.loads(prompt[:prompt.index('\nFORMATTING')] if '\nFORMATTING' in prompt else prompt)['stage'] in ca.BRIEF_KINDS:
                    text = json.dumps({'body': 'Position. Mechanism. Strongest objection. Evidence limits. Methods. Too short.'})
                return text, receipt

        def case(root, gateway):
            return ca.Case(Path(root), gateway, 'Q', ca.NO_EVIDENCE, session={'provider': 'codex', 'model': None},
                           software_test=True, researcher=ca.fake_research)
        os.chdir(ca.REPO)
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(ValueError):
                case(Path(d) / 'short', ShortBriefs('majority')).run()
            ok = case(Path(d) / 'full', ca.Fake('majority'))
            ok.run()
            filings = json.loads((ok.path / 'result.json').read_text())['filings']
            self.assertEqual(len(filings), 9)
            self.assertTrue(all(f['ballot_chars'] and f['brief_chars'] >= ca.SEPARATE_CAP // 2 for f in filings.values()))


if __name__ == '__main__':
    unittest.main()
