# Coordinator guide — tool-agnostic entry

Version 1.0.0, 19 October 2026. Michael is sole author. This page is the **canonical coordinator hub** for AI Outcomes chamber and filing work in this repository. Host-specific paste prompts point here; they do not duplicate policy.

## Start here

For the real-data local web app, use [the live research desk](live-research-desk.md) and `Open-Chamber.cmd`. Michael authorized NON-SECURE research on 24 November 2026. The new supervised native route preserves the existing secure refusal and offline commands; current qualification and exact per-case consent are required. The old direct-gateway runner remains retired.

1. Read [`AGENTS.md`](../AGENTS.md), [`docs/gitbook-metadata.md`](gitbook-metadata.md), [`docs/project-brief.md`](project-brief.md), and [`docs/legal-research-method.md`](legal-research-method.md).
2. Paste [`prompts/coordinator-bootstrap.md`](../prompts/coordinator-bootstrap.md) when opening a coordinator session in Cursor or another host.
3. Run preflight: `python -m scripts.project_doctor --json --profile coordinator --tier 0`
4. For container/OAuth operator setup, follow [`getting-started.md`](getting-started.md).

New process record: `python -m scripts.new_process_record setup-YYYY-MM-DD-slug "Title"`.

## Three independent axes

Changing one axis must not silently change the others.

| Axis | What it is | Examples in this repo |
| --- | --- | --- |
| **Host** | Application that runs the coordinator or worker CLI | Cursor, Codex CLI, Claude Code, manual operator |
| **Model backend** | OAuth/API route that performs text inference | Project-local Codex, Pi SDK (`codex`, `pi` in launch) |
| **Isolation** | OS/process boundary for workers | Docker packet relay (`chamber_isolation`); secure admission **blocked** until evidence |

Current execution/support matrix and complete nine-agent offline operator: [agent infrastructure](agent-infrastructure.md). Use `python -m scripts.chamber_launch agent-synthetic --output <fresh directory>` and `agent-recover --output <existing directory>`, or the equivalent `chamber_ask --agent-synthetic` / `--agent-recover` commands with `--output`. Definitions drive the compiler, bounded supervisor and real broker throughout all chamber stages. Former direct-gateway `synthetic` / `synthetic-branch` and question-driven `chamber_ask` execution refuse before provider construction. The separate [live research desk](live-research-desk.md) admits only its currently checked native subscription route in explicitly NON-SECURE mode. OpenRouter/Claude and secure admission remain blocked. Do not infer support from a host model menu or historical receipt.

## Permissions

| Role | May use | Must not |
| --- | --- | --- |
| **Coordinator** | Repository read/write, Git, packet prep, broker (`chamber_forum` / `BrokerRuntime`), filing (Notion/Git/GitBook), optional MCP | Impersonate drafting personas; claim secure isolation without receipts |
| **Drafting persona / clerk / justice** | Frozen packet text only | Tools, browsing, files, peer messaging, Notion/GitBook |
| **Cursor subagents** | Same tool surface as parent (implementation collaborators) | **Not** isolated chamber workers — see [`chambers.md`](chambers.md) |

Coordinator research must satisfy [`persona-research.md`](persona-research.md). Use Academic Research Suite when the host has it. If it is absent, record that limit. Do not drop provenance, locators, or read-scope.

## Chamber workflow (default)

[`docs/chambers.md`](chambers.md), [`prompts/chamber-dispatch.md`](../prompts/chamber-dispatch.md), [`templates/chamber-case.md`](../templates/chamber-case.md).

Nine v0.1 jury composites are confirmed; panel equals jury. Michael adopts additions; voting count stays odd. Secure runs remain **fail-closed** until isolated runner evidence is admitted. Instruction-only trials require Michael's explicit choice.

File transport for a synthetic protocol fixture is [`chamber-manual-transport.md`](chamber-manual-transport.md): `export-stage` / `import-stage` through the coordinator and `BrokerRuntime`. That path is not a Cursor subagent dispatch and not a secure run.

## Artifacts and schemas

Run manifests, stage receipts, and capability reports use versioned JSON under [`schemas/`](../schemas/). Policy: [`chamber-artifacts.md`](chamber-artifacts.md).

## Operator vs coordinator preflight

| Profile | Command |
| --- | --- |
| Coordinator (default) | `python -m scripts.project_doctor --profile coordinator --json` |
| Operator / tier focus | `python -m scripts.project_doctor --profile operator --json --tier 2` |

Write a filing copy: `--write-report .chamber-runtime/capability-report.json`

## Status dashboards

Three read-only operator commands (no writes, no transport):

- `python -m scripts.claim_disposition process/chamber01/claim-dispositions.md` — human-verification disposition tally
- `python -m scripts.filing_status` — three-destination filing dashboard over `process/` receipts
- `python -m scripts.runtime_retention` — stale `.chamber-runtime` store quarantine dry-run (never deletes)

## Filing

Completed archive reading and future storage: [run library](chamber-run-library.md). Use the offline static edition. The former metadata-only live status viewer was retired with the question runner on 2026-11-19 (P02) and now refuses; do not revive it as a reader. Human claim disposition and run-filing confirmation remain separate.

[`docs/notion-process.md`](notion-process.md). Track Notion read-back, GitHub publication, and live GitBook rendering **separately**.

## Roadmap and board

Implementation stages for the tool-agnostic platform: [`docs/orchestration/kanban.md`](orchestration/kanban.md) and [`writing/tool-agnostic-work-plan-v0.1.md`](../writing/tool-agnostic-work-plan-v0.1.md).

## Host-specific entry (pointers only)

- Cursor: [`prompts/coordinator-bootstrap.md`](../prompts/coordinator-bootstrap.md)
- Codex CLI: [`prompts/coordinator-codex.md`](../prompts/coordinator-codex.md)
- Claude Code: [`prompts/coordinator-claude.md`](../prompts/coordinator-claude.md)

Optional Codex host adapters remain under `.codex/agents/`; canonical instructions stay in this repository.
