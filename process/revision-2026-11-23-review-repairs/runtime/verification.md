# Runtime repair batch — findings 7, 8 and 9

Date: 2026-11-23 America/New_York. Reviewed baseline: f909a7054c62617cce81c99f9a6b8fa2eb5b7beb. Coordinator owns publication and shared documentation. This batch changes only its six assigned implementation/test files and these evidence files.

## Changes

- scripts/agent_supervisor.py: agent-output-byte-limit now belongs to the existing known format-failure allowlist. The same frozen dispatch may receive one explicit fresh repair after restart. Existing persisted reservations, route binding, two-attempt ceiling, and unknown-outcome refusal remain enforced.
- scripts/agent_contract.py: validates every stage's effective output contract, including inherited agent defaults, against its broker operation. A vote without its required answer/nomination/rationale override fails before bundle creation. Frozen dispatch validation recompiles the snapshot and rejects internally consistent bundles admitted by the previous defect.
- scripts/chamber_runtime.py: closes the ownership handle on every failed initialization path after opening it, including lock setup, configuration and journal replay. The original failure is re-raised; no store content is deleted, truncated or migrated.

## Regression evidence

Exact test changes: tests/test_agent_supervisor.py, tests/test_agent_contract.py, tests/test_chamber_runtime.py.

Seven new tests were run before implementation. All seven failed as expected: two agent-size repair attempts raised the old non-retryable error; malformed vote preparation and frozen validation unexpectedly accepted the contract; failed new-case/existing-config initialization retained the broker lock; failed replay retried as lock ownership failure instead of preserving the original incomplete-record diagnosis. The baseline run recorded 3 assertion failures and 4 errors, with no extra cleanup failures. Exact output: regressions-before.log.

After implementation, `python -m unittest tests.test_agent_supervisor tests.test_agent_contract tests.test_chamber_runtime -v` ran 60 tests in 3.615 seconds: all passed, no skips. Exact output: focused-after.log. This includes actual prepare_agent_stage and agent_supervisor CLI fixtures, fake three-stage workflow, prior unknown-outcome recovery tests, existing format-repair ceiling tests, and the new retained-traceback/config/replay regressions. `git diff --check` passed for all six assigned files.

No live inference, credential reads, paid adapters, Docker, real archive mutation or secure-admission qualification. The coordinator owns the final combined suite and checkpoint push. No commits were made by this worker.

## Shared-document follow-up

The operating instructions may now explicitly state that both route and agent output-byte-limit failures qualify for the existing single format repair; the compiler rejects incompatible inherited contracts; failed broker construction releases ownership without repairing journal bytes. None of these changes enable a production provider or alter chamber protocol semantics.
