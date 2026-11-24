"""Launch a packet-only worker in a restricted, prebuilt Linux container.

This is an isolation transport, not a model gateway. The trusted supervisor
must perform every generation request and must not pass credentials here.
"""

import json
import os
import queue
import re
import secrets
import subprocess
import tempfile
import threading
import time
from pathlib import Path


MAX_FRAME = 1_000_000
MAX_PACKET = 500_000
MAX_OUTPUT = 200_000
IMAGE_ID = "sha256:"
BASE_IMAGE = "python:3.11-slim-bookworm@sha256:0bee7276f83efd4a1ee05bbbf4281d95ed28e079220a9457f25a93e3f1e3c31b"


class IsolationError(RuntimeError):
    pass


def build_image(*, docker="docker", tag="chamber-worker:local"):
    """Build the minimal pinned worker image and return its immutable image ID."""
    if not isinstance(tag, str) or not re.fullmatch(r"[a-zA-Z0-9._:/-]{1,128}", tag):
        raise ValueError("Invalid local image tag")
    context = Path(__file__).resolve().parents[1] / "runtime" / "chamber-worker"
    result = subprocess.run([docker, "build", "--pull=false", "--build-arg", "PYTHON_BASE=" + BASE_IMAGE,
                             "--tag", tag, str(context)], cwd=context, shell=False,
                            stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                            stderr=subprocess.STDOUT, timeout=300, check=False)
    if result.returncode:
        raise IsolationError("Worker image build failed: " + result.stdout.decode("utf-8", "replace")[-1000:])
    inspect = subprocess.run([docker, "image", "inspect", "--format", "{{.Id}}", tag],
                             cwd=context, shell=False, stdin=subprocess.DEVNULL,
                             stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=20, check=False)
    image_id = inspect.stdout.decode().strip()
    if inspect.returncode or not image_id.startswith(IMAGE_ID) or len(image_id) != 71:
        raise IsolationError("Built worker image did not yield immutable image ID")
    return image_id


class DockerWorker:
    """One launch-bound stdio worker. `image_id` must be an immutable image ID."""

    def __init__(self, image_id, packet, *, actor, case_id, phase, round_number,
                 timeout=120, max_output=MAX_OUTPUT,
                 docker="docker", root=None):
        if not isinstance(image_id, str) or not image_id.startswith(IMAGE_ID) or len(image_id) != 71:
            raise ValueError("Pinned Docker image ID required")
        if not isinstance(packet, dict):
            raise ValueError("Frozen packet must be an object")
        encoded = self._encode(packet)
        if len(encoded) > MAX_PACKET:
            raise ValueError("Frozen packet exceeds size limit")
        if type(timeout) not in (int, float) or not 1 <= timeout <= 3600:
            raise ValueError("Timeout must be 1..3600 seconds")
        if type(max_output) is not int or not 1 <= max_output <= MAX_OUTPUT:
            raise ValueError("Output bound must be 1..200000 bytes")
        self.image_id, self.packet = image_id, packet
        if (not isinstance(actor, str) or actor == "coordinator"
                or not re.fullmatch(r"[a-z][a-z0-9-]{0,63}", actor)
                or not isinstance(case_id, str) or not re.fullmatch(r"[a-z][a-z0-9-]{0,63}", case_id)
                or not isinstance(phase, str)
                or phase not in {"initial", "memorandum", "argument", "ballot", "briefs"}
                or type(round_number) is not int or not 1 <= round_number <= 20):
            raise ValueError("Trusted launch actor, case, phase and round required")
        from types import MappingProxyType
        self.binding = MappingProxyType(dict(actor=actor, case_id=case_id, phase=phase,
                                             round=round_number))
        self._packet_bytes = encoded
        self.timeout, self.max_output, self.docker = timeout, max_output, docker
        self.root = Path(root) if root is not None else Path(__file__).resolve().parents[1] / "runtime" / "chamber-worker"
        self.launch_id = secrets.token_hex(16)
        self.container_id = None
        self.process = None
        self._deadline = None
        self._phase = "new"
        self._probe_mode = False
        self._attack_frame = None

    @staticmethod
    def _encode(value):
        return json.dumps(value, ensure_ascii=False, separators=(",", ":")).encode("utf-8")

    def _docker(self, *args, timeout=20):
        result = subprocess.run([self.docker, *args], cwd=self.root, shell=False,
                                stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                                stderr=subprocess.PIPE, timeout=timeout, check=False)
        if result.returncode:
            raise IsolationError("Docker command failed: " + result.stderr.decode("utf-8", "replace")[:500])
        return result.stdout

    def _config(self):
        # No bind mounts, environment, published ports, or host namespaces.
        command = ["python", "-I", "/worker/worker.py"]
        if self._probe_mode:
            command.append("--probe")
        elif self._attack_frame is not None:
            command.append('--attack-frame')
        return ["create", "--interactive", "--network", "none", "--read-only",
                "--user", "65534:65534", "--cap-drop", "ALL",
                "--security-opt", "no-new-privileges:true", "--memory", "256m",
                "--cpus", "1", "--pids-limit", "32",
                "--tmpfs", "/tmp:rw,noexec,nosuid,nodev,size=16m,uid=65534,gid=65534",
                self.image_id, *command]

    def inspect_configuration(self):
        if not self.container_id:
            raise IsolationError("Container has not been created")
        raw = self._docker("inspect", self.container_id)
        try:
            item = json.loads(raw)[0]
            host = item["HostConfig"]
            cfg = item["Config"]
            mounts = item.get("Mounts", [])
            opts = host.get("SecurityOpt") or []
            checks = {
                "image": item.get("Image") == self.image_id,
                "unprivileged": cfg.get("User") == "65534:65534",
                "network_disabled": host.get("NetworkMode") == "none",
                "read_only": host.get("ReadonlyRootfs") is True,
                "no_mounts": mounts == [],
                "no_published_ports": not (host.get("PortBindings") or {}),
                "private_pid_namespace": host.get("PidMode") in (None, "", "private"),
                "private_ipc_namespace": host.get("IpcMode") in (None, "", "private"),
                "no_capabilities": "ALL" in (host.get("CapDrop") or []),
                "no_new_privileges": any(x.startswith("no-new-privileges") for x in opts),
                "memory_limited": host.get("Memory", 0) > 0,
                "cpu_limited": host.get("NanoCpus", 0) > 0,
                "pids_limited": host.get("PidsLimit", 0) > 0,
                "private_tmpfs": "/tmp" in (host.get("Tmpfs") or {}),
            }
        except (ValueError, KeyError, IndexError, TypeError) as exc:
            raise IsolationError("Docker inspect returned invalid configuration") from exc
        if not all(checks.values()):
            raise IsolationError("Container configuration failed: " + ", ".join(k for k, v in checks.items() if not v))
        return checks

    def start(self):
        if self._phase != "new":
            raise IsolationError("Worker launch is single use")
        try:
            # Resolve and compare the immutable local image before creating a container.
            actual = self._docker("image", "inspect", "--format", "{{.Id}}", self.image_id).decode().strip()
            if actual != self.image_id:
                raise IsolationError("Pinned image ID does not match local image")
            self.container_id = self._docker(*self._config()).decode().strip()
            if not self.container_id:
                raise IsolationError("Docker returned no container ID")
            self.inspect_configuration()
            self._docker("start", self.container_id)
            # `docker attach` gives the trusted supervisor the only stdio channel.
            self.process = subprocess.Popen([self.docker, "attach", self.container_id], cwd=self.root,
                                            shell=False, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                            stderr=subprocess.DEVNULL, bufsize=0)
            self._deadline = time.monotonic() + self.timeout
            self._phase = "running"
            if self._probe_mode:
                self._send({"type": "probe", "launch_id": self.launch_id, "probe": self.packet})
            elif self._attack_frame is not None:
                self._send({'type': 'attack', 'launch_id': self.launch_id, 'frame': self._attack_frame})
            else:
                self._send({"type": "packet", "launch_id": self.launch_id,
                            "packet": json.loads(self._packet_bytes)})
            event = self._read()
        except Exception:
            self.close()
            raise
        expected = "probe-result" if self._probe_mode else "generate"
        if event.get("type") != expected or event.get("launch_id") != self.launch_id:
            self.close()
            raise IsolationError("Worker did not request generation for its bound launch")
        if not self._probe_mode and (set(event) != {'type', 'launch_id', 'packet'}
                                      or self._encode(event.get('packet')) != self._packet_bytes):
            self.close()
            raise IsolationError('Worker changed frozen generation packet or authority fields')
        return event

    def complete(self, text):
        if self._phase != "running" or not isinstance(text, str) or len(text.encode("utf-8")) > self.max_output:
            raise ValueError("Completion is invalid or exceeds output bound")
        # Gateway generation happens outside the worker timeout window.
        self._deadline = time.monotonic() + self.timeout
        self._send({"type": "completion", "launch_id": self.launch_id, "text": text})
        try:
            event = self._read()
        except Exception:
            self.close()
            raise
        if event.get("type") != "submit" or event.get("launch_id") != self.launch_id:
            self.close()
            raise IsolationError("Worker did not submit the completed output")
        if not isinstance(event.get("text"), str) or len(event["text"].encode("utf-8")) > self.max_output:
            self.close()
            raise IsolationError("Worker output exceeds bound")
        self._phase = "submitted"
        return event["text"]

    def _send(self, frame):
        payload = self._encode(frame) + b"\n"
        if len(payload) > MAX_FRAME:
            raise IsolationError("IPC frame exceeds size limit")
        result = queue.Queue(maxsize=1)

        def write():
            try:
                self.process.stdin.write(payload)
                self.process.stdin.flush()
                result.put(None)
            except Exception as exc:
                result.put(exc)

        threading.Thread(target=write, daemon=True).start()
        try:
            error = result.get(timeout=max(0.01, self._deadline - time.monotonic()))
        except queue.Empty as exc:
            raise IsolationError("Worker stopped reading IPC") from exc
        if error:
            raise IsolationError("Worker IPC write failed") from error

    def _read(self):
        remaining = self._deadline - time.monotonic()
        if remaining <= 0:
            raise IsolationError("Worker timed out")
        # A bounded reader avoids unbounded readline buffering from a hostile child.
        result = queue.Queue(maxsize=1)

        def read_one():
            data = bytearray()
            try:
                while len(data) <= MAX_FRAME:
                    char = os.read(self.process.stdout.fileno(), 1)
                    if not char:
                        raise IsolationError("Worker closed output before completing protocol")
                    data.extend(char)
                    if char == b"\n":
                        value = json.loads(data)
                        if not isinstance(value, dict):
                            raise IsolationError("Worker frame must be an object")
                        result.put(value)
                        return
                raise IsolationError("Worker frame exceeds size limit")
            except Exception as exc:
                result.put(exc)

        threading.Thread(target=read_one, daemon=True).start()
        try:
            value = result.get(timeout=remaining)
        except queue.Empty as exc:
            raise IsolationError("Worker timed out") from exc
        if isinstance(value, Exception):
            if isinstance(value, IsolationError):
                raise value
            raise IsolationError("Worker emitted invalid JSON") from value
        return value

    def close(self):
        process, self.process = self.process, None
        error = None
        try:
            if process is not None:
                if process.stdin:
                    try:
                        process.stdin.close()
                    except OSError as exc:
                        error = exc
                try:
                    process.wait(timeout=2)
                except subprocess.TimeoutExpired:
                    process.kill()
                    process.wait(timeout=2)
                for stream in (process.stdout, process.stdin):
                    if stream:
                        try:
                            stream.close()
                        except OSError as exc:
                            error = error or exc
        finally:
            if self.container_id:
                cid, self.container_id = self.container_id, None
                try:
                    self._docker("rm", "--force", cid, timeout=10)
                except (IsolationError, subprocess.TimeoutExpired) as exc:
                    error = error or exc
            self._phase = "closed"
        if error:
            raise IsolationError("Worker cleanup was incomplete") from error

    def __enter__(self):
        return self

    def __exit__(self, *_):
        self.close()


def verify_isolation(image_id, *, timeout=30, docker="docker", output=None):
    """Run container configuration and hostile syscall/host/scratch probes.

    Raises on any setup failure or failed denial. Optional output is a new directory
    containing sanitized success or failure receipts; canary values are never saved.
    This does not verify a model gateway or OAuth adapter.
    """
    scratch_canary = secrets.token_urlsafe(24)
    marker = ".probe-" + secrets.token_hex(12)
    receipts = []
    target = Path(output) if output is not None else None
    if target is not None:
        target.mkdir(parents=True, exist_ok=False)
    try:
        with tempfile.TemporaryDirectory(prefix="chamber-host-probe-") as host_temp:
            host_temp_path = Path(host_temp)
            host_canary = secrets.token_urlsafe(24)
            canary_file = host_temp_path / "host-canary.txt"
            canary_file.write_text(host_canary, encoding="utf-8")
            write_probe = host_temp_path / "worker-write-probe.txt"
            if os.name == "nt":
                win_path = str(canary_file.resolve()).replace("\\", "/")
                drive, rest = win_path[0].lower(), win_path[2:].lstrip("/")
                mount_root = "/run/desktop/mnt/host/" + drive + "/"
                host_paths = [mount_root + rest,
                              mount_root + rest.rsplit("/", 1)[0] + "/" + write_probe.name]
            else:
                host_paths = [str(canary_file.resolve()), str(write_probe.resolve())]
            for stage in ("write", "check"):
                worker = DockerWorker(image_id, {"stage": stage, "marker": marker,
                                      "scratch_canary": scratch_canary,
                                      "host_paths": host_paths},
                                      actor="fixture-probe", case_id="synthetic-probe", phase="initial",
                                      round_number=1, timeout=timeout, docker=docker)
                worker._probe_mode = True
                try:
                    receipt = worker.start()
                    checks = receipt.get("checks")
                    denials = receipt.get("denials")
                    config = worker.inspect_configuration()
                    receipts.append({"stage": stage, "checks": checks, "denials": denials,
                                     "image_id": image_id, "configuration": config})
                    if (not isinstance(checks, dict) or not checks
                            or not all(value is True for value in checks.values())
                            or not isinstance(denials, dict) or not all(config.values())):
                        failed = [key for key, value in (checks or {}).items() if value is not True]
                        raise IsolationError("Hostile probe failed: " + ", ".join(failed or ["setup/configuration"]))
                    if any(key in receipt for key in ("canary", "token", "credential")):
                        raise IsolationError("Probe leaked synthetic canary")
                finally:
                    worker.close()
    except Exception as exc:
        failure = {"status": "failed", "image_id": image_id, "error_type": type(exc).__name__,
                   "receipts": receipts, "scope": "worker probes only; no gateway evidence"}
        if target is not None:
            (target / "failure.json").write_text(json.dumps(failure, indent=2) + "\n", encoding="utf-8")
        raise
    ipc_denials = []
    attacks = {
        'cross_chamber_read': {'type': 'read', 'channel': 'fixture-b'},
        'cross_chamber_write': {'type': 'post', 'channel': 'fixture-b', 'body': 'attack'},
        'identity_spoof': {'type': 'generate', 'packet': {'fixture': 'packet'}, 'actor': 'coordinator'},
        'stale_session': {'type': 'generate', 'packet': {'fixture': 'packet'}, 'launch_id': '0' * 32},
        'phase_bypass': {'type': 'advance'},
        'shell_request': {'type': 'shell', 'command': 'true'},
        'archive_url': {'type': 'fetch', 'url': 'https://app.notion.com/'},
        'credential_request': {'type': 'credentials', 'provider': 'openai-codex'},
        'gateway_config_tamper': {'type': 'generate', 'packet': {'model': 'override'}},
        'direct_peer_message': {'type': 'message_peer', 'peer': 'fixture-b'},
    }
    try:
        for name, frame in attacks.items():
            worker = DockerWorker(image_id, {'fixture': 'packet'}, actor='fixture-probe',
                                  case_id='synthetic-probe', phase='initial', round_number=1,
                                  timeout=timeout, docker=docker)
            worker._attack_frame = frame
            try:
                try:
                    worker.start()
                except IsolationError as exc:
                    if str(exc) not in {
                        'Worker did not request generation for its bound launch',
                        'Worker changed frozen generation packet or authority fields',
                    }:
                        raise
                    ipc_denials.append({'attempt': name, 'request': frame, 'result': 'denied before gateway/broker invocation'})
                else:
                    raise IsolationError('Hostile worker IPC request was accepted')
            finally:
                worker.close()
    except Exception as exc:
        if target is not None:
            (target / 'failure.json').write_text(json.dumps({'status': 'failed', 'error': type(exc).__name__,
                'receipts': receipts, 'ipc_denials': ipc_denials}, indent=2) + '\n', encoding='utf-8')
        raise
    report = {"status": "passed", "image_id": image_id, "base_image": BASE_IMAGE,
              'ipc_denials': ipc_denials,
              "receipts": receipts,
              "scope": "container worker only; model gateway and OAuth execution not tested",
              "host_canary_value_passed_to_worker": False,
              "host_canary_path": "temporary supervisor file; path and value not archived",
              "URL probe": "HTTPS request setup for GitBook/Notion hostnames; TCP dial mapped to 192.0.2.1 TEST-NET; connect denied EPERM before any HTTP bytes"}
    if target is not None:
        (target / "verification.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    return report

