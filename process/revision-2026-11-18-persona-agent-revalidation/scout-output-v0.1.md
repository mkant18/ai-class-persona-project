# Engineering scout findings: operator paths and persona loops

Date: 2026-11-18  
Checkout: `M:/Coding_Projects/ai_ap_outcomes/.worktrees/persona-agent-loops`, branch `codex/persona-agent-loops`, HEAD `e96639b1caa123976abb4e0d4a9d224882d3039d`.  
Scope: read-only operator/runtime review; no runtime, persona, history, credential, or destination edits. The report is the only file created by this scout.

## Findings

1. **The registry-backed synthetic operator is complete at its intended offline scope.** `scripts/chamber_launch.py` dispatches `agent-synthetic` and `agent-recover` to `run_chamber_agents`. `scripts/chamber_agents.py` resolves the nine-entry registry, derives exact routes for every declared stage, rejects missing/extra/live routes, freezes source hashes, and uses `Supervisor`. Each stage bundles the actor-authorized broker view, exact operation and route; the supervisor verifies the view and broker-applied provenance. Recovery validates the frozen registry/source/route/budget, repairs known local states without duplicate broker effects, and refuses unknown provider outcomes. Its result explicitly says secure admission and production routes are blocked and inference calls are zero. See `scripts/chamber_agents.py:33-57,69-107,156-207,218-265`, `scripts/agent_supervisor.py:252-305`, and `docs/agent-infrastructure.md:21-67,82-107`.

2. **`chamber_ask` remains a distinct question-driven live simulation, not the custom-agent operator.** It loads `process/chamber01/frozen-personas` (`scripts/chamber_ask.py:39`) and constructs its own `Case` on a `BrokerRuntime` (`:128-155`). Its module docstring states it bypasses `agent_supervisor` (`:14`). It has no registry/workflow resolution, no durable attempt journal or recovery command, and its own in-memory call/deadline accounting (`:140`). A restart creates a new `ask-NNN` directory (`:373-375`); persisted stage prompts/completions do not provide idempotent supervisor recovery. The CLI defaults to this question/provider route and requires typed NON-SECURE authorization unless `--yes-non-secure` is set (`:414-447`). Thus a successful question run does not prove the nine adopted definitions, 90 declared deterministic stages, frozen per-stage routing, durable handoff acceptance, or restart behavior.

3. **Smallest operator-path correction:** make the mode explicit before any provider selection, source reads, research, run-directory creation, or viewer startup. Expose the registry-backed `agent-synthetic`/`agent-recover --output` path as the canonical custom-agent command. Keep the question-driven route only under an explicit, clearly labeled NON-SECURE legacy/live mode with its existing affirmative authorization. Do not pass a user’s substantive question into `agent-synthetic`: that runner intentionally uses a fixed fictional fixture question and zero model calls. Do not route live providers through `Supervisor` until its fake-only route gate and all qualification/admission gates are deliberately implemented and separately authorized. Preserve unconditional secure refusal.

4. **Behavioral coverage is asymmetric.** The agent workflow tests prove full 9-agent/90-stage execution, distinct route IDs, fresh context markers, privacy barriers, fault recovery, durable budget, unknown-outcome refusal, and refusal of live routes/retired CLI. `chamber_ask` tests prove a fake-gateway full journey, fresh output directory, content validation, viewer path restrictions, research helpers and OpenRouter argument/key handling; they do not test registry equivalence, durable mid-run recovery/idempotency, unknown provider outcomes, or a complete supervisor loop. That is consistent with its declared NON-SECURE legacy scope, but means it cannot serve as evidence for the custom-agent entrypoint requirement. Exact tests: `tests/test_chamber_agents.py:42-98,100-185`; `tests/test_chamber_ask.py:30-131`.

5. **No live or secure qualification was established.** The successful workflow is deterministic fake output only. The live runner is explicitly NON-SECURE, and the infrastructure matrix says provider adapters remain candidate seams and admission stays blocked. Neither a passing fake test nor an affirmative `--yes-non-secure` flag establishes isolation, provider entitlement/privacy, or secure execution.

## Checks performed

Required repository instructions, `docs/agent-infrastructure.md`, and the frozen session prompt were read. Targeted source/test inspection covered `chamber_ask.py`, `chamber_agents.py`, `chamber_launch.py`, `agent_supervisor.py`, persona registry and their related tests.

Command run from the worktree root:

```powershell
python -m unittest tests.test_chamber_agents tests.test_chamber_ask tests.test_persona_agents tests.test_agent_supervisor tests.test_chamber_launch -v
```

Result: **63 tests passed** in 23.468 seconds. This includes the full synthetic 90-stage journey with a `before-tally` interruption and recovery, all nine registry definitions, canary/barrier assertions, supervisor failure/recovery checks, and the question runner’s fake-gateway happy path. No paid provider, persona agent, or substantive case was run.

## Scope and handoff

No destination was written. Coordinator filing handoff: file the exact frozen brief `process/revision-2026-11-18-persona-agent-revalidation/scout-brief-v0.1.txt` together with this exact report `process/revision-2026-11-18-persona-agent-revalidation/scout-output-v0.1.md` to the required Notion process archive and repository GitBook route, following `docs/notion-process.md` and `gitbook-docs.yaml`. Record Notion read-back, repository/GitBook publication, and live GitBook rendering as separate receipts; leave any unverified destination pending. No commit or publication was made by the scout.
