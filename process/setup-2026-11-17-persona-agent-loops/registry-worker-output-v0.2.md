# Registry worker output v0.2

## Position

Corrected clerk channel routing and strengthened registry integrity checks. Prior output v0.1 remains preserved.

## Mechanism

- All supporting and opposing clerk stages now post to their owning justice channel (`justice-<slug>`), while each clerk retains its distinct actor identity.
- Added a Forum preflight test that resolves and submits all 9 justice initial stages and 18 clerk stages through `Forum.post` using protocol mode.
- Registry entries now pin `agent_sha256` over exact agent definition bytes. Resolver rejects altered definition bytes and pins each adopted ID to its expected name, card path, and agent path.
- JSON parsing rejects duplicate object keys.
- Tests also reject changed agent bytes and a card path remapped to another adopted persona.

## Strongest objection

Forum protocol preflight confirms that stage actor/channel/kind combinations are accepted by the local coordinator broker. It does not verify secure isolation or a complete end-to-end run.

## Evidence limits

The failure was reported by the coordinator's integration run at stage 10. The worker did not reproduce that whole run; targeted preflight directly exercised every initial and clerk operation with the current Forum implementation.

## Methods and filing handoff

- Exact prompt and prior output remain in `registry-worker-brief-v0.1.txt` and `registry-worker-output-v0.1.md`.
- Changed owned artifacts: `workflows/chamber-personas-v1.json`, `agents/persona-registry-v1.json`, `scripts/persona_agents.py`, and `tests/test_persona_agents.py`.
- Verification: `python -m unittest tests.test_persona_agents -v` — 4 tests passed. A separate check confirmed all 18 clerk stages target their justice owner.
- Registry strictness review found that card hashes alone did not bind the portable definition file. Added and verified exact definition-byte hashes, fixed adopted ID/name/path mapping, duplicate-key rejection, and altered-definition rejection.
- Filing remains coordinator-owned. Publish this v0.2 update as a separate versioned record in Notion and GitBook Process records through the existing Git Sync route. Verify Notion read-back, GitBook repository publication, and live GitBook rendering independently. No destination writes or live verification were performed by this worker.
