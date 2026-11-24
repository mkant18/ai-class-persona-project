"""Coordinator lifecycle locks outside movable stores; not a sandbox.

All concurrent writers must use this runtime version. Existing internal locks
remain required to detect already-running legacy owners.
"""

import hashlib
import os
from pathlib import Path
import stat


REGISTRY = Path(__file__).resolve().parents[1] / ".chamber-runtime" / "_ownership"


def acquire_lifecycle(lock_path):
    """Return a held, nonblocking lock handle; close it to release ownership."""
    for directory in (REGISTRY, *REGISTRY.parents):
        if not directory.exists() and not directory.is_symlink():
            continue
        info = directory.lstat()
        if not stat.S_ISDIR(info.st_mode) or getattr(info, "st_file_attributes", 0) & 0x400:
            raise OSError(f"Unsafe ownership registry: {directory}")
    REGISTRY.mkdir(parents=True, exist_ok=True)
    key = os.path.normcase(str(Path(lock_path).resolve()))
    target = REGISTRY / (hashlib.sha256(key.encode("utf-8")).hexdigest() + ".lock")
    if target.exists() or target.is_symlink():
        info = target.lstat()
        if not stat.S_ISREG(info.st_mode) or getattr(info, "st_file_attributes", 0) & 0x400:
            raise OSError(f"Unsafe ownership lock: {target}")
    handle = target.open("a+b")
    try:
        if os.name == "nt":
            import msvcrt
            if handle.seek(0, os.SEEK_END) == 0:
                handle.write(b"\0")
                handle.flush()
            handle.seek(0)
            msvcrt.locking(handle.fileno(), msvcrt.LK_NBLCK, 1)
        else:
            import fcntl
            fcntl.flock(handle.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
    except BaseException:
        handle.close()
        raise
    return handle
