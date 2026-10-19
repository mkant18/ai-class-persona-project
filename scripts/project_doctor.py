"""Unified preflight for chamber operator and coordinator setup."""

from __future__ import annotations

import argparse
import json
import os
import platform
import secrets
import shutil
import subprocess
import sys
from pathlib import Path

from scripts.chamber_gateway import GatewayError
from scripts.chamber_launch import default_pi_package, session_gateway, select_session
from scripts.project_config import operator_config, repo_root

NOTION_PROCESS_URL = "https://app.notion.com/p/3f9550ccf4a7813a8e4dc51ccc582f48"
SECURE_RUNTIME_DOC = "process/setup-2026-10-15-secure-runtime.md"

TIER_COMMANDS = {
    0: [
        "python -m unittest discover -s tests -v",
        "python -m scripts.chamber_verify --output .chamber-runtime/check-001",
        "python process/chamber01/run_case.py --self-test",
    ],
    1: [
        "python -m scripts.chamber_launch build",
        "python -m scripts.chamber_launch verify-isolation --image <from-build> --output .chamber-runtime/isolation-001",
    ],
    2: [
        "python -m scripts.chamber_launch oauth-check --provider codex",
        "python -m scripts.chamber_launch verify-gateway --provider codex --output .chamber-runtime/gateway-001",
    ],
}


def _status(ok: bool | None) -> str:
    if ok is True:
        return "pass"
    if ok is False:
        return "fail"
    return "skip"


def check_python() -> dict:
    version = platform.python_version_tuple()
    major, minor = int(version[0]), int(version[1])
    ok = major >= 3 and minor >= 11
    return {
        "name": "python",
        "status": _status(ok),
        "detail": platform.python_version(),
        "required": True,
    }


def check_imports() -> dict:
    try:
        import scripts.chamber_runtime  # noqa: F401
        import scripts.chamber_gateway  # noqa: F401
        import scripts.project_config  # noqa: F401
        ok = True
        detail = "scripts package imports"
    except ImportError as exc:
        ok = False
        detail = str(exc)
    return {"name": "python_imports", "status": _status(ok), "detail": detail, "required": True}


def check_node() -> dict:
    path = shutil.which("node")
    if not path:
        return {"name": "node", "status": "fail", "detail": "node not on PATH", "required": True}
    completed = subprocess.run(
        ["node", "--version"], capture_output=True, text=True, check=False, timeout=15
    )
    ok = completed.returncode == 0
    return {
        "name": "node",
        "status": _status(ok),
        "detail": (completed.stdout or completed.stderr or "").strip(),
        "required": True,
    }


def check_docker() -> dict:
    completed = subprocess.run(
        ["docker", "version", "--format", "{{json .Server}}"],
        capture_output=True,
        text=True,
        check=False,
        timeout=20,
    )
    if completed.returncode != 0:
        return {
            "name": "docker",
            "status": "fail",
            "detail": "docker engine unavailable",
            "required": False,
        }
    try:
        detail = json.loads(completed.stdout)
    except json.JSONDecodeError:
        detail = completed.stdout.strip()
    return {"name": "docker", "status": "pass", "detail": detail, "required": False}


def check_git(root: Path) -> dict:
    if not shutil.which("git"):
        return {"name": "git", "status": "skip", "detail": "git not on PATH", "required": False}
    branch = subprocess.run(
        ["git", "rev-parse", "--abbrev-ref", "HEAD"],
        cwd=root,
        capture_output=True,
        text=True,
        check=False,
    )
    dirty = subprocess.run(
        ["git", "status", "--porcelain"],
        cwd=root,
        capture_output=True,
        text=True,
        check=False,
    )
    fetch = subprocess.run(
        ["git", "fetch", "origin"],
        cwd=root,
        capture_output=True,
        text=True,
        check=False,
        timeout=60,
    )
    return {
        "name": "git",
        "status": "pass" if branch.returncode == 0 else "fail",
        "detail": {
            "branch": (branch.stdout or "").strip(),
            "dirty_files": len((dirty.stdout or "").splitlines()),
            "fetch": "ok" if fetch.returncode == 0 else "failed",
        },
        "required": False,
    }


def check_operator_paths() -> dict:
    config = operator_config()
    missing = []
    if not config.get("pi_package"):
        missing.append("pi_package")
    if not config.get("codex_cli"):
        missing.append("codex_cli")
    if not config.get("codex_native_binary"):
        missing.append("codex_native_binary")
    ok = not missing
    return {
        "name": "operator_paths",
        "status": _status(ok),
        "detail": config,
        "missing": missing,
        "required": False,
        "next": [] if ok else ["python -m scripts.bootstrap_codex"],
    }


def check_oauth(provider: str, model: str | None) -> dict:
    selection = select_session(provider, model)
    try:
        gateway = session_gateway(selection, default_pi_package())
        receipt = gateway.check()
        ok = True
        detail = receipt
    except (GatewayError, EOFError, ValueError, FileNotFoundError) as exc:
        ok = False
        detail = str(exc)
    return {
        "name": f"oauth_{provider}",
        "status": _status(ok),
        "detail": detail,
        "required": False,
    }


def check_notion_env() -> dict:
    token = os.environ.get("NOTION_TOKEN") or os.environ.get("NOTION_API_KEY")
    if token:
        return {
            "name": "notion",
            "status": "pass",
            "detail": "NOTION_TOKEN or NOTION_API_KEY set (MCP may still need Cursor plugin)",
            "required": False,
        }
    return {
        "name": "notion",
        "status": "skip",
        "detail": f"pending; mirror required per docs/notion-process.md ({NOTION_PROCESS_URL})",
        "required": False,
    }


def check_secure_gate() -> dict:
    return {
        "name": "secure_admission",
        "status": "skip",
        "detail": "blocked until isolated end-to-end evidence admitted",
        "doc": SECURE_RUNTIME_DOC,
        "required": False,
    }


def run_unittest(quick: bool) -> dict:
    env = os.environ.copy()
    if not shutil.which("docker"):
        env["CHAMBER_SKIP_DOCKER"] = "1"
    if quick:
        command = [
            sys.executable,
            "-m",
            "unittest",
            "tests.test_chamber_forum",
            "tests.test_chamber_runtime",
            "tests.test_chamber_gateway",
            "tests.test_chamber_launch",
            "tests.test_chamber_security_review",
            "-v",
        ]
    else:
        command = [sys.executable, "-m", "unittest", "discover", "-s", "tests", "-v"]
    completed = subprocess.run(
        command,
        cwd=repo_root(),
        capture_output=True,
        text=True,
        check=False,
        timeout=600,
    )
    ok = completed.returncode == 0
    tail = "\n".join((completed.stdout + completed.stderr).splitlines()[-20:])
    return {
        "name": "unittest",
        "status": _status(ok),
        "detail": tail,
        "required": True,
    }


def run_chamber_verify() -> dict:
    root = repo_root()
    runtime = root / ".chamber-runtime"
    runtime.mkdir(parents=True, exist_ok=True)
    out = runtime / f"doctor-verify-{secrets.token_hex(8)}"
    while out.exists():
        out = runtime / f"doctor-verify-{secrets.token_hex(8)}"
    completed = subprocess.run(
        [sys.executable, "-m", "scripts.chamber_verify", "--output", str(out)],
        cwd=root,
        capture_output=True,
        text=True,
        check=False,
        timeout=120,
    )
    ok = completed.returncode == 0
    return {
        "name": "chamber_verify",
        "status": _status(ok),
        "detail": (completed.stdout or completed.stderr)[-2000:],
        "output_dir": str(out),
        "required": True,
    }


def run_self_test() -> dict:
    completed = subprocess.run(
        [sys.executable, "process/chamber01/run_case.py", "--self-test"],
        cwd=repo_root(),
        capture_output=True,
        text=True,
        check=False,
        timeout=180,
    )
    ok = completed.returncode == 0 and "Software orchestration self-test passed" in (
        completed.stdout + completed.stderr
    )
    return {
        "name": "chamber01_self_test",
        "status": _status(ok),
        "detail": (completed.stdout or completed.stderr)[-1500:],
        "required": True,
    }


def run_bootstrap_codex() -> dict:
    completed = subprocess.run(
        [sys.executable, "-m", "scripts.bootstrap_codex", "--json"],
        cwd=repo_root(),
        capture_output=True,
        text=True,
        check=False,
        timeout=300,
    )
    ok = completed.returncode == 0
    return {
        "name": "bootstrap_codex",
        "status": _status(ok),
        "detail": completed.stdout if ok else (completed.stderr or completed.stdout),
        "required": False,
    }


def evaluate_tier(checks: list[dict], tier: int) -> bool:
    by_name = {check["name"]: check for check in checks}

    def must_pass(name: str) -> bool:
        check = by_name.get(name)
        return bool(check and check["status"] == "pass")

    if not must_pass("python") or not must_pass("python_imports"):
        return False
    if tier >= 0:
        for name in ("unittest", "chamber_verify", "chamber01_self_test"):
            if not must_pass(name):
                return False
    if tier >= 1 and by_name.get("docker", {}).get("status") != "pass":
        return False
    if tier >= 2:
        if not must_pass("operator_paths"):
            return False
        for name in ("oauth_codex", "oauth_pi"):
            if not must_pass(name):
                return False
    return True


def build_report(tier: int, *, quick: bool, provider: str, model: str | None, fix: bool) -> dict:
    root = repo_root()
    checks: list[dict] = []
    if fix:
        checks.append(run_bootstrap_codex())
    checks.extend(
        [
            check_python(),
            check_imports(),
            check_node(),
            check_git(root),
            check_operator_paths(),
            check_docker(),
            check_notion_env(),
            check_secure_gate(),
        ]
    )
    if tier >= 0:
        checks.append(run_unittest(quick))
        checks.append(run_chamber_verify())
        checks.append(run_self_test())
    if tier >= 2:
        checks.append(check_oauth("codex", None))
        checks.append(check_oauth("pi", model or "gpt-6-sol"))
    elif provider:
        checks.append(check_oauth(provider, model))

    ok = evaluate_tier(checks, tier)
    return {
        "repo_root": str(root),
        "tier": tier,
        "overall": "pass" if ok else "fail",
        "tier_commands": TIER_COMMANDS,
        "checks": checks,
    }


def print_human(report: dict) -> None:
    print(f"Project doctor — tier {report['tier']} — {report['overall']}")
    for check in report["checks"]:
        print(f"  [{check['status']}] {check['name']}: {check.get('detail') if check['name'] != 'operator_paths' else 'see JSON'}")
    if report["overall"] != "pass":
        print("Suggested next steps:")
        for step in report["tier_commands"].get(report["tier"], []):
            print(f"  {step}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true", help="Print JSON report")
    parser.add_argument("--tier", type=int, default=0, choices=(0, 1, 2), help="Required capability tier")
    parser.add_argument("--quick", action="store_true", help="Run subset of unit tests")
    parser.add_argument("--provider", choices=("codex", "pi"), help="Optional OAuth probe")
    parser.add_argument("--model", choices=("gpt-6-sol", "gpt-6-luna"), help="Pi model for OAuth probe")
    parser.add_argument(
        "--fix",
        action="store_true",
        help="Run safe bootstrap (project-local Codex npm install) before checks",
    )
    args = parser.parse_args()
    report = build_report(
        args.tier,
        quick=args.quick,
        provider=args.provider or "",
        model=args.model,
        fix=args.fix,
    )
    if args.json:
        print(json.dumps(report, indent=2, default=str))
    else:
        print_human(report)
    raise SystemExit(0 if report["overall"] == "pass" else 1)


if __name__ == "__main__":
    main()
