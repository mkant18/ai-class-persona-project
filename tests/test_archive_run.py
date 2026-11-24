import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import time
import unittest
from unittest.mock import patch

from scripts.archive_run import QUARANTINE, archive, purge, sweep, verified
from scripts.run_bundle import inventory_tree

FIXTURE_TMP = Path(__file__).resolve().parents[1] / ".chamber-runtime" / "run-library-fixture-tests"


def git(cwd, *args):
    return subprocess.run(["git", "-C", str(cwd), *args], check=True, capture_output=True, text=True).stdout.strip()


class ArchiveRunTests(unittest.TestCase):
    def setUp(self):
        FIXTURE_TMP.mkdir(parents=True, exist_ok=True)
        self.tmp = tempfile.TemporaryDirectory(dir=FIXTURE_TMP, prefix="archive-test-")
        base = Path(self.tmp.name)
        git(base, "init", "--bare", "-b", "main", "remote.git")
        self.repo = base / "repo"
        subprocess.run(["git", "clone", str(base / "remote.git"), str(self.repo)], check=True, capture_output=True)
        git(self.repo, "config", "user.email", "t@example.invalid")
        git(self.repo, "config", "user.name", "t")
        (self.repo / "README.md").write_text("x", encoding="utf-8")
        (self.repo / "process").mkdir()
        (self.repo / "process" / "SUMMARY.md").write_text("# Table of contents\n", encoding="utf-8")
        templates = self.repo / "templates"
        templates.mkdir()
        source_template = Path(__file__).resolve().parents[1] / "templates" / "process-document.md"
        shutil.copyfile(source_template, templates / "process-document.md")
        git(self.repo, "add", ".")
        git(self.repo, "commit", "-m", "init")
        git(self.repo, "push", "origin", "HEAD:main")
        git(self.repo, "branch", "--set-upstream-to=origin/main")
        self.root = base / "rt"
        self.root.mkdir()

    def tearDown(self):
        self.tmp.cleanup()

    def make_run(self, name, state="complete", body="hello"):
        run = self.root / name
        (run / "stages").mkdir(parents=True)
        (run / "status.json").write_text(json.dumps({"state": state, "question": "q"}), encoding="utf-8")
        (run / "stages" / "out.txt").write_text(body, encoding="utf-8")
        (run / "stages" / "crlf.txt").write_bytes(b"first\r\nsecond\r\n")
        (run / "stages" / "raw.bin").write_bytes(b"\x00\x01\xff\r\n")
        old = time.time() - 7200
        for p in [run, *run.rglob("*")]:
            os.utime(p, (old, old))
        return run

    def sweep(self, apply=True, grace=7):
        return sweep(self.root, self.repo, apply, grace, 30, "ask-*")

    def test_full_cycle_archives_pushes_restores_and_quarantines(self):
        run = self.make_run("ask-100")
        source = inventory_tree(run)
        self.sweep()
        self.assertFalse(run.exists())
        quarantined = next((self.root / QUARANTINE).glob("ask-100__*"))
        self.assertEqual(inventory_tree(quarantined), source)
        git(self.repo, "fetch", "origin")
        archive = json.loads((self.repo / "process/runs/ask-100/ARCHIVE.json").read_text())
        self.assertEqual(archive["format_version"], 2)
        self.assertEqual(archive["source_inventory"], list(source.values()))
        process_record = (self.repo / "process/runs/ask-100/process-record.md").read_text()
        for placeholder in ("[Stable record ID]", "For each input, prompt", "GitBook repository publication: pending / published"):
            self.assertNotIn(placeholder, process_record)
        self.assertIn("Fetched remote blob verification: pending", process_record)
        self.assertIn("local tar.xz restoration compared every path", process_record)
        self.assertIn("full member path/size/hash inventory is in `ARCHIVE.json`", process_record)
        shown = subprocess.run(["git", "-C", str(self.repo), "show", "origin/main:process/runs/ask-100/evidence.tar.xz"],
                               capture_output=True, check=True).stdout
        self.assertEqual(len(shown), archive["bundle"]["size"])
        self.assertIsNone(verified(quarantined, self.repo))

    def test_dry_run_changes_nothing(self):
        run = self.make_run("ask-101")
        self.sweep(apply=False)
        self.assertTrue(run.exists())
        self.assertFalse((self.repo / "process" / "runs").exists())

    def test_running_run_is_never_touched(self):
        run = self.make_run("ask-102", state="running")
        self.sweep()
        self.assertTrue(run.exists())

    def test_deadlocked_partial_run_is_archived_as_partial(self):
        run = self.make_run("ask-103", state="deadlocked")
        self.sweep()
        archive = json.loads((self.repo / "process/runs/ask-103/ARCHIVE.json").read_text())
        self.assertTrue(archive["partial"])
        report = (self.repo / "process/runs/ask-103/report.md").read_text()
        self.assertIn("partial evidence", report)

    def test_report_derives_roster_gaps_and_exposes_duplicate_events(self):
        run = self.make_run("ask-115", state="deadlocked")
        (run / "manifest.json").write_text(json.dumps({"roster": ["alpha", "beta"]}), encoding="utf-8")
        (run / "forum").mkdir()
        (run / "forum/events.json").write_text(json.dumps({"events": [
            {"id": "S1", "actor": "alpha", "kind": "ballot", "body": {"rationale": "first"}},
            {"id": "S2", "actor": "alpha", "kind": "ballot", "body": {"rationale": "second"}},
            {"id": "S3", "actor": "alpha", "kind": "brief", "body": {"kind": "minority", "text": "partial"}},
        ]}), encoding="utf-8")
        for path in [run, *run.rglob("*")]:
            os.utime(path, (time.time() - 7200, time.time() - 7200))
        archive(run, self.repo)
        report = (self.repo / "process/runs/ask-115/report.md").read_text()
        self.assertIn("Missing ballot event for roster actor(s): beta", report)
        self.assertIn("Missing brief event for roster actor(s): beta", report)
        self.assertIn("Duplicate ballot/brief event(s): S1, S2", report)
        self.assertIn("2 event(s)", report)

    def test_credential_content_and_filename_abort_and_keep_run(self):
        run = self.make_run("ask-104", body='{"access_token": "abc"}')
        with self.assertRaises(RuntimeError):
            self.sweep()
        self.assertTrue(run.exists())
        run.joinpath("stages", "ghp_secret-key.txt").write_text("nothing", encoding="utf-8")
        os.utime(run.joinpath("stages", "ghp_secret-key.txt"), (time.time() - 7200, time.time() - 7200))
        with self.assertRaises(RuntimeError):
            self.sweep()
        self.assertTrue(run.exists())

    def test_modern_key_forms_and_runtime_credential_names_are_refused(self):
        keys = (
            "sk-proj-" + "A" * 32,
            "sk-or-v1-" + "B" * 32,
            "sk-ant-" + "C" * 32,
            "ghp_" + "D" * 32,
            "github_pat_" + "E" * 32,
        )
        for index, token in enumerate(keys):
            run = self.make_run(f"ask-key-{index}")
            keyfile = run / "stages" / "key.txt"
            keyfile.write_text(token, encoding="utf-8")
            for path in [run, *run.rglob("*")]:
                os.utime(path, (time.time() - 7200, time.time() - 7200))
            with self.subTest(token=token[:10]), self.assertRaises(RuntimeError):
                archive(run, self.repo)
            self.assertTrue(run.exists())
        for name in ("local.json", "auth.json", "cache-dump.json"):
            run = self.make_run("ask-name-" + name.split(".")[0])
            (run / "stages" / name).write_text("placeholder", encoding="utf-8")
            for path in [run, *run.rglob("*")]:
                os.utime(path, (time.time() - 7200, time.time() - 7200))
            with self.subTest(filename=name), self.assertRaises(RuntimeError):
                archive(run, self.repo)
            self.assertTrue(run.exists())
    def test_failed_push_keeps_local_run(self):
        run = self.make_run("ask-105")
        git(self.repo, "remote", "set-url", "origin", str(Path(self.tmp.name) / "missing.git"))
        with self.assertRaises(RuntimeError):
            self.sweep()
        self.assertTrue(run.exists())

    def test_remote_verification_failure_returns_nonzero_and_keeps_source(self):
        run = self.make_run("ask-116")
        from scripts import archive_run
        original = archive_run.publish
        def publish_then_tamper(repo, run_id):
            commit = original(repo, run_id)
            (repo / "process" / "runs" / run_id / "report.md").write_text("local tamper", encoding="utf-8")
            return commit
        archive_run.publish = publish_then_tamper
        try:
            result = self.sweep()
        finally:
            archive_run.publish = original
        self.assertEqual(result, 1)
        self.assertTrue(run.exists())

    def test_archive_repeat_is_exact_and_conflict_fails_closed(self):
        run = self.make_run("ask-106")
        self.sweep()
        archive_path = self.repo / "process/runs/ask-106/ARCHIVE.json"
        before = archive_path.read_bytes()
        # Restore identical fixture from quarantine to exercise a resume after remote write.
        quarantined = next((self.root / QUARANTINE).glob("ask-106__*"))
        restored = self.root / "ask-106"
        shutil.copytree(quarantined, restored)
        self.assertIsNone(verified(restored, self.repo))
        self.assertEqual(archive_path.read_bytes(), before)
        (restored / "stages" / "out.txt").write_text("changed", encoding="utf-8")
        with self.assertRaises(RuntimeError):
            archive(restored, self.repo)

    def test_archive_apply_does_not_implicitly_purge_quarantine(self):
        self.make_run("ask-107")
        self.sweep()
        old = next((self.root / QUARANTINE).glob("ask-107__*"))
        os.utime(old, (time.time() - 20 * 86400, time.time() - 20 * 86400))
        self.sweep()
        self.assertTrue(old.exists())

    def test_purge_is_separate_and_enforces_minimum_grace(self):
        self.make_run("ask-108")
        self.sweep()
        old = next((self.root / QUARANTINE).glob("ask-108__*"))
        with self.assertRaises(ValueError):
            purge(self.root, 0, apply=True, repo=self.repo)
        self.assertTrue(old.exists())

    def test_purge_requires_receipt_remote_match_and_applies_only_to_fixture(self):
        self.make_run("ask-110")
        self.sweep()
        original = next((self.root / QUARANTINE).glob("ask-110__*"))
        old = self.root / QUARANTINE / f"ask-110__{int(time.time()) - 9 * 86400}"
        original.rename(old)
        self.assertEqual(purge(self.root, 7, apply=False, repo=self.repo), [old.name])
        self.assertTrue(old.exists())
        self.assertEqual(purge(self.root, 7, apply=True, repo=self.repo), [old.name])
        self.assertFalse(old.exists())

    def aged_quarantine(self, name):
        self.make_run(name)
        self.sweep()
        original = next((self.root / QUARANTINE).glob(name + "__*"))
        old = original.with_name(f"{name}__{int(time.time()) - 9 * 86400}")
        original.rename(old)
        return old

    def test_purge_refuses_unavailable_remote_even_with_cached_archive(self):
        old = self.aged_quarantine("ask-unavailable")
        git(self.repo, "remote", "set-url", "origin", str(Path(self.tmp.name) / "missing.git"))
        with patch("scripts.archive_run.shutil.rmtree") as remove:
            with self.assertRaises(RuntimeError):
                purge(self.root, 7, apply=True, repo=self.repo)
            remove.assert_not_called()
        self.assertTrue(old.exists())

    def test_purge_refuses_deleted_remote_branch_without_trusting_stale_ref(self):
        old = self.aged_quarantine("ask-deleted-branch")
        remote = Path(self.tmp.name) / "remote.git"
        git(remote, "update-ref", "-d", "refs/heads/main")
        with self.assertRaises(RuntimeError):
            purge(self.root, 7, repo=self.repo)
        self.assertTrue(old.exists())

    def test_purge_fetches_remote_removal_before_deleting(self):
        old = self.aged_quarantine("ask-remote-removal")
        remote = Path(self.tmp.name) / "remote.git"
        mirror = Path(self.tmp.name) / "purge-mirror"
        git(self.repo, "clone", str(remote), str(mirror))
        git(mirror, "config", "user.email", "t@example.invalid")
        git(mirror, "config", "user.name", "t")
        git(mirror, "rm", "process/runs/ask-remote-removal/evidence.tar.xz")
        git(mirror, "commit", "-m", "remove fixture archive remotely")
        git(mirror, "push", "origin", "main")
        # Do not fetch into self.repo: purge must obtain its own fresh snapshot.
        with self.assertRaises(RuntimeError):
            purge(self.root, 7, apply=True, repo=self.repo)
        self.assertTrue(old.exists())

    def test_purge_validates_receipt_destination_and_uses_recorded_branch(self):
        old = self.aged_quarantine("ask-scope")
        receipt_path = next((self.root / "_receipts" / "ask-scope").glob("verified-*.json"))
        receipt = json.loads(receipt_path.read_text())
        receipt["remote_path"] = "process/runs/another-run"
        receipt_path.write_text(json.dumps(receipt))
        with self.assertRaises(RuntimeError):
            purge(self.root, 7, repo=self.repo)
        receipt["remote_path"] = "process/runs/ask-scope"
        receipt_path.write_text(json.dumps(receipt))
        git(self.repo, "switch", "-c", "local-only-review")
        self.assertEqual(purge(self.root, 7, repo=self.repo), [old.name])

    def test_purge_verification_stays_bound_to_the_fetched_commit(self):
        old = self.aged_quarantine("ask-pinned")
        from scripts import archive_run
        original = archive_run.verified
        observed = []

        def verify_after_ref_change(run, repo, *, remote_commit=None):
            observed.append(remote_commit)
            git(repo, "update-ref", "-d", "refs/remotes/origin/main")
            return original(run, repo, remote_commit=remote_commit)

        with patch("scripts.archive_run.verified", side_effect=verify_after_ref_change):
            self.assertEqual(purge(self.root, 7, repo=self.repo), [old.name])
        self.assertEqual(observed, [git(self.repo, "rev-parse", "HEAD")])
        self.assertEqual(git(self.repo, "for-each-ref", "refs/chamber-purge/"), "")

    def test_missing_remote_blob_retains_quarantined_copy_on_revalidation(self):
        self.make_run("ask-111")
        self.sweep()
        mirror = Path(self.tmp.name) / "mirror"
        subprocess.run(["git", "clone", str(Path(self.tmp.name) / "remote.git"), str(mirror)], check=True, capture_output=True)
        git(mirror, "config", "user.email", "t@example.invalid")
        git(mirror, "config", "user.name", "t")
        git(mirror, "rm", "process/runs/ask-111/evidence.tar.xz")
        git(mirror, "commit", "-m", "fixture removes bundle")
        git(mirror, "push", "origin", "main")
        git(self.repo, "fetch", "origin")
        quarantined = next((self.root / QUARANTINE).glob("ask-111__*"))
        self.assertIn("path set differs", verified(quarantined, self.repo))
        self.assertTrue(quarantined.exists())

    def test_corrupted_remote_blob_fails_hash_check(self):
        self.make_run("ask-112")
        self.sweep()
        mirror = Path(self.tmp.name) / "mirror"
        subprocess.run(["git", "clone", str(Path(self.tmp.name) / "remote.git"), str(mirror)], check=True, capture_output=True)
        git(mirror, "config", "user.email", "t@example.invalid")
        git(mirror, "config", "user.name", "t")
        target = mirror / "process/runs/ask-112/evidence.tar.xz"
        target.write_bytes(b"tampered")
        git(mirror, "add", "process/runs/ask-112/evidence.tar.xz")
        git(mirror, "commit", "-m", "fixture tampers bundle")
        git(mirror, "push", "origin", "main")
        git(self.repo, "fetch", "origin")
        quarantined = next((self.root / QUARANTINE).glob("ask-112__*"))
        self.assertIn("remote blob bytes differ", verified(quarantined, self.repo))
        self.assertTrue(quarantined.exists())

    def test_source_mutation_after_archive_prevents_quarantine(self):
        run = self.make_run("ask-109")
        # An untracked edit made after bundle generation invalidates source verification.
        from scripts import archive_run
        original = archive_run.publish
        def publish_then_mutate(repo, run_id):
            commit = original(repo, run_id)
            (run / "stages/out.txt").write_text("raced", encoding="utf-8")
            return commit
        archive_run.publish = publish_then_mutate
        try:
            self.sweep()
        finally:
            archive_run.publish = original
        self.assertTrue(run.exists())

    def test_source_mutation_during_snapshot_keeps_source(self):
        run = self.make_run("ask-114")
        from scripts import archive_run
        original = archive_run._copy_snapshot
        def copy_then_mutate(source, snapshot, inventory):
            original(source, snapshot, inventory)
            (source / "stages/out.txt").write_text("snapshot race", encoding="utf-8")
        archive_run._copy_snapshot = copy_then_mutate
        try:
            with self.assertRaises(RuntimeError):
                self.sweep()
        finally:
            archive_run._copy_snapshot = original
        self.assertTrue(run.exists())

    def test_clear_boundary_mutation_retains_source_path(self):
        run = self.make_run("ask-113")
        from scripts import archive_run
        original = archive_run.clear
        def mutate_then_clear(path, root, receipt, inventory):
            (path / "stages/out.txt").write_text("late writer", encoding="utf-8")
            return original(path, root, receipt, inventory)
        archive_run.clear = mutate_then_clear
        try:
            with self.assertRaises(RuntimeError):
                self.sweep()
        finally:
            archive_run.clear = original
        self.assertTrue(run.exists())


if __name__ == "__main__":
    unittest.main()
