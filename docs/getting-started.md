# Getting started — full chamber operator setup

Run all commands from the **repository root** (the directory that contains `AGENTS.md` and `scripts/`). Works on macOS and Windows (bash, zsh, or PowerShell).

For the usable real-data web entry, start with [Live research desk](live-research-desk.md) and `Open-Chamber.cmd`. It uses the installed native subscription route after bounded qualification and explicit NON-SECURE case consent. The offline commands below retain their original fake-only boundary.

## Prerequisites

| Tool | Purpose |
| --- | --- |
| Python 3.11+ | Broker, launcher, tests (stdlib only for chamber scripts) |
| Node.js + npm | Pi SDK gateway; project-local Codex install |
| Docker Desktop | Restricted worker containers (tier 1+) |
| ChatGPT OAuth | Codex and/or Pi model routes (tier 2+) |

Optional for coordinator filing: Cursor **Notion** plugin or `NOTION_TOKEN` / `NOTION_API_KEY` for API checks. Git access to publish via `origin/main` Git Sync.

## Coordinator tier 0

Coordinator preflight does not need `bootstrap_codex`, Node, Docker, or OAuth:

Start new infrastructure preparation with the [current offline path and support matrix](agent-infrastructure.md). Bootstrap/login and historical live launch commands below are optional operator actions, not required setup side effects. Existing local configuration must not be overwritten.

```bash
python -m scripts.project_doctor --profile coordinator --json --tier 0
```

`project_doctor --tier` accepts only `0`, `1`, and `2`. Tiers 3 and 4 below are operator commands, not doctor flags.

`--quick` selects the smaller unittest set while preserving every requested tier, profile, provider and `--fix` check. Human, JSON and saved-report output use the same qualification result; a quick tier-2 check still requires the selected routes and Docker. The former unittest-only CLI summary is retired.

## First-time bootstrap

### Bash / zsh

```bash
python -m scripts.bootstrap_codex
# Log in once into the dedicated home (do not use global CODEX_HOME):
#   CODEX_HOME=.chamber-runtime/codex-oauth-home <path-from-bootstrap> login
test -e .chamber-runtime/local.json || cp templates/chamber-local.example.json .chamber-runtime/local.json
# Edit local.json only if auto-discovery fails (Pi path, etc.)
python -m scripts.project_doctor --tier 0
```

### PowerShell

```powershell
python -m scripts.bootstrap_codex
# CODEX_HOME=.chamber-runtime/codex-oauth-home <path-from-bootstrap> login
if (-not (Test-Path -LiteralPath '.chamber-runtime/local.json')) {
    Copy-Item -LiteralPath 'templates/chamber-local.example.json' -Destination '.chamber-runtime/local.json'
}
python -m scripts.project_doctor --tier 0
```

Use `python -m scripts.project_doctor --fix --tier 0` to re-run the Codex npm install before checks.

On Windows, bootstrap resolves the installed `npm.cmd` to its adjacent `node_modules/npm/bin/npm-cli.js` and invokes that file with Node directly. Paths remain literal arguments without a command shell. An incomplete or nonstandard batch shim without that npm entry fails before installation; install a complete Node/npm distribution or expose a native npm executable.

## Preflight (single entry)

Coordinators (default profile includes docs/schemas blockers):

```bash
python -m scripts.project_doctor --profile coordinator --json --tier 0
python -m scripts.project_doctor --write-report .chamber-runtime/capability-report.json --tier 0
```

Operators (tier/OAuth focus):

```bash
python -m scripts.project_doctor --profile operator --json --tier 2 --provider codex
```

Artifact schemas: [`docs/chamber-artifacts.md`](chamber-artifacts.md). Platform roadmap: [`docs/orchestration/kanban.md`](orchestration/kanban.md).

Exit code `0` means the selected tier passed. JSON lists each check and suggested tier commands.

## Capability tiers

| Tier | Purpose | Representative commands |
| --- | --- | --- |
| 0 | Software only; no Docker or OAuth | `python -m unittest discover -s tests -v` (set `CHAMBER_SKIP_DOCKER=1` if Docker is off); `python -m scripts.chamber_verify --output .chamber-runtime/check-001`; `python process/chamber01/run_case.py --self-test` |
| 1 | Container boundary | `python -m scripts.chamber_launch build` then `verify-isolation` |
| 2 | Selected route auth/path inspection (explicit repeatable `--provider`; no generation) | `project_doctor --tier 2 --provider codex` |
| 3 | Complete registry-driven deterministic chamber (operator command, not a `--tier` value) | `python -m scripts.chamber_launch agent-synthetic --output .chamber-runtime/agents-001` (offline; no model calls) |
| 4 | Historical nine-justice case interface, separately authorized and **NON-SECURE** | `process/chamber01/run_case.py` is preserved history; it is not the current custom-agent operator or live qualification |

Deep operator commands, recovery, and receipts: [chamber-operator.md](chamber-operator.md). Secure case admission remains **blocked** until existing evidence gates pass; `secure-start` exits nonzero by design.

## Historical chamber01 driver (tier 4)

These commands document the preserved historical interface. They bypass the current custom-agent supervisor; use the registry-driven operator below for infrastructure verification. A new case requires separate authorization and provider/gateway qualification.

```bash
python process/chamber01/run_case.py --provider codex
python process/chamber01/run_case.py --provider pi --model gpt-6-sol --run-dir run-005
```

Historical completed simulation: [process/chamber01.md](../process/chamber01.md). Do not reuse completed run directories; each attempt gets a fresh folder.

## Registry-driven chamber operator (offline)

```bash
python -m scripts.chamber_ask --agent-synthetic --output .chamber-runtime/agents-001
python -m scripts.chamber_ask --agent-recover --output .chamber-runtime/agents-001
python -m scripts.chamber_ask --self-test
```

These commands use the same nine adopted definitions, frozen compiler, durable supervisor and broker as `chamber_launch agent-synthetic` / `agent-recover`. The complete deterministic fixture exercises independent preparation, three argument rounds, sealed ballots, tally and winning/separate briefs without inference. New runs accept a complete fake-only `--routes` map and optional `--scenario abstention|deadlock` or `--fault before-tally`; recovery uses its frozen manifest. Question, source, provider, research and viewer flags cannot be mixed into this route. Former question-driven live execution refuses before any authentication, source read, research, viewer or provider side effect. Retired `Case`/viewer helpers are test fixtures under `tests/legacy_chamber_ask.py`; the active operator exposes no direct gateway runner. Historical runs and `process/chamber01/run_case.py` remain preserved. Live provider and gateway qualification, plus separate case authorization, remain required. No secure or production admission follows from these tests.

## Cursor coordinator

1. Open this repository in Cursor.
2. Paste [prompts/coordinator-bootstrap.md](../prompts/coordinator-bootstrap.md) when starting coordinator work.
3. New process record: `python -m scripts.new_process_record setup-YYYY-MM-DD-slug "Title"`.
4. Follow [gitbook-metadata.md](gitbook-metadata.md) and [notion-process.md](notion-process.md) for publication and three-way filing receipts.

## Local config

Gitignored operator file: `.chamber-runtime/local.json` (see [templates/chamber-local.example.json](../templates/chamber-local.example.json)). Optional env vars: [templates/env.example](../templates/env.example).

## Platform notes

- **Codex** installs under `.chamber-runtime/codex-current/`; OAuth store is `.chamber-runtime/codex-oauth-home/` only.
- **Pi** SDK is auto-discovered under `~/.pi/agent/install/releases/*/.../pi-coding-agent` unless overridden in `local.json`.
- **Windows Docker** socket recovery (quarantine transient dirs) is documented in [chamber-operator.md](chamber-operator.md); macOS typically uses Docker Desktop without that step.
