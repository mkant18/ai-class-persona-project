"""Report stale .chamber-runtime stores; --apply moves them to _quarantine, never deletes.

Dry-run (default) scans the runtime root, classifies each top-level store by
observed naming patterns, and reports which stores are NOT the most recent
completed receipt of their kind. --apply MOVES those older stores into
<root>/_quarantine/. Stores modified within the last 7 days, names that do
not match a known store family, and _quarantine itself are never touched.

Classification is deliberately conservative: a directory is only classified
when its name reduces (after stripping trailing date, version, or hex-id
tokens) to a known store stem observed or anticipated for this project
(isolation, gateway, synthetic, agents, agent, doctor-verify,
offline-agent-export, agent-build, luna). Everything else is reported as
unclassified and left alone.

Usage:
    python -m scripts.runtime_retention [--root .chamber-runtime] [--apply] [--days 7]
"""

from __future__ import annotations

import argparse
import os
from pathlib import Path
import re
import shutil
import sys
import time

VERSION = "1.0.0"

PROTECT_DAYS = 7
QUARANTINE_DIR = "_quarantine"

# Store families this runtime produces. A directory only becomes eligible
# when its name, after stripping date/version/hex suffixes, equals one of
# these stems exactly. Unknown stems (codex-*, merge-*, check-next, ...)
# are never classified and never moved.
KNOWN_STEMS = (
    "isolation",
    "gateway",
    "synthetic",
    "agents",
    "agent",
    "agent-build",
    "doctor-verify",
    "offline-agent-export",
    "luna",
)

_SUFFIX_PATTERNS = (
    re.compile(r"-\d{8}$"),          # -20261117
    re.compile(r"-\d{4}-\d{2}-\d{2}$"),  # -2026-11-17
    re.compile(r"-v\d+$", re.IGNORECASE),  # -v02
    re.compile(r"-[0-9a-f]{8,64}$", re.IGNORECASE),  # -8b2681481c4d5e4e
)


def dir_size(path):
    """Total file bytes under path (du-style, blocks not counted)."""
    total = 0
    for dirpath, _dirnames, filenames in os.walk(path):
        for name in filenames:
            full = os.path.join(dirpath, name)
            try:
                total += os.path.getsize(full)
            except OSError:
                pass
    return total


def human_size(n):
    for unit in ("B", "KB", "MB", "GB"):
        if n < 1024 or unit == "GB":
            if unit == "B":
                return f"{n} {unit}"
            return f"{n:.1f} {unit}"
        n /= 1024
    return f"{n:.1f} GB"


def classify(name):
    """Map a store name to its kind, or None when the name is not classifiable."""
    stem = name
    for _ in range(4):
        for pattern in _SUFFIX_PATTERNS:
            stripped = pattern.sub("", stem)
            if stripped != stem:
                stem = stripped
                break
        else:
            break
    if stem in KNOWN_STEMS and stem != name:
        return stem
    return None


def scan(root):
    """Inventory top-level directories under root."""
    stores = []
    for entry in sorted(os.listdir(root)):
        full = os.path.join(root, entry)
        if not os.path.isdir(full) or entry == QUARANTINE_DIR:
            continue
        try:
            mtime = os.path.getmtime(full)
        except OSError:
            continue
        stores.append(
            {
                "name": entry,
                "path": full,
                "size": dir_size(full),
                "mtime": mtime,
                "kind": classify(entry),
            }
        )
    return stores


def build_plan(stores, protect_seconds):
    """Group classified stores by kind; older members become candidates."""
    by_kind = {}
    for store in stores:
        if store["kind"] is None:
            continue
        by_kind.setdefault(store["kind"], []).append(store)
    plan = []
    for kind, members in sorted(by_kind.items()):
        members.sort(key=lambda s: s["mtime"])
        keep = members[-1]
        for older in members[:-1]:
            protected = (time.time() - older["mtime"]) < protect_seconds
            plan.append({"store": older, "kind": kind, "keep": keep, "protected": protected})
    return plan


def apply_plan(root, plan):
    """Move quarantine candidates into <root>/_quarantine (move only)."""
    dest_root = os.path.join(root, QUARANTINE_DIR)
    os.makedirs(dest_root, exist_ok=True)
    moved = []
    for item in plan:
        store = item["store"]
        dest = os.path.join(dest_root, store["name"])
        if os.path.exists(dest):
            dest = os.path.join(dest_root, f"{store['name']}-{int(time.time())}")
        shutil.move(store["path"], dest)
        moved.append((store["name"], dest))
    return moved


def main(argv=None):
    parser = argparse.ArgumentParser(description="Report/quarantine stale runtime stores (move only).")
    parser.add_argument("--root", default=".chamber-runtime", help="runtime root to scan")
    parser.add_argument("--apply", action="store_true", help="move candidates into <root>/_quarantine (default: dry-run)")
    parser.add_argument("--days", type=int, default=PROTECT_DAYS, help="never move stores modified within this many days")
    args = parser.parse_args(argv)

    root = args.root
    if not os.path.isdir(root):
        print(f"error: runtime root not found: {root}", file=sys.stderr)
        return 2

    stores = scan(root)
    protect_seconds = args.days * 86400
    plan = build_plan(stores, protect_seconds)
    candidates = [item for item in plan if not item["protected"]]

    mode = "APPLY" if args.apply else "DRY-RUN"
    classified = sum(1 for s in stores if s["kind"] is not None)
    total = sum(s["size"] for s in stores)
    print(f"runtime retention scan ({mode})  v{VERSION}")
    print(f"root: {root}")
    print(
        f"stores: {len(stores)} total, {classified} classified, "
        f"{len(stores) - classified} unclassified, {human_size(total)}"
    )
    print(f"protection: stores modified within {args.days} days are never moved")
    print()

    print("inventory:")
    for store in stores:
        kind = store["kind"] or "unclassified"
        modified = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(store["mtime"]))
        print(f"  {store['name']:<46} {human_size(store['size']):>10}  {modified}  {kind}")
    print()

    print("quarantine plan:")
    if not plan:
        print("  no store shares its kind with another store; nothing to quarantine")
    for item in plan:
        store = item["store"]
        keep = item["keep"]
        status = "PROTECTED (modified within window)" if item["protected"] else "QUARANTINE"
        print(
            f"  kind '{item['kind']}': keep {keep['name']} "
            f"({time.strftime('%Y-%m-%d %H:%M', time.localtime(keep['mtime']))})"
        )
        print(f"    -> {store['name']} ({human_size(store['size'])}) : {status}")
    print()
    print(f"summary: {len(plan)} older receipt(s), {len(candidates)} quarantine candidate(s)")

    if args.apply:
        actionable = [item for item in plan if not item["protected"]]
        if not actionable:
            print("apply: nothing eligible to move")
            return 0
        moved = apply_plan(root, actionable)
        for name, dest in moved:
            print(f"moved: {name} -> {dest}")
        print(f"apply: moved {len(moved)} store(s) into {os.path.join(root, QUARANTINE_DIR)}")
    else:
        if candidates:
            print("dry-run: re-run with --apply to move the candidate(s) into _quarantine")
        else:
            print("dry-run: no candidates eligible (all protected, unclassified, or single of kind)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
