# Core worker output v0.1

## Implementation

Extended the frozen compiler/supervisor/broker path for `post` (`initial`, `clerk-note`, `memorandum`, `argument`), `candidate`, `vote`, and `brief`. Workflow metadata owns operation kind, answer IDs, and channel; model output is limited by the effective output contract. Stage-level contracts support the exact ballot keys `answer`, `nomination`, and `rationale` while preserving base agent body-only compatibility.

Added optional canonical broker views (`actor`, `phase`, `round`, `events`, `sha256`) to compiled requests and prompts as `AUTHORIZED BROKER HANDOFF`. Broker-view fields are omitted from schema-v1 dispatches when no view is supplied, preserving historical frozen dispatch compatibility. `BrokerRuntime.snapshot_view(admin_key, actor)` returns exactly the Forum-authorized current view. Supervisor checks freshness before provider dispatch and again before applying a newly completed result. Same-phase broker changes therefore retain the durable local validated completion without applying it. Visible model events must map to one durable, broker-accepted attempt from the exact current workflow, source stage, and actor-agent definition. Generic inert-copy operation preflight reuses Forum policy. Added `Supervisor.resume_prepared(attempt_id, prompt)` for a durable prepared reservation only; unknown outcomes remain non-retryable.

Secure mode remains blocked; these changes do not claim sandbox isolation.

## Verification

Command: `python -m unittest tests.test_agent_contract tests.test_agent_supervisor`

Result: 46 tests passed. Added checks for prepared-reservation recovery, broker-view freshness, rejection of a visible model event without durable Supervisor acceptance, unchanged schema-v1 dispatch validation without a broker view, and same-phase view mutation between inference and broker application. The race test confirms the completion remains locally `validated` and no model event is applied.

## Changed owned files

- `scripts/agent_contract.py`
- `scripts/agent_supervisor.py`
- `scripts/chamber_runtime.py`
- `tests/test_agent_contract.py`
- `tests/test_agent_supervisor.py`

Other concurrent changes visible in the shared checkout were not modified or reverted. Coordinator was notified that clerk-note workflow channels must use each clerk's justice owner channel under existing Forum rules.

## Methods filing handoff

Coordinator: preserve this exact record and the frozen brief `process/setup-2026-11-17-persona-agent-loops/core-worker-brief-v0.1.txt` in Notion and GitBook Process records. Record repository publication, Notion read-back, and live GitBook rendering as separate statuses; this worker did not access either destination. Relevant implementation evidence is the five changed files above. Verification command/result: `python -m unittest tests.test_agent_contract tests.test_agent_supervisor` — 46 passed. Deviation: did not run the full synthetic chamber journey in this worker; coordinator reported passing all-90 majority/recovery integration and is running final CLI scenarios/full doctor. Clerk channel correction was incorporated in the shared workflow.
