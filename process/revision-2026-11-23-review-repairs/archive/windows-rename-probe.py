"""Disposable native rename probe; no production stores or providers."""
import ctypes
from ctypes import wintypes
import json
import os
import msvcrt
from contextlib import contextmanager
from pathlib import Path
import tempfile

kernel = ctypes.WinDLL('kernel32', use_last_error=True)
create = kernel.CreateFileW
create.argtypes = (wintypes.LPCWSTR, wintypes.DWORD, wintypes.DWORD, wintypes.LPVOID,
                   wintypes.DWORD, wintypes.DWORD, wintypes.HANDLE)
create.restype = wintypes.HANDLE
close = kernel.CloseHandle
close.argtypes = (wintypes.HANDLE,)
close.restype = wintypes.BOOL
set_info = kernel.SetFileInformationByHandle
set_info.argtypes = (wintypes.HANDLE, ctypes.c_int, wintypes.LPVOID, wintypes.DWORD)
set_info.restype = wintypes.BOOL


@contextmanager
def shared_delete_owner(path):
    native = create(str(path), 0xC0000000, 7, None, 3, 0, None)
    if native == wintypes.HANDLE(-1).value:
        raise ctypes.WinError(ctypes.get_last_error())
    try:
        descriptor = msvcrt.open_osfhandle(native, os.O_RDWR | os.O_BINARY)
    except BaseException:
        close(native)
        raise
    with os.fdopen(descriptor, 'r+b') as handle:
        msvcrt.locking(handle.fileno(), msvcrt.LK_NBLCK, 1)
        yield


class Rename(ctypes.Structure):
    _fields_ = [('Flags', wintypes.DWORD), ('RootDirectory', wintypes.HANDLE),
                ('FileNameLength', wintypes.DWORD), ('FileName', wintypes.WCHAR * 1)]


results = []
for flags in (0, 2):
    with tempfile.TemporaryDirectory(prefix='archive-rename-probe-', dir='.chamber-runtime') as tmp:
        root = Path(tmp).resolve()
        source = root / 'source'
        source.mkdir()
        lock = source / 'runtime.lock'
        lock.write_bytes(b'\0')
        dest = root / 'destination'
        name = str(dest).encode('utf-16-le')
        buf = ctypes.create_string_buffer(ctypes.sizeof(Rename) + len(name))
        info = Rename.from_buffer(buf)
        info.Flags = flags
        info.FileNameLength = len(name)
        ctypes.memmove(ctypes.addressof(buf) + Rename.FileName.offset, name, len(name))
        with shared_delete_owner(lock):
            handle = create(str(source), 0x10000, 7, None, 3, 0x02000000, None)
            if handle == wintypes.HANDLE(-1).value:
                raise ctypes.WinError(ctypes.get_last_error())
            try:
                success = bool(set_info(handle, 22, buf, len(buf)))
                error = 0 if success else ctypes.get_last_error()
            finally:
                close(handle)
        results.append({'flags': flags, 'success': success, 'winerror': error,
                        'source_exists': source.exists(), 'destination_exists': dest.exists()})
print(json.dumps(results, indent=2))
