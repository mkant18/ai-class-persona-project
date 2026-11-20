# Operator verification report v0.1

## Scope and snapshot

- Brief: `process/revision-2026-11-18-persona-agent-revalidation/verification-brief-v0.1.txt`
- Worktree: `M:/Coding_Projects/ai_ap_outcomes/.worktrees/persona-agent-loops`
- Branch/base observed before run: `codex/persona-agent-loops`, `e96639b1caa123976abb4e0d4a9d224882d3039d`
- Runtime output root: `.chamber-runtime/revalidation-luna-20261118-01/` (fresh at creation)
- No runtime source edits; no providers, authentication, credentials, secure/production routes, commits, or filing actions.

## Checks and evidence

1. Inspected `process/setup-2026-11-17-persona-agent-loops/verify-operator-v0.1.py`, `tests/test_persona_agents.py`, `tests/test_chamber_agents.py`, relevant `tests/test_agent_supervisor.py` budget/routing cases, and `tests/test_chamber_runtime.py` denied-channel/idempotency cases.
2. Ran the supplied operator verifier after copying it to `process/revision-2026-11-18-persona-agent-revalidation/verify-operator-luna-v0.1.py` and redirecting its destination to `.chamber-runtime/revalidation-luna-20261118-01/operator/`. It completed majority recovery and replay data: result phase `closed`, 9 agents, 90 stages/generations, 0 provider inference calls, zero cost, secure admission blocked, production routes blocked; tally denominator 9 (5–4). Exact run and event artifacts are in `.chamber-runtime/revalidation-luna-20261118-01/operator/majority/`, including `result.json`, `agent-run.json`, broker journal, bundles, and `replayed-events.json`.
3. Ran `python -m unittest tests.test_persona_agents tests.test_chamber_agents -v` with `TMP` and `TEMP` set to `.chamber-runtime/revalidation-luna-20261118-01/test-tmp`. Evidence: `operator-luna.unittest.log`, `operator-luna.unittest.exit.txt`.
   - All 5 `PersonaAgentRegistryTests` passed: exact adopted cards/workflow, CRLF normalization, complete stage preflight, unknown actor/version rejection, tamper and invalid loop policy rejection.
   - All 6 `ChamberAgentFailureTests` passed: durable budget exhaustion, forged authorized-view and spoof rejection, fake-only routes and unknown stage rejection, interruption recovery/idempotency, retired CLI refusal, unknown-outcome no-retry.
   - `ChamberAgentJourneyTests.setUpClass` failed closed before its journey could complete because recovery source hashes changed during the run. The builder concurrently edited `scripts/chamber_ask.py`, which is among the runtime's fingerprinted `scripts/*.py`. This is source-mutation refusal evidence, not a runtime defect. Parent coordinator directed preserving it and waiting for a stable-source notice before rerunning.

## Exact commands

```powershell
$env:TMP='M:/Coding_Projects/ai_ap_outcomes/.worktrees/persona-agent-loops/.chamber-runtime/revalidation-luna-20261118-01/test-tmp'
$env:TEMP=$env:TMP
python -m unittest tests.test_persona_agents tests.test_chamber_agents -v
```

The unittest command exited 1 due to the source-hash change in the class-level journey setup. Full stdout/stderr is preserved in `operator-luna.unittest.log`.

```powershell
$env:TMP='M:/Coding_Projects/ai_ap_outcomes/.worktrees/persona-agent-loops/.chamber-runtime/revalidation-luna-20261118-01'
$env:TEMP=$env:TMP
python process/revision-2026-11-18-persona-agent-revalidation/verify-operator-luna-v0.1.py
```

The verifier produced the complete majority artifacts above. Its outer invocation was stopped after it stalled before recording the remaining scenarios; no claims are made here about abstention/deadlock or later verifier checks from that attempt. Preserve the partial artifacts unchanged.

## Remaining work

- Wait for builder's stable-source notice, then rerun `tests.test_chamber_agents` and `tests.test_persona_agents` and one `python -m scripts.chamber_launch agent-synthetic --output .chamber-runtime/revalidation-luna-20261118-01/launch` with `--fault before-tally`, followed by `agent-recover` and completed replay. Parent handles all three chamber_ask scenarios and fault/recovery/replay.
- Append exact command/result logs and update pass/fail scope when stable-source runs finish.
- Filing handoff: coordinator owns the exact artifact archive and required Notion plus repository GitBook route. This report and runtime evidence are local only; Notion read-back, GitHub publication, and live GitBook rendering remain pending until separately confirmed by coordinator.

## Stable-snapshot rerun (completed before subsequent source edit)

After the first source-mutation refusal, the coordinator declared source stable. I created the fresh runtime root `.chamber-runtime/revalidation-luna-20261118-02/` and ran:

```powershell
$env:TMP='M:/Coding_Projects/ai_ap_outcomes/.worktrees/persona-agent-loops/.chamber-runtime/revalidation-luna-20261118-02/test-tmp'
$env:TEMP=$env:TMP
python -m unittest tests.test_persona_agents tests.test_chamber_agents -v
```

Result: exit 0; 15 tests passed in 103.472 seconds. Exact log and exit code: `operator-luna-final.unittest.log`, `operator-luna-final.unittest.exit.txt`. This covered all nine exact adopted-card definitions, tamper/unknown-stage rejection, bounded loops and durable budget limits, no retry after unknown outcome, denied spoofed/cross-release material, complete deterministic nine-agent 90-stage recovery, replay/idempotency, fresh contexts, and actual launcher recovery. The test's temp root was inside `revalidation-luna-20261118-02/test-tmp`.

A later builder message reported another edit to active `scripts/chamber_ask.py` while I had started `python -m scripts.chamber_launch agent-synthetic --output .chamber-runtime/revalidation-luna-20261118-02/launch --fault before-tally`. I stopped the wrapper before recovery/replay. No exact CLI result was captured; do not treat that attempted CLI sequence as passing. The runtime root is fresh and contains no completed launcher result. Re-run the suite and explicit launcher sequence after the coordinator confirms the post-cleanup source snapshot. Parent owns final `chamber_ask` scenarios and doctor/full-suite checks.

## Current disposition and filing handoff

- Verified: persona registry and operator journey suites passed on the coordinator-declared stable snapshot immediately before the subsequent builder edit.
- Preserved as failure evidence: earlier interrupted journey's fail-closed source hash mismatch during concurrent `chamber_ask.py` mutation.
- Incomplete: explicit standalone launcher fault/recovery/replay after the subsequent edit; no current-source final verification claim.
- Coordinator must archive this report and exact evidence to Notion and the repository GitBook route, then record distinct Notion read-back, GitHub publication, and rendered GitBook outcomes. None were attempted here.

## Correction after delayed command capture

The standalone launcher command sequence completed before the PowerShell capture returned; the three result files were written. This supersedes the preceding statement that the launcher attempt had no result. Exact results:

- `python -m scripts.chamber_launch agent-synthetic --output .chamber-runtime/revalidation-luna-20261118-02/launch --fault before-tally` — exit 1, expected injected stop (`launcher-luna-final-fault.stdout.txt` and `.result.txt`).
- `python -m scripts.chamber_launch agent-recover --output .chamber-runtime/revalidation-luna-20261118-02/launch` — exit 0, phase closed, 9 agents, 90 stages/generations, 0 provider calls (`launcher-luna-final-recover.*`).
- Same recovery command again — exit 0; Python structural JSON comparison of recover and replay stdout returned `json-equivalent=True` (`launcher-luna-final-replay.*`).

The recovery commands accepted the run's frozen source hashes at that time, confirming all three commands used a consistent snapshot. The coordinator then reported the builder's latest source cleanup. These results remain a valid pass for their frozen snapshot, but the current post-cleanup tree still requires coordinator-led rerun before making a current-source claim. No runtime files were altered by this correction.
