# verification-2026-11-17-operator-independent-review — Operator and Claude interface review v0.1

Date and timezone: 2026-11-17, America/New_York
Kind: verification
Status: sync pending
Notion parent: https://app.notion.com/p/3f9550ccf4a7813a8e4dc51ccc582f48
Notion child URL: pending coordinator filing
Last verified sync: not performed by this reviewer
Repository and base commit: `M:/Coding_Projects/ai_ap_outcomes/.worktrees/persona-agent-loops`; HEAD `9d8e59e06235a6022bd18cd16209bab8a5d4c1e2`
Request and scope: Execute `process/setup-2026-11-17-persona-agent-loops/review-brief-v0.1.txt`: independent operator review and Claude subscription documentation reconciliation. No runtime edits. No persona drafting, auth check, credentials or inference.
Changes and rationale: Added this independent review only. No runtime/provider changes.
Decisions by Michael versus proposals: No project/product decisions made. This report refines an earlier worker's interpretation of official Claude documentation; it does not authorize a provider or a paid run.

## Exact inputs and artifacts

Frozen assignment: `process/setup-2026-11-17-persona-agent-loops/review-brief-v0.1.txt`, SHA-256 `55c59e2be30758039836575b1ec9e1b149503d92082f3828170a9d477fd8129c`.

Reviewed source interfaces (current SHA-256 at report time):

- `scripts/chamber_agents.py` — `42ad7e8a9208b3f87a25f7c182cd4b609b8b62708673606eb2d1d534c23d9fac`
- `scripts/chamber_launch.py` — `4cb94de6d7d1ff0bd100f48d8b2f53fb216ea70cf233b092e12ce73eba6e6478`
- `scripts/agent_supervisor.py` — `ddced94175cc360ab77a8c2b99a9c9a24b1ec0693189f6d46c9c32bd742c6377`
- `scripts/agent_contract.py` — `ab879e54ff37b8be076f5192d682eda76c18aa8109100ed9688c067fb7371e8b`
- `scripts/chamber_runtime.py` — `9e15df7c65b33627cd1b91368b23a234d9269f1aeba809288b9a4790b186829c`
- `scripts/persona_agents.py` — `ca8b1be92f6abcfa100d4b48dbe3a40e12bbc5ec83246dc32cb8a54407f70f33`
- `workflows/chamber-personas-v1.json` — `e4b11eacf98ff597f26a1f5b02d2f232badcda33d4d283bca2b41dd711937a7b`
- `agents/persona-registry-v1.json` — `db03f0df27ffd5dbf8c8023906cfc1abbb7e44b53a048179cfff9ef67085fc55`

Inspected tests: `tests/test_agent_supervisor.py` SHA-256 `7e113049a3a80163cf0b924b026d07bec537cd16532d0fe7378604be5f7fb37b`; `tests/test_chamber_launch.py` `4c3ae4074f6add3e0dec62e8c69c9617ac885009759de092d8b352e07d1b59b3`; `tests/test_chamber_security_review.py` `8bc591394728e1e1ff4e574d3913f28fc3b693abe87d7e5957e28538b9c7523b`.

Earlier synthetic recovery output collection created during review: `process/setup-2026-11-17-persona-agent-loops/operator-independent-review-run-v0.1/` (459 files; 90 stage bundles; not evidence for the final source snapshot). Its `result.json` SHA-256 is `fd7e947c4734ddb3c2f04ef242612364918922167e198055354ba4ea84ad0fdc`; `agent-run.json` is `3fa2183ca4154e1eea5caeb34490476ced99838087c22ca5617c216afd5f79a5`; `supervisor/attempts.jsonl` is `fc88696cb4a50c71d23947697e8263c53a892aaef60339bb49bedf24b7422947` (60,958,999 bytes). The frozen manifest detects that 17 script/persona files now differ from its source snapshot, so do not resume or present that run as current-source verification. It is a deterministic fixture only and contains no real persona inference.

Official documentation reviewed on 2026-11-17:

- Support article, [Use the Claude Agent SDK with your Claude plan](https://support.claude.com/en/articles/15036540-use-the-claude-agent-sdk-with-your-claude-plan). The article states a June 15, 2026 pause of planned changes and current subscription-limit billing for Agent SDK, `claude -p`, and third-party app usage. It includes an October 7, 2026 update about API credits on Max, Ultra, and Team plans when using a linked Console organization API key.
- [Claude Code Legal and compliance](https://code.claude.com/docs/en/legal-and-compliance). It describes conditions for offering/running Claude Code in a product or service, distinguishes OAuth subscription authentication from API-key authentication for developers building products, and says those restrictions do not prevent end users signing in to the unmodified binary with their own subscription subject to those conditions.

The key reconciliation is that subscription usage by SDK/`claude -p`/third-party app is currently billed against plan limits, while hosted product use remains subject to commercial terms and the legal page's user-owned authentication, billing, binary and credential restrictions. These sources do not support a blanket claim that subscription use is technically incompatible with any third-party app. They also do not authorize pooling/intermediating subscription credentials or turning an individual plan into a multi-user service.

## Verification

Checks performed and actual results:

- Read the frozen review brief, repository `AGENTS.md`, `templates/process-document.md`, operator, resolver, compiler, supervisor, broker runtime, registry/workflow and relevant tests.
- After the latest observed operator/supervisor/contract edits, ran `python -m unittest discover -s tests -p 'test_agent_supervisor.py' -v`: 30 tests passed.
- Same current checkout: `test_chamber_launch.py`: 8 tests passed; `test_chamber_security_review.py`: 19 tests passed. Total current focused checks: 57 passed.
- Before later source edits, also ran `test_persona_agents.py` (4 passed) and `test_agent_broker_recovery.py` (1 passed). Treat those five results as earlier-snapshot checks, not final-source proof.
- Before later source edits, ran `python -m scripts.chamber_launch agent-synthetic --output process/setup-2026-11-17-persona-agent-loops/operator-independent-review-run-v0.1 --fault after-initial`, then `agent-recover` on that directory. The resulting fixture reports 9 personas, 90 stages, closed majority result, 90 unique broker-applied supervisor records, 97 unique broker request IDs, zero inference calls, and zero reserved cost. It is explicitly stale for current-source qualification because the exact source hashes changed after creation. A snapshot review found no same-round argument/candidate or ballot leakage in its 90 broker views; that observation is also limited to the stale fixture snapshot.
- Parent coordinator separately reported current majority90/recovery success after these source edits. Not independently re-run by this reviewer; coordinator owns that current end-to-end evidence.

Independent finding: no concrete correctness defect was demonstrated in the reviewed operator path or current focused tests. Role and channel policy is ultimately enforced by Forum preflight and broker apply; persona identity/card bytes resolve through the exact registry; supervisor replays durable local states and rejects unknown outcome resubmission; the fake-only route gate remains closed to live adapters. This is an operator review, not secure isolation qualification or production readiness.

Operational observation (not a correctness blocker): the earlier, stale fake run wrote a 60,958,999-byte supervisor journal for 90 stages because frozen dispatches are repeatedly embedded in state transitions. This size was measured only in that earlier snapshot; confirm current behavior before making an optimization decision.

Inherited evidence versus current checks: do not rely on inherited test reports for current code. Counts above are direct test runs from this reviewer. Full end-to-end current-source recovery is the coordinator's separate evidence; the synthetic directory here is stale and must not be substituted for it.

Runtime restrictions configured versus observed: current operator's route validation permits fake `test-double` only; result metadata reports zero inference and production/secure admission blocked. This was inspected and exercised in the earlier fixture, but it is not evidence of secure isolation. No provider auth was checked and no inference occurred.

Limitations, failures, and redactions: no source edits; no auth, credentials, inference, network calls beyond official documentation, or secure admission. Earlier fixture manifest differs from current tree and is excluded as final-source proof. No generic audit checklist is asserted.

## Filing recovery

Write/read-back result: not performed by reviewer. Exact report artifact is saved at `process/setup-2026-11-17-persona-agent-loops/operator-independent-review-v0.1.md`.

Pending items and next action: coordinator should file this report verbatim to Notion and GitBook repository through established routes, independently verify exact content, and keep live GitBook rendering status separate. Consider excluding or separately archiving the stale 459-file fixture collection if it is not needed for project process evidence; do not claim it verifies the final source.

## GitBook filing

GitBook record path (process/<stable-record-id>.md): `process/setup-2026-11-17-persona-agent-loops/operator-independent-review-v0.1.md`
Notion sync: pending
GitBook repository publication: pending
Publication commit and remote branch: pending coordinator
Exact archive paths and SHA-256 manifest: report and source hashes above; coordinator must prepare the archival manifest if publishing separate output files
Navigation entry in process/SUMMARY.md: pending coordinator
Live GitBook verification: pending
Verified site URL and check date (if available): not checked
Destination-specific failures and recovery action: none observed; destinations not accessed
