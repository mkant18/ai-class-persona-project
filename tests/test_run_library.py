"""Behavioral tests for the strict read-only run-library model."""

from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import shutil
import tempfile
import unittest
from unittest import mock

from scripts import run_library


SOURCE = run_library.DEFAULT_SOURCE


def _clone_fixture(root: Path) -> Path:
    """Make an independent disposable copy for destructive mutation probes."""
    target = root / "ask-002"
    target.mkdir()
    for src in SOURCE.rglob("*"):
        rel = src.relative_to(SOURCE)
        dst = target / rel
        if src.is_dir():
            dst.mkdir(exist_ok=True)
        else:
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)
    return target


def _replace(path: Path, data: bytes) -> None:
    path.unlink()
    path.write_bytes(data)


def _set_archive_digest(root: Path, rel: str) -> None:
    archive_path = root / "ARCHIVE.json"
    archive = json.loads(archive_path.read_text(encoding="utf-8"))
    archive["files"][rel] = hashlib.sha256((root / rel).read_bytes()).hexdigest()
    archive_path.unlink()
    archive_path.write_text(json.dumps(archive, indent=2) + "\n", encoding="utf-8")


def _set_result_forum_hash(root: Path) -> None:
    result_path = root / "result.json"
    result = json.loads(result_path.read_text(encoding="utf-8"))
    result["forum_sha256"] = hashlib.sha256((root / "forum/events.json").read_bytes()).hexdigest()
    _replace(result_path, json.dumps(result, ensure_ascii=False, separators=(",", ":")).encode("utf-8"))
    _set_archive_digest(root, "result.json")


def _align_completion_with_accepted(root: Path, stage: str) -> None:
    accepted_path = root / "stages" / stage / "accepted.json"
    accepted = json.loads(accepted_path.read_text(encoding="utf-8"))
    rel = f"stages/{stage}/attempt-01/completion.json"
    completion = json.loads((root / rel).read_text(encoding="utf-8"))
    completion["text"] = json.dumps(accepted["value"], ensure_ascii=False)
    _replace(root / rel, json.dumps(completion, ensure_ascii=False, separators=(",", ":")).encode("utf-8"))
    _set_archive_digest(root, rel)


class RunLibraryTests(unittest.TestCase):
    def test_actual_archive_inventory_and_broker_consistency(self) -> None:
        model = run_library.load_run(SOURCE, source_commit="test-recorded-commit")
        self.assertEqual(model["source_commit"], "test-recorded-commit")
        self.assertEqual(model["integrity"]["source_file_count"], 478)
        self.assertEqual(model["integrity"]["generated_file_count"], 3)
        self.assertEqual(model["integrity"]["event_count"], 98)
        self.assertEqual(model["integrity"]["ballot_count"], 9)
        self.assertEqual(model["integrity"]["brief_count"], 9)
        self.assertEqual(model["integrity"]["candidate_count"], 9)
        self.assertEqual(model["integrity"]["research_count"], 60)
        self.assertEqual(model["integrity"]["stage_count"], 117)
        self.assertTrue(model["integrity"]["all_listed_hashes_verified"])
        self.assertEqual(list(model["ballots"]), model["roster"])
        self.assertEqual(list(model["briefs"]), model["roster"])
        self.assertEqual(model["stages"]["sealed-ballots-humanists"]["event_ids"], [84])

    def test_markdown_contains_each_exact_ballot_and_brief(self) -> None:
        model = run_library.load_run(SOURCE)
        markdown = run_library.render_markdown(model)
        self.assertIn("predates a full-brief policy is unsupported", markdown)
        self.assertIn("The original `report.md` is preserved unchanged", markdown)
        for actor in model["roster"]:
            self.assertIn(model["ballots"][actor]["body"]["rationale"], markdown)
            self.assertIn(model["briefs"][actor]["body"]["text"], markdown)
        self.assertIn("NON-SECURE simulation — not a finding", markdown)

    def test_hash_mismatch_fails_with_locator(self) -> None:
        with tempfile.TemporaryDirectory(dir=Path(__file__).resolve().parents[1]) as tmp:
            root = _clone_fixture(Path(tmp))
            target = root / "status.json"
            _replace(target, target.read_bytes() + b" ")
            with self.assertRaisesRegex(ValueError, "status.json: source SHA-256"):
                run_library.load_run(root)

    def test_missing_inventory_member_fails_visibly(self) -> None:
        with tempfile.TemporaryDirectory(dir=Path(__file__).resolve().parents[1]) as tmp:
            root = _clone_fixture(Path(tmp))
            (root / "result.json").unlink()
            with self.assertRaisesRegex(ValueError, "result.json: required regular file is missing"):
                run_library.load_run(root)

    def test_duplicate_event_id_fails_after_updated_source_hash(self) -> None:
        with tempfile.TemporaryDirectory(dir=Path(__file__).resolve().parents[1]) as tmp:
            root = _clone_fixture(Path(tmp))
            rel = "forum/events.json"
            forum = json.loads((root / rel).read_text(encoding="utf-8"))
            forum["events"][1]["id"] = forum["events"][0]["id"]
            _replace(root / rel, json.dumps(forum, ensure_ascii=False, separators=(",", ":")).encode("utf-8"))
            _set_archive_digest(root, rel)
            _set_result_forum_hash(root)
            with self.assertRaisesRegex(ValueError, "unique integer id"):
                run_library.load_run(root)

    def test_conflicting_tally_fails_after_updated_source_hash(self) -> None:
        with tempfile.TemporaryDirectory(dir=Path(__file__).resolve().parents[1]) as tmp:
            root = _clone_fixture(Path(tmp))
            rel = "forum/events.json"
            forum = json.loads((root / rel).read_text(encoding="utf-8"))
            tally_event = next(e for e in forum["events"] if e["kind"] == "tally")
            tally_event["body"]["denominator"] = 10
            _replace(root / rel, json.dumps(forum, ensure_ascii=False, separators=(",", ":")).encode("utf-8"))
            _set_archive_digest(root, rel)
            _set_result_forum_hash(root)
            with self.assertRaisesRegex(ValueError, "event/result tally mismatch"):
                run_library.load_run(root)

    def test_traversal_inventory_path_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory(dir=Path(__file__).resolve().parents[1]) as tmp:
            root = _clone_fixture(Path(tmp))
            archive_path = root / "ARCHIVE.json"
            archive = json.loads(archive_path.read_text(encoding="utf-8"))
            digest = archive["files"].pop("status.json")
            archive["files"]["../status.json"] = digest
            archive_path.unlink()
            archive_path.write_text(json.dumps(archive, indent=2) + "\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "unsafe archive path"):
                run_library.load_run(root)

    def test_duplicate_json_keys_fail_visibly(self) -> None:
        with tempfile.TemporaryDirectory(dir=Path(__file__).resolve().parents[1]) as tmp:
            root = Path(tmp)
            (root / "bad.json").write_text('{"x":1,"x":2}', encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "duplicate JSON object key 'x'"):
                run_library._json(root, "bad.json")

    def test_bounded_format_retry_prompt_suffix(self) -> None:
        base = '{"request":"unchanged"}'
        prefix = run_library._RETRY_PREFIX
        allowed = base + prefix + "Target at most 200 words TOTAL. Do not add facts. Return the declared JSON object under the hard character bound."
        self.assertTrue(run_library._dispatch_matches_frozen(base, allowed, "attempt-02"))
        self.assertTrue(run_library._dispatch_matches_frozen(base, base, "attempt-01"))
        self.assertFalse(run_library._dispatch_matches_frozen(base, allowed, "attempt-01"))
        self.assertFalse(run_library._dispatch_matches_frozen(base, allowed + " extra", "attempt-02"))
        self.assertFalse(run_library._dispatch_matches_frozen(base, base + " arbitrary", "attempt-02"))

    def test_forum_hash_must_match_result(self) -> None:
        with tempfile.TemporaryDirectory(dir=Path(__file__).resolve().parents[1]) as tmp:
            root = _clone_fixture(Path(tmp))
            rel = "forum/events.json"
            forum = json.loads((root / rel).read_text(encoding="utf-8"))
            forum["events"][0]["body"] += " altered"
            _replace(root / rel, json.dumps(forum, ensure_ascii=False, separators=(",", ":")).encode("utf-8"))
            _set_archive_digest(root, rel)
            with self.assertRaisesRegex(ValueError, "result.json.forum_sha256"):
                run_library.load_run(root)

    def test_source_mutation_during_load_is_detected(self) -> None:
        with tempfile.TemporaryDirectory(dir=Path(__file__).resolve().parents[1]) as tmp:
            root = _clone_fixture(Path(tmp))
            original = run_library._read_bytes
            mutated = False

            def racing_read(read_root: Path, rel: str, source_bytes=None) -> bytes:
                nonlocal mutated
                data = original(read_root, rel, source_bytes)
                if read_root == root and rel == "forum/events.json" and source_bytes is None and not mutated:
                    mutated = True
                    _replace(root / rel, data + b" ")
                return data

            with mock.patch.object(run_library, "_read_bytes", side_effect=racing_read):
                with self.assertRaisesRegex(ValueError, "changed during model load"):
                    run_library.load_run(root)

    def test_broker_ballot_event_must_match_tally_payload(self) -> None:
        with tempfile.TemporaryDirectory(dir=Path(__file__).resolve().parents[1]) as tmp:
            root = _clone_fixture(Path(tmp))
            rel = "forum/events.json"
            forum = json.loads((root / rel).read_text(encoding="utf-8"))
            ballot = next(e for e in forum["events"] if e["kind"] == "ballot")
            ballot["body"]["rationale"] += " altered"
            _replace(root / rel, json.dumps(forum, ensure_ascii=False, separators=(",", ":")).encode("utf-8"))
            _set_archive_digest(root, rel)
            _set_result_forum_hash(root)
            with self.assertRaisesRegex(ValueError, "event/result tally mismatch|tally ballot payloads differ"):
                run_library.load_run(root)

    def test_detached_ballot_must_match_broker_event(self) -> None:
        with tempfile.TemporaryDirectory(dir=Path(__file__).resolve().parents[1]) as tmp:
            root = _clone_fixture(Path(tmp))
            rel = "stages/sealed-ballots-humanists/accepted.json"
            accepted = json.loads((root / rel).read_text(encoding="utf-8"))
            accepted["value"]["body"] += " altered"
            _replace(root / rel, json.dumps(accepted, ensure_ascii=False, separators=(",", ":")).encode("utf-8"))
            _set_archive_digest(root, rel)
            _align_completion_with_accepted(root, "sealed-ballots-humanists")
            with self.assertRaisesRegex(ValueError, "accepted ballot differs"):
                run_library.load_run(root)

    def test_detached_brief_must_match_broker_event(self) -> None:
        with tempfile.TemporaryDirectory(dir=Path(__file__).resolve().parents[1]) as tmp:
            root = _clone_fixture(Path(tmp))
            rel = "stages/separate-briefs-builders/accepted.json"
            accepted = json.loads((root / rel).read_text(encoding="utf-8"))
            accepted["value"]["body"] += " altered"
            _replace(root / rel, json.dumps(accepted, ensure_ascii=False, separators=(",", ":")).encode("utf-8"))
            _set_archive_digest(root, rel)
            _align_completion_with_accepted(root, "separate-briefs-builders")
            with self.assertRaisesRegex(ValueError, "accepted brief differs"):
                run_library.load_run(root)

    def test_argument_stage_result_must_link_exact_broker_post(self) -> None:
        with tempfile.TemporaryDirectory(dir=Path(__file__).resolve().parents[1]) as tmp:
            root = _clone_fixture(Path(tmp))
            rel = "stages/argument-1-builders/accepted.json"
            accepted = json.loads((root / rel).read_text(encoding="utf-8"))
            accepted["result"] = 999
            _replace(root / rel, json.dumps(accepted, ensure_ascii=False, separators=(",", ":")).encode("utf-8"))
            _set_archive_digest(root, rel)
            with self.assertRaisesRegex(ValueError, "accepted value/result does not match broker event"):
                run_library.load_run(root)

    def test_brief_kind_must_agree_with_ballot(self) -> None:
        with tempfile.TemporaryDirectory(dir=Path(__file__).resolve().parents[1]) as tmp:
            root = _clone_fixture(Path(tmp))
            forum_rel = "forum/events.json"
            forum = json.loads((root / forum_rel).read_text(encoding="utf-8"))
            brief = next(e for e in forum["events"] if e["kind"] == "brief" and e["actor"] == "builders")
            brief["body"]["kind"] = "concurrence"
            _replace(root / forum_rel, json.dumps(forum, ensure_ascii=False, separators=(",", ":")).encode("utf-8"))
            _set_archive_digest(root, forum_rel)
            _set_result_forum_hash(root)
            rel = "stages/separate-briefs-builders/accepted.json"
            accepted = json.loads((root / rel).read_text(encoding="utf-8"))
            accepted["stage"] = "concurrence"
            _replace(root / rel, json.dumps(accepted, ensure_ascii=False, separators=(",", ":")).encode("utf-8"))
            _set_archive_digest(root, rel)
            with self.assertRaisesRegex(ValueError, "brief kind conflicts with actor ballot"):
                run_library.load_run(root)

    def test_accepted_output_must_match_parsed_completion(self) -> None:
        with tempfile.TemporaryDirectory(dir=Path(__file__).resolve().parents[1]) as tmp:
            root = _clone_fixture(Path(tmp))
            rel = "stages/argument-1-builders/attempt-01/completion.json"
            completion = json.loads((root / rel).read_text(encoding="utf-8"))
            completion["text"] = "{\"body\":\"different output\"}"
            _replace(root / rel, json.dumps(completion, ensure_ascii=False, separators=(",", ":")).encode("utf-8"))
            _set_archive_digest(root, rel)
            with self.assertRaisesRegex(ValueError, "accepted value has no exact parsed completion.text match"):
                run_library.load_run(root)

    def test_edition_requires_fresh_destination_and_records_transform_hashes(self) -> None:
        with tempfile.TemporaryDirectory(dir=Path(__file__).resolve().parents[1]) as tmp:
            source = _clone_fixture(Path(tmp))
            model = run_library.load_run(source, source_commit="abc123")
            dest = Path(tmp) / "edition"
            run_library.write_edition(model, dest)
            output = (dest / "report.md").read_bytes()
            metadata = json.loads((dest / "edition-manifest.json").read_text(encoding="utf-8"))
            self.assertEqual(metadata["source_commit"], "abc123")
            self.assertEqual(metadata["report_sha256"], hashlib.sha256(output).hexdigest())
            with self.assertRaisesRegex(ValueError, "destination must not already exist"):
                run_library.write_edition(model, dest)
            status = source / "status.json"
            _replace(status, status.read_bytes() + b" ")
            with self.assertRaisesRegex(ValueError, "changed after model validation"):
                run_library.write_edition(model, Path(tmp) / "stale-edition")


if __name__ == "__main__":
    unittest.main()
