# verification-2026-11-23-repo-review — Whole repository code review and GitHub publication

Date and timezone: 2026-11-23 America/New_York
Kind: verification
Status: review and tests complete; destination receipts tracked separately
Notion parent: https://app.notion.com/p/3f9550ccf4a7813a8e4dc51ccc582f48
Notion child URL: see adjacent filing-receipt.json
Repository and base commit: mkant18/ai-class-persona-project, 3905e4809dfab97b45605ce4a9ee5be2653fae41

## Request, publication and scope

Exact user request: "Please push to github, and then please do a code review of the whole repo".

Existing commits on main were pushed first. GitHub refs/heads/main was independently read back as 3905e4809dfab97b45605ce4a9ee5be2653fae41. The current request lifts the prior publication hold; it does not authorize implementing findings or connecting pending P04-P07 features. No production code was changed. Existing .gitignore changes, SkillOpt staging, and unfinished integration artifacts remain local and excluded.

Review covered all current scripts, prototype code, runtime worker code, launcher, associated schemas/configurations/tests and operative documentation. Immutable historical scripts and runs were treated as evidence; they were not rewritten, requalified or executed against live providers. The published standalone specialists and fictional prototype are intentionally disconnected. That recorded integration gap is not counted as a new bug. Untracked floorplan and local caches are not part of the published repository.

## Findings, in priority order

### 1. P1 — Permanent purge trusts stale remote-tracking data

Location: [scripts/archive_run.py](../scripts/archive_run.py), lines 654-657; verification reads local refs at 462-479. Purge never refreshes the remote. An unavailable or removed destination still permits deletion when cached origin/main has the archive. The offline repro reaches the deletion call with origin pointing at a nonexistent directory; rmtree is mocked. Require a successful fresh fetch and verify its exact commit before deletion. See [archive review](verification-2026-11-23-repo-review/archive-review.md).

### 2. P2 — Retention can quarantine a currently active store

Location: [scripts/runtime_retention.py](../scripts/runtime_retention.py), lines 105-115. Directory mtime does not track edits to existing journals or nested files. A store whose journal was written less than one second ago is classified stale. Inspect descendant activity and ownership/completion, and recheck before moving. See archive review and archive-repro-output.jsonl.

### 3. P2 — Manual import applies an event before validating its receipt

Location: [scripts/chamber_manual.py](../scripts/chamber_manual.py), lines 359-370. A missing run_id in the envelope is detected after broker.call accepted the submission. The importer raises KeyError and writes no receipt, despite having changed broker state. Validate the full envelope/receipt and conflicting saved body before the broker call. See [surface review](verification-2026-11-23-repo-review/surfaces-review.md) and surface-repros.json.

### 4. P2 — Windows bootstrap cannot resolve the installed npm launcher

Location: [scripts/bootstrap_codex.py](../scripts/bootstrap_codex.py), lines 26-27. Bare npm with shell=False raises WinError 2 on this host even though shutil.which resolves npm.CMD. Bootstrap and doctor --fix fail before installation. Resolve and invoke the Windows launcher explicitly and safely. Reproduced using harmless --version only; no install attempted.

### 5. P2 — Quick doctor silently ignores an explicit qualification tier

Location: [scripts/project_doctor.py](../scripts/project_doctor.py), lines 784-789. --quick --tier 2 --provider codex enters a tier-0 summary and can exit zero without provider checks; adding --json changes semantics. Reject incompatible options or honor requested qualification independently of output formatting. The mocked reproduction establishes skipped dispatch, not any real account qualification.

### 6. P2 — Editorial ledgers can omit material changes

Location: [scripts/support_agents.py](../scripts/support_agents.py), lines 132-140. The validator only checks that each listed before/after substring appears. An edition can change a substantive hiring claim while logging only sample -> study. SupportStore.edit accepts that edition. Compute a complete authoritative diff or verify an unambiguous patch reconstructs the whole output. Human approval remains separate. See [specialist review](verification-2026-11-23-repo-review/specialist-review.md).

### 7. P2 — Agent-specific size rejection blocks the allowed format repair

Location: [scripts/agent_supervisor.py](../scripts/agent_supervisor.py), lines 455-456 and FORMAT_FAILURES at line 32. agent-output-byte-limit is absent from the repairable failure set. A known completed response within its route limit but beyond the agent limit prevents a valid second attempt. Preserve the two-attempt bound while classifying this rejection consistently. This affects valid larger-route configurations; shipped persona defaults reach the route limit first. See [runtime review](verification-2026-11-23-repo-review/runtime-review.md).

### 8. P2 — Vote stages can compile with an impossible inherited contract

Location: [scripts/agent_contract.py](../scripts/agent_contract.py), lines 114-124. Operation compatibility is checked only when the stage has an explicit output_contract. Omitting a vote override inherits body-only agent output and passes compilation. That output then raises KeyError('answer') in Supervisor, leaving the attempt completed. Validate the effective contract before dispatch. Existing shipped vote stages have explicit overrides; this is malformed-definition admission in the reusable compiler.

### 9. P2 — Failed broker construction retains its Windows ownership lock

Location: [scripts/chamber_runtime.py](../scripts/chamber_runtime.py), lines 48-86. After acquiring the lock, configuration validation/replay can raise without releasing it. A retained exception traceback keeps the failed instance alive, blocking a corrected retry despite no returned broker object. Close the owner file on construction failure while preserving store bytes. Reproduced with invalid clerk configuration followed by corrected retry inside the handler.

### 10. P2 — Retained research fetcher admits local-address aliases

Location: [scripts/chamber_research.py](../scripts/chamber_research.py), lines 53-69. Hostname checks accept localhost. and IPv6 loopback aliases; default urlopen redirects are unchecked. Search/feed data can induce local-service reads if this retained fetcher is used. Validate resolved public destinations and each redirect. Reproductions patch transport and contact no service. Current chamber_ask blocks live research, so this is a latent retained-module defect, not a demonstrated exploit through the active operator.

## Verification

The ten findings have saved offline reproductions. Reviewers changed only review artifacts, not implementation. GitHub publication at 3905e48 was verified with ls-remote. Existing-commit diff --check reported 738 lines of diagnostics, primarily CRLF/trailing-whitespace warnings; exact output is preserved in baseline-whitespace.log, not misrepresented as a clean baseline.

Initial sandboxed full-suite and doctor checks did not complete. A direct diagnostic runner captured tempfile.mkdtemp retrying in tests/test_archive_run.py:23. A direct mkdir probe returned WinError 5 in the existing .chamber-runtime/run-library-fixture-tests directory. Only the three identified initial review processes and the subsequent diagnostic runner were stopped. The suite was rerun with approved access to the existing fixture directory. Final approved-access run: 332 tests in 216.524 seconds; 328 passed, four Docker skips, no failures or errors. Tier-0 coordinator preflight (`--profile coordinator --quick --json --tier 0`) also passed, including its selected unittest subset, chamber_verify transport entry point, and chamber01 historical self-test. Optional Docker check failed and authentication checks were skipped; neither is qualified by this tier-0 result.

Docker tests are explicitly skipped via CHAMBER_SKIP_DOCKER=1. No live inference, substantive chamber run, paid qualification, browser acceptance, or secure isolation is established by this review. Recommendations are engineering proposals, not adopted manuscript claims.

## Exact artifacts and review provenance

Exact agent assignments, reviewer outputs, repro source/output, test logs, stack diagnostics, changed task state and this record are retained under process/verification-2026-11-23-repo-review/ and in the Notion evidence attachment. Manifest hashes bind those frozen contents; filing-receipt.json remains separate from the frozen evidence.

Coordinator owned archive/reader/retention review, reproduction validation, publication and final consolidation. Independent review tasks were /root/review_runtime, /root/review_specialists and /root/review_surfaces, all full-history implementation reviewers. They were not chamber personas and make no isolation claim.

## Filing recovery

Notion sync: see filing-receipt.json for current write/read-back result; this frozen record precedes that receipt.
GitBook repository publication: original implementation published at 3905e48; review record publication tracked separately in filing-receipt.json.
Live GitBook verification: unavailable. https://mk-hls.gitbook.io/mk-hls-docs/process/records redirected to an inaccessible app.gitbook.com administration URL during the check. A GitHub push does not establish rendered freshness.

Next action: prioritize the purge guard, then retention/manual-import safeguards and remaining P2 defects in separately authorized implementation. No fixes were applied during review.
