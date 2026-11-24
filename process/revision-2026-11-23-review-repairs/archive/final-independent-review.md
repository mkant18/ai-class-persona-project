# Final independent archive and retention review

2026-11-24. No remaining blocking finding in the reviewed correction. This acceptance is limited to the explicit Windows quiescence contract below; it is not a claim that arbitrary legacy writers can safely run through a move.

Reviewed `runtime_ownership.py`, `runtime_retention.py`, `chamber_runtime.py`, `agent_supervisor.py`, `support_agents.py`, and the changed retention tests. The earlier fresh-fetch/immutable-commit archive review remains applicable; `archive_run.py` did not need an additional correction from this review.

## Verified behavior

- Registry ancestors and existing lock files are checked for link/reparse or nonregular entries before ownership use. An independent run of the registry-parent symlink regression passed without skipping.
- The external registry uses canonical, case-normalized full internal-lock paths. Recursive retention inventory collects nested writer locks. An independent disposable fixture put broker, supervisor and support locks in three separate nested directories; all three real current-version writer entry points were refused at the internal-handle-release/rename gap, and the idle containing store then moved successfully on Windows. The broker attempt supplied valid initialization arguments and required the explicit retention ownership error, avoiding a missing-input false positive.
- Existing legacy ownership is still probed through the internal byte locks. The active-owner refusal regression passed even with the quiescence flag set.
- Windows stores containing ownership files are retained by default with an explicit `--writers-stopped` reason. Only the acknowledgement path releases internal handles before rename, while continuing to hold external lifecycle locks. No copy/delete fallback was introduced.
- Actual isolation `verification.json` output is accepted only for isolation stores; partial isolation reports and mismatched doctor reports remain unconfirmed. Both positive and negative regressions passed.
- Broker validation and internal-file-open failures release lifecycle ownership while failed objects and exception tracebacks remain alive. Support transaction body failures release both locks. Supervisor invalid initialization likewise releases both locks.
- Independent review found a further close-failure leak: internal handle close exceptions initially skipped external release in BrokerRuntime and Supervisor. The worker corrected close/destructor cleanup with `finally` and preserved original constructor errors. The new failure-injection regression passed for both classes after correction, checking actual external/internal reacquisition with failed objects retained.

## Evidence

- `final-independent-tests.log`: eight selected regression tests passed on Windows, no skips, including the tightened subprocess writer-gap test, real idle move, active legacy refusal, quiescence refusal, registry-parent safety, isolation formats and constructor close-failure cleanup.
- `final-independent-repros.json`: independent nested-store and failure-path probes all passed. The nested writer probe ran in the current process through the actual classes; the selected regression additionally tests subprocess writers.
- `close-failure-repro.json`: preserved red evidence of the subsequently corrected lifecycle leak.
- `delete-access-probe.json`: exploratory native Windows handle probe. DELETE-access plus share-delete correctly blocked a legacy ordinary open, but directory rename still returned WinError 5. This supports the decision not to claim an uninterrupted internal-lock rename solution on this host. The sharing behavior was checked against the [Microsoft CreateFile reference](https://learn.microsoft.com/en-us/windows/win32/api/fileapi/nf-fileapi-createfilea); directory-rename outcome is local experimental evidence.

## Remaining operational boundary

`--writers-stopped` is an operator acknowledgement, not proof that external processes are stopped. Legacy code or another repository installation does not use this installation's external registry. Those writers must already be stopped, and no new store owners may start during retention. Current-version ownership for the existing recorded lock paths is additionally enforced across the move gap. This is a maintenance contract for trusted coordinators, not secure isolation or a guarantee against arbitrary concurrent mutations.

All verification here used named disposable fixtures under the project runtime directory. No production store was moved or purged. The registry retained only normal ignored ownership markers. No implementation file was edited by the reviewer, and no remote, provider, OAuth or Docker operation was run. Full integrated suite and publication remain the parent's checks.
