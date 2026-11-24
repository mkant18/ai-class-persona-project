# Archive, retention and reader review

Baseline: 3905e4809dfab97b45605ce4a9ee5be2653fae41. Date: 2026-11-23 America/New_York. No production code changes.

## P1 — Refresh the remote before authorizing permanent purge

`scripts/archive_run.py:654-657` calls `verified(old, repo)` as the final destination check. That function reads `origin/<branch>` using local `ls-tree` and `cat-file`; neither `purge` nor its CLI branch fetches or checks the live remote. After initial archiving, the destination can disappear or change while the local remote-tracking ref still contains the old bundle. Purge still calls `shutil.rmtree`, violating its fresh-destination guarantee and potentially removing the recovery copy when the published copy is gone. Fetch the expected remote branch successfully immediately before destructive verification, bind that fetched commit to the receipt check, and fail closed on an unavailable or changed destination.

Offline reproduction in `archive-repros.py`: create an exact local v2 archive and matching cached `origin/main`, create the persisted verification receipt, age its quarantined fixture past seven days, and point origin at a nonexistent directory. Both the dry-run eligibility check and apply path succeed. The destructive `rmtree` is mocked; `archive-repro-output.jsonl` records `remote_exists: false` and `deletion_called_without_live_remote: true`. No real archive or remote was modified.

## P2 — Measure descendant activity before quarantining a runtime store

`scripts/runtime_retention.py:105-115` records only the top-level directory mtime. Appending to an existing journal or rewriting a nested status file does not update that directory timestamp. An older named store with current writes is therefore classified stale and moved by `--apply`, despite the promise to preserve stores modified in the last seven days. A resumed broker can lose its expected paths or fail later writes. Use the latest descendant modification and check active ownership/completion before the move; recheck immediately before applying the plan.

The same offline repro creates an old `agents-20261101` directory plus a newer store, then writes its existing journal immediately before scanning. The report marks it eligible for quarantine while the journal age is under one second. This probe does not move any live store.

## Coverage and limits

Read archive_run, run_bundle, runtime_retention, run_receipts, run_library, run_library_web, filing_status, claim_disposition and new_process_record, with related tests and archive/filing documentation. Checked archive containment, path validation, byte verification, restoration, receipt scope, source-model checks, escaped HTML, and legacy-vs-current status reporting. Review covers current executable code; frozen historical code and runs were treated as records, not rewritten or executed as live operations. V2 storage and the v1-only reader are explicitly distinct documented scopes, not reported as a new compatibility defect.

No actual purge, provider calls, browser-acceptance certification or secure-isolation qualification was performed. Test runner outcomes are recorded in the consolidated review.
