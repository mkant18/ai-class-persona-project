"""Archive finished chamber run folders to process/runs/ on private GitHub, then clear them locally.

Pipeline per run folder in <root> matching --glob (default ``ask-*``), dry-run unless --apply:

1. archive  - byte-exact copy to process/runs/<run-id>/ plus ARCHIVE.json (sha256 per file) and a
              README.md page. Only runs whose status.json state is complete/failed/error and
              untouched for --min-age-min minutes qualify; running/unknown runs are reported, never moved.
              A file that looks like a credential aborts that run's archive.
2. publish  - commit ONLY process/runs/ (+ its .gitattributes line), ``git fetch`` + ``merge --ff-only``,
              ``git push``. Never force-pushes. GitBook Git Sync then renders process/ (see gitbook-docs.yaml).
3. verify   - after fetching, every archived file's git blob must exist on origin/main with the same
              bytes, and the local source files must still equal ARCHIVE.json hashes.
4. clear    - verified runs are MOVED to <root>/_quarantine/<run-id>__<epoch>; quarantined folders older
              than --grace-days are then deleted. Nothing outside _quarantine is ever deleted.

Trust boundary: operator tool, no model calls, no network except ``git fetch/push``. Verification
covers GitHub only. Notion read-back and live GitBook rendering stay ``pending`` in ARCHIVE.json until a
human confirms them (AGENTS.md: never mark synced without a confirmed write). Archived runs are
NON-SECURE simulations unless their manifest says otherwise; archiving is not a finding or a disposition.

Usage: python -m scripts.archive_run [--root .chamber-runtime] [--apply] [--grace-days 7] [--min-age-min 30]
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import stat
import subprocess
import sys
import time
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
RUNS = "process/runs"
TERMINAL = {"complete", "failed", "error"}
SKIP_FILES = {"runtime.lock"}
QUARANTINE = "_quarantine"
SECRET = re.compile(rb"Bearer\s+[A-Za-z0-9._-]{16,}|sk-[A-Za-z0-9]{20,}|\"(?:access|refresh|id)_token\"\s*:")


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def git(repo: Path, *args: str) -> str:
    done = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True)
    if done.returncode:
        raise RuntimeError(f"git {' '.join(args)} failed: {done.stderr.strip()}")
    return done.stdout.strip()


def run_files(run: Path) -> dict[str, Path]:
    return {p.relative_to(run).as_posix(): p for p in sorted(run.rglob("*")) if p.is_file() and p.name not in SKIP_FILES}


def read_json(path: Path) -> dict:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def eligible(run: Path, min_age_min: float) -> str | None:
    """Return None when archivable, else the reason it is skipped."""
    state = read_json(run / "status.json").get("state")
    if state not in TERMINAL:
        return f"state={state!r} (not complete/failed/error)"
    newest = max(p.stat().st_mtime for p in run_files(run).values())
    if time.time() - newest < min_age_min * 60:
        return "modified too recently"
    return None


def archive(run: Path, repo: Path) -> bool:
    dest = repo / RUNS / run.name
    if (dest / "ARCHIVE.json").exists():
        return False
    files = run_files(run)
    for rel, path in files.items():
        if SECRET.search(path.read_bytes()):
            raise RuntimeError(f"{run.name}/{rel} looks like a credential; refusing to archive")
    for rel, path in files.items():
        (dest / rel).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(path, dest / rel)
    status = read_json(run / "status.json")
    manifest = read_json(run / "manifest.json")
    hashes = {rel: sha(path) for rel, path in files.items()}
    generated = render_docs(dest, run.name, status, manifest, hashes, repo)
    (dest / "ARCHIVE.json").write_text(json.dumps({
        "run_id": run.name,
        "archived_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "source_state": status.get("state"),
        "label": status.get("label"),
        "files": hashes,
        "generated": generated,
        "github_repository": "pending",
        "notion_readback": "pending",
        "live_gitbook_rendering": "pending",
    }, indent=2) + "\n", encoding="utf-8")
    return True


def render_docs(dest: Path, run_id: str, status: dict, manifest: dict, files: dict[str, str], repo: Path) -> dict[str, str]:
    """Write README.md, report.md and process-record.md next to the archived run; return their sha256."""
    tally = status.get("tally") or {}
    events = read_json(dest / "forum" / "events.json").get("events", [])
    ballots = [e for e in events if e.get("kind") == "ballot"]
    briefs = [e for e in events if e.get("kind") == "brief"]
    filings = read_json(dest / "result.json").get("filings", {})
    report = [f"# Report: {run_id}\n", f"**Label:** {status.get('label')}  \n**Question:** {status.get('question')}\n",
              f"## Outcome\n\nTally: {tally.get('answer')} {tally.get('counts')} of {tally.get('denominator')} "
              f"(author: {tally.get('author')}, deadlock: {tally.get('deadlock')}).\n",
              f"Limitation: {status.get('limitation')}\n",
              "## Filing completeness\n\n| Justice | Vote explanation (chars) | Brief kind | Brief (chars) |\n| --- | --- | --- | --- |"]
    report += [f"| {a} | {f.get('ballot_chars')} | {f.get('brief_kind')} | {f.get('brief_chars')} |" for a, f in filings.items()] or \
              ["| not recorded (run predates the full-brief policy) | | | |"]
    report.append("\n## Sealed-ballot vote explanations\n")
    for e in ballots:
        body = e.get("body") or {}
        report.append(f"### {e['actor']} voted {body.get('answer')} (nominated {body.get('nomination')})\n\n{body.get('rationale')}\n")
    report.append("## Briefs (full text)\n")
    for e in briefs:
        report.append(f"### {e['actor']} — {e['body'].get('kind')}\n\n{e['body'].get('text')}\n")
    (dest / "report.md").write_text("\n".join(report), encoding="utf-8")
    head = git(repo, "rev-parse", "HEAD")
    (dest / "process-record.md").write_text(
        f"# {run_id} — chamber run record\n\n"
        f"Date and timezone: {time.strftime('%Y-%m-%d %H:%M UTC', time.gmtime())} (archived)\n"
        "Kind: chamber run (NON-SECURE simulation; not a finding)\n"
        "Status: sync pending\n"
        "Notion parent: https://app.notion.com/p/3f9550ccf4a7813a8e4dc51ccc582f48\n"
        "Notion child URL:\nLast verified sync:\n"
        f"Repository and base commit: {head}\n"
        f"Request and scope: {status.get('question')}\n"
        f"Provider: {manifest.get('provider')}; calls: {status.get('calls')}; spend (usd): {status.get('spend_usd')}\n"
        "Decisions by Michael versus proposals: none recorded; all outputs are model proposals pending human disposition.\n\n"
        "## Exact inputs and artifacts\n\nEvery input, prompt and output of this run is archived byte-for-byte in this folder; "
        "SHA-256 per file is in `ARCHIVE.json`. Readable view: [report.md](report.md). "
        f"Files archived: {len(files)}.\n\n"
        "## Verification\n\nChecks performed: archive_run verifies each archived file's bytes on origin before clearing local copies.\n"
        f"Limitations: {status.get('limitation')}\n"
        "Research excerpts are unverified and not human-dispositioned (AGENTS.md claim-verification rule applies).\n\n"
        "## GitBook filing\n\nNotion sync: pending\nGitHub repository publication: pending until archive_run verifies\n"
        "Live GitBook verification: pending\n",
        encoding="utf-8",
    )
    (dest / "README.md").write_text(
        f"# Run {run_id}\n\n- Question: {status.get('question')}\n"
        f"- Tally: {tally.get('answer')} {tally.get('counts')}\n- State: {status.get('state')} ({status.get('calls')} calls)\n\n"
        "* [Readable report: vote explanations and full briefs](report.md)\n"
        "* [Process record](process-record.md)\n"
        "* Raw material: `result.json`, `forum/`, `stages/`, `research/`, `store/`, `ARCHIVE.json` (hashes, filing status)\n",
        encoding="utf-8",
    )
    return {n: sha(dest / n) for n in ("README.md", "report.md", "process-record.md")}


def write_index(repo: Path) -> None:
    rows = sorted(p.parent.name for p in (repo / RUNS).glob("*/ARCHIVE.json"))
    (repo / RUNS / "README.md").write_text(
        "# Chamber run archive\n\nArchived, non-secure live runs. Each is a simulation, not a finding.\n\n"
        + "".join(f"* [{r}]({r}/README.md)\n" for r in rows),
        encoding="utf-8",
    )
    summary = repo / "process" / "SUMMARY.md"  # make runs reachable from the GitBook table of contents
    link = "* [Chamber run archive](runs/README.md)"
    if summary.exists() and link not in summary.read_text(encoding="utf-8"):
        text = summary.read_text(encoding="utf-8")
        with summary.open("a", encoding="utf-8", newline="") as handle:
            handle.write(("" if text.endswith("\n") else "\n") + "\n" + link + "\n")


def publish(repo: Path, ids: list[str]) -> None:
    attrs = repo / ".gitattributes"
    line = f"{RUNS}/** -text"
    text = attrs.read_text(encoding="utf-8") if attrs.exists() else ""
    if line not in text.splitlines():  # keep archived bytes identical across checkouts
        attrs.write_text(text + ("" if text.endswith("\n") or not text else "\n") + line + "\n", encoding="utf-8")
    git(repo, "add", RUNS, ".gitattributes", "process/SUMMARY.md")
    if git(repo, "status", "--porcelain", "--", RUNS, ".gitattributes", "process/SUMMARY.md"):
        git(repo, "commit", "-m", f"Archive chamber runs: {', '.join(ids)}", "--only", RUNS, ".gitattributes", "process/SUMMARY.md")
    git(repo, "fetch", "origin")
    branch = git(repo, "rev-parse", "--abbrev-ref", "HEAD")
    git(repo, "merge", "--ff-only", f"origin/{branch}")
    git(repo, "push", "origin", branch)
    git(repo, "fetch", "origin")


def verified(run: Path, repo: Path) -> str | None:
    """Return None when the run is safely on origin and unchanged locally, else the failure."""
    receipt = read_json(repo / RUNS / run.name / "ARCHIVE.json")
    if not receipt.get("files"):
        return "no ARCHIVE.json"
    local = {rel: sha(p) for rel, p in run_files(run).items()}
    if local != receipt["files"]:
        return "local run changed since archive (or files missing)"
    branch = git(repo, "rev-parse", "--abbrev-ref", "HEAD")
    remote = {}
    for row in git(repo, "ls-tree", "-r", f"origin/{branch}", "--", f"{RUNS}/{run.name}").splitlines():
        meta, path = row.split("\t", 1)
        remote[path] = meta.split()[2]
    for rel in [*receipt["files"], *receipt.get("generated", {}), "ARCHIVE.json"]:
        path = repo / RUNS / run.name / rel
        if remote.get(f"{RUNS}/{run.name}/{rel}") != git(repo, "hash-object", "--no-filters", str(path)):
            return f"{rel} missing or different on origin"
    return None


def _force_remove(func, path, *_):  # Windows read-only files
    Path(path).chmod(stat.S_IWRITE)
    func(path)


def clear(run: Path, root: Path) -> None:
    quarantine = root / QUARANTINE
    quarantine.mkdir(exist_ok=True)
    shutil.move(str(run), str(quarantine / f"{run.name}__{int(time.time())}"))


def purge(root: Path, grace_days: float) -> list[str]:
    gone = []
    for old in (root / QUARANTINE).glob("*__*") if (root / QUARANTINE).exists() else []:
        m = re.fullmatch(r".+__(\d+)", old.name)
        if m and time.time() - int(m.group(1)) > grace_days * 86400:
            if sys.version_info >= (3, 12):
                shutil.rmtree(old, onexc=_force_remove)
            else:
                shutil.rmtree(old, onerror=_force_remove)
            gone.append(old.name)
    return gone


def sweep(root: Path, repo: Path, apply: bool, grace_days: float, min_age_min: float, glob: str) -> int:
    report = []
    ready = []
    for run in sorted(p for p in root.glob(glob) if p.is_dir()):
        reason = eligible(run, min_age_min)
        if reason:
            report.append(f"skip   {run.name}: {reason}")
        else:
            ready.append(run)
            report.append(f"ready  {run.name}")
    if not apply:
        print("\n".join(report) or "no runs found")
        print("dry-run: nothing changed; pass --apply to archive, publish, verify and clear")
        return 0
    new = []
    for run in ready:
        if archive(run, repo):
            new.append(run.name)
    if ready:
        write_index(repo)
        publish(repo, new or [r.name for r in ready])
    for run in ready:
        problem = verified(run, repo)
        if problem:
            report.append(f"KEEP   {run.name}: {problem}")
        else:
            clear(run, root)
            report.append(f"moved  {run.name} -> {QUARANTINE}")
    for name in purge(root, grace_days):
        report.append(f"purged {name} (older than {grace_days} days)")
    print("\n".join(report))
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Archive finished chamber runs to GitHub, then clear them locally.")
    ap.add_argument("--root", default=".chamber-runtime")
    ap.add_argument("--glob", default="ask-*")
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--grace-days", type=float, default=7)
    ap.add_argument("--min-age-min", type=float, default=30)
    args = ap.parse_args(argv)
    try:
        return sweep((REPO_ROOT / args.root).resolve(), REPO_ROOT, args.apply, args.grace_days, args.min_age_min, args.glob)
    except RuntimeError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
