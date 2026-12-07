# verification-2026-12-07-pr2-review — PR 2 scratch-file cleanup review

Date and timezone: 2026-12-07, America/New_York.
Kind: verification.
Status: no blocking PR findings; pre-existing HTTP timeout reproduced on main. Frozen pre-merge review; destination receipts are separate.
Notion parent: https://app.notion.com/p/3f9550ccf4a7813a8e4dc51ccc582f48
Repository and base commit: mkant18/ai-class-persona-project at b6b59aa84df9d5f0780aaeb685849ae3ab001d0f.

## Request and scope

Exact request from Michael:

> Review PR2, merge it to main, and then stop.

[PR 2](https://github.com/mkant18/ai-class-persona-project/pull/2), reviewed head d87eaa2efdbc93c665d3a15ca859ad339cd68ed0. Michael authorized this cleanup and its merge. No further implementation, research hearing, persona change or historical archive rewrite is included.

## Changes and rationale

The proposed tree deletes 335 tracked scratch/generated files: 313 under `.skillopt-sleep/`, 19 under `tmp/`, and three under `graphify-out/`. Its only modified file is `.gitignore`, with root-scoped ignores for those folders. The Git trees for `scripts/`, `tests/`, `schemas/`, `agents/`, `workflows/`, `process/`, `docs/`, `output/` and `writing/` are identical to the base. History retains the deleted files.

A merge into another checkout removes its tracked copies even though the author used `git rm --cached`. Before local integration, all 335 existing local copies were copied and SHA-256 checked under `.chamber-runtime/reviews/pr2-d87eaa2-20261207/local-preserved/`; `local-preservation.json` records each original path and hash. Local integration will restore only absent paths and verify all recorded hashes, preserving those files as ignored local data. Existing unrelated `tmpe4llstc1/` remains untouched.

## Review

An independent read-only explorer checked retained references and historical preservation. No blocking findings. Planning build scripts and Zotero receipts are reproduced in existing process records; final PDF/DOCX artifacts remain. Historical reconciliation notes that retained scratch files describe an earlier task; this explicitly authorized cleanup changes that tracking policy.

Exact independent reviewer assignment (implementation collaborator, inherited context; no persona dispatch):

```text
Independent read-only review of PR #2 cleanup. Repository M:/Coding_Projects/ai_ap_outcomes; fetched head d87eaa2efdbc93c665d3a15ca859ad339cd68ed0, base b6b59aa84df9d5f0780aaeb685849ae3ab001d0f. Changes remove 335 tracked files from tmp/ (19), .skillopt-sleep/ (313), graphify-out/ (3), plus .gitignore. Check retained code/docs/workflows for dependencies on removed files, historical evidence preservation hazards, ignore rule overreach. Use rg first; inspect exact git trees, no edits, no posting externally, no running broad tests (parent handles). Read global harness guide once per AGENTS. Report only concrete actionable bugs and merge blockers with file/line evidence; otherwise concise no-findings scope. You are not alone; preserve unrelated files and don't modify anything.
```

Independent review output, with Markdown formatting normalized:

```text
No blocking findings in PR #2 at d87eaa2.

Exact-tree searches found no retained runtime, test, workflow or current documentation dependency on removed folders. Planning build scripts and Zotero receipts are reproduced in historical process records; final PDF/DOCX artifacts remain. Ignore rules are root-scoped. git diff --check passed.

Local integration caveat: merging these deletions removes tracked files from this checkout. Preserve their local copies before fast-forwarding if they must remain on disk. Historical instructions retaining those artifacts concerned the earlier reconciliation; this PR explicitly changes that policy.
```

## Exact inputs and verification artifacts

The exact proposal is the immutable Git comparison from b6b59aa84df9d5f0780aaeb685849ae3ab001d0f to d87eaa2efdbc93c665d3a15ca859ad339cd68ed0. Its full tracked tree was exported with `git archive` for verification, without borrowing any of the removed folders from the existing checkout.

Evidence directory: `.chamber-runtime/reviews/pr2-d87eaa2-20261207/`. `changes.tsv` lists every changed path; `gitignore.diff` preserves the complete ignore-rule patch; `head.tar` preserves the proposed tree; `local-preservation.json` records the backed-up local files. These local verification artifacts contain no live provider calls.

## Verification

`git diff --check b6b59aa84df9d5f0780aaeb685849ae3ab001d0f d87eaa2efdbc93c665d3a15ca859ad339cd68ed0` passed. Both GitBook status checks were successful at the reviewed head; there were no GitHub Actions runs, submitted reviews or unresolved review threads.

The first full unittest run used a deeply nested export path: 445 tests in 542.591 seconds, 15 errors and four Docker skips. Fourteen errors were Windows path-length failures while archive tests created receipt filenames; the remaining error was a local HTTP timeout. The affected scripts and tests have identical committed blobs on main and the PR; the export applies configured Windows line endings to unpinned text files. Verification was restarted from the shorter project-local `.pr2/` export, with `CHAMBER_SKIP_DOCKER=1`, through `python -m scripts.project_doctor --profile coordinator --json --tier 0`. Its result is recorded below. The original run output remains in `unittest.log`; the shorter-path doctor report remains in `doctor-shortpath.json`.

The shorter-path tier-0 run completed 445 tests in 526.588 seconds: 440 passed, four Docker skips, and one error in `test_http_entry_runs_real_supervisor_runoff_with_injected_text_only_provider`: the final loopback HTTP read exceeded its existing three-second timeout. All 14 path-length failures cleared. Synthetic broker protocol/recovery acceptance and the chamber01 software orchestration self-test passed. The overall doctor verdict is fail because of that single HTTP test; no clean full-suite pass is claimed. Its optional native Codex path check also reports unavailable in the exported tree; no installation or qualification was attempted.

The full [doctor report](verification-2026-12-07-pr2-review/doctor-report.json) is preserved. Its `git_head` resolves the parent checkout (b6b59aa); the files under test are the independently exported and tree-checked PR head d87eaa2. An isolated rerun of the unchanged HTTP test is recorded below.

The isolated PR HTTP test repeated the same final-read timeout after 87.443 seconds. Its complete output is preserved in [http-isolated-pr.log](verification-2026-12-07-pr2-review/http-isolated-pr.log).

The same isolated test was then run sequentially on unchanged main b6b59aa84df9d5f0780aaeb685849ae3ab001d0f. It failed at the same final HTTP read after 90.140 seconds. See [http-baseline-main.log](verification-2026-12-07-pr2-review/http-baseline-main.log). This confirms the failure predates the cleanup; it is not a PR-specific merge blocker. No application or test changes were made to repair it, consistent with the requested review, merge and stop boundary.

These are offline software checks; they do not qualify Docker, providers, secure isolation or research claims.

## Filing recovery and GitBook

Notion read-back: pending.
GitHub publication of this review record: pending.
Merge result: consult the authoritative PR state; merge occurs only after the review gate.
Live GitBook rendering: unavailable through the web reader; the PR preview URL returned an access error. Successful GitBook status checks do not establish rendered content verification.

GitBook record path: `process/verification-2026-12-07-pr2-review.md`.
Navigation: `process/SUMMARY.md`.
The review record is frozen before merge; post-merge status and local-preservation checks are recorded separately in the local merge receipt. No further work follows the requested merge and its verification.
