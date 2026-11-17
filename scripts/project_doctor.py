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
from scripts.chamber_schema import (
    SCHEMA_CAPABILITY_REPORT,
    SCHEMA_VERSION,
    schemas_dir,
    validate_document,
)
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
        return {"name": "node", "status": "fail", "detail": "node not on PATH", "required": False}
    completed = subprocess.run(
        ["node", "--version"], capture_output=True, text=True, check=False, timeout=15
    )
    ok = completed.returncode == 0
    return {
        "name": "node",
        "status": _status(ok),
        "detail": (completed.stdout or completed.stderr or "").strip(),
        "required": False,
    }


def check_docker() -> dict:
    if not shutil.which("docker"):
        return {
            "name": "docker",
            "status": "fail",
            "detail": "docker engine unavailable",
            "required": False,
        }
    try:
        completed = subprocess.run(
            ["docker", "version", "--format", "{{json .Server}}"],
            capture_output=True,
            text=True,
            check=False,
            timeout=20,
        )
    except (OSError, subprocess.TimeoutExpired) as exc:
        return {
            "name": "docker",
            "status": "fail",
            "detail": f"docker engine unavailable: {exc}",
            "required": False,
        }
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
    fetch_ok = fetch.returncode == 0
    branch_ok = branch.returncode == 0
    return {
        "name": "git",
        "status": "pass" if branch_ok and fetch_ok else "fail",
        "detail": {
            "branch": (branch.stdout or "").strip(),
            "dirty_files": len((dirty.stdout or "").splitlines()),
            "fetch": "ok" if fetch_ok else "failed",
            "fetch_detail": (fetch.stderr or fetch.stdout or "").strip()[-500:],
        },
        "required": False,
    }


def operator_path_next(missing: list[str]) -> list[str]:
    """Name the tool that is actually missing. Codex bootstrap does not install Pi."""
    steps: list[str] = []
    if "pi_package" in missing:
        steps.append(
            "pi_package: install Pi or set pi_package in .chamber-runtime/local.json "
            "(discovered under ~/.pi/agent/install/releases/*/node_modules/@earendil-works/pi-coding-agent). "
            "python -m scripts.bootstrap_codex does not install Pi."
        )
    if "codex_cli" in missing or "codex_native_binary" in missing:
        steps.append("codex: python -m scripts.bootstrap_codex")
    return steps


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
        "next": [] if ok else operator_path_next(missing),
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


FILING_PENDING_MARKERS = ("pending", "unverified")


def _filing_status_pending(value) -> bool:
    if isinstance(value, dict):
        return any(
            _filing_status_pending(key) or _filing_status_pending(item)
            for key, item in value.items()
        )
    if isinstance(value, list):
        return any(_filing_status_pending(item) for item in value)
    if isinstance(value, str):
        lowered = value.lower()
        return any(marker in lowered for marker in FILING_PENDING_MARKERS)
    return False


def scan_process_receipts(root: Path) -> dict:
    """Lightweight scan of process/ records for pending or unverified filing receipts."""
    process_dir = root / "process"
    if not process_dir.is_dir():
        return {
            "name": "process_receipts",
            "status": "skip",
            "detail": "process/ directory not found",
            "required": False,
        }
    records: dict[str, dict] = {}
    for path in sorted(process_dir.rglob("*receipts*.json")):
        if not path.is_file():
            continue
        record = path.parent.relative_to(process_dir).as_posix() or "process/"
        entry = records.setdefault(record, {"receipts": 0, "pending": 0, "unknown": 0})
        entry["receipts"] += 1
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, UnicodeDecodeError, json.JSONDecodeError):
            entry["unknown"] += 1
            continue
        if _filing_status_pending(data):
            entry["pending"] += 1
    pending = sorted(name for name, entry in records.items() if entry["pending"])
    unknown = sorted(name for name, entry in records.items() if entry["unknown"] and not entry["pending"])
    if pending:
        status = "fail"
    elif unknown:
        status = "skip"
    else:
        status = "pass"
    detail = {
        "records": len(records),
        "receipt_files": sum(entry["receipts"] for entry in records.values()),
        "pending_records": pending,
        "unknown_records": unknown,
    }
    return {"name": "process_receipts", "status": status, "detail": detail, "required": False}


def check_worktree_clean(root: Path) -> dict:
    if not shutil.which("git"):
        return {"name": "worktree", "status": "skip", "detail": "git not on PATH", "required": False}
    completed = subprocess.run(
        ["git", "status", "--porcelain"],
        cwd=root,
        capture_output=True,
        text=True,
        check=False,
    )
    if completed.returncode != 0:
        return {
            "name": "worktree",
            "status": "skip",
            "detail": f"git status failed: {(completed.stderr or '').strip()}",
            "required": False,
        }
    dirty = [line for line in (completed.stdout or "").splitlines() if line.strip()]
    if dirty:
        status = "fail"
        detail = {"dirty_files": len(dirty), "files": dirty[:10]}
    else:
        status = "pass"
        detail = "clean"
    return {"name": "worktree", "status": status, "detail": detail, "required": False}


def run_quick_summary() -> dict:
    root = repo_root()
    unittest_check = run_unittest(quick=True, tier=0)
    docker_check = check_docker()
    receipts = scan_process_receipts(root)
    worktree = check_worktree_clean(root)

    receipts_detail = receipts.get("detail")
    if isinstance(receipts_detail, dict):
        receipt_text = (
            f"{receipts_detail['records']} records, "
            f"{receipts_detail['receipt_files']} receipt files"
        )
        if receipts_detail["pending_records"]:
            receipt_text += f"; pending/unverified: {', '.join(receipts_detail['pending_records'])}"
        if receipts_detail["unknown_records"]:
            receipt_text += f"; unknown (malformed): {', '.join(receipts_detail['unknown_records'])}"
    else:
        receipt_text = str(receipts_detail)
    worktree_detail = worktree.get("detail")
    if isinstance(worktree_detail, dict):
        worktree_text = f"{worktree_detail['dirty_files']} dirty files"
    else:
        worktree_text = str(worktree_detail)
    docker_detail = docker_check.get("detail")
    docker_text = "reachable" if docker_check.get("status") == "pass" else "unreachable"
    if isinstance(docker_detail, str):
        docker_text = docker_detail

    lines = [
        ("unittest (quick subset, CHAMBER_SKIP_DOCKER=1)", unittest_check["status"], "")
    ]
    for label, status, detail in [
        ("docker daemon", docker_check["status"], docker_text),
        ("process filing receipts", receipts["status"], receipt_text),
        ("working tree", worktree["status"], worktree_text),
    ]:
        lines.append((label, f"advisory-{status}", detail))
    overall = "pass" if unittest_check["status"] == "pass" else "fail"
    return {"overall": overall, "lines": lines}


def print_quick_summary(summary: dict) -> None:
    print("Project doctor — quick health summary")
    print(f"  [{summary['lines'][0][1]}] {summary['lines'][0][0]}")
    print("advisory checks (do not affect overall):")
    for label, status, detail in summary["lines"][1:]:
        suffix = f": {detail}" if detail else ""
        print(f"  [{status}] {label}{suffix}")
    print(f"overall (unittest gate): {summary['overall']}")


def check_secure_gate() -> dict:
    return {
        "name": "secure_admission",
        "status": "skip",
        "detail": "blocked until isolated end-to-end evidence admitted",
        "doc": SECURE_RUNTIME_DOC,
        "required": False,
    }


def check_subagent_isolation() -> dict:
    return {
        "name": "subagent_isolation",
        "status": "skip",
        "detail": "shared Cursor/workspace subagents are collaborators, not isolated chamber workers",
        "doc": "docs/chambers.md",
        "required": False,
    }


def check_instruction_only_gate() -> dict:
    return {
        "name": "instruction_only_default",
        "status": "skip",
        "detail": "instruction-only persona trials require Michael's explicit choice; not default",
        "doc": "docs/chambers.md",
        "required": False,
    }


REPOSITORY_DOC_PATHS = (
    "AGENTS.md",
    "docs/chambers.md",
    "docs/coordinator-guide.md",
    "docs/getting-started.md",
    "docs/chamber-artifacts.md",
    "prompts/coordinator.md",
    "prompts/coordinator-bootstrap.md",
    "prompts/coordinator-codex.md",
    "prompts/coordinator-claude.md",
)


def check_repository_docs(root: Path) -> dict:
    required = [root / relative for relative in REPOSITORY_DOC_PATHS]
    missing = [p.relative_to(root).as_posix() for p in required if not p.is_file()]
    ok = not missing
    return {
        "name": "repository_docs",
        "status": _status(ok),
        "detail": {"missing": missing} if missing else "canonical coordinator entry paths present",
        "required": True,
    }


ARTIFACT_SCHEMA_NAMES = (
    "chamber-run-manifest.schema.json",
    "chamber-stage-receipt.schema.json",
    "coordinator-capability-report.schema.json",
)


def check_artifact_schemas(root: Path) -> dict:
    missing = []
    invalid = []
    for name in ARTIFACT_SCHEMA_NAMES:
        path = schemas_dir(root) / name
        if not path.is_file():
            missing.append(name)
            continue
        try:
            json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            invalid.append({"name": name, "error": str(exc)})
    ok = not missing and not invalid
    detail: object
    if ok:
        detail = ARTIFACT_SCHEMA_NAMES
    else:
        detail = {"schemas_dir": str(schemas_dir(root)), "missing": missing, "invalid": invalid}
    return {
        "name": "artifact_schemas",
        "status": _status(ok),
        "detail": detail,
        "required": True,
    }


def git_head(root: Path) -> str:
    completed = subprocess.run(
        ["git", "rev-parse", "HEAD"],
        cwd=root,
        capture_output=True,
        text=True,
        check=False,
    )
    return (completed.stdout or "").strip() or "unknown"


def default_blockers() -> list[dict]:
    return [
        {
            "id": "secure_admission",
            "summary": "Secure chamber runs remain fail-closed until isolated end-to-end evidence is admitted",
            "doc": SECURE_RUNTIME_DOC,
        },
        {
            "id": "subagent_isolation",
            "summary": "Shared-workspace subagents do not satisfy secure worker isolation",
            "doc": "docs/chambers.md",
        },
        {
            "id": "instruction_only_default",
            "summary": "Instruction-only trials require Michael's explicit choice",
            "doc": "docs/chambers.md",
        },
    ]


def run_unittest(quick: bool, tier: int) -> dict:
    env = os.environ.copy()
    if tier == 0:
        env["CHAMBER_SKIP_DOCKER"] = "1"
    else:
        # Tier 1 is the real container gate; an inherited skip must not weaken it.
        env.pop("CHAMBER_SKIP_DOCKER", None)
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
            "tests.test_chamber_schema",
            *( ["tests.test_chamber_isolation"] if tier >= 1 else [] ),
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
        env=env,
    )
    ok = completed.returncode == 0
    tail = "\n".join((completed.stdout + completed.stderr).splitlines()[-20:])
    return {
        "name": "unittest",
        "status": _status(ok),
        "detail": {"output": tail, "docker_tests": "skipped by tier 0" if tier == 0 else "selected"},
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


def evaluate_tier(checks: list[dict], tier: int, *, profile: str = "coordinator") -> bool:
    """Tier gates follow each check's ``required`` flag plus explicit tier rules.

    Node, Docker, Codex, and Pi stay non-blocking at tier 0 (``required`` false).
    Coordinator tier 0 still fails when repository docs, schemas, unittest,
    chamber_verify, or the chamber01 self-test fail. Tier 2 requires matching
    operator-path and OAuth checks for every explicitly selected route.
    """
    by_name = {check["name"]: check for check in checks}

    def must_pass(name: str) -> bool:
        check = by_name.get(name)
        return bool(check and check["status"] == "pass")

    for check in checks:
        if check.get("required") and check.get("status") != "pass":
            return False
    if not must_pass("python") or not must_pass("python_imports"):
        return False
    if profile == "coordinator":
        for name in ("repository_docs", "artifact_schemas"):
            if not must_pass(name):
                return False
    if tier >= 0:
        for name in ("unittest", "chamber_verify", "chamber01_self_test"):
            if not must_pass(name):
                return False
    if tier >= 1 and by_name.get("docker", {}).get("status") != "pass":
        return False
    if tier >= 2:
        paths = {check["name"][len("operator_path_"):] for check in checks
                 if check.get("name", "").startswith("operator_path_")}
        auth = {check["name"][len("oauth_"):] for check in checks
                if check.get("name", "").startswith("oauth_")}
        if not paths or paths != auth or paths - {"codex", "pi"}:
            return False
        for route in paths:
            if not must_pass(f"operator_path_{route}") or not must_pass(f"oauth_{route}"):
                return False
    return True


def build_report(
    tier: int,
    *,
    quick: bool,
    provider: str,
    providers: list[str] | None = None,
    model: str | None,
    fix: bool,
    profile: str,
) -> dict:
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
    if profile == "coordinator":
        checks.extend(
            [
                check_repository_docs(root),
                check_artifact_schemas(root),
                check_subagent_isolation(),
                check_instruction_only_gate(),
            ]
        )
    if tier >= 0:
        checks.append(run_unittest(quick, tier))
        checks.append(run_chamber_verify())
        checks.append(run_self_test())
    selected = list(dict.fromkeys(providers or ([provider] if provider else [])))
    invalid_routes = [route for route in selected if route not in {"codex", "pi"}]
    if tier >= 2 and (not selected or invalid_routes):
        detail = "tier 2 requires at least one --provider route" if not selected else "unsupported selected provider route"
        checks.append({"name": "selected_routes", "status": "fail", "detail": detail, "required": True})
    if tier >= 2:
        config = operator_config()
        for route in selected:
            if route in invalid_routes:
                continue
            path = config.get("pi_package") if route == "pi" else config.get("codex_cli") and config.get("codex_native_binary")
            checks.append({"name": f"operator_path_{route}", "status": _status(bool(path)), "detail": path or f"{route} route is not installed/configured", "required": True})
            checks.append(check_oauth(route, model if route == "pi" else None))
    else:
        checks.append({"name": "authentication_routes", "status": "skip", "detail": "authentication qualification runs only at tier 2", "required": False})

    ok = evaluate_tier(checks, tier, profile=profile)
    report = {
        "schema_version": SCHEMA_VERSION,
        "repo_root": str(root),
        "profile": profile,
        "tier": tier,
        "quick": bool(quick),
        "overall": "pass" if ok else "fail",
        "git_head": git_head(root),
        "blockers": default_blockers() if profile == "coordinator" else [],
        "tier_commands": TIER_COMMANDS,
        "checks": checks,
    }
    return report


def print_human(report: dict) -> None:
    print(
        f"Project doctor — tier {report['tier']} — {report['overall']} — quick={report.get('quick')}"
    )
    for check in report["checks"]:
        if check["name"] == "git":
            detail = check.get("detail")
            if isinstance(detail, dict) and detail.get("dirty_files"):
                print(f"  Working tree is dirty ({detail['dirty_files']} files).")
        suffix = ""
        if check.get("status") == "fail" and not check.get("required"):
            suffix = " (non-blocking)"
        if check["name"] == "operator_paths":
            shown = {"missing": check.get("missing") or [], "next": check.get("next") or []}
        else:
            shown = check.get("detail")
        print(f"  [{check['status']}] {check['name']}{suffix}: {shown}")
    if report["overall"] != "pass":
        print("Suggested next steps:")
        commands = report["tier_commands"].get(report["tier"], [])
        if commands is None:
            commands = report["tier_commands"].get(str(report["tier"]), [])
        for step in commands:
            print(f"  {step}")


def validate_report(report: dict, *, enforce: bool) -> list[str]:
    errors = validate_document(SCHEMA_CAPABILITY_REPORT, report)
    if enforce and errors:
        raise SystemExit(f"Capability report failed schema validation: {errors}")
    return errors


def write_report(path: Path, report: dict, *, schema_validate: bool) -> None:
    if schema_validate:
        validate_report(report, enforce=True)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(report, indent=2, default=str) + "\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true", help="Print JSON report")
    parser.add_argument("--tier", type=int, default=0, choices=(0, 1, 2), help="Required capability tier")
    parser.add_argument("--quick", action="store_true", help="Print a compact one-screen health summary (unittest quick subset, docker daemon, process filing receipts, working tree); with --json or --write-report, selects the unit-test subset inside the full report instead")
    parser.add_argument("--provider", choices=("codex", "pi"), action="append", help="Route to probe at tier 2; repeat to select multiple routes")
    parser.add_argument("--model", choices=("gpt-6-sol", "gpt-6-luna"), help="Pi model for OAuth probe")
    parser.add_argument(
        "--profile",
        choices=("coordinator", "operator"),
        default="coordinator",
        help="Coordinator includes filing/docs blockers; operator focuses on runtime tiers",
    )
    parser.add_argument(
        "--write-report",
        metavar="PATH",
        help="Write schema-validated JSON capability report to PATH",
    )
    parser.add_argument(
        "--schema-validate",
        action=argparse.BooleanOptionalAction,
        default=True,
        help="Validate JSON report against coordinator-capability-report schema (default: on)",
    )
    parser.add_argument(
        "--fix",
        action="store_true",
        help="Run safe bootstrap (project-local Codex npm install) before checks",
    )
    args = parser.parse_args()
    if args.quick and not args.json and not args.write_report:
        summary = run_quick_summary()
        print_quick_summary(summary)
        raise SystemExit(0 if summary["overall"] == "pass" else 1)
    report = build_report(
        args.tier,
        quick=args.quick,
        provider="",
        providers=args.provider,
        model=args.model,
        fix=args.fix,
        profile=args.profile,
    )
    if args.schema_validate and args.json:
        validate_report(report, enforce=True)
    if args.write_report:
        write_report(Path(args.write_report), report, schema_validate=args.schema_validate)
    if args.json:
        print(json.dumps(report, indent=2, default=str))
    else:
        print_human(report)
        if report.get("blockers"):
            print("Known blockers (coordinator):")
            for blocker in report["blockers"]:
                print(f"  - {blocker['id']}: {blocker['summary']}")
    raise SystemExit(0 if report["overall"] == "pass" else 1)


if __name__ == "__main__":
    main()
