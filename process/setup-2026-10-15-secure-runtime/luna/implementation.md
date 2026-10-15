# Docker worker transport implementation handoff — Luna

Date: 2026-10-15. Implementation collaborator; no persona or real case. Files owned and changed: `scripts/chamber_isolation.py`, `runtime/chamber-worker/Dockerfile`, `runtime/chamber-worker/.dockerignore`, `runtime/chamber-worker/worker.py`, `tests/test_chamber_isolation.py`. Coordinator-owned broker, gateway and launcher not modified.

## API

- `build_image(docker="docker", tag="chamber-worker:local") -> sha256 image ID`. Builds only the minimal runtime context with `--pull=false`; base is pinned to `python:3.11-slim-bookworm@sha256:0bee7276f83efd4a1ee05bbbf4281d95ed28e079220a9457f25a93e3f1e3c31b`.
- `DockerWorker(image_id, packet, *, actor, case_id, phase, round_number, timeout=120, max_output=200000, docker="docker")`. Identity/phase binding is trusted supervisor state in an immutable mapping, separate from the packet. The worker sees only launch ID and frozen packet. `start()` returns its `generate` request, `complete(text)` relays the supervisor's completion and returns `submit` text. Worker cannot select model/provider/prompt or make gateway calls. Single-use lifecycle. `close()` closes streams and removes only its own container. Callers map the instance's trusted `.binding` to broker authorization; this module does not integrate `BrokerRuntime`.
- `verify_isolation(image_id, *, timeout=30, docker="docker", output=None) -> report`. Executes two separate fixed hostile-probe launches. Any setup error, false check, incomplete result or inspect mismatch raises. When `output` names a new directory, sanitized `verification.json` or `failure.json` is written before return/raise. No synthetic canary values are retained.

Container config is inspected before launch: image ID exact, user 65534, network none, read-only root, no mounts/ports, private PID/IPC namespaces, all caps dropped, no-new-privileges, memory/CPU/PID bounds and private `/tmp` tmpfs. Docker's default seccomp remains enabled. The worker installs an additional x86_64 BPF filter before reading a packet; unsupported platform/filter setup fails closed. It denies socket/connect/socketpair, clone/fork/vfork, execve/execveat, ptrace, mount/umount, unshare/setns, clone3, x32 syscall ABI and non-x86_64 ABI. It has bounded JSON frames, bounded packet/output, and no model SDK or secret environment.

## Evidence

Docker Desktop Linux engine responded `linux x86_64`. Official base already present locally with RepoDigest `python@sha256:0bee7276f83efd4a1ee05bbbf4281d95ed28e079220a9457f25a93e3f1e3c31b`; no Docker start/stop/repair or host security changes performed. Final uniquely tagged worker image inspected as `sha256:868a3d2aaa8c6a1d441b807fa1cbba25a83bafbb1873e3299d325664e61149c7`.

`python -m unittest tests.test_chamber_isolation -v`: exit 0, four tests passed in 6.545s. Tests cover frozen packet/binding, single use, malformed JSON, launch-ID spoofed completion, image/binding rejection, two-container hostile probes and cleanup. Full output: `tests-output.txt`.

`verify_isolation()` passed against the final image. Receipts are in `isolation-probe-007/verification.json`; captured command output is `isolation-command-output.txt`; exact build log is `build-output.txt`. Both probe stages recorded true for socket, peer IPC, GitBook/Notion URL connect, fork, execve, ptrace, mount, unshare, setns and shell denial; unprivileged UID; read-only root; absent Docker socket; host-canary read/write denial; and separate scratch. Denial causes were `EPERM` for denied syscalls/URL connect, `EROFS` for rootfs write, and `ENOENT` for host file attempts. Docker inspect checks all passed.

A supervisor-only random canary file is created in the OS temp directory; only the candidate path is sent to the fixed probe, never the value. Host read and exclusive-write probes target the expected Docker Desktop drive-mount path. `ENOENT` plus inspect showing zero mounts supports no host path exposure; the missing-path errno alone does not prove the path mapping exists. Scratch uses a different synthetic canary passed to the probe and must disappear in a separately launched container. GitBook/Notion checks construct HTTPS requests with the target Host header but map the TCP dial to TEST-NET `192.0.2.1`; `connect(2)` returns `EPERM` before any HTTP bytes. This tests syscall-level egress denial without contacting those services.

An earlier URL probe used `urllib` name resolution and returned `gaierror`, so its GitBook/Notion assertions failed closed. Exact sanitized failure: `failed-url-probe-pre-fix.json`. The fix tests the connection syscall separately and records `EPERM`. An earlier integration-test image-ID failure was a concurrent mutable-tag race; tests now build under a unique per-run tag. That was setup failure, not a containment pass.

## Limits and Methods

This proves the container worker transport's tested settings and probes for this image and local Docker host. It does not prove the separate model-facing gateway's OAuth entitlement, model/tool denial, expiry/quota handling, no-fallback policy, or fresh model context. It does not complete a synthetic chamber workflow, bind worker calls into durable broker operations, probe direct agent messaging outside container IPC/network, or establish that GitBook/Notion rendering is inaccessible through an unverified gateway. Do not enable secure mode from these receipts alone. Coordinator still owns gateway, launcher integration, complete synthetic case, phase/recovery verification and the secure gate.

Exact commands/results are retained in `build-output.txt`, `tests-output.txt`, `isolation-command-output.txt`, and `isolation-probe-007/verification.json`. No Notion/GitBook filing or publication performed by this agent.
