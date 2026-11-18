"""Content-scoped run filing attestations; not a live verifier or isolation boundary.

append_receipt exclusively creates attempts; collect_receipts validates declarations
against current local bytes. Evidence remains an attestation, not an online check.
"""
from __future__ import annotations

from datetime import date, datetime
import hashlib
import json
import os
from pathlib import Path
import re
import stat
import tempfile

SCHEMA = "run-filing-receipt-v1"
DESTINATIONS = {"notion_readback", "github_repository", "live_gitbook_rendering"}
STATUSES = {"pending", "attempted", "verified", "failed", "unavailable"}
HASH = re.compile(r"[0-9a-f]{64}")
ID = re.compile(r"[a-zA-Z0-9][a-zA-Z0-9._-]{0,127}")


def scoped_path(repo: Path, relative: str) -> Path:
    if not isinstance(relative, str) or not relative or "\\" in relative or ":" in relative:
        raise ValueError("invalid relative path")
    if relative.startswith("/") or any(p in {"", ".", ".."} for p in relative.split("/")):
        raise ValueError("unsafe relative path")
    target = repo.absolute()
    for part in relative.split("/"):
        target /= part
        if target.exists() or target.is_symlink():
            info = target.lstat()
            if stat.S_ISLNK(info.st_mode) or getattr(info, "st_file_attributes", 0) & 0x400:
                raise ValueError("link/reparse path refused")
    return target


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate receipt key: {key}")
        result[key] = value
    return result


def utc(value) -> bool:
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
        return parsed.utcoffset() is not None and parsed.utcoffset().total_seconds() == 0
    except (TypeError, ValueError, AttributeError):
        return False


def confirmation_date(value) -> bool:
    if isinstance(value, str) and re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
        try:
            date.fromisoformat(value)
            return True
        except ValueError:
            return False
    return utc(value)


def validate_receipt(data: dict, repo: Path) -> list[str]:
    if not isinstance(data, dict):
        return ["receipt is not an object"]
    issues = []
    if data.get("schema_version") != SCHEMA:
        issues.append("unknown receipt schema")
    for key in ("run_id", "edition_id", "attempt_id"):
        if not isinstance(data.get(key), str) or not ID.fullmatch(data[key]):
            issues.append(f"invalid {key}")
    if not isinstance(data.get("destination"), str) or data["destination"] not in DESTINATIONS or not isinstance(data.get("status"), str) or data["status"] not in STATUSES:
        issues.append("unknown destination/status")
    if not utc(data.get("checked_at_utc")):
        issues.append("missing/invalid UTC check time")
    if not isinstance(data.get("checked_by"), str) or not data["checked_by"].strip():
        issues.append("missing check actor")
    if not isinstance(data.get("supersedes"), list) or any(not isinstance(x, str) or not ID.fullmatch(x) for x in data.get("supersedes", [])):
        issues.append("invalid supersedes attempt IDs")
    for key in ("record_sha256", "archive_sha256"):
        if not isinstance(data.get(key), str) or not HASH.fullmatch(data[key]):
            issues.append(f"invalid {key}")
    try:
        record = scoped_path(repo, data.get("record_path"))
        if not data["record_path"].startswith("process/") or digest(record) != data.get("record_sha256"):
            issues.append("record missing/stale hash")
        archive = scoped_path(repo, f"process/runs/{data.get('run_id')}/ARCHIVE.json")
        if digest(archive) != data.get("archive_sha256"):
            issues.append("archive stale hash")
    except (OSError, ValueError, TypeError):
        issues.append("record/archive unavailable or unsafe")
    evidence = data.get("evidence")
    if not isinstance(evidence, dict):
        issues.append("missing structured evidence")
        evidence = {}
    if data.get("status") != "verified":
        return issues
    confirmation = data.get("human_confirmation")
    if not isinstance(confirmation, dict) or any(not isinstance(confirmation.get(k), str) or not confirmation[k].strip() for k in ("confirmed_by", "confirmed_on", "authorization")):
        issues.append("missing human run-filing confirmation")
    elif not confirmation_date(confirmation["confirmed_on"]):
        issues.append("invalid human confirmation date")
    elif confirmation["confirmed_by"] != "Michael":
        issues.append("unauthorized run-filing confirmer")
    destination = data.get("destination")
    if not isinstance(destination, str):
        return issues
    for key in {
        "notion_readback": ("content_readback", "artifact_readback"),
        "github_repository": ("fetched", "blob_bytes_match", "manifest_coverage"),
        "live_gitbook_rendering": ("record_readback", "navigation_readback", "content_links_match"),
    }.get(destination, ()):
        if evidence.get(key) is not True:
            issues.append(f"missing evidence: {key}")
    if destination in {"notion_readback", "live_gitbook_rendering"} and (not isinstance(evidence.get("url"), str) or not evidence["url"].startswith("https://")):
        issues.append("missing destination HTTPS URL")
    if destination == "github_repository":
        if not isinstance(evidence.get("commit"), str) or not re.fullmatch(r"[0-9a-f]{40,64}", evidence["commit"]):
            issues.append("missing fetched commit")
        if not isinstance(evidence.get("branch"), str) or not evidence["branch"].startswith("origin/"):
            issues.append("missing fetched branch")
    artifacts = evidence.get("artifacts")
    if not isinstance(artifacts, dict) or not artifacts:
        issues.append("missing exact artifact manifest")
    else:
        required_paths = {str(data.get("record_path")), f"process/runs/{data.get('run_id')}/ARCHIVE.json"}
        try:
            edition = scoped_path(repo, f"process/run-editions/{data.get('run_id')}/{data.get('edition_id')}")
            edition_files = [p for p in edition.rglob("*") if p.is_file()]
            if not edition_files or not (edition / "edition-manifest.json").is_file():
                issues.append("edition unavailable or unrecognized")
            required_paths.update(p.relative_to(repo.absolute()).as_posix() for p in edition_files)
        except (OSError, ValueError, TypeError):
            issues.append("edition unsafe/unavailable")
        if not required_paths.issubset(artifacts):
            issues.append("artifact manifest does not cover record/archive/edition")
        for rel, expected in artifacts.items():
            try:
                if not isinstance(expected, str) or not HASH.fullmatch(expected) or digest(scoped_path(repo, rel)) != expected:
                    issues.append(f"artifact missing/stale: {rel}")
            except (OSError, ValueError, TypeError):
                issues.append(f"artifact unsafe/unavailable: {rel}")
    return issues


def collect_receipts(repo: Path, run_id: str, edition_id: str | None = None) -> list[dict]:
    repo = repo.absolute()
    if not isinstance(run_id, str) or not ID.fullmatch(run_id):
        raise ValueError("invalid run ID")
    folder = scoped_path(repo, f"process/run-receipts/{run_id}")
    rows = []
    for path in sorted(folder.glob("*-receipt.json")):
        try:
            scoped_path(repo, path.relative_to(repo).as_posix())
            data = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=_unique_object)
            issues = validate_receipt(data, repo)
            if not isinstance(data, dict):
                data = {}
            if data.get("run_id") != run_id or (edition_id is not None and data.get("edition_id") != edition_id):
                issues.append("receipt scope mismatch")
        except (OSError, ValueError, TypeError) as exc:
            data, issues = {}, [str(exc)]
        rows.append(dict(path=path.as_posix(), data=data, issues=issues, status="pending" if issues else data["status"]))
    by_id = {}
    for row in rows:
        attempt = row["data"].get("attempt_id")
        by_id.setdefault(attempt if isinstance(attempt, str) else None, []).append(row)
    for row in rows:
        data = row["data"]
        attempt = data.get("attempt_id")
        if len(by_id.get(attempt if isinstance(attempt, str) else None, [])) > 1:
            row["issues"].append("duplicate attempt ID")
        for predecessor in data.get("supersedes", []) if isinstance(data.get("supersedes"), list) else []:
            previous = by_id.get(predecessor, []) if isinstance(predecessor, str) else []
            if len(previous) != 1 or previous[0] is row:
                row["issues"].append("unknown/ambiguous superseded attempt")
            elif (previous[0]["data"].get("destination") != data.get("destination") or previous[0]["data"].get("edition_id") != data.get("edition_id")):
                row["issues"].append("supersedes crosses scope")
            elif not utc(previous[0]["data"].get("checked_at_utc")) or not utc(data.get("checked_at_utc")) or datetime.fromisoformat(previous[0]["data"]["checked_at_utc"].replace("Z", "+00:00")) >= datetime.fromisoformat(data["checked_at_utc"].replace("Z", "+00:00")):
                row["issues"].append("supersession must name an earlier attempt")
            elif not row["issues"]:
                previous[0]["issues"].append("superseded attempt; history retained")
    active = [r for r in rows if not r["issues"]]
    for row in active:
        if sum(r["data"].get("destination") == row["data"].get("destination") and r["data"].get("edition_id") == row["data"].get("edition_id") for r in active) > 1:
            row["issues"].append("conflicting/ambiguous active attempts")
    for row in rows:
        if row["issues"]:
            row["status"] = "pending"
    return rows


def append_receipt(repo: Path, data: dict) -> Path:
    issues = validate_receipt(data, repo)
    if issues:
        raise ValueError("; ".join(issues))
    folder = scoped_path(repo, f"process/run-receipts/{data['run_id']}")
    folder.mkdir(parents=True, exist_ok=True)
    if any(row["data"].get("attempt_id") == data["attempt_id"] for row in collect_receipts(repo, data["run_id"])):
        raise ValueError("attempt ID already exists")
    path = folder / f"{data['attempt_id']}-receipt.json"
    # A complete fsynced temporary inode is linked exclusively at its final name.
    # Linking an existing destination fails; no reader can observe a partial JSON.
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", newline="\n", dir=folder, prefix=".receipt-", suffix=".pending", delete=False) as handle:
            temporary = Path(handle.name)
            handle.write(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
            handle.flush()
            os.fsync(handle.fileno())
        os.link(temporary, path)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)
    return path
