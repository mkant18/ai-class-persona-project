import json
from pathlib import Path
import tempfile
import unittest

from scripts.filing_status import (
    BUCKET_OK,
    BUCKET_PENDING,
    BUCKET_UNKNOWN,
    _bucket,
    _live_gitbook_status,
    _notion_status,
    _record_name,
    _repository_status,
    collect,
    report,
)


class BucketTests(unittest.TestCase):
    def test_none_is_unknown(self):
        self.assertEqual(_bucket(None), BUCKET_UNKNOWN)

    def test_negative_wins_over_positive(self):
        self.assertEqual(_bucket("unverified but published"), BUCKET_PENDING)
        self.assertEqual(_bucket("read-back pending"), BUCKET_PENDING)
        self.assertEqual(_bucket("publication failed"), BUCKET_PENDING)
        self.assertEqual(_bucket("live rendering unavailable"), BUCKET_PENDING)

    def test_positive_words(self):
        self.assertEqual(_bucket("verified by read-back"), BUCKET_OK)
        self.assertEqual(_bucket("published to repository"), BUCKET_OK)
        self.assertEqual(_bucket("exact match confirmed"), BUCKET_OK)

    def test_unrecognized_text_is_unknown(self):
        self.assertEqual(_bucket("archived somewhere"), BUCKET_UNKNOWN)
        self.assertEqual(_bucket(""), BUCKET_UNKNOWN)

    def test_matching_is_case_insensitive(self):
        self.assertEqual(_bucket("Pending Coordinator Review"), BUCKET_PENDING)
        self.assertEqual(_bucket("Read-Back Verified"), BUCKET_OK)


class NotionStatusTests(unittest.TestCase):
    def test_free_text_notion_dict(self):
        self.assertEqual(_notion_status({"notion": {"status": "verified read-back"}}), "verified read-back")

    def test_free_text_notion_string(self):
        self.assertEqual(_notion_status({"notion": "pending coordinator review"}), "pending coordinator review")

    def test_camelcase_boolean_true(self):
        self.assertEqual(_notion_status({"notionReadback": True}), "verified (notionReadback)")

    def test_camelcase_boolean_false(self):
        self.assertEqual(_notion_status({"notionExactVerified": False}), "pending (notionExactVerified false)")

    def test_camelcase_string(self):
        self.assertEqual(_notion_status({"notionReadback": "read-back verified"}), "read-back verified")

    def test_snake_case_booleans(self):
        self.assertEqual(_notion_status({"page_readback": True}), "verified (page_readback)")
        self.assertEqual(_notion_status({"readback": False}), "pending (readback false)")

    def test_parts_all_exact(self):
        data = {"parts": [{"exactReadback": True}, {"exactReadback": True}]}
        self.assertEqual(_notion_status(data), "verified (2 exact parts)")

    def test_parts_any_readback(self):
        data = {"parts": [{"exactReadback": False, "readback": True}, {"readback": False}]}
        self.assertEqual(_notion_status(data), "verified (parts)")

    def test_parts_no_readback(self):
        data = {"parts": [{"readback": False}]}
        self.assertIsNone(_notion_status(data))

    def test_notion_record_string_is_archived(self):
        self.assertEqual(_notion_status({"notionRecord": "page-id"}), "archived (read-back not recorded)")

    def test_record_with_dash_is_archived(self):
        self.assertEqual(_notion_status({"record": "setup-2026-10-15"}), "archived (read-back not recorded)")

    def test_no_evidence_is_none(self):
        self.assertIsNone(_notion_status({"case": "chamber-01"}))


class RepositoryStatusTests(unittest.TestCase):
    def test_status_dict_under_repository(self):
        self.assertEqual(_repository_status({"repository": {"status": "published"}}), "published")

    def test_status_string_under_gitbook_repository(self):
        self.assertEqual(_repository_status({"gitbook_repository": "pending sync"}), "pending sync")

    def test_status_under_repository_publication(self):
        self.assertEqual(_repository_status({"repository_publication": {"status": "verified push"}}), "verified push")

    def test_repository_published_boolean(self):
        self.assertEqual(_repository_status({"repositoryPublished": True}), "verified (repositoryPublished)")
        self.assertEqual(_repository_status({"repositoryPublished": False}), "pending (repositoryPublished false)")

    def test_publication_string_is_clipped_to_eight_chars(self):
        self.assertEqual(_repository_status({"publication": "deadbeefcafe1234"}), "published (deadbeef)")

    def test_top_level_status_mentioning_publication(self):
        self.assertEqual(_repository_status({"status": "publication pending"}), "publication pending")

    def test_top_level_status_without_publication_is_ignored(self):
        self.assertIsNone(_repository_status({"status": "complete"}))

    def test_no_evidence_is_none(self):
        self.assertIsNone(_repository_status({"case": "chamber-01"}))


class LiveGitBookStatusTests(unittest.TestCase):
    def test_live_gitbook_dict(self):
        self.assertEqual(_live_gitbook_status({"liveGitBook": {"status": "rendered"}}), "rendered")

    def test_live_gitbook_string(self):
        self.assertEqual(_live_gitbook_status({"liveGitBook": "verified in browser"}), "verified in browser")

    def test_snake_case_variants(self):
        self.assertEqual(_live_gitbook_status({"live_gitbook": "pending"}), "pending")
        self.assertEqual(_live_gitbook_status({"gitbook_live": "verified"}), "verified")

    def test_no_evidence_is_none(self):
        self.assertIsNone(_live_gitbook_status({"liveGitbook": "wrong case"}))


class RecordNameTests(unittest.TestCase):
    def test_record_id_wins(self):
        self.assertEqual(_record_name(Path("x.json"), {"record_id": "r1", "stable_id": "s1", "case": "c1"}), "r1")

    def test_stable_id_then_case_then_stem(self):
        self.assertEqual(_record_name(Path("x.json"), {"stable_id": "s1", "case": "c1"}), "s1")
        self.assertEqual(_record_name(Path("x.json"), {"case": "c1"}), "c1")
        self.assertEqual(_record_name(Path("stem.json"), {"other": 1}), "stem")


class CollectTests(unittest.TestCase):
    def _write(self, root, name, payload):
        path = root / name
        if isinstance(payload, str):
            path.write_text(payload, encoding="utf-8")
        else:
            path.write_text(json.dumps(payload), encoding="utf-8")
        return path

    def test_collect_over_synthetic_process_dir(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self._write(root, "breceipt-b.json", {"record_id": "rec-b", "notionReadback": True})
            self._write(root, "areceipt-a.json", {"record_id": "rec-a", "notion": {"status": "verified"}})
            nested = root / "chamber01"
            nested.mkdir()
            self._write(nested, "creceipt.json", {"case": "setup-2026-10-15", "repositoryPublished": True})

            rows = collect(root)
            self.assertEqual(len(rows), 3)
            # sorted by path: areceipt-a, breceipt-b, nested/creceipt
            self.assertEqual([r["record"] for r in rows], ["rec-a", "rec-b", "setup-2026-10-15"])
            self.assertIsNone(rows[0]["malformed"])
            self.assertEqual(rows[0]["notion"], "verified")
            self.assertIsNone(rows[0]["repository"])
            self.assertEqual(rows[1]["notion"], "verified (notionReadback)")
            self.assertEqual(rows[2]["repository"], "verified (repositoryPublished)")
            for row in rows:
                self.assertIsNone(row["live"])

    def test_malformed_json_produces_malformed_row(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self._write(root, "badreceipt.json", "{ not json")
            rows = collect(root)
            self.assertEqual(len(rows), 1)
            row = rows[0]
            self.assertIsNotNone(row["malformed"])
            self.assertIsNone(row["notion"])
            self.assertIsNone(row["repository"])
            self.assertIsNone(row["live"])
            self.assertEqual(row["record"], "badreceipt")

    def test_non_object_json_is_malformed(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self._write(root, "listreceipt.json", [1, 2, 3])
            rows = collect(root)
            self.assertEqual(len(rows), 1)
            self.assertEqual(rows[0]["malformed"], "top-level JSON is not an object")

    def test_non_receipt_files_are_ignored(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self._write(root, "case.md", "# not a receipt")
            self._write(root, "manifest.json", {"record_id": "m1"})
            self.assertEqual(collect(root), [])

    def test_report_marks_malformed_row_pending(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self._write(root, "badreceipt.json", "{ not json")
            text = report(collect(root))
            self.assertIn("malformed", text)
            self.assertIn("1 record(s) with a pending", text)


if __name__ == "__main__":
    unittest.main()
