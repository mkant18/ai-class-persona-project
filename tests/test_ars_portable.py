import unittest

from scripts import ars_portable as ap
from scripts.chamber_shocks import ARS_PIN, DEFAULT_ARS_DIR


class FakeCrossref:
    def doi_lookup_with_title_check(self, doi, title):
        return {'DOI': doi, 'title': [title]} if doi == '10.1093/jla/laae003' else None

    def title_search(self, title, year):
        return None


class FakeOpenAlex:
    def doi_lookup_with_title_check(self, doi, title):
        return {'id': 'https://openalex.org/W4400047099', 'title': title} if doi == '10.1093/jla/laae003' else None

    def title_search(self, title, year):
        return None


class RateLimitedS2:
    def lookup(self, entry):
        raise RuntimeError('S2 API HTTP 429 after 3 retries')


class EmptyArxiv:
    def title_search(self, title, year):
        return None


CLIENTS = {'crossref': FakeCrossref(), 'openalex': FakeOpenAlex(), 'semantic-scholar': RateLimitedS2(),
           'arxiv': EmptyArxiv()}
REFS = [
    {'id': 'E2', 'title': 'Large Legal Fictions', 'year': 2024, 'doi': '10.1093/jla/laae003'},
    {'id': 'E7', 'url': 'https://www.thoughtworks.com/jev'},
    {'id': 'E1', 'title': 'Formal Opinion 512', 'url': 'https://www.americanbar.org/512'},
]


def probe(url):
    return {'status': 200, 'title': 'Jev'} if 'thoughtworks' in url else {'status': 403}


def receipt():
    return ap.verify(REFS, clients=CLIENTS, probe=probe, commit=ARS_PIN)


MEMO = ('Argument.\n\n## Citations\n\n| Source | Link | Status |\n|---|---|---|\n'
        '| Dahl | https://doi.org/10.1093/jla/laae003 | verified |\n'
        '| Thoughtworks | https://www.thoughtworks.com/jev | verified |\n'
        '| ABA 512 | https://www.americanbar.org/512 | unverified |\n\n## Methods\n\nFollowed the protocol.\n')


class VerifyTests(unittest.TestCase):
    def test_statuses_and_error_isolation(self):
        r = receipt()
        by_id = {ref['id']: ref for ref in r['refs']}
        self.assertEqual(by_id['E2']['status'], 'verified')
        self.assertIn('crossref', by_id['E2']['basis'])
        self.assertFalse(by_id['E2']['resolvers']['semantic-scholar']['answered'])  # 429 recorded, not fatal
        self.assertEqual(by_id['E7']['status'], 'verified')  # live link, no index
        self.assertEqual(by_id['E1']['status'], 'unverified')  # 403 and no match
        self.assertEqual(r['resolvers_answered'], ['arxiv', 'crossref', 'openalex'])

    def test_refs_need_ids(self):
        with self.assertRaises(ValueError):
            ap.verify([{'title': 'x'}], clients=CLIENTS, probe=probe, commit=ARS_PIN)


class CheckMemoTests(unittest.TestCase):
    def test_good_memo_passes(self):
        result = ap.check_memo(MEMO, receipt())
        self.assertTrue(result['passed'], result)

    def test_overclaimed_verified_fails(self):
        memo = MEMO.replace('americanbar.org/512 | unverified', 'americanbar.org/512 | verified')
        result = ap.check_memo(memo, receipt())
        self.assertFalse(result['passed'])
        self.assertIn('receipt says unverified', [c for c in result['checks']
                                                   if c['name'] == 'citations_match_receipt'][0]['detail'])

    def test_link_not_in_receipt_fails(self):
        memo = MEMO.replace('## Methods', '| Extra | https://example.org/new | verified |\n\n## Methods')
        self.assertFalse(ap.check_memo(memo, receipt())['passed'])

    def test_tampered_receipt_fails(self):
        r = receipt()
        r['refs'][2]['status'] = 'verified'
        checks = {c['name']: c['ok'] for c in ap.check_memo(MEMO, r)['checks']}
        self.assertFalse(checks['receipt_intact'])

    def test_one_resolver_is_not_enough(self):
        clients = {'crossref': FakeCrossref(), 'semantic-scholar': RateLimitedS2()}
        r = ap.verify(REFS, clients=clients, probe=probe, commit=ARS_PIN)
        checks = {c['name']: c['ok'] for c in ap.check_memo(MEMO, r)['checks']}
        self.assertFalse(checks['resolver_calls'])

    def test_missing_methods_fails(self):
        self.assertFalse(ap.check_memo(MEMO.replace('## Methods', '## Notes'), receipt())['passed'])


@unittest.skipUnless((DEFAULT_ARS_DIR / '.claude-plugin' / 'plugin.json').is_file(), 'pinned ARS checkout not present')
class PinnedCheckoutTests(unittest.TestCase):
    def test_protocol_bundle_is_hashed_and_complete(self):
        text, manifest = ap.protocol_bundle()
        self.assertEqual(manifest['ars_commit'], ARS_PIN)
        self.assertEqual(len(manifest['files']), len(ap.PROTOCOL_FILES))
        self.assertIn('deep-research/SKILL.md', text)
        self.assertEqual(manifest['bundle_sha256'], ap._sha(text))

    def test_clients_load_from_pinned_checkout(self):
        clients = ap.load_clients(DEFAULT_ARS_DIR)
        self.assertEqual(set(clients), set(ap.CLIENTS))


if __name__ == '__main__':
    unittest.main()
