"""Filing destination status report for process/ filing receipts.

Scans ``process/`` for filing receipt JSON (``*receipt*.json``) and prints one
row per receipt with the three tracked destinations from the project workflow:
Notion read-back, GitBook repository publication and live GitBook rendering.
Receipt formats vary across project history (camelCase, snake_case, flat
boolean flags, exact-part archives and free-text status), so each destination
is resolved through several known shapes and reported as ``unknown`` when no
recognized evidence exists. This module only reads existing files; it opens no
transport, constructs no adapter and claims no live verification.

Usage: ``python -m scripts.filing_status [--process-dir PATH]``
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]

COL_RECORD = 52
COL_STATUS = 26

BUCKET_OK = "ok"
BUCKET_PENDING = "pending"
BUCKET_UNKNOWN = "unknown"


def _bucket(status: str | None) -> str:
    """Classify a free-text status. Negative evidence wins over positive."""
    if status is None:
        return BUCKET_UNKNOWN
    s = status.lower()
    if any(w in s for w in ("unverified", "pending", "unavailable", "blocked", "failed")):
        return BUCKET_PENDING
    if any(w in s for w in ("verified", "published", "success", "read-back", "exact")):
        return BUCKET_OK
    return BUCKET_UNKNOWN


def _bool_status(value: object, label: str) -> str | None:
    if value is True:
        return f"verified ({label})"
    if value is False:
        return f"pending ({label} false)"
    return None


def _first_status(data: dict, keys: tuple[str, ...]) -> str | None:
    """Return the ``status`` string of the first dict found under ``keys``."""
    for key in keys:
        node = data.get(key)
        if isinstance(node, dict) and isinstance(node.get("status"), str):
            return node["status"]
        if isinstance(node, str) and node:
            return node
    return None


def _notion_status(data: dict) -> str | None:
    status = _first_status(data, ("notion",))
    if status:
        return status
    for key in ("notionReadback", "notionReadbackVerified", "notionExactVerified"):
        if key in data:
            value = data[key]
            if isinstance(value, str):
                return value
            found = _bool_status(value, key)
            if found:
                return found
    for key in ("page_readback", "readback"):
        found = _bool_status(data.get(key), key)
        if found:
            return found
    parts = data.get("parts")
    if isinstance(parts, list) and parts:
        if all(isinstance(p, dict) and p.get("exactReadback") is True for p in parts):
            return f"verified ({len(parts)} exact parts)"
        if any(isinstance(p, dict) and p.get("readback") is True for p in parts):
            return "verified (parts)"
    if isinstance(data.get("notionRecord"), str) or (
        isinstance(data.get("record"), str) and "-" in str(data.get("record"))
    ):
        return "archived (read-back not recorded)"
    return None


def _repository_status(data: dict) -> str | None:
    status = _first_status(data, ("repository", "gitbook_repository", "repository_publication"))
    if status:
        return status
    found = _bool_status(data.get("repositoryPublished"), "repositoryPublished")
    if found:
        return found
    publication = data.get("publication")
    if isinstance(publication, str) and publication:
        return f"published ({publication[:8]})"
    top = data.get("status")
    if isinstance(top, str) and "publication" in top.lower():
        return top
    return None


def _live_gitbook_status(data: dict) -> str | None:
    return _first_status(data, ("liveGitBook", "live_gitbook", "gitbook_live"))


def _record_name(path: Path, data: dict) -> str:
    for key in ("record_id", "stable_id", "case"):
        value = data.get(key)
        if isinstance(value, str) and value:
            return value
    return path.stem


def _clip(text: str, width: int) -> str:
    if len(text) <= width:
        return text.ljust(width)
    return text[: width - 1] + "…"


def collect(process_dir: Path) -> list[dict]:
    """Read every receipt under ``process_dir`` and return status rows."""
    rows = []
    for path in sorted(process_dir.rglob("*receipt*.json")):
        rel = path.relative_to(REPO_ROOT) if path.is_relative_to(REPO_ROOT) else path
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
            rows.append({
                "record": path.stem,
                "path": str(rel),
                "malformed": str(exc),
                "notion": None,
                "repository": None,
                "live": None,
            })
            continue
        if not isinstance(data, dict):
            rows.append({
                "record": path.stem,
                "path": str(rel),
                "malformed": "top-level JSON is not an object",
                "notion": None,
                "repository": None,
                "live": None,
            })
            continue
        rows.append({
            "record": _record_name(path, data),
            "path": str(rel),
            "malformed": None,
            "notion": _notion_status(data),
            "repository": _repository_status(data),
            "live": _live_gitbook_status(data),
        })
    return rows


def report(rows: list[dict]) -> str:
    header = (
        _clip("RECORD", COL_RECORD)
        + _clip("NOTION READ-BACK", COL_STATUS)
        + _clip("REPOSITORY PUBLICATION", COL_STATUS)
        + _clip("LIVE GITBOOK", COL_STATUS)
        + "RECEIPT"
    )
    lines = [header, "-" * len(header)]
    for row in rows:
        if row["malformed"] is not None:
            lines.append(
                _clip(row["record"], COL_RECORD)
                + _clip("malformed", COL_STATUS)
                + _clip("malformed", COL_STATUS)
                + _clip("malformed", COL_STATUS)
                + f"{row['path']} ({row['malformed']})"
            )
            continue
        lines.append(
            _clip(row["record"], COL_RECORD)
            + _clip(row["notion"] or "unknown", COL_STATUS)
            + _clip(row["repository"] or "unknown", COL_STATUS)
            + _clip(row["live"] or "unknown", COL_STATUS)
            + row["path"]
        )

    lines.append("")
    lines.append("Summary of pending or unknown destinations:")
    pending_total = 0
    for row in rows:
        gaps = [
            label
            for label, value in (
                ("Notion read-back", row["notion"]),
                ("GitBook repository publication", row["repository"]),
                ("live GitBook rendering", row["live"]),
            )
            if row["malformed"] is not None or _bucket(value) != BUCKET_OK
        ]
        if not gaps:
            continue
        pending_total += 1
        if row["malformed"] is not None:
            lines.append(f"- {row['record']} ({row['path']}): receipt unreadable ({row['malformed']})")
        else:
            lines.append(f"- {row['record']} ({row['path']}): {', '.join(gaps)}")
    lines.append("")
    lines.append(
        f"{len(rows)} receipt(s) scanned; {pending_total} record(s) with a pending, "
        f"unknown or unreadable destination."
    )
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--process-dir",
        type=Path,
        default=REPO_ROOT / "process",
        help="directory to scan (default: <repo>/process)",
    )
    args = parser.parse_args(argv)
    process_dir = args.process_dir.resolve()
    if not process_dir.is_dir():
        parser.error(f"process directory not found: {process_dir}")
    print(report(collect(process_dir)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
