import copy
import hashlib
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from scripts.run_receipts import SCHEMA, append_receipt, collect_receipts, validate_receipt


class ReceiptTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(dir=Path(__file__).resolve().parents[1])
        self.addCleanup(self.temp.cleanup)
        self.repo = Path(self.temp.name)
        self.record = self.repo / 'process/record.md'
        self.record.parent.mkdir()
        self.record.write_bytes(b'exact record')
        archive = self.repo / 'process/runs/ask-fixture/ARCHIVE.json'
        archive.parent.mkdir(parents=True)
        archive.write_bytes(b'{}')
        edition = self.repo / 'process/run-editions/ask-fixture/v1/edition-manifest.json'
        edition.parent.mkdir(parents=True)
        edition.write_bytes(b'{}')
        self.data = dict(schema_version=SCHEMA, run_id='ask-fixture', edition_id='v1',
                         record_path='process/record.md', record_sha256=self.sha(b'exact record'),
                         archive_sha256=self.sha(b'{}'), destination='notion_readback',
                         status='verified', attempt_id='attempt-1', checked_at_utc='2026-11-18T20:00:00Z',
                         checked_by='coordinator', supersedes=[],
                         human_confirmation=dict(confirmed_by='Michael', confirmed_on='2026-11-18T20:00:00Z', authorization='explicit run filing approval'),
                         evidence=dict(url='https://app.notion.com/example', content_readback=True, artifact_readback=True,
                                       artifacts={'process/record.md': self.sha(b'exact record'),
                                                  'process/runs/ask-fixture/ARCHIVE.json': self.sha(b'{}'),
                                                  'process/run-editions/ask-fixture/v1/edition-manifest.json': self.sha(b'{}')}))

    @staticmethod
    def sha(value):
        return hashlib.sha256(value).hexdigest()

    def test_append_is_exclusive_and_readback_exact(self):
        path = append_receipt(self.repo, self.data)
        self.assertEqual(json.loads(path.read_text(encoding='utf-8')), self.data)
        with self.assertRaises(ValueError):
            append_receipt(self.repo, self.data)
        self.assertEqual(collect_receipts(self.repo, 'ask-fixture')[0]['status'], 'verified')

    def test_unknown_write_and_missing_confirmation_stay_pending(self):
        for key in ('human_confirmation', 'evidence'):
            data = copy.deepcopy(self.data)
            del data[key]
            self.assertTrue(validate_receipt(data, self.repo))
        data = copy.deepcopy(self.data)
        data['evidence']['content_readback'] = 'verified exactly'
        self.assertTrue(validate_receipt(data, self.repo))
        data['status'] = 'pending'
        del data['human_confirmation']
        data['evidence'] = {'outcome': 'unknown write, inspect destination before retry'}
        append_receipt(self.repo, data)
        self.assertEqual(collect_receipts(self.repo, 'ask-fixture')[0]['status'], 'pending')

    def test_stale_hash_cannot_keep_verification(self):
        append_receipt(self.repo, self.data)
        self.record.write_bytes(b'new edition')
        self.assertEqual(collect_receipts(self.repo, 'ask-fixture')[0]['status'], 'pending')

    def test_conflicting_attempts_require_explicit_supersession(self):
        append_receipt(self.repo, self.data)
        second = copy.deepcopy(self.data)
        second['attempt_id'] = 'attempt-2'
        second['status'] = 'failed'
        append_receipt(self.repo, second)
        self.assertEqual([r['status'] for r in collect_receipts(self.repo, 'ask-fixture')], ['pending', 'pending'])

    def test_new_attempt_can_invalidate_prior_success(self):
        append_receipt(self.repo, self.data)
        second = copy.deepcopy(self.data)
        second.update(attempt_id='attempt-2', status='failed', supersedes=['attempt-1'], checked_at_utc='2026-11-18T20:00:01Z')
        append_receipt(self.repo, second)
        rows = collect_receipts(self.repo, 'ask-fixture')
        self.assertEqual([r['status'] for r in rows], ['pending', 'failed'])
        self.assertEqual(json.loads(Path(rows[0]['path']).read_text(encoding='utf-8'))['status'], 'verified')

    def test_unknown_schema_and_traversal_refused(self):
        data = copy.deepcopy(self.data)
        data['schema_version'] = 'unrecognized verified v2'
        self.assertTrue(validate_receipt(data, self.repo))
        data['schema_version'] = SCHEMA
        data['record_path'] = '../outside.md'
        self.assertTrue(validate_receipt(data, self.repo))

    def test_exact_destination_evidence_required(self):
        for destination in ('github_repository', 'live_gitbook_rendering'):
            data = copy.deepcopy(self.data)
            data['destination'] = destination
            self.assertTrue(validate_receipt(data, self.repo))

    def test_edition_scope_and_manifest_coverage_required(self):
        data = copy.deepcopy(self.data)
        data['edition_id'] = 'v999'
        self.assertTrue(validate_receipt(data, self.repo))
        data = copy.deepcopy(self.data)
        del data['evidence']['artifacts']['process/run-editions/ask-fixture/v1/edition-manifest.json']
        self.assertTrue(validate_receipt(data, self.repo))

    def test_machine_cannot_confirm_run_filings(self):
        data = copy.deepcopy(self.data)
        data['human_confirmation']['confirmed_by'] = 'Codex'
        self.assertIn('unauthorized run-filing confirmer', validate_receipt(data, self.repo))

    def test_structured_dashboard_never_uses_substring_heuristic(self):
        from scripts import filing_status
        folder = self.repo / 'process/run-receipts/ask-fixture'
        folder.mkdir(parents=True)
        data = copy.deepcopy(self.data)
        data.update(status='unverified but published exactly', notion={'status': 'verified'})
        (folder / 'attempt-1-receipt.json').write_text(json.dumps(data), encoding='utf-8')
        with patch.object(filing_status, 'REPO_ROOT', self.repo):
            rows = filing_status.collect(self.repo / 'process')
        self.assertEqual(rows[0]['notion'], 'pending')
        self.assertTrue(rows[0]['issues'])

    def test_malformed_typed_fields_are_pending_without_crash(self):
        folder = self.repo / 'process/run-receipts/ask-fixture'
        folder.mkdir(parents=True)
        data = copy.deepcopy(self.data)
        data['attempt_id'] = ['bad']
        data['destination'] = ['notion_readback']
        (folder / 'bad-receipt.json').write_text(json.dumps(data), encoding='utf-8')
        self.assertEqual(collect_receipts(self.repo, 'ask-fixture')[0]['status'], 'pending')

    def test_duplicate_json_status_cannot_attest(self):
        folder = self.repo / 'process/run-receipts/ask-fixture'
        folder.mkdir(parents=True)
        payload = json.dumps(self.data).replace('"status": "verified"', '"status": "failed", "status": "verified"')
        (folder / 'ambiguous-receipt.json').write_text(payload, encoding='utf-8')
        row = collect_receipts(self.repo, 'ask-fixture')[0]
        self.assertEqual(row['status'], 'pending')
        self.assertIn('duplicate receipt key', row['issues'][0])
