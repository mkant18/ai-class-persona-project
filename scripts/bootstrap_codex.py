"""Install pinned project-local Codex CLI for chamber OAuth gateway."""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path

from scripts.project_config import (
    CODEX_VERSION,
    codex_home_dir,
    codex_install_dir,
    discover_codex_cli_entry,
    operator_config,
    repo_root,
    resolve_codex_native_binary,
)


def npm_command(*args: str) -> list[str]:
    """Resolve npm without invoking a Windows command shell."""
    launcher = shutil.which("npm")
    if not launcher:
        raise RuntimeError("npm not found; install Node.js with npm before bootstrap")
    path = Path(launcher)
    if path.suffix.lower() in {".cmd", ".bat"}:
        cli = path.parent / "node_modules" / "npm" / "bin" / "npm-cli.js"
        if not cli.is_file():
            raise RuntimeError(f"npm-cli.js not found beside the npm launcher: {cli}")
        sibling = path.parent / "node.exe"
        node = str(sibling) if sibling.is_file() else shutil.which("node")
        if not node or Path(node).suffix.lower() in {".cmd", ".bat"}:
            raise RuntimeError("Node executable not found for npm-cli.js")
        return [node, str(cli), *args]
    return [launcher, *args]


def install_codex(root: Path) -> dict:
    install = codex_install_dir(root)
    package = f"@openai/codex@{CODEX_VERSION}"
    command = npm_command("install", "--prefix", str(install), package)
    install.mkdir(parents=True, exist_ok=True)
    completed = subprocess.run(command, capture_output=True, text=True, check=False)
    if completed.returncode != 0:
        raise RuntimeError(
            "npm install failed. Ensure Node.js is installed.\n"
            + (completed.stderr or completed.stdout or "")
        )
    entry = discover_codex_cli_entry(install)
    if not entry:
        raise RuntimeError(f"Codex CLI not found after install under {install}")
    native = resolve_codex_native_binary(entry)
    home = codex_home_dir(root)
    home.mkdir(parents=True, exist_ok=True)
    return {
        "codex_install": str(install),
        "codex_cli": str(entry),
        "codex_native_binary": str(native),
        "codex_home": str(home),
        "codex_version": CODEX_VERSION,
        "login_hint": (
            f"CODEX_HOME={home} {native} login "
            "(ChatGPT OAuth into dedicated home; never copy global credentials)"
        ),
    }


AFTER_INSTALL_LINES = (
    "Coordinator preflight does not need this Codex install: "
    "python -m scripts.project_doctor --profile coordinator --json --tier 0",
    "Codex OAuth check only (Pi is separate; doctor tier 2 still requires both "
    "oauth_codex and oauth_pi): python -m scripts.chamber_launch oauth-check --provider codex",
)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true", help="Print machine-readable result")
    args = parser.parse_args()
    root = repo_root()
    try:
        result = install_codex(root)
        result["operator"] = operator_config(root)
    except (OSError, RuntimeError, subprocess.SubprocessError) as exc:
        payload = {"status": "failed", "error": str(exc)}
        print(json.dumps(payload, indent=2))
        raise SystemExit(1) from exc
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print("Codex bootstrap complete.")
        for key in ("codex_cli", "codex_native_binary", "codex_home"):
            print(f"  {key}: {result[key]}")
        print(f"  Next: {result['login_hint']}")
        for line in AFTER_INSTALL_LINES:
            print(f"  Then: {line}")
    return 0


if __name__ == "__main__":
    sys.exit(main() or 0)
