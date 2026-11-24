"""Cross-platform operator paths for chamber launch and doctor."""

from __future__ import annotations

import json
import platform
import shutil
from pathlib import Path

CODEX_VERSION = "0.162.1"
CODEX_CATALOG_HASH = "cb34a5114118cac100f66c00c6be0bc64ad9b7e8a61290dcedec33813de65e14"
LOCAL_CONFIG_NAME = "local.json"


def repo_root(start: Path | None = None) -> Path:
    """Return the repository root.

    Called with no argument, this file lives in ``scripts/``, one level down.
    An explicit path is already the repository root. Do not walk parents again:
    a shallow checkout such as ``/workspace`` has no ``parents[1]``, and a deep
    checkout would point ``.chamber-runtime`` outside the repository.
    """
    if start is None:
        return Path(__file__).resolve().parents[1]
    return Path(start).resolve()


def runtime_dir(root: Path | None = None) -> Path:
    return repo_root(root) / ".chamber-runtime"


def load_local_config(root: Path | None = None) -> dict:
    path = runtime_dir(root) / LOCAL_CONFIG_NAME
    if not path.is_file():
        return {}
    return json.loads(path.read_text(encoding="utf-8"))


def _path_from_config(config: dict, key: str, root: Path | None = None) -> Path | None:
    value = config.get(key)
    if not value:
        return None
    path = Path(value).expanduser()
    if not path.is_absolute():
        path = repo_root(root) / path
    return path if path.exists() else None


def discover_pi_package(config: dict | None = None, root: Path | None = None) -> Path | None:
    config = config or {}
    explicit = _path_from_config(config, "pi_package", root)
    if explicit and explicit.is_dir():
        return explicit.resolve()
    base = Path.home() / ".pi/agent/install/releases"
    if not base.is_dir():
        return None
    candidates = sorted(
        base.glob("*/node_modules/@earendil-works/pi-coding-agent"),
        key=lambda p: p.stat().st_mtime,
        reverse=True,
    )
    for candidate in candidates:
        if candidate.is_dir():
            return candidate.resolve()
    return None


def codex_install_dir(root: Path | None = None) -> Path:
    return runtime_dir(root) / "codex-current"


def codex_home_dir(root: Path | None = None) -> Path:
    return runtime_dir(root) / "codex-oauth-home"


def _codex_bin_names() -> tuple[str, ...]:
    if platform.system() == "Windows":
        return ("codex.cmd", "codex.exe", "codex")
    return ("codex",)


def discover_codex_cli_entry(install: Path) -> Path | None:
    if not install.is_dir():
        return None
    bin_dir = install / "node_modules" / ".bin"
    for name in _codex_bin_names():
        entry = bin_dir / name
        if entry.is_file():
            return entry.resolve()
    return None


def resolve_codex_native_binary(cli_entry: Path) -> Path:
    """Resolve npm shim to the pinned platform binary used by CodexOAuthGateway."""
    cli_entry = cli_entry.resolve()
    suffix = cli_entry.suffix.lower()
    node_modules = cli_entry.parent.parent
    if suffix == ".cmd":
        binary = (
            node_modules
            / "@openai"
            / "codex-win32-x64"
            / "vendor"
            / "x86_64-pc-windows-msvc"
            / "bin"
            / "codex.exe"
        )
        if binary.is_file():
            return binary.resolve()
        raise FileNotFoundError(f"Windows Codex binary missing under {node_modules / '@openai'}")
    if cli_entry.is_file() and ( _is_native_binary(cli_entry) or suffix == ".exe"):
        return cli_entry.resolve()
    if cli_entry.name == "codex" and not suffix:
        if cli_entry.is_file() and _is_native_binary(cli_entry):
            return cli_entry
        for pattern in (
            "@openai/codex-darwin-arm64/vendor/aarch64-apple-darwin/bin/codex",
            "@openai/codex-darwin-x64/vendor/x86_64-apple-darwin/bin/codex",
            "@openai/codex-linux-x64/vendor/x86_64-unknown-linux-gnu/bin/codex",
        ):
            binary = node_modules / pattern
            if binary.is_file():
                return binary.resolve()
        for match in sorted((node_modules / "@openai").glob("codex-*/vendor/*/bin/codex")):
            if match.is_file():
                return match.resolve()
    if cli_entry.is_file() and _is_native_binary(cli_entry):
        return cli_entry
    raise FileNotFoundError(f"Cannot resolve native Codex binary from {cli_entry}")


def _is_native_binary(path: Path) -> bool:
    if not path.is_file():
        return False
    if platform.system() == "Windows":
        return path.suffix.lower() == ".exe"
    return path.stat().st_mode & 0o111


def discover_codex_cli(config: dict | None = None, root: Path | None = None) -> Path | None:
    config = config or {}
    explicit = _path_from_config(config, "codex_cli", root)
    if explicit and explicit.is_file():
        return explicit.resolve()
    install = _path_from_config(config, "codex_install", root) or codex_install_dir(root)
    entry = discover_codex_cli_entry(install)
    if entry:
        return entry
    which = shutil.which("codex")
    if which:
        return Path(which).resolve()
    return None


def operator_config(root: Path | None = None, *, pi_package: Path | None = None) -> dict:
    root = repo_root(root)
    config = load_local_config(root)
    pi = pi_package or discover_pi_package(config)
    codex_cli = discover_codex_cli(config, root)
    codex_native = None
    codex_native_error = None
    if codex_cli:
        try:
            codex_native = resolve_codex_native_binary(codex_cli)
        except OSError as exc:
            codex_native_error = str(exc)
    home = _path_from_config(config, "codex_home", root) or codex_home_dir(root)
    return {
        "repo_root": str(root),
        "platform": platform.system(),
        "python_version": platform.python_version(),
        "codex_version_pin": CODEX_VERSION,
        "codex_catalog_hash": CODEX_CATALOG_HASH,
        "pi_package": str(pi) if pi else None,
        "codex_install": str(codex_install_dir(root)),
        "codex_cli": str(codex_cli) if codex_cli else None,
        "codex_native_binary": str(codex_native) if codex_native else None,
        "codex_native_error": codex_native_error,
        "codex_home": str(home),
        "local_config": str(runtime_dir(root) / LOCAL_CONFIG_NAME),
    }


def codex_gateway_paths(root: Path | None = None) -> tuple[Path, Path]:
    """Return (cli_entry, codex_home) for CodexOAuthGateway construction."""
    root = repo_root(root)
    config = load_local_config(root)
    cli = discover_codex_cli(config, root)
    if not cli:
        raise FileNotFoundError(
            "Codex CLI unavailable. Run: python -m scripts.bootstrap_codex "
            "then log in with dedicated CODEX_HOME (see docs/getting-started.md)."
        )
    home = _path_from_config(config, "codex_home", root) or codex_home_dir(root)
    home.mkdir(parents=True, exist_ok=True)
    return cli, home
