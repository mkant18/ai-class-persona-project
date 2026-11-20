# revision-2026-11-19-main-consolidation — Worktree integration plan and core decisions

Date and timezone: 2026-11-19, America/New_York.
Kind: revision / investigation / planning.
Status: plan ready for review; no commit or push. Destination receipts are separate.
Notion parent: https://app.notion.com/p/3f9550ccf4a7813a8e4dc51ccc582f48.
Repository and base commit: main 94e7099df02e5e7ba626b59cfda664767fcfa4b0.

## Request and scope

Michael first requested all current work committed/pushed to main, preparation for the next test, and separate lists of planned and deployed agents. He selected all three worktrees. He then requested a merge plan prioritizing the most recent relevant work, with core choices recorded for a stronger reviewer. Asked whether to stop at planning or also commit/push, he explicitly selected **“Stop at the plan for review.”** This controls the continuation. Exact requests are retained in requests-v0.1.json.

## Changes and rationale

Created the [merge plan](../docs/worktree-merge-plan-v0.1.md) and [core decisions ledger](../CORE_DECISIONS.md). They cover source precedence, connection gaps, a review-gated sequence, next synthetic test preparation and distinct registered/planned/provisional/live-qualified agent statuses. Confirmed constraints are separate from proposals P01–P08. Updated task state, method/process navigation and the standing decisions index; no prior research decision is resolved.

The consequential proposal is the newer persona feature replacing direct live question execution with the supervised deterministic operator. The plan makes its refusal of old question/provider/viewer flags explicit. Standalone specialists and the fictional prototype are not described as connected live operation.

## Exact inputs and artifacts

Inspected global harness instructions, project policies, freshly fetched origin, all checkout tips/statuses, adopted registry, persona feature diff, specialist specification/modules/tests, prototype instructions/tests and current Notion process/model-design/architecture records. Memory discovery pointers were checked against current sources.

Adjacent evidence directory: incoming path lists, prior task-state snapshots, copied-artifact list, withdrawn-preview SHA-256 manifest, exact Notion read-back JSON, candidate test log/exit, requests-v0.1.json and final-state.json. filing-artifacts-v0.1.json freezes exact planning-file contents and hashes independently of this record and later receipts.

## Verification and limits

Main HEAD equals fetched origin/main at 94e7099. Persona: 4486e30, two unique commits. Specialists: 94e7099 plus uncommitted work. Visualization: 47e8525 plus staged/unstaged/untracked work, no unique commits relative to main.

A no-commit merge/import preview began before the planning stop. Conflicts affected .gitattributes, AGENTS.md and task-state.md. git merge --abort restored tracked source. All 73 imported files were checked against untouched originals and moved to .chamber-runtime/maintenance/merge-preview-20261119. HEAD remained unchanged. Source worktrees and nightly staging were not changed.

The candidate unittest attempt recorded 51 passes then stalled at test_archive_apply_does_not_implicitly_purge_quarantine. Its identified process was stopped before restoration. Exit -1 and partial log are retained. Cause is undiagnosed; no full-suite pass or proven source regression is claimed. No model calls, credential changes, provider qualification, substantive hearing, real-data UI test or participant subagents.

Local planning links and whitespace are checked separately. Model names in inventories remain proposed assignments, not newly verified availability.

## Decisions and filing recovery

Michael: include all worktrees, prioritize recent relevant work, record core choices, stop for plan review. Proposals P01–P08 await review; no agent adoption, card revision, provider enablement or human source disposition follows.

Notion read-back: see separate filing-receipt.json. GitHub publication: intentionally deferred by the review stop. Live GitBook rendering: unverified for unpublished files. Next: review CORE_DECISIONS.md and the plan; await lifting of the review stop before implementation, commit or push. Preserve worktrees and runtime archives.
