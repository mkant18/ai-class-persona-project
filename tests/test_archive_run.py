import json
import os
from pathlib import Path
import subprocess
import tempfile
import time
import unittest

from scripts.archive_run import QUARANTINE, sweep


def git(cwd, *args):
    subprocess.run(["git", "-C", str(cwd), *args], check=True, capture_output=True)


class ArchiveRunTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        base = Path(self.tmp.name)
        git(base, "init", "--bare", "-b", "main", "remote.git")
        self.repo = base / "repo"
        subprocess.run(["git", "clone", str(base / "remote.git"), str(self.repo)], check=True, capture_output=True)
        git(self.repo, "config", "user.email", "t@example.invalid")
        git(self.repo, "config", "user.name", "t")
        (self.repo / "README.md").write_text("x", encoding="utf-8")
        (self.repo / "process").mkdir()
        (self.repo / "process" / "SUMMARY.md").write_text("# Table of contents\n", encoding="utf-8")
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
        old = time.time() - 7200
        for p in [run, *run.rglob("*")]:
            os.utime(p, (old, old))
        return run

    def sweep(self, apply=True, grace=7):
        return sweep(self.root, self.repo, apply, grace, 30, "ask-*")

    def test_full_cycle_archives_pushes_verifies_and_quarantines(self):
        run = self.make_run("ask-100")
        self.sweep()
        self.assertFalse(run.exists())
        self.assertEqual(len(list((self.root / QUARANTINE).glob("ask-100__*"))), 1)
        git(self.repo, "fetch", "origin")
        shown = subprocess.run(["git", "-C", str(self.repo), "show", "origin/main:process/runs/ask-100/stages/out.txt"],
                               capture_output=True, text=True, check=True).stdout
        self.assertEqual(shown, "hello")

    def test_dry_run_changes_nothing(self):
        run = self.make_run("ask-101")
        self.sweep(apply=False)
        self.assertTrue(run.exists())
        self.assertFalse((self.repo / "process" / "runs").exists())

    def test_running_run_is_never_touched(self):
        run = self.make_run("ask-102", state="running")
        self.sweep()
        self.assertTrue(run.exists())

    def test_credential_aborts_and_keeps_run(self):
        run = self.make_run("ask-103", body='{"access_token": "abc"}')
        with self.assertRaises(RuntimeError):
            self.sweep()
        self.assertTrue(run.exists())

    def test_failed_push_keeps_local_run(self):
        run = self.make_run("ask-104")
        git(self.repo, "remote", "set-url", "origin", str(Path(self.tmp.name) / "missing.git"))
        with self.assertRaises(RuntimeError):
            self.sweep()
        self.assertTrue(run.exists())

    def test_purge_deletes_only_after_grace(self):
        self.make_run("ask-105")
        self.sweep()
        kept = next((self.root / QUARANTINE).glob("ask-105__*"))
        self.sweep(grace=0)  # nothing new; grace 0 purges anything older than 0s
        time.sleep(1.1)
        self.sweep(grace=0)
        self.assertFalse(kept.exists())


if __name__ == "__main__":
    unittest.main()
