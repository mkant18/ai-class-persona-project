# Registry worker output v0.1

## Position

Implemented an offline resolver and registry for exactly the nine adopted v0.1 persona cards. Each stable runtime ID maps to its unchanged card bytes and a portable agent definition. The workflow supplies justice stages and supporting/opposing clerk roles; clerk roles reuse the relevant adopted persona agent and do not add identities or adoption.

## Mechanism

- `scripts/persona_agents.py`: `load_persona_registry(root)` validates registry version, exact roster, loop policy, confined paths, card hashes, and byte-for-byte embedded card content. `resolve_persona(root, persona_id, stage_id, actor_id)` returns exactly `agent_path`, `agent`, `workflow_path`, `workflow`, and `stage` after identity and authorization checks.
- `agents/persona-registry-v1.json`: stable IDs, names, v0.1 card paths and hashes; loop policy freezes `resolve -> validate-freeze -> reserve -> fresh-dispatch -> validate-result -> broker-apply -> accepted-handoff`, at most two format attempts, fresh context, and no tools.
- `agents/persona-*-v0.1.json`: separate portable definitions, retaining exact card bytes and hashes.
- `workflows/chamber-personas-v1.json`: all nine personas have initial, clerk supporting/opposing, memorandum, candidate, argument rounds 1–3, sealed ballot, and winning/concurrence/dissent/mixed/abstention brief stages. Actors are `justice-<slug>`, `clerk-<slug>-supporting`, and `clerk-<slug>-opposing`; public argument posts use `MAIN_Chamber`. Candidate IDs are fixed as `candidate-<slug>`.
- `tests/test_persona_agents.py`: exact nine-persona resolution; unknown persona/stage, actor mismatch, changed workflow version, card tampering, and altered loop-policy rejection.

## Strongest objection

The schema and resolver establish identity and authorization boundaries, not secure runtime isolation or persona behavioral calibration. No claim of secure execution, new adoption, or inference was made.

## Evidence limits

Card text was read from the adopted roster's nine `personas/nine-composites/*/card-v0.1.md` files; exact-byte hashes are embedded and rechecked. No new source claims or persona revisions were introduced. Registry IDs, stage IDs, role assignments, operation fields, and channel assignments are implementation metadata.

## Methods and filing handoff

- Exact prompt: `process/setup-2026-11-17-persona-agent-loops/registry-worker-brief-v0.1.txt`.
- Exact output: this file, `process/setup-2026-11-17-persona-agent-loops/registry-worker-output-v0.1.md`.
- Verification: `python -m unittest tests.test_persona_agents -v` — 3 tests passed. A direct `validate_definitions` check loaded all nine agents and returned 126 validated workflow stages.
- Deviations: stage IDs are `justice.<phase>.<slug>`, `clerk.supporting.<slug>`, and `clerk.opposing.<slug>`; actor IDs use hyphens to satisfy Forum's actor grammar. Candidate IDs are `candidate-<slug>`. Generic workflow version is `1.0.0`; registry version is separately `1.0.0`.
- Filing is coordinator-owned. Save this exact stable-ID record to the Notion process page/child and GitBook Process records through the existing Git Sync route. Verify Notion read-back, GitBook repository publication, and live GitBook rendering independently; report each status and receipts. No destination writes or GitBook live verification were performed by this worker.
