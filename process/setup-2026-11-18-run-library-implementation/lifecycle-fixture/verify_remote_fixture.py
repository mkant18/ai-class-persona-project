"""Independent verifier for the disposable local bare-remote lifecycle fixture."""

from __future__ import annotations

import hashlib
import io
import json
import subprocess
import sys
import tarfile
from pathlib import Path, PurePosixPath

BASE = Path(__file__).resolve().parents[3] / ".chamber-runtime" / "run-library-fixture-archive-v01-20261118"
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from scripts.run_bundle import inventory_tree

REPO = BASE / "repo"
RUN_ID = "ask-fixture-20261118"
ARCHIVE_DIR = REPO / "process" / "runs" / RUN_ID
QUARANTINE = BASE / "archive-root" / "_quarantine"


def git_bytes(*args: str) -> bytes:
    return subprocess.run(["git", "-C", str(REPO), *args], check=True, capture_output=True).stdout


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def main() -> None:
    meta = json.loads((ARCHIVE_DIR / "ARCHIVE.json").read_text(encoding="utf-8"))
    assert meta["format_version"] == 2 and meta["run_id"] == RUN_ID
    source_inventory = {row["path"]: row for row in meta["source_inventory"]}
    archive_files = {
        path.relative_to(ARCHIVE_DIR).as_posix(): path.read_bytes()
        for path in ARCHIVE_DIR.rglob("*") if path.is_file()
    }
    tree_lines = git_bytes("ls-tree", "-r", "--full-tree", "origin/main", "--", f"process/runs/{RUN_ID}").decode().splitlines()
    remote: dict[str, str] = {}
    for line in tree_lines:
        _mode_type_oid, path = line.split("\t", 1)
        mode, kind, oid = _mode_type_oid.split()
        assert kind == "blob" and mode in {"100644", "100755"}
        remote[path.removeprefix(f"process/runs/{RUN_ID}/")] = oid
    assert set(remote) == set(archive_files)
    for rel, expected in archive_files.items():
        assert git_bytes("cat-file", "blob", remote[rel]) == expected, rel

    bundle_path = meta["bundle"]["path"]
    bundle = git_bytes("cat-file", "blob", remote[bundle_path])
    assert len(bundle) == meta["bundle"]["size"]
    assert sha(bundle) == meta["bundle"]["sha256"]

    existing = sorted(QUARANTINE.glob(f"{RUN_ID}__*"), key=lambda p: p.name)
    assert existing, "quarantine source missing"
    source = existing[-1]
    restored = BASE / "independent-restored-final"
    assert not restored.exists(), f"preserving existing restore output: {restored}"
    restored.mkdir()
    with tarfile.open(fileobj=io.BytesIO(bundle), mode="r:xz") as stream:
        members = stream.getmembers()
        names = [member.name for member in members]
        assert len(names) == len(set(names)) and set(names) == set(source_inventory)
        for member in members:
            path = PurePosixPath(member.name)
            assert not path.is_absolute() and all(part not in {"", ".", ".."} for part in path.parts)
            assert member.isfile() and not member.issym() and not member.islnk()
            data = stream.extractfile(member).read()
            expected = source_inventory[member.name]
            assert len(data) == expected["size"] and sha(data) == expected["sha256"]
            target = restored.joinpath(*path.parts)
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(data)

    assert inventory_tree(restored) == source_inventory
    assert inventory_tree(source) == source_inventory
    commit = git_bytes("rev-parse", "origin/main").decode().strip()
    print(json.dumps({
        "fixture_id": RUN_ID,
        "remote_commit": commit,
        "remote_paths": len(remote),
        "archive_files": len(archive_files),
        "raw_members": len(source_inventory),
        "bundle_sha256": meta["bundle"]["sha256"],
        "restored_path": str(restored),
        "restored_vs_inventory": "exact",
        "quarantine_vs_inventory": "exact",
        "remote_blobs_vs_archive_tree": "exact",
    }, indent=2))


if __name__ == "__main__":
    main()
