# revision-2026-11-19-worktree-integration — Worktree integration into main

Date and timezone: 2026-11-19 23:11 EST
Kind: revision
Status: sync pending
Notion parent: https://app.notion.com/p/3f9550ccf4a7813a8e4dc51ccc582f48
Notion child URL: pending
Last verified sync: none
Repository and base commit: `main` at `9b2b1e61313ad468295244b7f9c0c12b95f4f77d` (verified before work began). No fetch or push was performed in this task.
Request and scope: On 2026-11-19 Michael instructed "merge all the branches." This authorizes execution-sequence steps 1–3 of [the merge plan](../docs/worktree-merge-plan-v0.1.md): freeze and preserve, merge the persona operator, and import the standalone specialist and visualization components. Steps 4–6 (connection features) are **not** authorized and were not started.
Changes and rationale: Three local commits on `main` (below). Source worktrees were read and copied only; they were not modified or removed. `.chamber-runtime/`, `.skillopt-sleep/` and untracked `graphify-out/` state were not staged.
Decisions by Michael versus proposals: Michael's instruction accepts P01, P02, P03 and P08 as executed (review outcome in [CORE_DECISIONS.md](../CORE_DECISIONS.md)). P04–P07 remain proposals pending review. P02's retirement of the live question runner was flagged to Michael; reversal remains his call.

## Source tips

| Source | Location | Tip | Imported content |
| --- | --- | --- | --- |
| Base | `main` | `9b2b1e61313ad468295244b7f9c0c12b95f4f77d` | — |
| Persona operator | `.worktrees/persona-agent-loops`, `codex/persona-agent-loops` | `4486e308ccf96c0f4a04524e5ccd1cb977bb93e6` | Two commits merged with `--no-ff` |
| Specialists | `.worktrees/Cleaning_Crew-and-Potential_Qs`, `Cleaning_Crew-and-Potential_Qs` | `94e7099df02e5e7ba626b59cfda664767fcfa4b0` + uncommitted working files | 12 manifest paths copied as plain files |
| Visualization | `M:/Coding_Projects/ai_ap_outcomes_visualization`, `codex/chamber-visualization` | `47e8525bd6f71d7fac2979d0e06650a327e833fa` + staged/unstaged/untracked working files | 61 manifest paths copied as plain files; `.gitignore` additions merged |

Before copying, every source file was re-hashed against [withdrawn-preview-manifest.json](revision-2026-11-19-main-consolidation/withdrawn-preview-manifest.json) (working-file SHA-256 `3c08f50a696e0883cac693677968e88cc68149789d01921f91af258f44e776a8`): 0 mismatches, and none of the 73 paths already existed on main.

## Commits

1. `715f52776ecb2042e72e2cd7341d57af0da1321e` — *Record worktree integration plan, decisions and review outcome.* Planning records from the review stop (CORE_DECISIONS.md, merge plan, main-consolidation record and evidence, SUMMARY/decisions/task-state updates) plus the dated review-outcome entry. A secret/token pattern scan of the staged files found no credentials.
2. `3bcb9754a97d37b5aa458b18677919e57e9930fa` — *Merge codex/persona-agent-loops: registry-backed chamber_ask operator.* Main-only files `scripts/archive_run.py`, `scripts/run_library.py`, `scripts/run_library_web.py`, `scripts/run_bundle.py`, `scripts/run_receipts.py`, `scripts/runtime_retention.py` and `tests/test_archive_run.py` have blob IDs identical to `9b2b1e6`. No path present in `9b2b1e6` was deleted.
3. The commit that adds this record — *Import Cleaning Crew/Potential Questions specialists and chamber visualization prototype.* 73 manifest files, `.gitattributes` byte-preservation rules, `.gitignore` additions, navigation links, P02 doc fixes and this record.

## Conflict log

| File | Chosen | Rejected | Impact |
| --- | --- | --- | --- |
| `.gitattributes` (commit 2) | Union of both sides: main's run-library/run-editions `-text` rules and `scripts/run_*.py` LF pins, plus the branch's `chamber_ask.py`, `tests/test_chamber_ask.py` and `tests/legacy_chamber_ask.py` LF pins and the `revision-2026-11-18-persona-agent-revalidation` `-text` rules | Neither side's rules dropped | No path loses an LF pin or byte protection. Identical to the trial-merge resolution. |
| `AGENTS.md` (commit 2) | Main's archive/run-library/run-bundle/run-receipts/retention lines; branch's `chamber_ask` description (auto-merged); test-count line replaced with "pending re-verification after 2026-11-19 integration" | Main's stale "302 tests, 4 Docker skips" claim; main's live-runner description | Orientation matches the merged operator; no count is claimed until a fresh tier-0 run. |
| `task-state.md` (commit 2) | Ours (the commit 1 version) plus one pointer line | Persona-branch task state | Persona state preserved at `4486e30` and [prior-task-state-persona.md](revision-2026-11-19-main-consolidation/prior-task-state-persona.md). |
| `.gitignore` (commit 3) | Main's lines plus `prototype/.state/`, `prototype/.browser-state/`, `.reticle/` | — | Result is identical to the visualization worktree's `.gitignore`; no exclusion dropped. |
| `process/SUMMARY.md` (commit 3) | Main's file with added links | Visualization worktree's whole file | Not copied wholesale; only navigation entries for the incoming records were added. |

## Byte preservation and 73/73 verification

`core.autocrlf=true`. Twenty manifest files contain CR bytes (CRLF text, mixed endings or binary PNG). These `.gitattributes` rules were added before staging so their blobs keep source bytes:

```text
agents/support-routes-v1.json -text
process/implementation-2026-10-15-chamber-prototype-v0.1/** -text whitespace=cr-at-eol
process/revision-2026-10-15-chamber-visualization-workplan-v0.4/** -text whitespace=cr-at-eol
prototype/** -text
```

All other manifest files are LF-only text and are stored unchanged. After `git add`, the SHA-256 of `git cat-file blob :<path>` was compared with the manifest for every entry: **73/73 match**.

## P02 stale-reference fixes (rule 5)

- `docs/coordinator-guide.md`: "metadata-only live status viewer" now marked retired with the question runner (2026-11-19, P02).
- `docs/chamber-run-library.md`: the "live status server remains metadata-only and separate" sentence now marks that server retired.
- `scripts/research_methods/README.md`: the `chamber_ask "q" --research-methods` example is labelled historical; the route refuses with exit 2.
- `docs/getting-started.md` and `AGENTS.md` already described the merged operator after the persona merge; neither advertises `--provider openrouter` or question runs as current.
- Imported files were left byte-exact. Known stale reference: `docs/chamber-specialist-implementation-handoff.md` line 26 still calls `scripts/chamber_ask.py` "the actual NON-SECURE live entry" with `Case.batch`. That route is retired; read the handoff as historical. `docs/chamber-run-library-design-v0.1.md` (historical proposal) still mentions `chamber_ask_web`; it was left unchanged.

## Verification

Checks performed and actual results: source re-hash 73/73 against the manifest; index blob hashes 73/73; main-only file blob IDs unchanged across the merge; no deletions in the merge; `git diff --cached --check` run before commit 3 (see limitations).
Inherited evidence versus current checks: The trial merge at `C:/Users/micha/AppData/Local/Temp/claude/06867f9f3ed8a08a/8a2268e8-7c78-4407-b835-63559f31b8e3/scratchpad/trial-merge` (base `94e7099`, branch `trial/merge-review-20261119`, uncommitted) was used only as a reference for the `.gitattributes` and `AGENTS.md` resolutions; its `tmp02rgul6m` and `.chamber-runtime` content was ignored. Its partial test log is inherited evidence, not verification of this integration.
Runtime restrictions configured versus observed: No test suite, `project_doctor`, model or provider call, fetch or push ran in this task. A separate tester owns the suite run.
Limitations, failures, and redactions: `git diff --cached --check` reports trailing-CR whitespace only inside frozen manifest bytes: `agents/support-routes-v1.json` (294 lines), `prototype/server.py` (2), `prototype/web/app.js` (46), `prototype/web/index.html` (22), `prototype/web/style.css` (5). These are exact source bytes and were left as they are. No hits in non-manifest edits.

## Known gaps

- Runs produced by the new registry operator lack `status.json`, `manifest.json` and `forum/events.json`, so `scripts/archive_run.py` skips them.
- Archive tests fail on paths longer than 260 characters on Windows.
- `archive_run` git subprocess calls have no timeout (consistent with the earlier archive-test stall).
- P04–P07 pending review.
- Plan steps 4–6 not done: imported specialist modules, evidence index, support stores and the prototype remain disconnected offline components. A green module test would be component evidence only.
- A full-suite pass for the integrated tree is not yet established.

## Filing recovery

Write/read-back result: none attempted.
Pending items and next action: tester runs the tier-0 suite; Michael then decides on publication. Notion filing and push remain pending.

## GitBook filing

GitBook record path (process/revision-2026-11-19-worktree-integration.md): this file
Notion sync: pending
GitBook repository publication: pending
Publication commit and remote branch: pending (local commits only; not pushed)
Exact archive paths and SHA-256 manifest: [withdrawn-preview-manifest.json](revision-2026-11-19-main-consolidation/withdrawn-preview-manifest.json)
Navigation entry in process/SUMMARY.md: added
Live GitBook verification: pending
Verified site URL and check date (if available): none
Destination-specific failures and recovery action: none attempted; each destination stays pending until separately confirmed.

Record content and artifact versions are frozen separately from filing receipts; do not embed the record inside itself. Receipts reference the frozen record and publication commit without recursive re-archiving.
