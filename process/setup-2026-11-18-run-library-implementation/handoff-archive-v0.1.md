# Archive and lifecycle engineering handoff v0.1

Status: implementation and assigned verification complete; coordinator integration and external filing remain pending.

## Owned changes

- `scripts/run_bundle.py`: v2 regular-file inventory, normalized/cross-platform path rules, size limits, tar.xz PAX writer, and prevalidated manual restoration. Rejects links/reparse points, duplicates, case collisions, traversal, non-portable names, unsupported member types, size/hash mismatches, and source changes.
- `scripts/archive_run.py`: retains dry-run default; handles complete/failed/error/deadlocked terminal sources; snapshots with inventory checks; emits v2 archive, reading copies and generated report/process record; publishes only `process/runs/<run-id>`; checks fetched remote path set and blob bytes; restores fetched bundle independently; writes a local external verification receipt before the final inventory check and contained quarantine move. Purge requires its own `--purge --apply`, at least seven days’ grace, matching receipt/archive scope, current remote verification and unchanged source. Archive apply never invokes purge.
- `tests/test_run_bundle.py`, `tests/test_archive_run.py`: 25 focused tests passed; all test worktrees/temp files were under the project’s M: `.chamber-runtime/run-library-fixture-tests/`.
- Lifecycle evidence: [archive-lifecycle-v0.1.md](lifecycle-fixture/archive-lifecycle-v0.1.md), full test transcript and exit codes, fixture manifest/inventory, repeat transcript and [independent remote verifier](lifecycle-fixture/verify_remote_fixture.py).

SHA-256 values for the four owned implementation/test files and the lifecycle verifier are recorded in the lifecycle Methods document. The source archive v2 does not recursively hash its own `ARCHIVE.json`; the successful fixture’s archive path is anchored by its local fetched remote commit. Generator code SHA-256 and runtime/compiler details are in the Methods handoff.

## State and safeguards

No change or migration was made to `process/runs/ask-002/`; its historical bytes remain protected. No project remote, Notion, GitBook, provider, or model operation was performed. The disposable lifecycle remote is local to `.chamber-runtime/run-library-fixture-archive-v01-20261118/` and is not a publication receipt.

The fixture first exposed two issues and was retained for evidence: a false positive from short `sk-` matching inside `ask-fixture-...`, and Git newline conversion in a local fixture repo without `process/runs/** -text`. The key matcher was narrowed and the fixture repository configured for binary-preserving archive paths. A unit test now asserts that post-push verification failure returns nonzero and leaves source in place. Exact outcomes and fixture recovery steps are in the linked Methods file.

The durable per-run lock serializes this tool’s lifecycle invocations; it cannot prevent a non-cooperating source writer. Inventory checks before snapshot, after snapshot, after publication, immediately before rename, and after rename catch content races and restore the source path when a late write is observed. A crashed stale lock intentionally fails closed for operator review.

## Handoff and remaining work

Coordinator owns integrated test execution, receipt/dashboard schema integration, process navigation, project process record, external Notion read-back, real repository publication, and live GitBook verification. Keep archive filing flags pending until destination-specific evidence and human run-filing confirmation exist. Independent integrated verifier has been notified that these owned files and fixture are ready.
