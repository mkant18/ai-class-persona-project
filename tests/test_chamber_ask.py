import json
import os
import tempfile
import unittest
import urllib.error
import urllib.request
from pathlib import Path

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


if __name__ == '__main__':
    unittest.main()
