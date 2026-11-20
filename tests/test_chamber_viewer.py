"""Synthetic viewer invariants; no model calls or broker mutation.

Run: python -m unittest discover -s tests -p test_chamber_viewer.py -v
"""
import collections
import hashlib
import json
import tempfile
import threading
import unittest
from unittest.mock import patch
from urllib.error import HTTPError
from urllib.request import Request, urlopen

from prototype.fixture import build_fixture
from prototype.store import Store
from prototype.server import make_server


PHASES = ('initial', 'memoranda', 'round1', 'round2', 'round3', 'ballots', 'release', 'briefs')


def digest(text):
    return hashlib.sha256(text.encode('utf-8')).hexdigest()


def advance(store, through='briefs', variant='standard'):
    for phase in PHASES[:PHASES.index(through) + 1]:
        store.trigger(phase, 'test-' + phase, variant)
    return store.projection(variant=variant)


class FixtureTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.fixture = build_fixture()

    def test_full_stress_fixture_and_stable_identity(self):
        artifacts = self.fixture['artifacts']
        counts = collections.Counter(a['kind'] for a in artifacts)
        self.assertEqual(18, counts['clerk note'])
        self.assertEqual(9, counts['initial submission'])
        self.assertEqual(9, counts['memorandum'])
        self.assertEqual(27, counts['argument'])
        self.assertEqual(9, counts['ballot'])
        self.assertEqual(9, sum(n for kind, n in counts.items() if kind.endswith(' brief')))
        notes = [a for a in artifacts if a['kind'] == 'clerk note']
        self.assertTrue(all(len(a['text'].split()) >= 3000 for a in notes))
        self.assertGreaterEqual(sum(len(a['text'].split()) for a in notes), 54000)
        again = build_fixture()
        self.assertEqual(self.fixture, again)
        self.assertEqual(len(artifacts), len({(a['id'], a['version']) for a in artifacts}))

    def test_every_pin_matches_immutable_scalar_text_and_hash(self):
        artifacts = {(a['id'], a['version']): a for a in self.fixture['artifacts']}
        self.assertEqual(27, len(self.fixture['pins']))
        astral = crlf = repeated = False
        for pin in self.fixture['pins']:
            with self.subTest(pin=pin['id']):
                artifact = artifacts[pin['artifact_id'], pin['version']]
                text = artifact['text']
                self.assertEqual(digest(text), artifact['hash'])
                self.assertEqual(artifact['hash'], pin['hash'])
                self.assertEqual(pin['quote'], text[pin['start']:pin['end']])
                self.assertEqual(digest(pin['quote']), pin['quote_hash'])
                self.assertGreaterEqual(pin['start'], 0)
                self.assertGreater(pin['end'], pin['start'])
                astral |= any(ord(c) > 0xffff for c in text[:pin['start']])
                crlf |= '\r\n' in text
                repeated |= text.count(pin['quote']) > 1 and pin['start'] != text.index(pin['quote'])
        self.assertTrue(astral, 'Fixture must expose UTF-16/scalar offset disagreement')
        self.assertTrue(crlf, 'Fixture must preserve CRLF')
        self.assertTrue(repeated, 'Repeated quote must pin a non-first occurrence')


class StoreTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.store = Store(self.temp.name)

    def test_explicit_phase_completion_idempotence_and_restart(self):
        self.assertEqual([], self.store.projection()['completed'])
        with self.assertRaises((ValueError, RuntimeError)):
            self.store.trigger('round3', 'too-early')
        first = self.store.trigger('initial', 'same-request')
        self.assertEqual(first, self.store.trigger('initial', 'same-request'))
        before = self.store.projection()
        after = Store(self.temp.name).projection()
        self.assertEqual(before, after)
        self.assertEqual(['initial'], after['completed'])
        self.assertEqual(1, len(after['receipts']))

    def test_every_barrier_filters_before_delivery_and_direct_access(self):
        fixture = build_fixture()
        for barrier in (None,) + PHASES:
            if barrier:
                self.store.trigger(barrier, 'barrier-' + barrier)
            michael = self.store.projection()
            public = self.store.projection('public')
            for role in ('forged', 'revoked', 'j1'):
                with self.subTest(barrier=barrier, role=role):
                    with self.assertRaises(PermissionError):
                        self.store.projection(role)
            for audience, projection in (('michael', michael), ('public', public)):
                allowed = {(a['id'], a['version']) for a in projection['artifacts']}
                for artifact in fixture['artifacts']:
                    key = artifact['id'], artifact['version']
                    if key in allowed:
                        self.assertEqual(artifact, self.store.artifact(*key, audience=audience))
                    else:
                        with self.assertRaises(KeyError):
                            self.store.artifact(*key, audience=audience)
                if barrier not in ('release', 'briefs'):
                    self.assertIsNone(projection['decision'])
                    self.assertFalse(any(a['kind'] == 'ballot' for a in projection['artifacts']))
                ids = {a['id'] for a in projection['artifacts']}
                self.assertTrue(all(p['artifact_id'] in ids for p in projection['pins']))
                pin_ids = {p['id'] for p in projection['pins']}
                self.assertTrue(all(set(a['passage_ids']) <= pin_ids for a in projection['annotations']))

    def test_answer_majority_does_not_create_common_rationale(self):
        result = advance(self.store)
        decision = result['decision']
        self.assertEqual(9, decision['denominator'])
        self.assertEqual(5, decision['threshold'])
        self.assertEqual('A', decision['winner'])
        self.assertEqual(5, decision['counts']['A'])
        self.assertEqual(4, decision['counts']['B'])
        artifacts = {a['id']: a for a in result['artifacts']}
        self.assertEqual('B', artifacts['j5-initial']['positions']['answer'])
        self.assertEqual('A', artifacts['j5-round3']['positions']['answer'])
        self.assertIn('cost', json.dumps(artifacts['j5-round3']['positions']).lower())
        rationales = [a['positions']['rationale'] for a in result['artifacts']
                      if a['kind'] == 'ballot' and a['positions']['answer'] == 'A']
        self.assertGreater(len(set(rationales)), 1)
        self.assertTrue(any(s['id'] == 'SYN-S-COST' and s['status'] != 'available'
                            for s in result['sources']))

    def test_deadlock_is_separate_attempt_with_full_denominator(self):
        standard = advance(self.store)
        deadlock = advance(self.store, through='release', variant='deadlock')
        self.assertNotEqual(standard['attempt_id'], deadlock['attempt_id'])
        self.assertIsNone(deadlock['decision']['winner'])
        self.assertEqual(9, deadlock['decision']['denominator'])
        self.assertEqual(5, deadlock['decision']['threshold'])
        self.assertEqual(4, deadlock['decision']['counts']['A'])
        self.assertEqual(4, deadlock['decision']['counts']['B'])
        self.assertEqual(standard, self.store.projection())
        with self.assertRaises(ValueError):
            self.store.trigger('briefs', 'deadlock-briefs', 'deadlock')

    def test_correction_reload_history_immutable_original_and_stale_conflict(self):
        before = advance(self.store, 'round3')
        annotation = next(a for a in before['annotations'] if a['id'] == 'j5-turn-v1')
        payload = dict(annotation_id=annotation['id'], base_version=annotation['version'], action='correct',
                       value='Answer changed; cost judgment reserved.', reason='Exact passages support narrower description.', previous_event_id=None)
        event = self.store.review(payload)
        current = Store(self.temp.name).projection()
        self.assertEqual([event], current['reviews'])
        self.assertEqual(before['artifacts'], current['artifacts'])
        self.assertEqual(before['annotations'], current['annotations'])
        with self.assertRaises(RuntimeError):
            self.store.review(payload)
        with self.assertRaises(RuntimeError):
            self.store.review(dict(payload, previous_event_id=event['id'], base_version='obsolete'))
        recovered = Store(self.temp.name).projection()
        self.assertEqual([event], recovered['reviews'])
        self.assertEqual(2,len(recovered['failures']))
        self.assertEqual(event['id'],recovered['failures'][-1]['current_event_id'])
        self.assertEqual('obsolete',recovered['failures'][-1]['attempted_base_version'])
        self.assertEqual([],Store(self.temp.name).projection('public')['failures'])
        for role in ('public', 'revoked', 'j1', 'coordinator'):
            with self.assertRaises(PermissionError):
                self.store.review(dict(payload, audience=role))
        rejected = self.store.review(dict(payload, previous_event_id=event['id'], action='reject', value=''))
        self.assertEqual(event['id'], rejected['previous_event_id'])
        self.assertEqual([event, rejected], Store(self.temp.name).projection()['reviews'])

    def test_failed_disk_write_is_not_acknowledged_and_retry_preserves_reviews(self):
        advance(self.store, 'round3')
        payload = dict(annotation_id='j5-turn-v1', base_version='v1', action='confirm', value='', reason='Read both exact passages.')
        before = self.store.projection()
        with patch.object(self.store, '_save', side_effect=OSError('disk full')):
            with self.assertRaises(OSError):
                self.store.review(payload)
        self.assertEqual(before, self.store.projection())
        self.assertEqual(before, Store(self.temp.name).projection())
        event = self.store.review(payload)
        first = self.store.trigger('ballots', 'ballots-retry')
        self.assertEqual(first, self.store.trigger('ballots', 'another-id-same-phase'))
        self.assertEqual([event], self.store.projection()['reviews'])
        with self.assertRaises(ValueError):
            self.store.trigger('release', 'ballots-retry')

    def test_partial_anchor_and_interpretation_failures_remain_honest(self):
        partial = advance(self.store, 'round2', 'partial')
        self.assertEqual('partial', partial['manifest']['status'])
        self.assertTrue(partial['manifest']['errors'])
        self.assertFalse(any(a['phase'] == 'round2' for a in partial['artifacts']))
        self.assertEqual(9, len([a for a in partial['artifacts'] if a['phase'] == 'round1']))
        prior = partial['manifest']['version']
        self.store.trigger('round2', 'duplicate-partial', 'partial')
        self.assertEqual(prior, self.store.projection(variant='partial')['manifest']['version'])
        mismatch = advance(self.store, 'round1', 'anchor-mismatch')
        self.assertTrue(any(p['status'].startswith('unresolved') for p in mismatch['pins']))
        unavailable = advance(self.store, 'round3', 'interpretation-failure')
        self.assertEqual(27, len(unavailable['pins']))
        self.assertTrue(unavailable['sources'])
        self.assertTrue(all(a['origin'] == 'deterministic' for a in unavailable['annotations']))
        self.assertTrue(unavailable['manifest']['errors'])

    def test_reprocess_reuses_ids_retains_old_generation_and_rejects_late_job(self):
        before = advance(self.store, 'round3')
        event = self.store.review(dict(annotation_id='j5-turn-v1', base_version='v1', action='confirm', value='', reason='Read original pair.'))
        version = before['manifest']['version']
        receipt = self.store.reprocess(expected_version=version)
        self.assertTrue(receipt['reused'])
        self.assertEqual(version, receipt['manifest']['version'])
        regenerated = self.store.reprocess(expected_version=version, extractor_version='synthetic-extractor-v2')
        self.assertFalse(regenerated['reused'])
        after = Store(self.temp.name).projection()
        self.assertNotEqual(version, after['manifest']['version'])
        self.assertEqual('synthetic-extractor-v2', after['manifest']['extractor_version'])
        self.assertTrue(any(h['version'] == version for h in after['history']))
        self.assertEqual(before['artifacts'], after['artifacts'])
        self.assertEqual(before['completed'], after['completed'])
        self.assertEqual([event], after['reviews'])
        with self.assertRaises(RuntimeError):
            self.store.reprocess(expected_version=version, extractor_version='late-old-worker')
        recovered = Store(self.temp.name).projection()
        self.assertEqual(after['manifest'], recovered['manifest'])
        self.assertEqual(after['reviews'], recovered['reviews'])
        self.assertEqual(after['artifacts'], recovered['artifacts'])
        self.assertEqual(version,recovered['failures'][-1]['expected_version'])
        self.assertEqual(after['manifest']['version'],recovered['failures'][-1]['current_version'])
        self.assertEqual([],Store(self.temp.name).projection('public')['failures'])

    def test_no_adapter_only_canaries_in_any_raw_projection(self):
        for variant in ('standard', 'deadlock', 'partial', 'anchor-mismatch', 'interpretation-failure', 'review-failure'):
            advance(self.store, 'release', variant)
            for audience in ('michael', 'public'):
                body = json.dumps(self.store.projection(audience, variant))
                self.assertNotIn('PRIVATE_CANARY_DO_NOT_DELIVER', body)
                self.assertNotIn('SEALED_CANARY_DO_NOT_DELIVER', body)


class HTTPTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.server = make_server(self.temp.name, port=0)
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()
        self.base = 'http://127.0.0.1:' + str(self.server.server_port)
        self.addCleanup(self.cleanup)

    def cleanup(self):
        self.server.shutdown()
        self.server.server_close()
        self.thread.join()
        self.temp.cleanup()

    def request(self, path, payload=None, origin=True):
        headers = {}
        body = None
        if payload is not None:
            body = json.dumps(payload).encode()
            headers['Content-Type'] = 'application/json'
            if origin:
                headers['Origin'] = self.base
        try:
            response = urlopen(Request(self.base + path, body, headers), timeout=5)
        except HTTPError as error:
            response = error
        with response:
            self.assertEqual('no-store', response.headers.get('Cache-Control'))
            return response.status, response.read().decode()

    def test_http_mutation_boundary_and_sealed_direct_url(self):
        status, body = self.request('/api/projection?audience=forged')
        self.assertEqual(403, status)
        self.assertEqual({'error': 'Audience unavailable'}, json.loads(body))
        self.assertEqual(403, self.request('/api/trigger', {'phase': 'initial', 'request_id': 'bad'}, False)[0])
        self.assertEqual([], self.server.store.projection()['completed'])
        for phase in PHASES[:6]:
            self.assertEqual(200, self.request('/api/trigger', {'phase': phase, 'request_id': phase})[0])
            self.assertEqual(404, self.request('/api/artifacts/ballot-j5/1')[0])
        self.assertEqual(200, self.request('/api/trigger', {'phase': 'release', 'request_id': 'release'})[0])
        ballots = [a for a in self.server.store.projection()['artifacts'] if a['kind'] == 'ballot']
        ballot = ballots[0]
        self.assertEqual(200, self.request('/api/artifacts/' + ballot['id'] + '/' + str(ballot['version']))[0])
        for path in ('/events.json', '/fixture.py', '/store.py', '/.state/state.json', '/api/export', '/%2e%2e/fixture.py'):
            self.assertEqual(404, self.request(path)[0], path)

    def test_malformed_http_and_stale_prepare_are_rejected(self):
        for raw in (b'{', b'[]', b'null', b'"text"'):
            request = Request(self.base + '/api/reviews', raw,
                              {'Origin':self.base, 'Content-Type':'application/json'})
            with self.assertRaises(HTTPError) as error:
                urlopen(request, timeout=5)
            self.assertEqual(400, error.exception.code)
            error.exception.close()
        version = self.server.store.projection()['manifest']['version']
        status, body = self.request('/api/prepare', {'expected_version':version,'extractor_version':'new-synthetic-extractor'})
        self.assertEqual(200, status)
        self.assertNotEqual(version,json.loads(body)['manifest']['version'])
        self.assertEqual(409, self.request('/api/prepare', {'expected_version':version})[0])


if __name__ == '__main__':
    unittest.main()
