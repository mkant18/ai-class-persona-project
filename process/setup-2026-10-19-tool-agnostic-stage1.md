# setup-2026-10-19-tool-agnostic-stage1 — Stage 1 portable entry and artifact schemas

Date and timezone: 2026-10-19 12:24 EDT
Kind: setup
Status: sync pending
Notion parent: https://app.notion.com/p/3f9550ccf4a7813a8e4dc51ccc582f48
Notion child URL: https://app.notion.com/p/3fe550ccf4a78192b069d7abaeb23ec4
Last verified sync: not re-verified for this audit revision
Repository and base commit: fix commit SHA is the `git_head` of [capability-report-v1.json](setup-2026-10-19-tool-agnostic-stage1/capability-report-v1.json). That report is generated on a clean checkout of the commit that contains these fixes. This record and the report are added in the following evidence commit, so `git_head` is the parent.

Request and scope: Stage 1 audit fixes Michael accepted on 2026-10-19. Schema contract and doctor truthfulness before Stage 2. No Stage 2 design, no secure-run authorization, no new case question, no persona adoption, no manuscript conclusion.

Audited commit: `646e672` (Stage 1 portable coordinator entry, schemas, doctor, Kanban).

Changes and rationale: Default stage receipts now validate when `output_sha256` is null, and `completion_state: pass` without a 64-hex hash does not. `additionalProperties` schemas are applied to extra values, so a non-array `tier_commands` entry fails. New run manifests reject security-claim keys (`secure`, `isolated`, `isolated_end_to_end`, `isolation_verified`), require `instruction_only_authorization` when mode is `instruction-only`, and require non-empty `filing_receipts.notion_readback` and `filing_receipts.git_publication` before `filing_status: synced`. Default filing status stays `pending`. Ordinary legacy keys (`clerks`, `driver_sha256`) still validate. `process/chamber01/run-004/manifest.json` is `legacy_pre_schema` and was not migrated.

`evaluate_tier` honors `required`. Tier 0 passes when node, Codex, Pi, and Docker fail, and fails when repository docs, artifact schemas, unittest, `chamber_verify`, or the chamber01 self-test fail. `node.required` is false at doctor tiers 0–2. Human output marks non-blocking failures and a dirty tree. `git` fails when `git fetch origin` fails. `operator_paths.next` names the missing tool. Codex-only bootstrap points at coordinator tier 0 and a Codex OAuth check; it does not send the operator to coordinator tier 2. Tier 2 still requires both `oauth_codex` and `oauth_pi`.

`repository_docs` requires `docs/chamber-artifacts.md`, `prompts/coordinator.md`, `prompts/coordinator-bootstrap.md`, `prompts/coordinator-codex.md`, and `prompts/coordinator-claude.md`. `artifact_schemas` parses each schema with `json.loads`. Capability reports include `quick`. `--schema-validate` stays on for JSON and `--write-report`.

`repo_root` no longer walks parents when the caller already passed the repository root. That walk crashed on `/workspace` and, on a deep checkout, pointed `.chamber-runtime` outside the repository. Missing `docker` is a failed non-blocking check instead of a crash. The launch test that constructs a Codex gateway uses a PATH stand-in when no Codex CLI is installed, so the suite runs without Codex.

Decisions by Michael versus proposals: Michael accepted this audit-fix list. No new research conclusion, persona adoption, or case question. Secure admission stays fail-closed. Instruction-only mode still requires his explicit choice on the artifact. The uncommitted Kanban diff labeled `red-team-kanban-2026-10-19` was not in this worktree at `646e672` (clean tree, no stash). Nothing from that label was reverted because it was not present. Filing status on the committed board was corrected: TAP-S1's gate is code-only; TAP-S1-FILING stays in `review` until Notion read-back and `origin/main` publication are confirmed. TAP-S5 stays `blocked`.

## Exact inputs and artifacts

| Artifact | Purpose |
| --- | --- |
| `docs/coordinator-guide.md` | Canonical coordinator hub; Academic Research Suite when the host has it |
| `docs/chamber-artifacts.md` | Schema rules; pre-schema archives are `legacy_pre_schema` |
| `docs/orchestration/kanban.md`, `cards.json` | Code gate versus publication gate |
| `schemas/*.schema.json` | Null output hash, filing receipts, `quick` |
| `scripts/chamber_schema.py` | Validator and manifest contract |
| `scripts/project_doctor.py` | Tier 0 truthfulness |
| `scripts/project_config.py` | Repository root used as given |
| `scripts/bootstrap_codex.py` | Tier 0 and Codex OAuth next steps |
| `tests/test_chamber_schema.py`, `tests/test_project_doctor.py` | Regression tests for the holes above |
| `capability-report-v1-precommit-quick-snapshot.json` | Dirty `--quick` snapshot from `646e672`'s parent `ded63f0` (21 dirty files, "Ran 56 tests"). Not the audit-fix receipt. |
| `capability-report-v1.json` | Clean full tier-0 report; `quick` false |

## Verification

Checks performed on the fix commit, clean tree, `CHAMBER_SKIP_DOCKER=1`:

- `python3 -m unittest discover -s tests -v` — result recorded from the run against that commit
- `python3 -m scripts.project_doctor --profile coordinator --json --tier 0 --quick` — overall pass; blockers `secure_admission`, `subagent_isolation`, `instruction_only_default`; `chamber_verify` secure status `blocked`
- The same doctor command without `--quick` — overall pass or the exact failure recorded in the evidence commit

Counts and `git_head` in the capability report are the source of truth for the clean run. A dirty pre-commit full run on this machine reported 78 tests, skipped=4, overall pass, and the same three blockers. That dirty run is not the filed receipt.

Inherited evidence versus current checks: Secure-runtime receipts unchanged. `BrokerRuntime` secure mode still raises. `secure-start` is not set to success. Shared-workspace subagents are not isolated workers.

Runtime restrictions configured versus observed: No secure admission change.

Limitations, failures, and redactions: Academic Research Suite was not invoked; this task did not prepare a research packet. Notion read-back, `origin/main` publication, and live GitBook are tracked separately below and stay pending until each receipt exists. No manifest `filing_status` is `synced`.

## Filing recovery

Write/read-back result: Repository record updated in git. Notion mirror for this revision is pending read-back.
Pending items and next action: Publish through Git Sync to `origin/main` only if that update fast-forwards or merges without discarding other work. Read the Notion child back. Check live GitBook separately. Leave TAP-S1-FILING in `review` until Notion read-back and `origin/main` publication are both confirmed.

## GitBook filing

GitBook record path: `process/setup-2026-10-19-tool-agnostic-stage1.md`
Notion sync: pending
GitBook repository publication: pending
Publication commit and remote branch: pending until `origin/main` contains the fix
Exact archive paths: `process/setup-2026-10-19-tool-agnostic-stage1/capability-report-v1.json` and `capability-report-v1-precommit-quick-snapshot.json`
Navigation entry in process/SUMMARY.md: updated 2026-10-19
Live GitBook verification: pending
Verified site URL and check date (if available): not checked in this revision yet
Destination-specific failures and recovery action: none recorded yet
