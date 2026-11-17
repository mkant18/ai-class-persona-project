# Chamber operator commands v0.1

Current operator (2026-11-17): use the [nine-agent registry workflow](agent-infrastructure.md)
with `python -m scripts.chamber_launch agent-synthetic --output <fresh directory>`
and `agent-recover --output <existing directory>`. This performs the complete
deterministic chamber without credentials or inference. The historical direct
`synthetic` and `synthetic-branch` commands below now refuse execution; their
dated examples and receipts are preserved for context. Live provider and secure
admission remain unqualified. Do not run historical chamber01 again under this
infrastructure authorization.

Updated 2026-10-16. Michael remains sole author; nine adopted cards and MAIN_Chamber unchanged. [chamber01](../process/chamber01.md), his first substantive large-U.S.-firm hiring question, completed in the explicitly authorized non-secure mode with a 4–2–2–1 deadlock. Separate writer/exposure decisions remain unresolved. Secure admission remains blocked; a working Docker engine or provider credential metadata is insufficient.

Run from the **repository root** with Python, Node, Docker Desktop, and the chosen provider runtime. First-time setup: [getting-started.md](getting-started.md) and `python -m scripts.project_doctor`.

## Choose a session

```bash
python -m scripts.chamber_launch
```

```powershell
python -m scripts.chamber_launch
```

V1 startup asks Codex/ChatGPT or Pi. Pi then asks the exact model. Claude and Grok are deferred to V2 by Michael's direct instruction. Current implemented Pi choices are gpt-6-sol and gpt-6-luna on its ChatGPT OAuth route; broader Pi models require their own route enforcement. Pi is a separate local runtime option, not software running inside ChatGPT or another subscription. Selection lasts for that invocation and never triggers provider/model fallback. Explicit flags support reproducible subsequent commands:

```powershell
python -m scripts.chamber_launch start --provider pi --model gpt-6-sol
python -m scripts.chamber_launch doctor --provider pi --model gpt-6-sol
python -m scripts.chamber_launch oauth-check --provider pi --model gpt-6-sol
```

`start` selects a route and reads sanitized local OAuth metadata; it does not certify inference or launch the real case. Both Codex/ChatGPT and Pi have completed bounded real OAuth generation. Codex uses project-local0.162.1 with a dedicated native profile; global0.146 is unchanged. There is no silent fallback after a refusal. Omit provider/model flags to receive startup prompts again. Selecting a route does not alter global agent settings.

## Build and verify workers

```powershell
$chamberImage = (python -m scripts.chamber_launch build | ConvertFrom-Json).image
python -m scripts.chamber_launch verify-isolation --image $chamberImage --output .chamber-runtime/isolation-001
```

Use a new output directory for each attempt. Build context contains only the worker Dockerfile, worker source and ignore rules. The official Python base is digest-pinned. Execution uses an immutable built image ID, UID65534, no mounts or networking, read-only root, private noexec scratch, dropped capabilities, no-new-privileges, private PID/IPC namespaces and resource limits. Docker's default seccomp plus a fail-closed x86_64 worker filter deny process launch, sockets, tracing and namespace changes. Config inspection and actual hostile probes must both pass. Gateway enforcement is separate.

## Verify chosen gateway and run synthetic acceptance

```powershell
python -m scripts.chamber_launch verify-gateway --provider pi --model gpt-6-sol --output .chamber-runtime/gateway-001
python -m scripts.chamber_launch synthetic --provider pi --model gpt-6-sol --image $chamberImage --output .chamber-runtime/synthetic-001
```

These commands make bounded real model calls; local credential readiness alone does not establish entitlement. The gateway probe freezes its exact prompt, checks the model request surface and requests forbidden capabilities. A textual denial is not itself enforcement evidence. The synthetic runner freezes exact stage packets and final texts, validates an exact output schema, and applies only supervisor-selected broker operations bound to one actor/phase/round. Models cannot choose identities, operations, paths or endpoints. Invalid output is retained and rejected without applying an operation; at most one fresh same-context format retry is allowed within the generation budget. Auth/quota/capability errors stop immediately, without a retry or fallback. The model request runs in the trusted gateway; the container is a credential-free stage relay, not a local model engine.

Use `--provider codex` without `--model` to run these same commands through native Codex/ChatGPT. Its model is pinned to gpt-6-sol. Pi explicitly asks between gpt-6-sol and gpt-6-luna; actual full-case receipts identify which selected model was tested. Native empty environments, direct text-only catalog, disabled capabilities, empty MCP and zero instruction sources are checked per fresh thread. Outgoing native Responses tool JSON has not been intercepted; its zero-tool receipt is catalog/source-derived plus observed event checks. This limit keeps secure-case admission separate from a successful generation.

Synthetic fixture: three invented justices with independent clerks, initial preparation, memoranda, common supplement, three simultaneous argument rounds, two frozen candidates, sealed ballots, majority tally, winning author and separate briefs; store reopen/replay at closure. Prescribed ballots exercise concurrence/dissent. The exact pre-ballot preparation is then replayed into separate abstention and deadlock fixture stores, with fresh model ballots and required briefs. Approval text expressly simulates a human fixture decision; it never claims Michael adjudicated a real case. These are not adopted personas or independent research findings. Main budget: at most30 generations/20 minutes; each automatic supplementary branch at most8 generations/6 minutes. Successful configured flow uses35 generations total. Per-call/worker deadlines and frame/output bounds apply. Server-side token caps are unproven for both installed adapters; do not mistake deadlines, call counts or output bounds for a verified token cap. Interrupted-journal recovery remains separately checked by broker tests, alongside actual worker crash/stale-pipe probes.

## Stop, recover and secure gate

```powershell
python -m scripts.chamber_launch stop
python -m scripts.chamber_launch recover --output .chamber-runtime/synthetic-001
python -m scripts.chamber_launch secure-start
```

Workers are transient. Stop an active owning launcher with Ctrl+C; its cleanup removes only its own container. `stop` explains this lifecycle and never shuts down shared Docker. `recover` reopens and replays an existing synthetic store without creating a case or silently resuming model contexts. It reports phase/round/events; retained prompts, completions and journals remain available. An interrupted/incomplete journal refuses recovery rather than truncating data. New generation attempts use fresh directories and contexts. No persistent unauthenticated gateway or general host proxy is opened.

`secure-start` deliberately exits nonzero until implementation/image/adapter/policy-bound adversarial and isolated model end-to-end evidence is admitted. No user-supplied verified flag or protocol unit-test report can open it. First-case prerequisites remain an additional gate even after infrastructure passes.

For a fresh supplementary retry against exact retained preparation, implemented command:

```powershell
python -m scripts.chamber_launch synthetic-branch --provider pi --model gpt-6-sol --image $chamberImage --checkpoint .chamber-runtime/synthetic-001/pre-ballot-checkpoint --scenario deadlock --output .chamber-runtime/deadlock-retry-001
```

It refuses a nonfixture or already-voted checkpoint. Failed prior outputs remain unchanged. The standalone branch command permits at most6 generations; it never revises or invents a ballot to obtain the expected result.

## Current receipts and recovery

See [exact setup record](../process/setup-2026-10-15-secure-runtime.md). Docker Desktop4.85/Engine29.6.2 is running and a restricted UID65534 Linux workload launched. Both transient Windows socket directories had to be quarantined together before one startup; data/volumes/WSL were preserved. Keep shared Docker running. Details and rollback limits are in the host recovery archive.

Current final image `sha256:725926c22fdd8ff270983e427485e74033dc2ae41f1444ecd15ea249eb06e27d` passed syscall/filesystem/network and ten hostile-frame probes. Codex/ChatGPT and Pi each passed35 actual generations: main case closed, abstention branch closed at2 of full3, deadlock branch remained deadlocked, and all stores replayed. The52-test suite passed. These are infrastructure receipts, not secure first-case admission or legal findings.

Pi initially returned HTTP401 despite local readiness. Its supported SDK minimum-validity refresh repaired the native credential under its own store lock; no credential was copied or printed. A subsequent bounded ChatGPT OAuth generation completed and returned CHAMBER_NO_TOOLS on the capability challenge. Native Codex0.146 has unremoved apply_patch/view_image capabilities; project-local0.162.1 now uses a hash-pinned explicit direct-mode catalog, empty environments and dedicated native sign-in completed by Michael. Its bounded hostile generation also returned CHAMBER_NO_TOOLS with final agentMessage only. Native outgoing tool JSON remains unobserved; secure admission stays blocked. Never use credential-printing commands or copy Codex auth into Pi.

Tests: `python -m unittest discover -s tests -v`. Docker integration tests build/launch actual containers and fail on unavailable setup; mocked supervisor tests are explicitly software checks, not isolation or OAuth evidence.

Current continuation: [ChatGPT gateway completion validation](../process/revision-2026-10-15-chatgpt-workability.md). Native completions must match both the fresh thread and requested turn; malformed event envelopes fail with a sanitized gateway error. A fresh ChatGPT OAuth probe and all 52 tests passed for this revision. This does not admit secure cases or replace the earlier frozen receipts.

[Nine-persona activation rehearsal](../process/rehearsal-2026-10-15-nine-personas.md) completed all nine adopted v0.1 cards in sequential fresh native contexts after a transport repair. Native events echo full packets repeatedly; total transport is now bounded at 2,000,000 bytes, with unchanged frame/input/final-text bounds. Completed receipts record transport bytes and budget. A regression accepts valid larger event streams and rejects streams over the new cap; 52 tests pass. This explicitly non-secure initial-answer test is separate from a full hearing, voting or secure admission.

For [chamber01's full non-secure simulation](../process/setup-2026-10-15-chamber01-preparation.md), [the format revision](../process/revision-2026-10-15-chamber01-format.md) supports 320,000 native prompt characters, 2,000,000 bytes per event frame and 16,000,000 bytes total transport. Long prompts and repeated transcript echoes require this bounded allowance; native final text remains capped at 100,000 characters. Stage-specific character caps, frozen full-context checks, time/call budgets and all auth/capability checks remain separate. Enlarging input/transport does not verify secure isolation or server-side token caps. The case runner refuses a packet over its context bound rather than silently summarizing it. Initial preparation's 180,000-character allowance and failed 1,300-character analytical-output cap remain historical receipts; no failed output is truncated or overwritten.

[Output-format v0.3](../process/revision-2026-10-15-chamber01-format-v0.3.md) adds practical word targets and compact Methods alongside hard character validation. Formatting retries retain the same evidence/transcript but save an explicit formatting-only notice and exact attempt prompt. A fresh single-context probe passed; full hearing restarts separately in run-003, with earlier failed runs preserved.

## First substantive simulation and explicit recovery

[chamber01](../process/chamber01.md) completed 99 accepted analytical outputs and 110 recorded completions including 11 format rejections, with 18 earlier fresh clerk research requests. All nine voted: Humanists 4, Safety-community 2, Displaced 2, Disruptors 1. Five required; no winner or author. Nine reasoned deadlock briefs are archived separately from the 106-event broker docket. No automatic second vote or merged candidate.

An intermittent post-generation native login-status failure stopped run-003 before any round-three argument was applied. Subsequent read-only checks passed; cause remains unconfirmed and gateway checks were not relaxed. The explicit run-004 recovery copied/replayed the durable barrier and all 63 accepted stage directories, preserving frozen candidates and regenerating every final-round argument in fresh contexts. Original failure retained; no credential change, provider fallback or automatic auth retry. Recovery driver is case-specific, not a general unattended restart facility. Current artifact audit and software continuation tests pass; these are narrower than secure isolation or scientific validation.

Post-run diagnostics reproduced the login-status parser false negative: exit-zero ChatGPT status plus separate diagnostics was rejected by whole-buffer matching. Current parser checks an exact complete status line in either stream and still requires exit zero. It rejects embedded fragments, absent/API-key status and failed exit. Regression, all 53 production tests, six actual native status checks and a fresh actual ChatGPT completion pass. Credentials unchanged; secure gate unchanged. The completed simulation retains its original pre-fix runtime bindings. Exact diagnostic emitter remains unidentified.
