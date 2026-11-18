# setup-2026-11-18-worktree-cleanup — Worktree cleanup and Cleaning Crew branch

Date and timezone: 2026-11-18, America/New_York
Kind: setup / verification
Status: frozen record; destination-specific receipts separate
Notion parent: https://app.notion.com/p/3f9550ccf4a7813a8e4dc51ccc582f48
Notion child URL: external filing receipt
Last verified sync: external filing receipt
Repository and base commit: M:/Coding_Projects/ai_ap_outcomes; 0213250ef12beae3096ad1c8943c66da2f30ca87
Request and scope: clean stale branches/worktrees, then create a branch and worktree for Cleaning Crew and potential questions. No research or implementation work requested.
Changes and rationale: remove only clean merged checkouts and a recovery reference backed by a verified bundle. Preserve unmerged commits, uncommitted work, ignored runtime data and all existing research artifacts.
Decisions by Michael versus proposals: Michael requested cleanup and branch creation. Git forbids spaces; coordinator used Cleaning_Crew-and-Potential_Qs for the requested name.

## Exact inputs and artifacts

Exact user request:

> Please open a new branch and worktree after cleaning all stale branches and worktrees. Call the new branch "Cleaning_Crew-and -Potential_Qs"

The complete before/after inventory, recovery-bundle hashes, cleanup results and worktree creation output are in [cleanup-result-v0.1.json](setup-2026-11-18-worktree-cleanup/cleanup-result-v0.1.json).

Local recovery bundle: `M:\Coding_Projects\ai_ap_outcomes\.chamber-runtime\maintenance\worktree-cleanup-20261118-160456\before-cleanup.bundle`, SHA-256 `e43caeb083de443ab5bf4b41202391ee69d81e8f3114215d0cf5c048e5e23357`. Contains all pre-cleanup refs; `git bundle verify` passed. Kept local, outside publication. Earlier conflict history also remains in the previously published `process/revision-2026-11-17-persona-agents-main-merge/archive/exact-evidence-v0.1.zip` (nested tar member `local-main-history-v0.1.bundle`); extracted bundle verified.

Exact maintenance commands (explicit project working directory):

```powershell
git fetch --prune origin
git merge --ff-only origin/main
git fetch --refetch origin
git fsck --connectivity-only --no-reflogs
git bundle create .chamber-runtime/maintenance/worktree-cleanup-20261118-160456/before-cleanup.bundle --all
git bundle verify .chamber-runtime/maintenance/worktree-cleanup-20261118-160456/before-cleanup.bundle
git worktree remove M:/Coding_Projects/ai_ap_outcomes-docs-readability
git worktree remove M:/Coding_Projects/ai_ap_outcomes-publication-round03
git branch -D codex/main-conflict-preservation-20261117
git worktree prune --verbose
git worktree add --no-track -b Cleaning_Crew-and-Potential_Qs M:/Coding_Projects/ai_ap_outcomes/.worktrees/Cleaning_Crew-and-Potential_Qs origin/main
```

## Verification

Current checks: removed two clean worktrees with no untracked/ignored files and HEADs ancestral to origin/main. Both directories no longer exist. Recovery branch head cc87cf8b1287abdaf5404767f187d910eb40510a verified in recovery bundle before deleting the reference. New worktree checks out Cleaning_Crew-and-Potential_Qs with a clean index/worktree, initially at the fetched main commit. Retained worktrees have identical porcelain status before/after cleanup. Repository backing record is published on main; new worktree fast-forwards to that record before delivery.

Retained: codex/persona-agent-loops has two unmerged commits (2886dae and 4486e30), plus 10,581 ignored runtime files; codex/chamber-visualization is merged but its worktree has 63 status entries and 13 ignored files. Their branches/worktrees and the remote persona branch remain untouched. These cannot be classified as disposable stale work from the available evidence.

Failure and repair: initial all-ref bundle creation failed with missing tree 28a8119cbf5a88c96ae4af85e8d74e3eb59fb643. Connectivity check found seven missing historical tree objects. A non-destructive git fetch --refetch origin restored them; connectivity check then exited 0 and the all-ref recovery bundle verified. No history rewrite, reset, stash, forced worktree removal or credential change. No application code changed; no application test rerun needed for Git-only maintenance.

## Filing recovery

Notion read-back and repository publication are tracked independently in the external filing receipt. Live GitBook freshness requires an actual rendered read; publication alone does not establish it. Local recovery bundle and ignored runtime data must not be published.

## GitBook filing

GitBook record path: process/setup-2026-11-18-worktree-cleanup.md
Notion sync: external filing receipt
GitBook repository publication: external filing receipt; main
Publication commit and remote branch: external filing receipt
Exact evidence: adjacent cleanup-result-v0.1.json; full record and evidence mirrored to Notion
Navigation entry: process/SUMMARY.md
Live GitBook verification: external filing receipt
