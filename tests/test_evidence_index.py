import hashlib
import json
import unittest

from scripts.evidence_index import (
    EvidenceIndex, EvidenceSpan, ExtractionContract, SourceDocument, normalize_url,
)


def source(text='Café\r\nTen. No effect.', *, url='https://example.org/Report?v=One',
           version='2026', scope='panel'):
    return SourceDocument(url, version, text.encode('utf-8'), 'partial_text', '2026-11-18T12:00:00Z',
                          scope, ('independent-study-1',), 'Report')


def span(document, part, category='support', **kwargs):
    offset = document.text.index(part)
    return EvidenceSpan(offset, offset + len(part), part, category, 'page 1', **kwargs)


def document_hash(document):
    data = json.dumps(document, sort_keys=True, ensure_ascii=False, separators=(',', ':')).encode('utf-8')
    return hashlib.sha256(data).hexdigest()


class EvidenceIndexTests(unittest.TestCase):
    def test_url_identity_preserves_case_sensitive_version_components(self):
        self.assertEqual(normalize_url('HTTPS://Example.ORG:443/Report/?v=One&v=Two#intro'),
                         'https://example.org:443/Report/?v=One&v=Two')
        for url in ('https://example.org/report?v=One', 'https://example.org/Report?v=one',
                    'https://example.org/Report/?v=One', 'http://example.org/Report?v=One'):
            self.assertNotEqual(source(url=url).source_id, source().source_id)
        self.assertNotEqual(source(version='amendment').source_id, source().source_id)
        self.assertNotEqual(source('changed capture').source_id, source().source_id)
        for url in ('file:///Report', 'https://user@example.org/Report', 'https://example.org\\bad/',
                    'https://example.org:invalid/Report'):
            with self.subTest(url=url), self.assertRaises(ValueError):
                normalize_url(url)

    def test_extraction_rejects_shifted_offsets_and_inexact_fields_without_caching(self):
        document = source()
        index = EvidenceIndex()
        key = index.add_source(document)
        contract = ExtractionContract('v1', ('measure', 'population'))
        for invalid in (EvidenceSpan(7, 11, 'Ten.', 'support', 'page 1'),
                        span(document, 'Ten.', fields=(('measure', '10'),)),
                        span(document, 'Ten.', fields=(('measure', 'Ten'), ('measure', 'Ten'))),
                        span(document, 'Ten.', fields=(('method', 'Ten'),))):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                index.extract(key, contract, 'panel', lambda *_: [invalid])
        self.assertEqual(index.coverage('panel')['unindexed_source_ids'], [key])
        observed = span(document, 'Ten.', fields=(('measure', 'Ten'),), uncertain=True)
        self.assertEqual(index.extract(key, contract, 'panel', lambda *_: [observed]), (observed,))
        entry = index.phase_packet('first', 'panel')['spans'][0]
        self.assertEqual((entry['start'], entry['end'], entry['text']), (6, 10, 'Ten.'))
        self.assertEqual(entry['missing_fields'], ['population'])
        self.assertEqual(document.content, 'Café\r\nTen. No effect.'.encode('utf-8'))

    def test_cache_isolated_by_scope_contract_and_material(self):
        index = EvidenceIndex()
        access = ('panel', 'private:justice-1')
        contract = ExtractionContract('v1', instructions='case one')
        document = source()
        key = index.add_source(document)
        calls = []

        def extractor(capture, current_contract):
            calls.append((capture.access_scope, current_contract.instructions, capture.text))
            return [span(capture, capture.text)]

        with self.assertRaises(ValueError):
            index.extract(key, contract, access[1], extractor)
        index.extract(key, contract, access[0], extractor)
        index.extract(key, contract, access[0], extractor)
        index.extract(key, ExtractionContract('v1', instructions='case two'), access[0], extractor)
        self.assertEqual(index.add_source(source(scope=access[1])), key)
        index.extract(key, contract, access[1], extractor)
        changed = index.add_source(source('replacement text'))
        index.extract(changed, contract, access[0], extractor)
        self.assertEqual(len(calls), 4)
        self.assertEqual(len(index.phase_packet('first', access[0])['spans']), 3)
        self.assertEqual(len(index.phase_packet('first', access[1])['spans']), 1)

    def test_snapshot_roundtrip_rechecks_material_and_spans(self):
        index = EvidenceIndex()
        document = source()
        index.add_source(source('private contents', scope='private'))
        key = index.add_source(document)
        contract = ExtractionContract('v1', ('measure',))
        index.extract(key, contract, 'panel', lambda *_: [span(document, 'Ten.', fields=(('measure', 'Ten'),))])
        snapshot = json.loads(json.dumps(index.to_document('panel')))
        self.assertEqual(snapshot['sources'][0]['content'], document.text)
        self.assertNotIn('private contents', json.dumps(snapshot))
        restored = EvidenceIndex.from_document(snapshot, access_scope='panel')
        self.assertEqual(restored.phase_packet('first', 'panel'), index.phase_packet('first', 'panel'))
        restored.extract(key, contract, 'panel', lambda *_: self.fail('expected validated cache hit'))
        with self.assertRaises(ValueError):
            EvidenceIndex.from_document(snapshot, access_scope='private')
        snapshot['extractions'][0]['spans'][0]['text'] = 'One.'
        del snapshot['sha256']
        snapshot['sha256'] = document_hash(snapshot)
        with self.assertRaisesRegex(ValueError, 'offsets differ'):
            EvidenceIndex.from_document(snapshot, access_scope='panel')
        capture = document.to_document()
        capture['content'] = 'new source text'
        with self.assertRaisesRegex(ValueError, 'expected capture'):
            SourceDocument.from_document(capture, access_scope='panel')

    def test_phase_packet_omits_only_whole_optional_passages_and_hashes_manifest(self):
        optional = 'Optional ' + 'é' * 2500
        document = source(f'Mandatory. Qualified. Contrary. Unknown. Outside. {optional}')
        index = EvidenceIndex()
        key = index.add_source(document)
        contract = ExtractionContract('v1')
        index.extract(key, contract, 'panel', lambda *_: [
            span(document, 'Mandatory.', 'context', required=True),
            span(document, 'Qualified.', 'qualification'),
            span(document, 'Contrary.', 'counterevidence'),
            span(document, 'Unknown.', 'authority', uncertain=True),
            span(document, 'Outside.', 'currency'),
            span(document, optional),
        ])
        complete = index.phase_packet('first', 'panel', categories=['support'])
        compact = index.phase_packet('first', 'panel', categories=['support'], max_bytes=4500)
        self.assertEqual({entry['text'] for entry in compact['spans']},
                         {'Mandatory.', 'Qualified.', 'Contrary.', 'Unknown.'})
        self.assertEqual({entry['reason'] for entry in compact['manifest']['omitted']},
                         {'outside_selected_categories', 'packet_byte_limit'})
        self.assertEqual(compact['sources'][0]['dependencies'], ['independent-study-1'])
        self.assertNotEqual(complete['sha256'], compact['sha256'])
        digest = compact.pop('sha256')
        self.assertEqual(digest, document_hash(compact))
        with self.assertRaisesRegex(ValueError, 'cannot fit protected evidence'):
            index.phase_packet('first', 'panel', max_bytes=20)

    def test_gap_retrieval_is_bounded_reports_failures_and_skips_covered_categories(self):
        index = EvidenceIndex()
        contract = ExtractionContract('v1')
        gaps = []
        advances = []

        def retrieve(gap):
            gaps.append(gap)
            if gap == 'counterevidence':
                raise OSError('no access')
            for counter in range(10):
                advances.append(counter)
                yield source(gap, url=f'https://example.org/{gap}/{counter}')

        summary = index.fill_gaps('panel', contract, retrieve,
                                  lambda doc, _: [span(doc, doc.text, doc.text)],
                                  max_queries=3, max_documents=1)
        self.assertEqual(gaps, ['support'])
        self.assertEqual(advances, [0])
        self.assertTrue(summary['document_limit_reached'])
        summary = index.fill_gaps('panel', contract, retrieve,
                                  lambda doc, _: [span(doc, doc.text, doc.text)],
                                  max_queries=2, max_documents=1)
        self.assertEqual(gaps, ['support', 'counterevidence', 'rival_explanation'])
        self.assertEqual(summary['attempts'][0]['status'], 'failed')
        self.assertIn('counterevidence', summary['coverage']['gaps'])
        self.assertNotIn('rival_explanation', summary['coverage']['gaps'])


if __name__ == '__main__':
    unittest.main()
