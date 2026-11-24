# Archive and runtime-retention repair evidence

Date: 2026-11-23 America/New_York. Implements findings 1 and 2 from process/verification-2026-11-23-repo-review.md. No production store was purged or moved. No Git commit/push performed by this worker.

## Final behavior

Purge requires a valid receipt scoped to origin, its recorded branch and exact run path. It explicitly fetches that branch into a unique temporary ref with a 60-second timeout, so unavailable/deleted branches cannot reuse cached origin refs. It pins an immutable fetched commit, requires the receipt's publication commit to remain its ancestor, and verifies byte-exact archive content against that commit. The temporary ref is removed. The current checkout branch and subsequent origin/main ref changes cannot redirect verification. The grace period and separate apply flag are unchanged.

Retention inventories all descendant mtimes, sizes and identities, rejects links/reparse/special entries, and requires a recognized terminal marker. It retains stores with unknown or active completion. Existing runtime/supervisor/support locks are probed during planning and final recheck. Unknown ownership markers are retained. Both the source and its proposed keeper must still match the plan. Destination containment/collisions are checked and rename is the only move operation; no copy/delete fallback exists. The independently reviewed Windows follow-up below supersedes the initial locked-rename implementation.

Completion formats were checked against current writers: chamber_agents and historical SyntheticRun emit result.json with closed/deadlocked phase; chamber_verify emits verification.json protocol/recovery passed; isolation emits passed status. status.json and explicit receipt.json terminal status are accepted. Unrecognized legacy/partial outputs remain for manual review. The prior retention fixture's empty receipt was changed to an explicit complete receipt, matching the now-enforced completion boundary.

## Tests

1. Red baseline: three targeted tests failed on the old code. Unavailable remote still reached the purge deletion call (mocked); current nested writes were marked stale; a write after planning was still moved. Exact output: red-tests.log.
2. Initial focused suite: 40 archive/retention tests passed in 89.500 seconds. Exact output: focused-tests.log.
3. Additional safety tests: 23 tests passed in 6.739 seconds, including immutable fetched-commit binding, active Windows lock, unsafe destination symlink, external plan path, and unknown/running completion. Exact output: safety-tests.log.
4. Final retention suite after the keeper-state recheck: 23 tests passed in 0.123 seconds. Exact output: retention-final-tests.log.

Archive scenarios use disposable physical files and local bare remotes under the project; retention's preexisting tests use TemporaryDirectory fixtures. The unavailable-remote regression mocks rmtree; other lifecycle tests purge only their named fixture stores. No live GitHub service, provider, Docker or research inference was exercised. Full integrated suite belongs to the parent.

Known host boundary: existing archive fixture directories require approved execution outside the restricted sandbox. Used require_escalated for test execution instead of repeating the known tempfile permission loop.

## Independent-review follow-up

The independent review identified two real omissions: ordinary open Windows lock handles prevented moving eligible stores, and successful isolation reports were not recognized at their actual `verification.json` path. `followup-red.log` records three expected failures for these cases and absent retained-reason reporting. `followup-green.log` is an intermediate run with the Windows move still failing; it is not final passing evidence.

Isolation completion now recognizes the actual passed-status/image-id/receipts shape only for the isolation family. Partial records remain retained; protocol/recovery verification remains supported for other families. Retention now reports specific reasons when an otherwise eligible candidate remains.

Disposable native probes found that delete sharing, FileRenameInfoEx with POSIX semantics, and additionally requesting DELETE access did not allow directory rename with open descendant handles on this host. See `windows-rename-probe.json` and the independent `delete-access-probe.json`. Microsoft's [rename documentation](https://learn.microsoft.com/en-us/windows-hardware/drivers/ddi/ntifs/ns-ntifs-_file_rename_information) also describes the open-descendant restriction. No production store was used in these probes.

The coordinated correction adds external lifecycle ownership at the three existing writer sites: BrokerRuntime constructor/close/destructor, Supervisor constructor/close, and SupportStore transactions. Keys derive from canonical internal-lock paths; files reside under this repository's `.chamber-runtime/_ownership/`, outside moved stores. Existing registry ancestors are validated before directory creation. The registry is excluded from retention scans, and its lock files are never deleted by retention.

Automatic approval review rejected an initial proposal to release internal handles based only on a documented legacy-process assumption. The accepted implementation enforces an additional default-false `writers_stopped` API argument and explicit `--writers-stopped` CLI acknowledgement for Windows lock-bearing moves. It asserts that legacy/different-installation owners are stopped and no new owners will start during maintenance. Without it, candidates remain with an actionable reason. With controlled quiescence acknowledged, retention holds external locks, probes legacy internal locks, rechecks the source, closes only internal handles on Windows, and renames while keeping external ownership. Current writers from the same installation cannot enter that interval. This is not a guarantee against legacy writers started contrary to the acknowledgement, different installation registries, or writers ignoring the protocol.

`followup-coordinated-tests.log` records the initial 85-test passing coordinated run. Independent critique then strengthened its race test to require valid new-case broker inputs and the exact lifecycle refusal, avoiding a missing-input false positive. `followup-final-tests.log` records 85 passing tests in 15.999 seconds after that correction.

The review additionally injected an internal-owner flush failure followed by a close failure and found external-lock leakage. BrokerRuntime close/destructor and Supervisor close now release the external lock in `finally`; constructor cleanup preserves the original failure. The new regression retains the failed objects while reacquiring both actual locks. Final affected suite: **86 tests passed in 15.500 seconds, no skips**, in `followup-cleanup-final-tests.log`. Command: `python -m unittest tests.test_runtime_retention tests.test_chamber_runtime tests.test_agent_supervisor tests.test_support_agents -v`. Scoped `git diff --check` passed after the cleanup changes. All moves were disposable fixtures with controlled ownership; no real cleanup was performed.

## Files ready for parent checkpoint

- scripts/archive_run.py
- scripts/runtime_retention.py
- scripts/runtime_ownership.py (new lifecycle helper)
- scripts/chamber_runtime.py (preserves parent's constructor recovery repair)
- scripts/agent_supervisor.py
- scripts/support_agents.py (preserves parent's complete editorial-ledger repair)
- tests/test_archive_run.py
- tests/test_runtime_retention.py
- docs/chamber-run-library.md
- process/revision-2026-11-23-review-repairs/archive/ (this report and logs)

`git diff --check` over the implementation/test/document paths passed. No historical review artifact was edited. Parent owns integrated verification and publication of this batch.
