"""Create a new process/ record from the standard template."""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

NOTION_PARENT = "https://app.notion.com/p/3f9550ccf4a7813a8e4dc51ccc582f48"
TEMPLATE = Path(__file__).resolve().parents[1] / "templates/process-document.md"


def repo_root() -> Path:
    return Path(__file__).resolve().parents[1]


def git_head(root: Path) -> str:
    completed = subprocess.run(
        ["git", "rev-parse", "HEAD"],
        cwd=root,
        capture_output=True,
        text=True,
        check=False,
    )
    return (completed.stdout or "").strip() or "unknown"


def validate_stable_id(stable_id: str) -> None:
    if not re.fullmatch(r"(setup|revision|verification|rehearsal|round\d+)-[\w-]+", stable_id):
        if not re.fullmatch(r"round\d{2}", stable_id):
            raise ValueError(
                "Stable ID should look like setup-YYYY-MM-DD-slug, revision-..., verification-..., or roundNN"
            )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stable_id", help="e.g. setup-2026-10-19-cross-platform-operator")
    parser.add_argument("title", help="Descriptive title for the record")
    parser.add_argument("--kind", default="setup", help="setup / revision / verification / decision")
    args = parser.parse_args()
    validate_stable_id(args.stable_id)
    root = repo_root()
    path = root / "process" / f"{args.stable_id}.md"
    if path.exists():
        print(f"Refusing to overwrite existing record: {path}", file=sys.stderr)
        raise SystemExit(1)
    now = datetime.now(ZoneInfo("America/New_York")).strftime("%Y-%m-%d %H:%M %Z")
    body = TEMPLATE.read_text(encoding="utf-8")
    body = body.replace("[Stable record ID] — [Title]", f"{args.stable_id} — {args.title}")
    body = body.replace("Date and timezone:", f"Date and timezone: {now}")
    body = body.replace("Kind: setup / revision / source intake / verification / decision", f"Kind: {args.kind}")
    body = body.replace("Repository and base commit:", f"Repository and base commit: {git_head(root)}")
    body = body.replace(
        "GitBook record path (process/<stable-record-id>.md):",
        f"GitBook record path (process/{args.stable_id}.md):",
    )
    path.write_text(body, encoding="utf-8", newline="\n")
    print(path)
    print(f"Notion parent: {NOTION_PARENT}")
    print("Next: fill exact artifacts, add link in process/SUMMARY.md if required, publish via Git Sync, verify Notion + live GitBook.")


if __name__ == "__main__":
    main()
