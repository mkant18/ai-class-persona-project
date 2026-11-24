"""Offline review probes. All mutations stay in a fresh project-local fixture."""
import json
import os
from pathlib import Path
import subprocess
import tempfile
import time
from unittest.mock import patch

from scripts import archive_run, run_bundle, runtime_retention

ROOT = Path(__file__).resolve().parents[2]


def git(root, *args):
    return subprocess.run(["git", "-C", str(root), *args], check=True,
                          capture_output=True, text=True, timeout=30).stdout.strip()


def main():
    fixture_root = ROOT / ".chamber-runtime" / "review-fixtures"
    fixture_root.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=fixture_root) as temporary:
        base = Path(temporary)
        stores = base / "stores"
        stores.mkdir()
        older = stores / "agents-20261101"
        newer = stores / "agents-20261122"
        older.mkdir()
        newer.mkdir()
        journal = older / "journal.jsonl"
        journal.write_text("initial\n", encoding="utf-8")
        old = time.time() - 30 * 86400
        os.utime(older, (old, old))
        journal.write_text("active write now\n", encoding="utf-8")
        plan = runtime_retention.build_plan(runtime_retention.scan(str(stores)), 7 * 86400)
        print(json.dumps({"probe": "retention", "journal_age_seconds": time.time()-journal.stat().st_mtime,
                          "active_store_marked_for_quarantine": not plan[0]["protected"]}))

        repo = base / "repo"
        repo.mkdir()
        git(repo, "init", "-b", "main")
        git(repo, "config", "user.name", "Review fixture")
        git(repo, "config", "user.email", "review@example.invalid")
        git(repo, "config", "commit.gpgsign", "false")
        runtime = base / "runtime"
        runtime.mkdir()
        run = runtime / "ask-review"
        run.mkdir()
        (run / "status.json").write_text('{"state":"complete","question":"fixture"}', encoding="utf-8")
        (repo / "templates").mkdir()
        (repo / "templates/process-document.md").write_bytes((ROOT / "templates/process-document.md").read_bytes())
        archive_run.archive(run, repo)
        git(repo, "add", ".")
        git(repo, "commit", "-m", "fixture")
        commit = git(repo, "rev-parse", "HEAD")
        git(repo, "update-ref", "refs/remotes/origin/main", commit)
        git(repo, "remote", "add", "origin", str(base / "nonexistent-remote.git"))
        receipt = archive_run.persist_receipt(runtime, run, repo, commit)
        quarantined = archive_run.clear(run, runtime, receipt, run_bundle.inventory_tree(run))
        aged = quarantined.with_name("ask-review__" + str(int(time.time()-8*86400)))
        quarantined.rename(aged)
        eligible = archive_run.purge(runtime, 7, apply=False, repo=repo)
        # Do not delete even fixture contents via the production purge function.
        with patch("scripts.archive_run.shutil.rmtree") as deletion:
            archive_run.purge(runtime, 7, apply=True, repo=repo)
        print(json.dumps({"probe": "purge", "remote_exists": (base / "nonexistent-remote.git").exists(),
                          "eligible": eligible, "deletion_called_without_live_remote": deletion.called}))


if __name__ == "__main__":
    main()
