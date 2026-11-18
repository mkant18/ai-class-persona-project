"""Validated stdlib v2 run bundles; no extraction API trusts tar member paths.

Bundle entries are regular files named by normalized relative POSIX paths. A
caller must provide a fresh destination for packing or restoration.
"""

from __future__ import annotations

import hashlib
import os
import re
import stat
import tarfile
from pathlib import Path, PurePosixPath

FORMAT_VERSION = 2
SKIP_FILES = {"runtime.lock"}
MAX_MEMBERS = 100_000
MAX_MEMBER_BYTES = 2 * 1024 * 1024 * 1024
MAX_TOTAL_BYTES = 8 * 1024 * 1024 * 1024
MAX_BUNDLE_BYTES = 4 * 1024 * 1024 * 1024


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def validate_member_path(value: str) -> str:
    if not isinstance(value, str) or not value or "\\" in value or "\x00" in value:
        raise ValueError(f"invalid bundle path: {value!r}")
    path = PurePosixPath(value)
    if path.is_absolute() or any(part in {"", ".", ".."} for part in value.split("/")):
        raise ValueError(f"unsafe bundle path: {value!r}")
    if path.parts and (":" in value or path.as_posix() != value):
        raise ValueError(f"non-normalized bundle path: {value!r}")
    invalid = set('<>:"|?*')
    reserved = re.compile(r"^(?:CON|PRN|AUX|NUL|COM[1-9]|LPT[1-9])(?:\..*)?$", re.I)
    for part in path.parts:
        if part.endswith((".", " ")) or any(ord(c) < 32 or c in invalid for c in part) or reserved.fullmatch(part):
            raise ValueError(f"non-portable bundle path component: {part!r}")
    return value


def _is_reparse(st: os.stat_result) -> bool:
    attrs = getattr(st, "st_file_attributes", 0)
    return bool(attrs & getattr(stat, "FILE_ATTRIBUTE_REPARSE_POINT", 0x400))


def _check_parent_chain(path: Path) -> None:
    """Reject symlink/junction/reparse ancestors before creating any target."""
    current = path.absolute()
    chain = []
    while current != current.parent:
        chain.append(current)
        current = current.parent
    for item in reversed(chain):
        try:
            st = item.lstat()
        except FileNotFoundError:
            continue
        if stat.S_ISLNK(st.st_mode) or _is_reparse(st) or not stat.S_ISDIR(st.st_mode):
            raise ValueError(f"unsafe destination ancestor: {item}")


def _read_regular(path: Path) -> tuple[bytes, os.stat_result]:
    before = path.lstat()
    if stat.S_ISLNK(before.st_mode) or _is_reparse(before) or not stat.S_ISREG(before.st_mode):
        raise ValueError(f"not a plain regular file: {path}")
    data = path.read_bytes()
    after = path.lstat()
    if (before.st_dev, before.st_ino, before.st_size, before.st_mtime_ns) != (
        after.st_dev, after.st_ino, after.st_size, after.st_mtime_ns
    ) or len(data) != after.st_size:
        raise RuntimeError(f"source changed while reading: {path}")
    return data, after


def inventory_tree(root: Path) -> dict[str, dict[str, int | str]]:
    """Hash an exact regular-file tree and reject links, reparse points and races."""
    root = root.absolute()
    _check_parent_chain(root.parent)
    root_stat = root.lstat()
    if not stat.S_ISDIR(root_stat.st_mode) or _is_reparse(root_stat):
        raise ValueError(f"source root is not a plain directory: {root}")
    result: dict[str, dict[str, int | str]] = {}
    folded: dict[str, str] = {}
    stack = [root]
    while stack:
        directory = stack.pop()
        st_dir = directory.lstat()
        if not stat.S_ISDIR(st_dir.st_mode) or stat.S_ISLNK(st_dir.st_mode) or _is_reparse(st_dir):
            raise ValueError(f"unsafe source directory: {directory}")
        for entry in sorted(os.scandir(directory), key=lambda item: item.name, reverse=True):
            path = Path(entry.path)
            rel = path.relative_to(root).as_posix()
            validate_member_path(rel)
            key = rel.casefold()
            if key in folded and folded[key] != rel:
                raise ValueError(f"case-insensitive path collision: {folded[key]} and {rel}")
            folded[key] = rel
            st = path.lstat()
            if stat.S_ISLNK(st.st_mode) or _is_reparse(st):
                raise ValueError(f"link/reparse source rejected: {rel}")
            if stat.S_ISDIR(st.st_mode):
                stack.append(path)
            elif stat.S_ISREG(st.st_mode):
                if path.name in SKIP_FILES:
                    continue
                data, checked = _read_regular(path)
                result[rel] = {"path": rel, "size": len(data), "sha256": digest(data)}
                if (checked.st_dev, checked.st_ino) != (st.st_dev, st.st_ino):
                    raise RuntimeError(f"source changed during inventory: {rel}")
            else:
                raise ValueError(f"special source entry rejected: {rel}")
    if len(result) > MAX_MEMBERS or sum(int(row["size"]) for row in result.values()) > MAX_TOTAL_BYTES:
        raise ValueError("source exceeds bundle resource limits")
    return dict(sorted(result.items()))


def verify_tree(root: Path, inventory: dict[str, dict[str, int | str]]) -> None:
    actual = inventory_tree(root)
    if actual != inventory:
        raise RuntimeError("source inventory changed")


def pack(root: Path, destination: Path, inventory: dict[str, dict[str, int | str]]) -> dict[str, int | str]:
    """Create deterministic-metadata tar.xz at a non-existent destination."""
    if destination.exists() or destination.is_symlink():
        raise FileExistsError(f"bundle destination must be fresh: {destination}")
    _check_parent_chain(destination.parent)
    verify_tree(root, inventory)
    destination.parent.mkdir(parents=True, exist_ok=True)
    with tarfile.open(destination, mode="x:xz", format=tarfile.PAX_FORMAT, preset=6) as archive:
        for rel, row in inventory.items():
            data, _ = _read_regular(root / Path(*PurePosixPath(rel).parts))
            if len(data) != row["size"] or digest(data) != row["sha256"]:
                raise RuntimeError(f"source changed while bundling: {rel}")
            info = tarfile.TarInfo(rel)
            info.size = len(data)
            info.mtime = info.uid = info.gid = 0
            info.uname = info.gname = ""
            info.mode = 0o644
            archive.addfile(info, __import__("io").BytesIO(data))
    verify_tree(root, inventory)
    data = destination.read_bytes()
    return {"path": destination.name, "size": len(data), "sha256": digest(data)}


def restore(bundle: Path, destination: Path, inventory: dict[str, dict[str, int | str]]) -> dict[str, dict[str, int | str]]:
    """Validate all tar metadata before writing, then restore exact inventoried files."""
    if destination.exists() or destination.is_symlink():
        raise FileExistsError(f"restore destination must be fresh: {destination}")
    _check_parent_chain(destination.parent)
    _check_parent_chain(bundle.parent)
    bundle_before = bundle.lstat()
    if stat.S_ISLNK(bundle_before.st_mode) or _is_reparse(bundle_before) or not stat.S_ISREG(bundle_before.st_mode):
        raise ValueError(f"bundle is not a plain regular file: {bundle}")
    if bundle_before.st_size > MAX_BUNDLE_BYTES:
        raise ValueError("bundle exceeds compressed size limit")
    expected = dict(sorted(inventory.items()))
    if len(expected) > MAX_MEMBERS:
        raise ValueError("inventory exceeds member-count limit")
    folded: dict[str, str] = {}
    for rel, row in expected.items():
        if not isinstance(row, dict):
            raise ValueError(f"invalid inventory entry: {rel!r}")
        validate_member_path(rel)
        key = rel.casefold()
        if key in folded:
            raise ValueError(f"case-insensitive inventory collision: {folded[key]} and {rel}")
        folded[key] = rel
        if row.get("path") != rel or type(row.get("size")) is not int or row["size"] < 0:
            raise ValueError(f"invalid inventory entry: {rel!r}")
        if not isinstance(row.get("sha256"), str) or not re.fullmatch(r"[0-9a-f]{64}", row["sha256"]):
            raise ValueError(f"invalid inventory digest: {rel!r}")
    if sum(v["size"] for v in expected.values()) > MAX_TOTAL_BYTES:
        raise ValueError("inventory exceeds total-size limit")
    destination.mkdir(parents=False)
    created = destination.lstat()
    try:
        with tarfile.open(bundle, mode="r:xz") as archive:
            members = archive.getmembers()
            if len(members) > MAX_MEMBERS:
                raise ValueError("bundle exceeds member-count limit")
            names: list[str] = []
            for member in members:
                rel = validate_member_path(member.name)
                if not member.isfile() or member.issym() or member.islnk() or member.size > MAX_MEMBER_BYTES:
                    raise ValueError(f"unsupported tar member: {rel}")
                names.append(rel)
            if len(names) != len(set(names)) or sorted(names) != sorted(expected):
                raise ValueError("bundle member paths do not exactly match inventory")
            actual: dict[str, dict[str, int | str]] = {}
            for member in members:
                rel = member.name
                stream = archive.extractfile(member)
                if stream is None:
                    raise ValueError(f"unreadable tar member: {rel}")
                data = stream.read(MAX_MEMBER_BYTES + 1)
                if len(data) != member.size or len(data) > MAX_MEMBER_BYTES:
                    raise ValueError(f"tar member size mismatch: {rel}")
                row = {"path": rel, "size": len(data), "sha256": digest(data)}
                if row != expected[rel]:
                    raise ValueError(f"tar member hash/size mismatch: {rel}")
                target = destination.joinpath(*PurePosixPath(rel).parts)
                target.parent.mkdir(parents=True, exist_ok=True)
                with target.open("xb") as out:
                    out.write(data)
                actual[rel] = row
        if actual != expected:
            raise ValueError("restored inventory mismatch")
        bundle_after = bundle.lstat()
        if (bundle_before.st_dev, bundle_before.st_ino, bundle_before.st_size, bundle_before.st_mtime_ns) != (
            bundle_after.st_dev, bundle_after.st_ino, bundle_after.st_size, bundle_after.st_mtime_ns
        ):
            raise RuntimeError("bundle changed during restore")
        return actual
    except BaseException:
        # Remove only the fresh directory created here, after checking identity
        # and rejecting a replacement link/reparse point.
        try:
            current = destination.lstat()
            if (stat.S_ISDIR(current.st_mode) and not _is_reparse(current)
                    and (created.st_dev, created.st_ino) == (current.st_dev, current.st_ino)):
                import shutil
                shutil.rmtree(destination)
        except FileNotFoundError:
            pass
        raise
