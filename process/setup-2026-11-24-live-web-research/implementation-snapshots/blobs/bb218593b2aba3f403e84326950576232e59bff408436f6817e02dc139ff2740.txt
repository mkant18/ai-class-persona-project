"""Report stale .chamber-runtime stores; --apply moves them to _quarantine, never deletes.

Dry-run (default) scans the runtime root, classifies each top-level store by
observed naming patterns, and reports which stores are NOT the most recent
completed receipt of their kind. --apply MOVES those older stores into
<root>/_quarantine/. Any descendant activity within the last 7 days protects
the store. Unknown completion, active ownership, unsafe paths and unrecognized
store names are retained. This is a trusted-coordinator maintenance operation,
not protection against arbitrary writers that ignore the runtime's locks.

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
from contextlib import contextmanager, ExitStack
import json
import os
from pathlib import Path
import re
import secrets
import stat
import sys
import time

VERSION = "1.1.0"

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


def _plain_directory(path):
    """Reject link/reparse ancestors before reading or moving a store."""
    for part in reversed((path, *path.parents)):
        info = part.lstat()
        if not stat.S_ISDIR(info.st_mode) or getattr(info, "st_file_attributes", 0) & 0x400:
            raise ValueError(f"Unsafe runtime directory: {part}")


def _settled(path):
    """Recognize terminal writer outputs; a store name alone proves nothing."""
    for name in ("status.json", "result.json", "verification.json", "isolation.json", "receipt.json"):
        marker = path / name
        if not marker.exists():
            continue
        try:
            value = json.loads(marker.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            return False
        if not isinstance(value, dict):
            return False
        if name == "status.json":
            return value.get("state") in {"complete", "failed", "error", "deadlocked"}
        if name == "result.json":
            return value.get("phase") in {"closed", "deadlocked"}
        if name == "verification.json":
            if classify(path.name) == "isolation":
                return (value.get("status") == "passed"
                        and isinstance(value.get("image_id"), str) and bool(value["image_id"])
                        and isinstance(value.get("receipts"), list))
            return value.get("protocol") == "passed" and value.get("recovery") == "passed"
        return value.get("status") in {"complete", "passed", "failed"}
    return False


def _inspect(path):
    _plain_directory(path)
    entries, locks, size, newest = [], [], 0, 0
    pending = [path]
    while pending:
        current = pending.pop()
        info = current.lstat()
        if stat.S_ISLNK(info.st_mode) or getattr(info, "st_file_attributes", 0) & 0x400:
            raise ValueError(f"Unsafe runtime entry: {current}")
        entries.append((str(current.relative_to(path)), info.st_dev, info.st_ino, info.st_size, info.st_mtime_ns))
        newest = max(newest, info.st_mtime)
        if stat.S_ISDIR(info.st_mode):
            pending.extend(sorted(current.iterdir()))
        elif stat.S_ISREG(info.st_mode):
            size += info.st_size
            if current.suffix == ".lock":
                locks.append(current)
        else:
            raise ValueError(f"Non-regular runtime entry: {current}")
    return dict(name=path.name, path=str(path), size=size, mtime=newest,
                kind=classify(path.name), settled=_settled(path),
                signature=sorted(entries), locks=sorted(locks))


@contextmanager
def _idle_owners(paths):
    """Hold external lifecycle locks while probing existing internal owners."""
    from scripts.runtime_ownership import acquire_lifecycle
    with ExitStack() as lifecycle, ExitStack() as internal:
        for path in paths:
            if path.name not in {"runtime.lock", "supervisor.lock", "support-state.lock"}:
                raise OSError(f"Unrecognized ownership marker: {path}")
            lifecycle.enter_context(acquire_lifecycle(path))
        for path in paths:
            handle = internal.enter_context(path.open("r+b"))
            if os.name == "nt":
                import msvcrt
                msvcrt.locking(handle.fileno(), msvcrt.LK_NBLCK, 1)
            else:
                import fcntl
                fcntl.flock(handle.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
        yield internal.close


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
    root = Path(root).absolute()
    _plain_directory(root)
    stores = []
    for full in sorted(root.iterdir()):
        if full.name in {QUARANTINE_DIR, "_ownership"}:
            continue
        if full.is_symlink() or getattr(full.lstat(), "st_file_attributes", 0) & 0x400:
            raise ValueError(f"Unsafe runtime entry: {full}")
        if not full.is_dir():
            continue
        store = _inspect(full)
        try:
            with _idle_owners(store["locks"]):
                pass
        except OSError:
            store["settled"] = False
        stores.append(store)
    return stores


def build_plan(stores, protect_seconds):
    """Group classified stores by kind; older members become candidates."""
    by_kind = {}
    for store in stores:
        if store["kind"] is None or not store["settled"]:
            continue
        by_kind.setdefault(store["kind"], []).append(store)
    plan = []
    for kind, members in sorted(by_kind.items()):
        members.sort(key=lambda s: s["mtime"])
        keep = members[-1]
        for older in members[:-1]:
            protected = (time.time() - older["mtime"]) < protect_seconds
            plan.append({"store": older, "kind": kind, "keep": keep, "protected": protected,
                         "protect_seconds": protect_seconds})
    return plan


def apply_plan(root, plan, *, retained=None, writers_stopped=False):
    """Move candidates only; Windows lock-bearing moves require quiescence.

    writers_stopped acknowledges that legacy/different-installation writers
    have been stopped and no new store owners will be started during retention.
    Existing current-version owners are additionally excluded by lifecycle locks.
    """
    root = Path(root).absolute()
    _plain_directory(root)
    dest_root = root / QUARANTINE_DIR
    if not dest_root.exists():
        dest_root.mkdir()
    _plain_directory(dest_root)
    moved = []
    if retained is None:
        retained = []
    for item in plan:
        store = item["store"]
        source = Path(store["path"]).absolute()
        if source.parent != root or source.name != store["name"] or not classify(source.name):
            raise ValueError("Retention plan escaped its runtime root")
        if item["protected"]:
            retained.append((source.name, "modified within protection window"))
            continue
        keeper = Path(item["keep"]["path"]).absolute()
        if keeper.parent != root or keeper == source:
            raise ValueError("Retention keeper escaped its runtime root")
        try:
            kept = _inspect(keeper)
        except FileNotFoundError:
            retained.append((source.name, "keeper no longer exists"))
            continue
        if not kept["settled"] or kept["signature"] != item["keep"]["signature"]:
            retained.append((source.name, "keeper changed or completion unconfirmed"))
            continue
        current = _inspect(source)
        if current["signature"] != store["signature"] or not current["settled"]:
            retained.append((source.name, "source changed or completion unconfirmed"))
            continue
        if os.name == "nt" and current["locks"] and not writers_stopped:
            retained.append((source.name, "Windows ownership files require --writers-stopped; stop all writers first"))
            continue
        try:
            with _idle_owners(current["locks"]) as release_internal:
                latest = _inspect(source)
                if (latest["signature"] != current["signature"] or not latest["settled"]
                        or time.time() - latest["mtime"] < item["protect_seconds"]):
                    retained.append((source.name, "source changed or recently active"))
                    continue
                _plain_directory(dest_root)
                dest = dest_root / source.name
                if dest.exists() or dest.is_symlink():
                    dest = dest_root / f"{source.name}-{secrets.token_hex(16)}"
                if dest.exists() or dest.is_symlink():
                    raise FileExistsError(f"Quarantine destination exists: {dest}")
                if os.name == "nt":
                    # The explicit quiescence acknowledgement above is required:
                    # legacy or different-installation writers do not coordinate.
                    # Current owners remain excluded by external lifecycle locks.
                    release_internal()
                source.rename(dest)
                moved.append((source.name, str(dest)))
        except OSError as exc:
            # Ownership conflicts and move failures retain the source, with a
            # reason for the operator; never copy/delete as a fallback.
            retained.append((source.name, f"ownership check or move failed: {exc}"))
            continue
    return moved


def main(argv=None):
    parser = argparse.ArgumentParser(description="Report/quarantine stale runtime stores (move only).")
    parser.add_argument("--root", default=".chamber-runtime", help="runtime root to scan")
    parser.add_argument("--apply", action="store_true", help="move candidates into <root>/_quarantine (default: dry-run)")
    parser.add_argument("--writers-stopped", action="store_true", help="acknowledge all legacy/different-installation writers are stopped and no new owners will start; required for Windows lock-bearing moves")
    parser.add_argument("--days", type=int, default=PROTECT_DAYS, help="never move stores modified within this many days")
    args = parser.parse_args(argv)
    if args.days < 0:
        parser.error("--days must be nonnegative")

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
        if not store["settled"]:
            kind += " (active or completion unconfirmed; retained)"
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
        retained = []
        moved = apply_plan(root, actionable, retained=retained, writers_stopped=args.writers_stopped)
        for name, dest in moved:
            print(f"moved: {name} -> {dest}")
        for name, reason in retained:
            print(f"retained: {name}: {reason}")
        print(f"apply: moved {len(moved)} store(s) into {os.path.join(root, QUARANTINE_DIR)}")
    else:
        if candidates:
            print("dry-run: re-run with --apply to move the candidate(s) into _quarantine")
        else:
            print("dry-run: no candidates eligible (all protected, unclassified, or single of kind)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
