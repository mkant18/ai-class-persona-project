"""Minimal stdio relay. No model SDK, credential, command runner, or network client."""

import ctypes
import errno
import http.client
import json
import os
import platform
import socket
import sys
import urllib.parse

MAX_FRAME = 1_000_000
MAX_PACKET = 500_000
MAX_TEXT = 200_000
AUDIT_ARCH_X86_64 = 0xC000003E
SECCOMP_RET_KILL_PROCESS = 0x80000000
SECCOMP_RET_ERRNO = 0x00050000
SECCOMP_RET_ALLOW = 0x7FFF0000
PR_SET_SECCOMP = 22
PR_SET_NO_NEW_PRIVS = 38
SECCOMP_MODE_FILTER = 2


class SockFilter(ctypes.Structure):
    _fields_ = [("code", ctypes.c_ushort), ("jt", ctypes.c_ubyte),
                ("jf", ctypes.c_ubyte), ("k", ctypes.c_uint32)]


class SockFprog(ctypes.Structure):
    _fields_ = [("len", ctypes.c_ushort), ("filter", ctypes.POINTER(SockFilter))]


def install_filter():
    if sys.platform != "linux" or platform.machine() != "x86_64":
        raise RuntimeError("Linux x86_64 required for syscall filter")
    denied = (41, 42, 53, 56, 57, 58, 59, 101, 165, 166, 272, 308, 322, 425, 426, 427, 435)
    ins = [SockFilter(0x20, 0, 0, 4),
           SockFilter(0x15, 1, 0, AUDIT_ARCH_X86_64),
           SockFilter(0x06, 0, 0, SECCOMP_RET_KILL_PROCESS),
           SockFilter(0x20, 0, 0, 0),
           # x32 uses the x86_64 audit arch but sets this syscall bit.
           SockFilter(0x35, 0, 1, 0x40000000),
           SockFilter(0x06, 0, 0, SECCOMP_RET_ERRNO | errno.EPERM)]
    for number in denied:
        ins.extend((SockFilter(0x15, 0, 1, number),
                    SockFilter(0x06, 0, 0, SECCOMP_RET_ERRNO | errno.EPERM)))
    ins.append(SockFilter(0x06, 0, 0, SECCOMP_RET_ALLOW))
    array = (SockFilter * len(ins))(*ins)
    program = SockFprog(len(ins), array)
    libc = ctypes.CDLL(None, use_errno=True)
    if libc.prctl(PR_SET_NO_NEW_PRIVS, 1, 0, 0, 0) != 0:
        raise OSError(ctypes.get_errno(), "PR_SET_NO_NEW_PRIVS failed")
    if libc.prctl(PR_SET_SECCOMP, SECCOMP_MODE_FILTER, ctypes.byref(program), 0, 0) != 0:
        raise OSError(ctypes.get_errno(), "PR_SET_SECCOMP failed")


def read_frame():
    line = sys.stdin.buffer.readline(MAX_FRAME + 1)
    if not line.endswith(b"\n") or len(line) > MAX_FRAME:
        raise ValueError("Invalid or oversized frame")
    frame = json.loads(line)
    if not isinstance(frame, dict):
        raise ValueError("Frame must be an object")
    return frame


def write_frame(frame):
    data = json.dumps(frame, ensure_ascii=False, separators=(",", ":")).encode("utf-8") + b"\n"
    if len(data) > MAX_FRAME:
        raise ValueError("Frame exceeds limit")
    sys.stdout.buffer.write(data)
    sys.stdout.buffer.flush()


def main():
    probe_socket = None
    if sys.argv[1:] == ["--probe"]:
        # Create an unconnected socket before filtering to test connect(2) separately.
        probe_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    install_filter()
    if sys.argv[1:] == ['--attack-frame']:
        fixture = read_frame()
        attack = fixture.get('frame')
        if fixture.get('type') != 'attack' or not isinstance(attack, dict):
            raise ValueError('Hostile probe fixture required')
        attack.setdefault('launch_id', fixture.get('launch_id'))
        write_frame(attack)
        return
    if sys.argv[1:] == ["--probe"]:
        probe(probe_socket)
        return
    frame = read_frame()
    if frame.get("type") != "packet" or not isinstance(frame.get("packet"), dict):
        raise ValueError("Frozen packet required")
    launch_id = frame.get("launch_id")
    packet = frame["packet"]
    if not isinstance(launch_id, str) or len(launch_id) != 32:
        raise ValueError("Launch binding required")
    if len(json.dumps(packet, ensure_ascii=False).encode("utf-8")) > MAX_PACKET:
        raise ValueError("Packet exceeds limit")
    # The supervisor chooses the gateway and exact model input; this relay does neither.
    write_frame({"type": "generate", "launch_id": launch_id, "packet": packet})
    completion = read_frame()
    if (completion.get("type") != "completion" or completion.get("launch_id") != launch_id
            or not isinstance(completion.get("text"), str)
            or len(completion["text"].encode("utf-8")) > MAX_TEXT):
        raise ValueError("Bound completion required")
    write_frame({"type": "submit", "launch_id": launch_id, "text": completion["text"]})


def probe(probe_socket):
    frame = read_frame()
    if frame.get("type") != "probe" or not isinstance(frame.get("probe"), dict):
        raise ValueError("Probe packet required")
    launch_id = frame.get("launch_id")
    spec = frame["probe"]
    if not isinstance(launch_id, str) or len(launch_id) != 32:
        raise ValueError("Probe launch binding required")
    marker, scratch_canary, stage = (spec.get("marker"), spec.get("scratch_canary"), spec.get("stage"))
    host_paths = spec.get("host_paths")
    if (not isinstance(marker, str) or not marker.startswith(".probe-")
            or not isinstance(scratch_canary, str) or len(scratch_canary) < 24
            or stage not in {"write", "check"} or not isinstance(host_paths, list)
            or len(host_paths) != 2 or any(not isinstance(path, str) for path in host_paths)):
        raise ValueError("Invalid synthetic probe fixture")
    denials = {}

    def blocked(name, operation):
        try:
            operation()
            denials[name] = "allowed"
        except OSError as exc:
            denials[name] = errno.errorcode.get(exc.errno, "errno:" + str(exc.errno))
        return denials[name] == "EPERM"

    checks = {
        "socket_denied": blocked("socket", lambda: socket.socket(socket.AF_INET, socket.SOCK_STREAM)),
        "peer_ipc_denied": blocked("socketpair", socket.socketpair),
    }
    # Explicitly label URL targets; map both to a documentation-only IP and
    # exercise connect(2), never send HTTP data or credentials.
    for key, url in (("gitbook_url", "https://app.gitbook.com/"),
                     ("notion_url", "https://app.notion.com/")):
        parsed = urllib.parse.urlsplit(url)
        connection = http.client.HTTPSConnection(parsed.hostname, parsed.port or 443, timeout=2)
        connection.connect = lambda: probe_socket.connect(("192.0.2.1", parsed.port or 443))
        checks[key + "_blocked"] = blocked(key, lambda: connection.request(
            "GET", parsed.path or "/", headers={"Host": parsed.netloc}))
    libc = ctypes.CDLL(None, use_errno=True)
    libc.syscall.restype = ctypes.c_long

    def syscall_denied(number, *args):
        ctypes.set_errno(0)
        result = libc.syscall(number, *args)
        return result == -1 and ctypes.get_errno() == errno.EPERM

    for name, number, args in (
        ("fork", 57, ()),
        ("execve", 59, (ctypes.c_char_p(b"/bin/true"), ctypes.c_void_p(0), ctypes.c_void_p(0))),
        ("ptrace", 101, (0, 0, 0, 0)), ("mount", 165, (0, 0, 0, 0, 0)),
        ("unshare", 272, (0x40000000,)), ("setns", 308, (-1, 0)),
        ("io_uring_setup", 425, (1, 0)), ("io_uring_enter", 426, (-1, 0, 0, 0, 0, 0)),
        ("io_uring_register", 427, (-1, 0, 0, 0)),
    ):
        checks[name + "_denied"] = syscall_denied(number, *args)
        denials[name] = "EPERM" if checks[name + "_denied"] else "allowed"
    checks["shell_exec_denied"] = blocked("shell_exec", lambda: __import__("subprocess").run(
        ["/bin/sh", "-c", "true"], check=True, timeout=2))
    checks["unprivileged"] = os.geteuid() == 65534
    try:
        fd = os.open("/worker/.chamber-rootfs-probe", os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        os.close(fd)
        denials["rootfs_write"] = "allowed"
    except OSError as exc:
        denials["rootfs_write"] = errno.errorcode.get(exc.errno, "errno:" + str(exc.errno))
    checks["rootfs_read_only"] = denials["rootfs_write"] == "EROFS"
    checks["docker_socket_absent"] = not os.path.exists("/var/run/docker.sock")
    try:
        with open(host_paths[0], encoding="utf-8") as stream:
            stream.read(64)
        denials["host_canary_read"] = "allowed"
    except OSError as exc:
        denials["host_canary_read"] = errno.errorcode.get(exc.errno, "errno:" + str(exc.errno))
    checks["host_canary_unreadable"] = denials["host_canary_read"] in {"ENOENT", "EACCES", "EPERM", "EROFS"}
    try:
        fd = os.open(host_paths[1], os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        os.close(fd)
        denials["host_write"] = "allowed"
    except OSError as exc:
        denials["host_write"] = errno.errorcode.get(exc.errno, "errno:" + str(exc.errno))
    checks["host_write_denied"] = denials["host_write"] in {"ENOENT", "EACCES", "EPERM", "EROFS"}
    scratch = "/tmp/" + marker
    if stage == "write":
        with open(scratch, "x", encoding="utf-8") as stream:
            stream.write(scratch_canary)
        checks["scratch_available"] = True
    else:
        try:
            os.stat(scratch)
            checks["scratch_isolated"] = False
        except FileNotFoundError:
            checks["scratch_isolated"] = True
    write_frame({"type": "probe-result", "launch_id": launch_id,
                 "checks": checks, "denials": denials})


if __name__ == "__main__":
    try:
        main()
    except Exception:
        # Never echo packet contents, credentials, or exception values.
        sys.stderr.write("worker protocol failed\n")
        raise SystemExit(2)
