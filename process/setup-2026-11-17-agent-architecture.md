# setup-2026-11-17-agent-architecture — Current runtime and custom-agent redesign

Date and timezone: 2026-11-17, America/New_York.
Kind: setup / investigation and proposal.
Status: sync pending; runtime unchanged.
Notion parent: https://app.notion.com/p/3f9550ccf4a7813a8e4dc51ccc582f48
Notion child URL / last verified sync: separate filing receipt.
Repository and base commit: mkant18/ai-class-persona-project, 8b5e847a61ce83e617116ac860e91b77ddd89f02.

## Request and scope

Exact user request:

```text
Can we please rework the way that this project works, we need to create a bunch of custom agents that have their own work-flows, calling OpenRouter based models in tandem with my Claude or Codex subscription. Please start by figuring out HOW the system works, as well as how to make them independent and isolated but-for the planned communication methods.
```

Investigation first. No new card, case, inference, credential migration, provider adapter, global setting or secure admission change. Michael remains sole author. Nine adopted v0.1 cards and historical outputs preserved. Proposed architecture is not adopted policy. Inherited no-first-question text conflicts with later chamber01 records; no case is invented or dispatched.

## Changes and rationale

Saved [architecture v0.1](setup-2026-11-17-agent-architecture/architecture-v0.1.md), current task-state.md and this process record/navigation entry. Exact investigation dispatches and outputs are archived beside the report. Hash manifest freezes attributable artifacts; record and receipt metadata are separate to avoid recursive archiving.

Current runtime has a chamber-specific broker and one run-wide Codex/Pi gateway. Pi is ChatGPT OAuth, not OpenRouter. Docker workers relay packets; inference runs in the trusted host gateway. Reuse staged visibility and durable recovery; propose versioned agents/workflows, per-stage model routes and explicit communication permissions. Host custom-agent TOML alone cannot establish isolation.

## Methods and verification

Read global harness once and local workflow/method documents. Applied how skill: two scoped read-only coordinator explorers, then an explainer continuation. These are shared-workspace implementation collaborators, not chamber participants. Skill-named external model slugs/Task API unavailable; inherited available model/collaboration API substituted. OpenAI docs manual route and official provider documentation informed interface observations. Notion knowledge-capture workflow used for required archival mirror.

Git CLI fetch failed for missing usable HTTPS authentication; gh reports mkant18 token invalid. Authenticated GitHub connector compare of base against main returned identical, ahead_by 0, behind_by 0, total_commits 0. Connector fetched docs/coordinator-guide.md matched local. No incoming changes needed integration at that check. CLI fetch is not marked successful.

Current preflight command: python -m scripts.project_doctor --profile coordinator --json --tier 0.
Overall fail. Existing test suite ran 74 tests with one error in DockerIsolationTests.setUpClass: Docker Linux engine pipe absent. Scripted chamber broker/recovery and chamber01 software orchestration self-test passed. These exercised no model inference and establish no current isolation qualification. Doctor produced its own synthetic broker evidence under .chamber-runtime/doctor-verify-d9c5e3ff47444d7d. Prior production/OAuth reports are inherited evidence only.

Current global codex-cli: 0.169.0; Claude Code: 2.1.316. Project adapter still pins Codex 0.162.1. No upgrades, provider-auth probes, credential reads/copies or model calls. Installed Claude help shows relevant controls but does not establish effective tool removal/auth. Docker was not started or repaired.

Official sources/read limits are recorded in architecture-v0.1.md. Manual downloaded under ignored tmp/openai-docs-cache. rg launcher failed; used tracked-file inventory and scoped PowerShell reads/searches. Failed absent workflow.md/pstack-rule reads were corrected using the tracked workflow index; no result relies on absent files.

Rendered GitBook root redirected to inaccessible administration URL through web tool. Live freshness/rendering unavailable. Notion parent fetched; returned as-of timestamp 2026-10-19, so it supplies archival context, not current live GitBook proof.

Optional question exact text: For the redesign, should each agent retain private memory across stages, or start fresh each stage with only explicitly released material?
Options: Fresh stages with explicit handoffs (Recommended); Private memory within each case; Private memory across cases.
Michael's exact answer on 2026-11-17: “Fresh stages with explicit handoffs (Recommended)”. This adopts the redesign memory rule: fresh provider context for every stage, continuity solely through explicit authorized artifacts. No runtime implementation is claimed.

## Exact inputs and artifacts

Complete authored report, explorer prompts/outputs, root task-state snapshot and navigation change are frozen in archive-v0.1.md and manifest-v0.1.json. The architecture explanation is the explainer output, with separate appended coordinator source/control notes. Summaries in this overview do not replace exact archived output. No raw secrets or unrelated private data included.

## Filing recovery

Fetch established Notion parent before child creation. Read back exact artifact blocks, not only titles. Preserve stable ID and contents if either destination fails. Existing origin/main remains Git Sync destination. CLI authentication unavailable; connector publication, if used, must preserve branch and verify exact files without force.

GitBook record path: process/setup-2026-11-17-agent-architecture.md.
Notion sync: pending; separate receipt records actual read-back.
GitBook repository publication: pending; separate receipt records actual commit.
Publication target: origin/main.
Archive: setup-2026-11-17-agent-architecture/archive-v0.1.md and manifest-v0.1.json.
Navigation: process/SUMMARY.md.
Live GitBook verification: unavailable via web tool; independent pending status.

Next proposed engineering milestone: qualify OpenRouter plus native subscription routes behind one bounded text contract, then run a mixed-provider synthetic workflow with actual capability denials and replay. Runtime definitions do not adopt new personas or resolve writer/jury exposure.

