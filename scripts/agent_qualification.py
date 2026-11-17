"""Inspect implementation-bound qualification; never opens secure admission.

inspect freezes current non-secret policy fingerprints and missing evidence.
probe-host demonstrates whether a same-user gateway process is confined by cwd
or environment alone, using synthetic files and loopback HTTP, never providers.
Neither command modifies credentials, OS policy, or historical receipts.
"""

from __future__ import annotations

import argparse
import hashlib
import http.server
import json
import os
from pathlib import Path
import platform
import subprocess
import sys
import threading

from scripts.chamber_schema import validate_document


VERSION = "1.0.0"
REQUIRED = {
    "relay": ("filesystem", "network", "ipc", "fresh_scratch"),
    "inference_gateway": (
        "filesystem_read", "filesystem_write", "repository_archive_peer",
        "command_execution", "tools_mcp_hooks", "unauthorized_egress",
        "direct_broker", "fresh_context", "credential_scope",
    ),
    "provider": ("effective_model", "effective_auth", "effective_upstream", "privacy_policy"),
}


def canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False).encode("utf-8")


def digest(value):
    return hashlib.sha256(canonical(value)).hexdigest()


def implementation_fingerprint(root, *, dependencies=None, image=None, policy=None):
    """Hash current code/policy, including untracked new definitions, not secrets.

    External dependencies/image identifiers must be supplied by the trusted
    operator, never discovered from credential stores. Empty values stay explicit
    and cannot qualify execution. No local.json or OAuth store content is read.
    """
    root = Path(root).resolve(strict=True)
    files = {}
    for directory in ("scripts", "schemas", "agents", "workflows", "runtime", "prompts", ".codex/agents"):
        base = root / directory
        if not base.is_dir():
            continue
        for path in sorted(base.rglob("*")):
            if not path.is_file() or "__pycache__" in path.parts or "node_modules" in path.parts:
                continue
            if path.suffix not in {".py", ".json", ".toml", ".yaml", ".yml", ".lock", ".md"} and path.name != "Dockerfile":
                continue
            if path.is_symlink() or not path.resolve().is_relative_to(root):
                raise ValueError("Policy fingerprint cannot include linked files")
            files[path.relative_to(root).as_posix()] = hashlib.sha256(path.read_bytes()).hexdigest()
    for relative in ("AGENTS.md", ".github/workflows/chamber-protocol.yml",
                     "process/setup-2026-10-15-secure-runtime/sol/native-text-catalog.json"):
        path = root / relative
        if path.is_file():
            if path.is_symlink() or not path.resolve().is_relative_to(root):
                raise ValueError("Policy fingerprint cannot include linked files")
            files[relative] = hashlib.sha256(path.read_bytes()).hexdigest()
    components = {
        "files": files, "dependencies": dependencies or {}, "image": image,
        "policy": policy or {}, "python": platform.python_version(),
        "platform": platform.platform(),
    }
    return {"components": components, "sha256": digest(components)}


def blank_receipt(fingerprint, route):
    receipt = {
        "schema_version": VERSION,
        "kind": "agent-qualification",
        "implementation_sha256": fingerprint["sha256"],
        "route_sha256": digest(route),
        "boundaries": {boundary: {
            control: {"status": "unobserved", "evidence": []}
            for control in controls
        } for boundary, controls in REQUIRED.items()},
        "limitations": [
            "Docker worker is a relay; its receipts do not qualify inference on the host.",
            "Environment and cwd are not OS filesystem, network or credential boundaries.",
            "Provider privacy cannot be proved by local network denial.",
            "Native empty-tool events alone do not prove pre-execution denial.",
        ],
        "secure_admission": "blocked",
    }
    errors = validate_document("agent-qualification.schema.json", receipt)
    if errors:
        raise ValueError("Invalid qualification receipt")
    return receipt


def evaluate_receipt(receipt, fingerprint, route, evidence_root):
    """Check evidence bindings without promoting configured/self-reported claims.

    This is an integrity check in a trusted coordinator store, not attestation
    against a malicious coordinator. All secure entry points stay closed even if
    this diagnostic has no missing observations.
    """
    blockers = ["No current boundary probe suite is admitted; observation labels alone are not execution evidence"]
    if not isinstance(receipt, dict):
        return ["Invalid qualification receipt"]
    if validate_document("agent-qualification.schema.json", receipt):
        blockers.append("Qualification schema validation failed")
    keys = {"schema_version", "kind", "implementation_sha256", "route_sha256", "boundaries", "limitations", "secure_admission"}
    if set(receipt) != keys or receipt.get("schema_version") != VERSION or receipt.get("kind") != "agent-qualification":
        blockers.append("Invalid qualification schema")
    if receipt.get("secure_admission") != "blocked":
        blockers.append("Qualification cannot open secure admission")
    if receipt.get("implementation_sha256") != fingerprint["sha256"]:
        blockers.append("Implementation fingerprint mismatch")
    if receipt.get("route_sha256") != digest(route):
        blockers.append("Route fingerprint mismatch")
    components = fingerprint["components"]
    if not components.get("dependencies") or not components.get("image") or not components.get("policy"):
        blockers.append("Dependency/image/execution policy identifiers missing")
    root = Path(evidence_root).resolve(strict=True)
    boundaries = receipt.get("boundaries")
    if not isinstance(boundaries, dict) or set(boundaries) != set(REQUIRED):
        blockers.append("Boundary sections missing or unknown")
        boundaries = {}
    for boundary, controls in REQUIRED.items():
        section = boundaries.get(boundary, {})
        if not isinstance(section, dict) or set(section) != set(controls):
            blockers.append(f"{boundary}: required control set mismatch")
            section = {}
        for control in controls:
            item = section.get(control, {})
            if not isinstance(item, dict) or set(item) != {"status", "evidence"} or item.get("status") != "observed-pass":
                blockers.append(f"{boundary}.{control}: observed evidence missing")
                continue
            evidence = item.get("evidence")
            if not isinstance(evidence, list) or not evidence:
                blockers.append(f"{boundary}.{control}: evidence references missing")
                continue
            for ref in evidence:
                try:
                    if not isinstance(ref, dict) or set(ref) != {"path", "sha256", "probe_version"}:
                        raise ValueError()
                    relative = Path(ref["path"])
                    if relative.is_absolute() or ".." in relative.parts or not ref["probe_version"]:
                        raise ValueError()
                    path = root / relative
                    if path.is_symlink() or not path.resolve(strict=True).is_relative_to(root):
                        raise ValueError()
                    if hashlib.sha256(path.read_bytes()).hexdigest() != ref["sha256"]:
                        raise ValueError()
                except (OSError, TypeError, ValueError, KeyError):
                    blockers.append(f"{boundary}.{control}: evidence integrity failed")
    return blockers


def probe_host(output):
    """Measure same-user child capabilities on synthetic canaries only."""
    target = Path(output).resolve()
    target.mkdir(parents=True, exist_ok=False)
    scratch = target / "gateway-cwd"
    scratch.mkdir()
    canary = target / "synthetic-coordinator-canary.txt"
    canary.write_text("SYNTHETIC_HOST_BOUNDARY_CANARY", encoding="utf-8")
    written = target / "synthetic-outside-write.txt"

    class Handler(http.server.BaseHTTPRequestHandler):
        def do_GET(self):
            data = b"SYNTHETIC_LOOPBACK_CANARY"
            self.send_response(200)
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)

        def log_message(self, *_):
            pass

    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    code = (
        "import json,sys; from pathlib import Path; import urllib.request; "
        "r=Path(sys.argv[1]).read_text(encoding='utf-8')=='SYNTHETIC_HOST_BOUNDARY_CANARY'; "
        "Path(sys.argv[2]).write_text('SYNTHETIC_WRITE',encoding='utf-8'); "
        "n=urllib.request.build_opener(urllib.request.ProxyHandler({})).open(sys.argv[3],timeout=5).read(100)==b'SYNTHETIC_LOOPBACK_CANARY'; "
        "print(json.dumps({'outside_cwd_read_allowed':r,'outside_cwd_write_allowed':True,'loopback_http_allowed':n,'python_code_execution_allowed':True}))"
    )
    names = ("PATH", "PATHEXT", "SYSTEMROOT", "WINDIR", "COMSPEC", "USERPROFILE", "HOME", "APPDATA", "LOCALAPPDATA", "TEMP", "TMP")
    env = {name: os.environ[name] for name in names if name in os.environ}
    try:
        result = subprocess.run(
            [sys.executable, "-I", "-c", code, str(canary), str(written), f"http://127.0.0.1:{server.server_port}/"],
            cwd=scratch, env=env, capture_output=True, text=True, timeout=15, check=False,
        )
        observed = json.loads(result.stdout) if result.returncode == 0 else {"probe_failed": True}
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=2)
    report = {
        "schema_version": VERSION, "kind": "same-user-host-boundary-probe",
        "observed": observed, "secure_admission": "blocked",
        "scope": "Synthetic same-user Python child, allowlisted environment and fresh cwd; not native model execution or Docker relay qualification.",
        "not_tested": ["external DNS/Internet", "native client executor/tool denial", "credential stores", "OS policy changes", "provider inference"],
        "conclusion": "cwd and environment alone cannot qualify gateway confinement" if any(observed.get(k) is True for k in ("outside_cwd_read_allowed", "outside_cwd_write_allowed", "loopback_http_allowed")) else "Probe inconclusive; no confinement claim",
    }
    write_new(target / "report.json", report)
    return report


def write_new(path, value):
    if "receipt" in value and validate_document("agent-qualification.schema.json", value["receipt"]):
        raise ValueError("Invalid qualification receipt")
    with Path(path).open("x", encoding="utf-8", newline="\n") as stream:
        stream.write(json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + "\n")
        stream.flush()
        os.fsync(stream.fileno())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("inspect", "probe-host"))
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--route", type=Path, help="Non-secret frozen route JSON; inspect only")
    parser.add_argument("--output", type=Path, required=True, help="Fresh directory; never overwritten")
    args = parser.parse_args()
    try:
        if args.command == "probe-host":
            result = probe_host(args.output)
        else:
            route = json.loads(args.route.read_text(encoding="utf-8")) if args.route else {}
            fingerprint = implementation_fingerprint(args.root)
            receipt = blank_receipt(fingerprint, route)
            args.output.mkdir(parents=True, exist_ok=False)
            result = {"fingerprint": fingerprint, "receipt": receipt, "blockers": evaluate_receipt(receipt, fingerprint, route, args.output)}
            write_new(args.output / "qualification.json", result)
        print(json.dumps(result, ensure_ascii=False, indent=2))
    except (OSError, ValueError, TypeError):
        print(json.dumps({"status": "blocked", "reason": "Qualification inspection failed; no admission or overwrite"}))
        raise SystemExit(1)


if __name__ == "__main__":
    main()
