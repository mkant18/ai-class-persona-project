"""Safely snapshot, publish, verify and quarantine finished chamber runs.

The default is dry-run. Publication uses only stdlib Python and git. The remote
must contain exact fetched blob bytes and the independently restored bundle
must match both inventory and the still-present source before source clearing.
This tool does not verify Notion or live GitBook rendering.
"""

from __future__ import annotations

import argparse
from contextlib import contextmanager
import hashlib
import json
import os
import re
import secrets
import shutil
import stat
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from typing import Any

from scripts import run_bundle

REPO_ROOT = Path(__file__).resolve().parents[1]
RUNS = "process/runs"
TERMINAL = {"complete", "failed", "error", "deadlocked"}
SKIP_FILES = run_bundle.SKIP_FILES
QUARANTINE = "_quarantine"
RECEIPTS = "_receipts"
LOCKS = "_archive_locks"
SECRET_BYTES = re.compile(
    rb"Bearer\s+[A-Za-z0-9._~+/-]{16,}|"
    rb"(?:sk-proj|sk-or-v1|sk-ant)-[A-Za-z0-9_-]{16,}|"
    rb"(?:sk|rk|pk)[-_][A-Za-z0-9]{20,}|"
    rb"xox[baprs]-[A-Za-z0-9_-]{16,}|"
    rb"(?:ghp|gho|ghs|ghr)[-_][A-Za-z0-9_-]{16,}|"
    rb"github_pat_[A-Za-z0-9_]{16,}|"
    rb"sk-(?:proj|or-v1|ant)-[A-Za-z0-9_-]{16,}|"
    rb"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----|"
    rb"\"(?:access|refresh|id)_token\"\s*:\s*\"?[^\s\",}]+",
    re.IGNORECASE,
)
SECRET_NAMES = re.compile(r"(?:oauth|credential|secret|token|private[-_]?key|(?:^|[._/-])auth(?:[._/-]|$)|local\.json|cache|\.env(?:\.|$))", re.I)
READING_PATHS = (
    "manifest.json", "status.json", "result.json", "forum/events.json",
    "research/packet.json", "research/log.json",
)
PROCESS_TEMPLATE = Path("templates/process-document.md")


def sha_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha(path: Path) -> str:
    return sha_bytes(path.read_bytes())


def git(repo: Path, *args: str, check: bool = True, timeout: float | None = None) -> str:
    try:
        done = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True, timeout=timeout)
    except subprocess.TimeoutExpired as exc:
        raise RuntimeError(f"git {args[0]} timed out; no destination verification") from exc
    if check and done.returncode:
        raise RuntimeError(f"git {' '.join(args)} failed ({done.returncode}): {done.stderr.strip()}")
    return done.stdout.strip() if done.returncode == 0 else ""


def _resolved(path: Path) -> Path:
    return path.resolve(strict=False)


def _contained(path: Path, root: Path) -> Path:
    target, base = _resolved(path), _resolved(root)
    if target == base or base not in target.parents:
        raise ValueError(f"path is not contained under approved root: {path}")
    current = path.absolute()
    while current != current.parent:
        try:
            st = current.lstat()
        except FileNotFoundError:
            current = current.parent
            continue
        if stat.S_ISLNK(st.st_mode) or getattr(st, "st_file_attributes", 0) & 0x400:
            raise ValueError(f"link/reparse path rejected: {current}")
        current = current.parent
    return target


@contextmanager
def _contained_temp(parent: Path, prefix: str):
    """Create and clean a temporary tree only beneath a checked parent."""
    parent = Path(os.path.abspath(parent))
    run_bundle._check_parent_chain(parent)
    with tempfile.TemporaryDirectory(prefix=prefix, dir=parent) as name:
        path = Path(name)
        _contained(path, parent)
        try:
            yield path
        finally:
            if path.exists():
                _contained(path, parent)


def read_json(path: Path) -> dict[str, Any]:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
        return value if isinstance(value, dict) else {}
    except (OSError, ValueError):
        return {}


def run_files(run: Path) -> dict[str, Path]:
    inventory = run_bundle.inventory_tree(run)
    return {rel: run.joinpath(*rel.split("/")) for rel in inventory}


def eligible(run: Path, min_age_min: float) -> str | None:
    status = read_json(run / "status.json")
    state = status.get("state")
    if state not in TERMINAL:
        return f"state={state!r} (not settled/terminal)"
    if state == "deadlocked" and not any(rel != "status.json" for rel in run_files(run)):
        return "deadlocked run has no partial evidence to preserve"
    files = run_files(run)
    if not files:
        return "no eligible regular files"
    newest = max(path.stat().st_mtime for path in files.values())
    if time.time() - newest < min_age_min * 60:
        return "modified too recently"
    return None


def _secret_scan(root: Path, inventory: dict[str, dict[str, int | str]]) -> None:
    for rel in inventory:
        if SECRET_NAMES.search(rel):
            raise RuntimeError(f"credential-bearing filename; refusing to archive: {rel}")
        data = root.joinpath(*rel.split("/")).read_bytes()
        if SECRET_BYTES.search(data):
            raise RuntimeError(f"credential-shaped content; refusing to archive: {rel}")


def _same_inventory(left: dict[str, dict[str, int | str]], right: dict[str, dict[str, int | str]]) -> bool:
    return left == right


def _inventory_from_rows(rows: Any) -> dict[str, dict[str, int | str]]:
    if not isinstance(rows, list):
        raise ValueError("source_inventory must be an array")
    inventory: dict[str, dict[str, int | str]] = {}
    folded: set[str] = set()
    for row in rows:
        if not isinstance(row, dict) or set(row) != {"path", "size", "sha256"}:
            raise ValueError("source_inventory row has missing or unknown fields")
        rel = run_bundle.validate_member_path(row["path"])
        if rel in inventory or rel.casefold() in folded:
            raise ValueError(f"duplicate/case-colliding source path: {rel}")
        if type(row["size"]) is not int or row["size"] < 0:
            raise ValueError(f"invalid source size: {rel}")
        if not isinstance(row["sha256"], str) or not re.fullmatch(r"[0-9a-f]{64}", row["sha256"]):
            raise ValueError(f"invalid source SHA-256: {rel}")
        folded.add(rel.casefold())
        inventory[rel] = {"path": rel, "size": row["size"], "sha256": row["sha256"]}
    if len(inventory) > run_bundle.MAX_MEMBERS or sum(v["size"] for v in inventory.values()) > run_bundle.MAX_TOTAL_BYTES:
        raise ValueError("source inventory exceeds resource limits")
    return dict(sorted(inventory.items()))


def _copy_snapshot(source: Path, snapshot: Path, inventory: dict[str, dict[str, int | str]]) -> None:
    if snapshot.exists():
        raise FileExistsError(f"snapshot destination is not fresh: {snapshot}")
    snapshot.mkdir(parents=True)
    for rel, row in inventory.items():
        data, _ = run_bundle._read_regular(source.joinpath(*rel.split("/")))
        if len(data) != row["size"] or sha_bytes(data) != row["sha256"]:
            raise RuntimeError(f"source changed during snapshot: {rel}")
        target = snapshot.joinpath(*rel.split("/"))
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
    run_bundle.verify_tree(source, inventory)
    run_bundle.verify_tree(snapshot, inventory)


def _json_write(path: Path, data: dict[str, Any], *, exclusive: bool = False) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = (json.dumps(data, ensure_ascii=False, indent=2, sort_keys=True) + "\n").encode("utf-8")
    temp = path.with_name(path.name + f".{os.getpid()}.tmp")
    try:
        with temp.open("xb") as handle:
            handle.write(payload)
            handle.flush()
            os.fsync(handle.fileno())
        if exclusive:
            try:
                os.link(temp, path)
            except FileExistsError:
                if path.read_bytes() != payload:
                    raise RuntimeError(f"conflicting existing receipt: {path}")
        else:
            os.replace(temp, path)
    finally:
        if temp.exists():
            temp.unlink()


def _read_copies(snapshot: Path, inventory: dict[str, dict[str, int | str]], dest: Path) -> dict[str, dict[str, Any]]:
    mapping: dict[str, dict[str, Any]] = {}
    for rel in READING_PATHS:
        if rel not in inventory:
            continue
        src = snapshot.joinpath(*rel.split("/"))
        data = src.read_bytes()
        if len(data) > 2 * 1024 * 1024:
            continue
        target_rel = f"reading/{rel}"
        target = dest.joinpath(*target_rel.split("/"))
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
        row = inventory[rel]
        mapping[target_rel] = {"source_path": rel, "size": row["size"], "sha256": row["sha256"]}
    for target_rel, row in mapping.items():
        data = dest.joinpath(*target_rel.split("/")).read_bytes()
        if len(data) != row["size"] or sha_bytes(data) != row["sha256"]:
            raise RuntimeError(f"reading copy mismatch: {target_rel}")
    return mapping


def _full_fenced(text: str) -> str:
    fence = "`" * max(4, max((len(m.group(0)) for m in re.finditer(r"`+", text)), default=0) + 1)
    return f"{fence}text\n{text}\n{fence}"


def _partial_evidence(status: dict[str, Any], manifest: dict[str, Any], inventory: dict[str, Any], events: list[dict[str, Any]]) -> tuple[bool, list[str], list[str], list[str]]:
    required = ("status.json", "manifest.json", "result.json", "forum/events.json")
    missing_files = [path for path in required if path not in inventory]
    roster_raw = manifest.get("roster") or status.get("roster") or []
    roster = [str(row.get("id") or row.get("actor") or row.get("name")) if isinstance(row, dict) else str(row)
              for row in roster_raw if isinstance(row, (str, dict))]
    ballots = {str(e.get("actor")) for e in events if e.get("kind") == "ballot"}
    briefs = {str(e.get("actor")) for e in events if e.get("kind") == "brief"}
    missing_ballots = [actor for actor in roster if actor not in ballots]
    missing_briefs = [actor for actor in roster if actor not in briefs]
    partial = status.get("state") != "complete" or bool(missing_files or missing_ballots or missing_briefs)
    return partial, missing_files, missing_ballots, missing_briefs


def _render_report(snapshot: Path, run_id: str, status: dict[str, Any], inventory: dict[str, Any], manifest: dict[str, Any]) -> str:
    events_obj = read_json(snapshot / "forum" / "events.json")
    events = events_obj.get("events", []) if isinstance(events_obj.get("events"), list) else []
    ballots = [e for e in events if isinstance(e, dict) and e.get("kind") == "ballot"]
    briefs = [e for e in events if isinstance(e, dict) and e.get("kind") == "brief"]
    state = status.get("state")
    out = [f"# Report: {run_id}", "", "**NON-SECURE simulation — not a finding.**", "",
           f"**State:** {state}", f"**Question:** {status.get('question', 'not recorded')}", "",
           "This generated reading copy derives ballot and brief presence from the archived event stream. It does not alter or replace any historical report.", "",
           "## Filing completeness", "", "| Actor | Vote explanation chars | Brief kind | Brief chars |", "| --- | ---: | --- | ---: |"]
    partial, missing_files, missing_ballots, missing_briefs = _partial_evidence(status, manifest, inventory, events)
    roster_raw = manifest.get("roster") or status.get("roster") or []
    roster = [str(row.get("id") or row.get("actor") or row.get("name")) if isinstance(row, dict) else str(row)
              for row in roster_raw if isinstance(row, (str, dict))]
    actors = roster + sorted({str(e.get("actor", "unknown")) for e in ballots + briefs if str(e.get("actor", "unknown")) not in roster})
    for actor in actors:
        actor_ballots = [e for e in ballots if str(e.get("actor")) == actor]
        actor_briefs = [e for e in briefs if str(e.get("actor")) == actor]
        rationale_chars = sum(len(str((e.get("body") or {}).get("rationale", ""))) for e in actor_ballots)
        text_chars = sum(len(str((e.get("body") or {}).get("text", ""))) for e in actor_briefs)
        kinds = ", ".join(str((e.get("body") or {}).get("kind", "")) for e in actor_briefs)
        out.append(f"| {actor} | {len(actor_ballots)} event(s); {rationale_chars} chars | {kinds or 'missing'} | {len(actor_briefs)} event(s); {text_chars} chars |")
    duplicate_events = [*(e for e in ballots if sum(str(x.get("actor")) == str(e.get("actor")) for x in ballots) > 1),
                        *(e for e in briefs if sum(str(x.get("actor")) == str(e.get("actor")) for x in briefs) > 1)]
    if partial or missing_ballots or missing_briefs or duplicate_events:
        out.extend(["", "**Integrity notice:** presence is derived from recorded events; counts below are not inferred completions."])
        if missing_files:
            out.append("Missing expected evidence file(s): " + ", ".join(missing_files) + ".")
        if missing_ballots:
            out.append("Missing ballot event for roster actor(s): " + ", ".join(missing_ballots) + ".")
        if missing_briefs:
            out.append("Missing brief event for roster actor(s): " + ", ".join(missing_briefs) + ".")
        if duplicate_events:
            out.append("Duplicate ballot/brief event(s): " + ", ".join(str(e.get("id")) for e in duplicate_events) + ".")
    if partial:
        out.extend(["", "## Partial/deadlocked evidence", "", "This archive preserves available partial evidence. Missing ballots, briefs, or a completed tally are not inferred."])
    out.extend(["", "## Sealed-ballot vote explanations", ""])
    for event in ballots:
        body = event.get("body") or {}
        out.extend([f"### {event.get('actor')} — event {event.get('id')}", "", f"Answer: {body.get('answer')}; nomination: {body.get('nomination')}", "", _full_fenced(str(body.get("rationale", ""))), ""])
    out.extend(["## Briefs (full text)", ""])
    for event in briefs:
        body = event.get("body") or {}
        out.extend([f"### {event.get('actor')} — {body.get('kind')} — event {event.get('id')}", "", _full_fenced(str(body.get("text", ""))), ""])
    return "\n".join(out).rstrip() + "\n"


def _process_record(repo: Path, run_id: str, source: Path, status: dict[str, Any], manifest: dict[str, Any], inventory: dict[str, Any], bundle_meta: dict[str, Any], generated_utc: str) -> str:
    template = (repo / PROCESS_TEMPLATE).read_text(encoding="utf-8") if (repo / PROCESS_TEMPLATE).exists() else ""
    if not template.startswith("# [Stable record ID]"):
        raise RuntimeError("process-document template missing or unrecognized")
    try:
        base = git(repo, "rev-parse", "HEAD")
    except RuntimeError:
        base = "not recorded"
    execution_commit = manifest.get("execution_commit") or manifest.get("source_commit") or "not captured in source manifest"
    values = {
        "[Stable record ID]": f"archive-{run_id}-v2",
        "[Title]": f"{run_id} future-format chamber archive",
        "Date and timezone:": f"Date and timezone: {generated_utc} (archive generation)",
        "Kind: setup / revision / source intake / verification / decision": "Kind: verification",
        "Status: sync pending / synced": "Status: sync pending",
        "Notion parent:": "Notion parent: https://app.notion.com/p/3f9550ccf4a7813a8e4dc51ccc582f48",
        "Notion child URL:": "Notion child URL: pending",
        "Last verified sync:": "Last verified sync: pending",
        "Repository and base commit:": f"Repository and base commit: archive base {base}; publication commit pending",
        "Request and scope:": f"Request and scope: preserve finished run {run_id} in v2 archive format",
        "Changes and rationale:": "Changes and rationale: create a versioned exact-byte tar.xz bundle, byte-verified reading copies, and generated reading record.",
        "Decisions by Michael versus proposals:": "Decisions by Michael versus proposals: none recorded; archive is not author adoption, human disposition, or a finding.",
        "Checks performed and actual results:": f"Checks performed and actual results: source inventory captured; local tar.xz restoration compared every path, size, and SHA-256; reading copies compared byte-for-byte with sources. Bundle SHA-256: {bundle_meta['sha256']}. Fetched remote blob verification: pending at record generation.",
        "Inherited evidence versus current checks:": "Inherited evidence versus current checks: run files are preserved as source bytes; only checks listed above were observed. No prior publication receipt was inferred.",
        "Runtime restrictions configured versus observed:": "Runtime restrictions configured versus observed: no provider or model call occurred in this archive operation.",
        "Limitations, failures, and redactions:": f"Limitations, failures, and redactions: source state {status.get('state')}; Notion and live GitBook read-back remain pending. {len(inventory)} raw members.",
        "Write/read-back result:": "Write/read-back result: local restoration passed; remote repository read-back pending at record generation; Notion read-back pending.",
        "Pending items and next action:": "Pending items and next action: fetched remote verification, human confirmation, Notion read-back, and live GitBook rendering remain separate.",
        "GitBook record path (process/<stable-record-id>.md):": f"GitBook record path (process/<stable-record-id>.md): {RUNS}/{run_id}/process-record.md",
        "Notion sync: pending / verified": "Notion sync: pending",
        "GitBook repository publication: pending / published": "GitBook repository publication: pending",
        "Publication commit and remote branch:": "Publication commit and remote branch: pending at record generation",
        "Exact archive paths and SHA-256 manifest:": f"Exact archive paths and SHA-256 manifest: `evidence.tar.xz` SHA-256 {bundle_meta['sha256']}; full member path/size/hash inventory is in `ARCHIVE.json`.",
        "Navigation entry in process/SUMMARY.md:": "Navigation entry in process/SUMMARY.md: not created by archive worker",
        "Live GitBook verification: pending / verified / unavailable": "Live GitBook verification: pending",
        "Verified site URL and check date (if available):": "Verified site URL and check date (if available): not checked",
        "Destination-specific failures and recovery action:": "Destination-specific failures and recovery action: none observed at record generation; check uncertain writes before retry.",
    }
    lines = template.splitlines()
    lines[0] = f"# archive-{run_id}-v2 — {run_id} future-format chamber archive"
    for index, line in enumerate(lines):
        for key, value in values.items():
            if line.startswith(key):
                lines[index] = value
                break
    artifacts = ("Exact artifacts: `evidence.tar.xz` is the complete byte-exact source bundle; "
                 "`ARCHIVE.json` contains the full member path/size/SHA-256 inventory; `reading/` contains "
                 "byte-verified copies; `report.md` and this record are generated reading copies. "
                 "All exact prompts, attempts, accepted outputs, research, failures, and event records are "
                 "available in the bundle. The generated projection does not replace source artifacts.\n\n"
                 f"Run ID: {run_id}; source path at capture: {source}; member count: {len(inventory)}.\n"
                 f"Bundle size: {bundle_meta['size']} bytes; SHA-256: {bundle_meta['sha256']}.\n")
    idx = lines.index("## Exact inputs and artifacts")
    instructions = "For each input, prompt, output, or changed file: path or source ID, version/SHA-256, purpose, and full exact content in a fenced block or verified linked child/attachment. Include the manifest when split across pages. Label summaries explicitly; they do not substitute for exact contents."
    frozen_note = "Record content and artifact versions are frozen separately from filing receipts; do not embed the record inside itself. Receipts reference the frozen record and publication commit without recursive re-archiving."
    lines[idx + 1:idx + 3] = ["", artifacts]
    text = "\n".join(lines).replace(instructions, "").replace(frozen_note, "").rstrip() + "\n"
    return (text + "\n## Archive provenance\n\n"
            f"Archive base commit: {base}. Execution commit: {execution_commit}. Generator commit: not captured because implementation changes were uncommitted at generation.\n"
            f"Generator: scripts.archive_run format 2. Source state: {status.get('state')}. Raw members: {len(inventory)}.\n")


def _make_v2(source: Path, repo: Path, run_id: str, stage: Path) -> dict[str, Any]:
    inventory = run_bundle.inventory_tree(source)
    _secret_scan(source, inventory)
    with _contained_temp(stage.parent, "run-snapshot-") as tmp:
        snapshot = tmp / "source"
        _copy_snapshot(source, snapshot, inventory)
        files = run_bundle.inventory_tree(snapshot)
        if not _same_inventory(files, inventory):
            raise RuntimeError("source changed during snapshot")
        bundle_meta = run_bundle.pack(snapshot, stage / "evidence.tar.xz", inventory)
        restored = tmp / "restored"
        run_bundle.restore(stage / "evidence.tar.xz", restored, inventory)
        reading = _read_copies(snapshot, inventory, stage)
        status = read_json(snapshot / "status.json")
        manifest = read_json(snapshot / "manifest.json")
        (stage / "report.md").write_text(_render_report(snapshot, run_id, status, inventory, manifest), encoding="utf-8", newline="\n")
        generated = {"report.md": sha(stage / "report.md")}
        generated_utc = time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime())
        process_record = _process_record(repo, run_id, source, status, manifest, inventory, bundle_meta, generated_utc)
        (stage / "process-record.md").write_text(process_record, encoding="utf-8", newline="\n")
        event_rows = read_json(snapshot / "forum" / "events.json").get("events", [])
        if not isinstance(event_rows, list):
            event_rows = []
        event_rows = [event for event in event_rows if isinstance(event, dict)]
        partial = _partial_evidence(status, manifest, inventory, event_rows)[0]
        archive = {
            "format_version": 2, "run_id": run_id,
            "source_state": status.get("state"), "partial": partial,
            "archived_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
            "source_inventory": list(inventory.values()),
            "bundle": bundle_meta, "reading_copies": reading, "generated": generated,
            "generator": {"name": "scripts.archive_run", "version": "2", "python_version": sys.version.split()[0],
                          "compression": "stdlib lzma XZ preset 6", "liblzma_version": "not exposed by Python stdlib"},
            "filing": {"github_repository": "pending", "notion_readback": "pending", "live_gitbook_rendering": "pending", "human_confirmation": "pending"},
        }
        (stage / "ARCHIVE.json").write_text(json.dumps(archive, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8", newline="\n")
        archive["generated"]["process-record.md"] = sha(stage / "process-record.md")
        (stage / "ARCHIVE.json").write_text(json.dumps(archive, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8", newline="\n")
        return archive


def archive(run: Path, repo: Path) -> bool:
    """Create a v2 archive; exact existing content is reusable, conflicts fail closed."""
    inventory = run_bundle.inventory_tree(run)
    _secret_scan(run, inventory)
    dest = repo / RUNS / run.name
    run_bundle._check_parent_chain(dest.parent)
    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.exists():
        _contained(dest, repo / RUNS)
        existing = read_json(dest / "ARCHIVE.json")
        try:
            have = _inventory_from_rows(existing.get("source_inventory"))
        except ValueError:
            have = {}
        if existing.get("format_version") == 2 and have == inventory:
            return False
        raise RuntimeError(f"archive destination exists with different or unknown inventory: {dest}")
    with _contained_temp(dest.parent, f".{run.name}-stage-") as stage_root:
        stage = stage_root / run.name
        stage.mkdir()
        _make_v2(run, repo, run.name, stage)
        run_bundle.verify_tree(run, inventory)
        os.replace(stage, dest)
    return True


def publish(repo: Path, run_id: str) -> str:
    """Commit just the named run path, fast-forward, push and fetch it again."""
    rel = f"{RUNS}/{run_id}"
    if not (repo / rel / "ARCHIVE.json").is_file():
        raise RuntimeError(f"archive missing before publish: {rel}")
    git(repo, "add", "--", rel)
    staged = git(repo, "diff", "--cached", "--name-only", "--", rel).splitlines()
    if any(not p.startswith(rel + "/") and p != rel for p in staged):
        raise RuntimeError("staged paths escaped the explicit archive path")
    status = git(repo, "status", "--porcelain", "--untracked-files=all", "--", rel)
    if status:
        git(repo, "commit", "--only", "-m", f"Archive chamber run {run_id} (v2)", "--", rel)
    branch = git(repo, "rev-parse", "--abbrev-ref", "HEAD")
    git(repo, "fetch", "origin")
    git(repo, "merge", "--ff-only", f"origin/{branch}")
    git(repo, "push", "origin", branch)
    git(repo, "fetch", "origin")
    return git(repo, "rev-parse", f"origin/{branch}")


def _local_expected_files(archive_dir: Path) -> dict[str, bytes]:
    files: dict[str, bytes] = {}
    for path in sorted(archive_dir.rglob("*")):
        st = path.lstat()
        if stat.S_ISLNK(st.st_mode) or getattr(st, "st_file_attributes", 0) & 0x400:
            raise RuntimeError(f"archive contains link/reparse entry: {path}")
        if stat.S_ISDIR(st.st_mode):
            continue
        if not stat.S_ISREG(st.st_mode):
            raise RuntimeError(f"archive contains non-file entry: {path}")
        rel = path.relative_to(archive_dir).as_posix()
        run_bundle.validate_member_path(rel)
        if any(existing.casefold() == rel.casefold() for existing in files):
            raise RuntimeError(f"archive has case-insensitive path collision: {rel}")
        files[rel] = path.read_bytes()
    return files


def _remote_files(repo: Path, revision: str, run_id: str) -> dict[str, tuple[str, str]]:
    prefix = f"{RUNS}/{run_id}/"
    rows = git(repo, "ls-tree", "-r", "--full-tree", revision, "--", f"{RUNS}/{run_id}").splitlines()
    result: dict[str, tuple[str, str]] = {}
    for row in rows:
        meta, path = row.split("\t", 1)
        mode, kind, oid = meta.split()
        if kind != "blob" or mode not in {"100644", "100755"} or not path.startswith(prefix):
            raise RuntimeError(f"unexpected remote tree entry: {path}")
        result[path[len(prefix):]] = (oid, mode)
    return result


def _cat_blob(repo: Path, oid: str) -> bytes:
    proc = subprocess.run(["git", "-C", str(repo), "cat-file", "blob", oid], capture_output=True)
    if proc.returncode:
        raise RuntimeError(f"git cat-file failed: {proc.stderr.decode(errors='replace').strip()}")
    return proc.stdout


def verified(run: Path, repo: Path, *, remote_commit: str | None = None) -> str | None:
    """Verify exact remote path set and bytes, bundle restoration and live source."""
    try:
        run_id = run.name.rsplit("__", 1)[0] if re.fullmatch(r".+__\d+", run.name) else run.name
        archive_dir = repo / RUNS / run_id
        _contained(archive_dir, repo / RUNS)
        receipt = read_json(archive_dir / "ARCHIVE.json")
        if receipt.get("format_version") != 2:
            return "unknown or missing v2 ARCHIVE.json"
        inventory = _inventory_from_rows(receipt.get("source_inventory"))
        if not inventory:
            return "empty source inventory"
        run_bundle.verify_tree(run, inventory)
        if remote_commit is None:
            branch = git(repo, "rev-parse", "--abbrev-ref", "HEAD")
            remote_commit = git(repo, "rev-parse", "--verify", f"origin/{branch}^{{commit}}")
        if not re.fullmatch(r"[0-9a-f]{40}|[0-9a-f]{64}", remote_commit):
            return "remote verification requires an immutable commit ID"
        remote = _remote_files(repo, remote_commit, run_id)
        expected_bytes = _local_expected_files(archive_dir)
        if set(remote) != set(expected_bytes):
            return f"remote path set differs (expected {len(expected_bytes)}, got {len(remote)})"
        remote_bytes: dict[str, bytes] = {}
        for rel, data in expected_bytes.items():
            oid = remote[rel][0]
            actual = _cat_blob(repo, oid)
            if actual != data:
                return f"remote blob bytes differ: {rel}"
            remote_bytes[rel] = actual
        for rel, expected_hash in receipt.get("generated", {}).items():
            data = remote_bytes.get(rel)
            if data is None or sha_bytes(data) != expected_hash:
                return f"generated reading file missing or hash mismatch: {rel}"
        bundle_meta = receipt.get("bundle", {})
        bundle_data = remote_bytes.get(bundle_meta.get("path", ""))
        if bundle_data is None or len(bundle_data) != bundle_meta.get("size") or sha_bytes(bundle_data) != bundle_meta.get("sha256"):
            return "remote bundle missing or hash/size mismatch"
        with _contained_temp(run.parent, "remote-restore-") as temp:
            remote_bundle = temp / "evidence.tar.xz"
            remote_bundle.write_bytes(bundle_data)
            restored = temp / "restored"
            run_bundle.restore(remote_bundle, restored, inventory)
            run_bundle.verify_tree(restored, inventory)
            run_bundle.verify_tree(run, inventory)
        reading = receipt.get("reading_copies", {})
        if not isinstance(reading, dict) or any(not str(k).startswith("reading/") for k in reading):
            return "invalid reading-copy mappings"
        if set(k for k in expected_bytes if k.startswith("reading/")) != set(reading):
            return "reading-copy path set differs from manifest"
        for rel, row in reading.items():
            data = remote_bytes.get(rel)
            if data is None or len(data) != row["size"] or sha_bytes(data) != row["sha256"]:
                return f"reading copy differs: {rel}"
        return None
    except (OSError, ValueError, RuntimeError, KeyError, TypeError) as exc:
        return str(exc)


def _receipt_path(root: Path, run_id: str, inventory: dict[str, Any], remote_commit: str) -> Path:
    bundle_hash = sha_bytes(json.dumps(inventory, sort_keys=True).encode())
    return root / RECEIPTS / run_id / f"verified-{bundle_hash}-{remote_commit[:12]}.json"


def persist_receipt(root: Path, run: Path, repo: Path, remote_commit: str) -> Path:
    receipt = read_json(repo / RUNS / run.name / "ARCHIVE.json")
    inventory = _inventory_from_rows(receipt.get("source_inventory"))
    run_bundle.verify_tree(run, inventory)
    branch = git(repo, "rev-parse", "--abbrev-ref", "HEAD")
    data = {
        "schema_version": 1, "run_id": run.name, "status": "verified",
        "source_inventory": list(inventory.values()), "archive_sha256": receipt["bundle"]["sha256"],
        "remote": "origin", "branch": branch, "remote_commit": remote_commit,
        "verified_at_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "remote_path": f"{RUNS}/{run.name}", "human_confirmation": "pending",
    }
    path = _receipt_path(root, run.name, inventory, remote_commit)
    if path.parent.exists():
        _contained(path.parent, root)
    else:
        path.parent.mkdir(parents=True)
        _contained(path.parent, root)
    if path.exists():
        _contained(path.parent, root)
        st = path.lstat()
        if not stat.S_ISREG(st.st_mode) or getattr(st, "st_file_attributes", 0) & 0x400:
            raise RuntimeError(f"receipt path is not a plain file: {path}")
        old = read_json(path)
        for key in ("schema_version", "run_id", "status", "source_inventory", "archive_sha256", "remote", "branch", "remote_commit", "remote_path"):
            if old.get(key) != data.get(key):
                raise RuntimeError(f"conflicting existing receipt field {key}: {path}")
    else:
        _json_write(path, data, exclusive=True)
    return path


def clear(run: Path, root: Path, receipt_path: Path, inventory: dict[str, Any]) -> Path:
    _contained(run, root)
    persisted = read_json(receipt_path)
    expected = list(inventory.values())
    if persisted.get("status") != "verified" or persisted.get("source_inventory") != expected:
        raise RuntimeError("cannot quarantine without matching persisted external verification receipt")
    quarantine = root / QUARANTINE
    if quarantine.exists():
        _contained(quarantine, root)
    else:
        quarantine.mkdir()
    _contained(quarantine, root)
    run_bundle.verify_tree(run, inventory)
    dest = quarantine / f"{run.name}__{int(time.time())}"
    if dest.exists():
        raise RuntimeError(f"quarantine destination exists: {dest}")
    os.replace(run, dest)
    try:
        _contained(dest, quarantine)
        run_bundle.verify_tree(dest, inventory)
    except BaseException:
        # A late writer can race the atomic rename. Restore the source location
        # when possible; otherwise preserve the only copy under quarantine.
        if not run.exists() and dest.exists():
            os.replace(dest, run)
        raise
    return dest


@contextmanager
def _lifecycle_lock(root: Path, run_id: str):
    """Serialize archive workers for this run; source hashes still guard writers."""
    lock_dir = root / LOCKS
    if lock_dir.exists():
        _contained(lock_dir, root)
    else:
        lock_dir.mkdir()
    _contained(lock_dir, root)
    lock = lock_dir / f"{run_id}.lock"
    fd = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    try:
        os.write(fd, f"pid={os.getpid()}\nstarted_utc={time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())}\n".encode())
        os.fsync(fd)
        yield
    finally:
        os.close(fd)
        lock.unlink(missing_ok=True)


def _fresh_purge_commit(repo: Path, receipt: dict[str, Any], run_id: str) -> str:
    """Fetch the recorded branch into a unique ref; never rely on cached origin refs."""
    branch = receipt.get("branch")
    prior = receipt.get("remote_commit")
    if (receipt.get("remote") != "origin" or receipt.get("remote_path") != f"{RUNS}/{run_id}"
            or not isinstance(branch, str) or not branch
            or not isinstance(prior, str) or not re.fullmatch(r"[0-9a-f]{40}|[0-9a-f]{64}", prior)):
        raise RuntimeError("purge refused: invalid receipt destination scope")
    branch_ref = f"refs/heads/{branch}"
    git(repo, "check-ref-format", branch_ref)
    temporary_ref = f"refs/chamber-purge/{secrets.token_hex(16)}"
    try:
        # An explicit branch refspec fails when the remote branch was deleted,
        # unlike a generic fetch that can leave a stale origin/<branch> ref.
        git(repo, "fetch", "--no-tags", "--no-write-fetch-head", "origin", f"{branch_ref}:{temporary_ref}", timeout=60)
        commit = git(repo, "rev-parse", "--verify", f"{temporary_ref}^{{commit}}")
        git(repo, "merge-base", "--is-ancestor", prior, commit)
        return commit
    finally:
        git(repo, "update-ref", "-d", temporary_ref)


def purge(root: Path, grace_days: float, *, apply: bool = False, repo: Path | None = None) -> list[str]:
    """Separate, default-dry-run purge; requires verified receipt and remote bytes."""
    if grace_days < 7:
        raise ValueError("purge grace period must be at least 7 days")
    quarantine = root / QUARANTINE
    if not quarantine.exists():
        return []
    _contained(quarantine, root)
    results = []
    for old in sorted(quarantine.iterdir()):
        if not old.is_dir() or old.is_symlink() or not re.fullmatch(r".+__(\d+)", old.name):
            continue
        _contained(old, quarantine)
        if time.time() - int(old.name.rsplit("__", 1)[1]) < grace_days * 86400:
            continue
        run_id = old.name.rsplit("__", 1)[0]
        if repo is None:
            raise RuntimeError("purge requires repository for fresh destination verification")
        with _lifecycle_lock(root, run_id):
            receipts = list((root / RECEIPTS / run_id).glob("verified-*.json"))
            if not receipts:
                raise RuntimeError(f"purge refused without verified external receipt: {old}")
            receipt_path = max(receipts, key=lambda p: p.stat().st_mtime_ns)
            _contained(receipt_path.parent, root)
            receipt_stat = receipt_path.lstat()
            if not stat.S_ISREG(receipt_stat.st_mode) or getattr(receipt_stat, "st_file_attributes", 0) & 0x400:
                raise RuntimeError(f"purge refused non-regular receipt: {receipt_path}")
            receipt = read_json(receipt_path)
            inventory = _inventory_from_rows(receipt.get("source_inventory"))
            if receipt.get("status") != "verified" or not inventory:
                raise RuntimeError(f"purge refused with invalid receipt: {old}")
            archive_dir = repo / RUNS / run_id
            _contained(archive_dir, repo / RUNS)
            archive_meta = read_json(archive_dir / "ARCHIVE.json")
            if receipt.get("run_id") != run_id or receipt.get("archive_sha256") != (archive_meta.get("bundle") or {}).get("sha256"):
                raise RuntimeError(f"purge refused because receipt scope no longer matches destination: {old}")
            run_bundle.verify_tree(old, inventory)
            remote_commit = _fresh_purge_commit(repo, receipt, run_id)
            if verified(old, repo, remote_commit=remote_commit):
                raise RuntimeError(f"purge refused: remote destination verification failed for {old}")
            results.append(old.name)
            if apply:
                _contained(old, quarantine)
                run_bundle.verify_tree(old, inventory)
                tombstone = quarantine / f".purging-{run_id}-{int(time.time())}"
                if tombstone.exists():
                    raise RuntimeError(f"purge staging destination exists: {tombstone}")
                os.replace(old, tombstone)
                try:
                    _contained(tombstone, quarantine)
                    run_bundle.verify_tree(tombstone, inventory)
                    shutil.rmtree(tombstone)
                except BaseException:
                    if tombstone.exists() and not old.exists():
                        os.replace(tombstone, old)
                    raise
    return results


def sweep(root: Path, repo: Path, apply: bool, grace_days: float, min_age_min: float, glob: str) -> int:
    _contained(root, root.parent)
    if not repo.is_dir() or not (repo / ".git").exists():
        raise RuntimeError(f"repo must be an existing git worktree: {repo}")
    report: list[str] = []
    ready: list[Path] = []
    for run in sorted(p for p in root.glob(glob) if p.is_dir()):
        _contained(run, root)
        reason = eligible(run, min_age_min)
        if reason:
            report.append(f"skip   {run.name}: {reason}")
        else:
            ready.append(run)
            report.append(f"ready  {run.name}")
    if not apply:
        print("\n".join(report) or "no runs found")
        print("dry-run: nothing changed; pass --apply to archive, publish, verify and quarantine")
        return 0
    failures = False
    for run in ready:
        with _lifecycle_lock(root, run.name):
            inventory = run_bundle.inventory_tree(run)
            archived = archive(run, repo)
            remote_commit = publish(repo, run.name)
            issue = verified(run, repo)
            if issue:
                report.append(f"KEEP   {run.name}: {issue}")
                failures = True
                continue
            receipt_path = persist_receipt(root, run, repo, remote_commit)
            # Recheck after the external receipt is durable, immediately before move.
            current = run_bundle.inventory_tree(run)
            if current != inventory:
                report.append(f"KEEP   {run.name}: source changed after external receipt; {receipt_path}")
                failures = True
                continue
            dest = clear(run, root, receipt_path, inventory)
            report.append(f"moved  {run.name} -> {dest.relative_to(root)} (archive {'created' if archived else 'reused'})")
    print("\n".join(report) or "no runs found")
    return 1 if ready and failures else 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Safely archive finished chamber runs (dry-run by default).")
    parser.add_argument("--root", default=".chamber-runtime")
    parser.add_argument("--repo", default=None, help="git worktree for verification; defaults to this repository")
    parser.add_argument("--glob", default="ask-*")
    parser.add_argument("--apply", action="store_true")
    parser.add_argument("--purge", action="store_true", help="separate guarded quarantine purge action")
    parser.add_argument("--grace-days", type=float, default=7)
    parser.add_argument("--min-age-min", type=float, default=30)
    args = parser.parse_args(argv)
    try:
        root = Path(args.root)
        root = Path(os.path.abspath(REPO_ROOT / root)) if not root.is_absolute() else Path(os.path.abspath(root))
        run_bundle._check_parent_chain(root)
        repo = Path(os.path.abspath(args.repo)) if args.repo else REPO_ROOT
        run_bundle._check_parent_chain(repo)
        if args.purge:
            gone = purge(root, args.grace_days, apply=args.apply, repo=repo)
            print(("purged " if args.apply else "eligible ") + (", ".join(gone) if gone else "none"))
            return 0
        return sweep(root, repo, args.apply, args.grace_days, args.min_age_min, args.glob)
    except (OSError, ValueError, RuntimeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
