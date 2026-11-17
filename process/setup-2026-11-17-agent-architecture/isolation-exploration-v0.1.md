# Isolation exploration v0.1 — exact coordinator-agent exchange

Date: 2026-11-17, America/New_York.
Agent: `/root/isolation_map`.
Scope: read-only coordinator architecture investigation; not a drafting persona, chamber participant, secure run, or participant-isolation demonstration. Shared workspace access was available. No runtime changes.
Model limitation: the `how` skill's named models and Task tool were unavailable; the parent requested the inherited available model. No model identifier was independently observed by this child.
Base inspected: `8b5e847a61ce83e617116ac860e91b77ddd89f02`. The findings below preserve their original freshness limitation; after their return, the parent reported that the GitHub connector confirmed main identical to local base. This child did not independently repeat that check.
Archive scope: exact received exploration assignment, two retained substantive intermediate messages, exact final returned findings, and exact filing assignment. Tool calls and full tool outputs are not reproduced here; findings identify files read and verification limits. No missing transcript has been reconstructed as verbatim.

## Exact received exploration assignment

```text
Read-only coordinator architecture investigation, NOT blind persona. User asks how system works and how custom agent workflows can be independent except planned communication. Own angle scripts/chamber_forum.py, chamber_runtime.py, chamber_isolation.py, runtime/chamber-worker/*, schemas + relevant tests. Identify actual enforcement versus instructions, phase/actor/message authority, admission blockers, strongest reuse plan, exact lines. Do not modify files, run models, access credentials, or launch cases. Read global harness once. Git fetch auth failed at base 8b5e847a61ce83e617116ac860e91b77ddd89f02 so freshness unavailable. rg launcher broken; git grep or Python. Report components, flow, files read, boundaries, gotchas, open questions. Not alone; preserve edits. No isolation claim for this shared-workspace exploration. how skill's named models/Task tool unavailable; inherited available model.
```

## Exact retained intermediate messages

```text
Key finding: restricted Docker worker is only a packet/completion relay; actual model inference runs in trusted host gateway. Containers don't by themselves isolate model tools or host adapter capabilities (worker.py:102-109; isolation.py:1-5). Secure gates are unconditional in Forum:16-17 and BrokerRuntime:40-41. Existing broker is strong reusable phase/actor/release policy foundation; docs/chambers:37 intentionally releases all initial thoughts/clerk notes/memos at hearing start (Forum.read:93), while private research requests stay private. Gathering exact reuse details.
```

```text
Additional decisive lines: SyntheticRun.stage:156-171 freezes broker-authorized visible transcript; :180-192 launches container relay, calls host gateway.complete(prompt), checks returned text equals completion; :202-216 supervisor alone chooses operation/channel/answer ID. DockerWorker:108-113 no network/mounts, RO root, UID65534, cap drop, no-new-privileges, tmpfs, CPU/mem/PID bounds; :177-184 exact launch ID + byte-frozen packet, no authority fields accepted. Current schemas explicitly exclude secure mode; chamber_schema.py rejects security-claim fields. Secure-start:404-405 unconditionally refuses.
```

## Exact final returned findings

````markdown
Repository-backed findings at `8b5e847a61ce83e617116ac860e91b77ddd89f02`. Git freshness unavailable. Read-only inspection; no models, containers, cases, or tests run.

### Components and flow

The project already separates the communication policy, durable broker, isolated transport, and model gateway. Its secure execution path remains deliberately disabled.

1. `Forum` owns the chamber state machine: initial preparation → memorandum → argument rounds → sealed ballot → tally → briefs. Random credentials bind actors; names inside model output confer no authority. [scripts/chamber_forum.py:14]
2. `BrokerRuntime` wraps `Forum` with phase/round-bound bearer sessions, an exclusive OS store lock, durable operation journals, and replay. [scripts/chamber_runtime.py:36]
3. `SyntheticRun.stage` obtains the actor’s authorized transcript, constructs and saves the frozen prompt, and starts a fresh restricted Docker worker. [scripts/chamber_launch.py:149]
4. The container sends back exactly that packet with its launch ID. The trusted **host process** calls `gateway.complete(prompt)`. The container receives and returns the completion. It is a relay; inference and provider authentication do not execute inside the container. [scripts/chamber_launch.py:180], [runtime/chamber-worker/worker.py:102]
5. The supervisor validates output, selects the permitted broker operation and destination, and submits with its retained actor session. Models cannot choose identities, operation names, channels, paths, endpoints, or provider settings. [scripts/chamber_launch.py:193], [scripts/chamber_launch.py:202]

### Actual communication enforcement

`Forum.post` checks actor role, chamber ownership, phase, submission kind, and duplicates. Clerks cannot submit argument, memorandum, vote, or brief operations. [scripts/chamber_forum.py:60]

`Forum.read` supplies actor-specific views:

- Initial justices cannot see clerk notes or other initial positions.
- At memorandum phase, each justice receives its own chamber notes.
- At hearing start, **all initial thoughts, clerk notes, and memoranda are intentionally released** to justices. This is prescribed by `docs/chambers.md:37`, implemented at `chamber_forum.py:93`.
- Private research requests remain chamber-only.
- Current-round arguments and answer candidates stay sealed until the round advances.
- Ballots remain private until the coordinator tallies.

Only the coordinator advances phases, admits common evidence supplements, approves abstentions, and tallies. Evidence supplements are admitted before a round’s submissions begin. Missing required submissions block transitions. [scripts/chamber_forum.py:99], [:130], [:143], [:165]

`BrokerRuntime.call` rejects sessions outside their original phase and round. Its request deduplication returns the originally captured response rather than a later view of the docket. Coordinator credentials are never accepted by the socket transport. [scripts/chamber_runtime.py:198], [:261], [:287]

### Actual worker restrictions

`DockerWorker` uses an immutable image ID and inspects created configuration before execution. Configuration includes no network, no bind mounts, no published ports, UID65534, read-only root, dropped capabilities, no-new-privileges, private tmpfs, and CPU/memory/PID bounds. [scripts/chamber_isolation.py:101], [:115]

The worker installs an x86_64 Linux seccomp filter denying socket creation/connect/socketpair, process creation/exec, ptrace, mount/namespace manipulation, and io_uring syscalls. [runtime/chamber-worker/worker.py:34]

IPC is single-launch, bounded JSON over attached stdio. The host rejects a changed launch ID, packet, or additional authority fields before gateway invocation. [scripts/chamber_isolation.py:147]

`verify_isolation` contains real host-canary, scratch separation, root-write, syscall/network, and ten hostile IPC probes. Its declared scope is explicitly **container transport only**, excluding gateway/authentication. Current tests cover those probes, but were only inspected during this task. [scripts/chamber_isolation.py:304], [tests/test_chamber_isolation.py:42]

### What remains instructions or unverified

The prompt’s no-tools/no-research language is an instruction. Actual model tool removal must be established independently in each gateway adapter. Container denial does not prove that a host-side CLI cannot discover repository instructions, load extensions, execute tools, or reuse memory.

Secure mode is unconditionally refused in all three entry points:

- `Forum.__init__`: `scripts/chamber_forum.py:16`
- `BrokerRuntime.__init__`: `scripts/chamber_runtime.py:40`
- CLI `secure-start`: `scripts/chamber_launch.py:404`

The manifest schema has no `secure` mode, and `chamber_schema.py` expressly rejects security-claim keys. There is no implemented admission mechanism that binds successful receipts to the currently selected code/image/gateway/policy and opens secure execution.

Existing schema checks also enforce that passing stage receipts contain output hashes and that `synced` manifests contain both Notion and Git publication receipts. These are useful audit controls, not capability enforcement.

### Strongest reuse plan

Keep the durable broker, frozen stage inputs, supervisor-selected operations, exact artifact records, and staged release barriers.

Replace the fixed fixture orchestration with versioned agent/workflow definitions. Each definition should bind role/card, workflow transitions, authorized input artifacts, allowed outputs/messages, provider/model, tools, budgets, and memory lifetime. Identity and permissions must remain outside model-controlled text.

Use provider adapters behind the trusted gateway: OpenRouter HTTP, Codex subscription-native, and Claude subscription-native. Give every analytical stage a fresh context. Persist necessary agent memory only as explicitly authorized, versioned artifacts that the coordinator selects for the next stage. Provider authentication stays outside participant contexts.

For text-only stages, the strongest minimal participant is a frozen request with no tool schemas and no executing model-selected actions. The current relay container contributes transport probes but does not enclose inference; that distinction must remain explicit. Agents requiring local tools need an execution sandbox enclosing those tools, with narrowly brokered access rather than the existing relay alone.

Communication should remain artifact/message based: sender, recipient/channel, case, stage, input version, message type, payload limits, and allowed delivery barrier. No direct shared folders, cross-agent sessions, arbitrary network, or unrestricted agent-to-agent messaging.

Then admit each adapter/workflow combination through current-code-bound hostile capability probes and an end-to-end synthetic journey before enabling secure cases. Fresh context prevents transcript inheritance; it does not prove statistical independence between models or eliminate shared training biases.

### Files read

`scripts/chamber_forum.py`, `scripts/chamber_runtime.py`, `scripts/chamber_isolation.py`, relevant `scripts/chamber_launch.py` regions, `scripts/chamber_schema.py`, `runtime/chamber-worker/worker.py`, `runtime/chamber-worker/Dockerfile`, all three schemas, `tests/test_chamber_isolation.py`, `tests/test_chamber_security_review.py`, `tests/test_chamber_forum.py`, relevant `docs/chambers.md` regions, and the global harness guide.

Open questions: current Docker availability and image receipts; actual gateway request/tool enforcement; supported subscription authentication rules; OpenRouter provider routing/data policies; how reusable agent memory and cross-workflow exposure should differ from the current chamber protocol.
````

## Exact received filing assignment

```text
Filing task. Own ONLY process/setup-2026-11-17-agent-architecture/isolation-exploration-v0.1.md. Save your exact received exploration prompt and exact final returned findings, with date/model limitation/no participant-isolation note; also any substantive intermediate messages you sent if retained. Do not reconstruct missing text as verbatim; identify limits. This is coordinator filing, not persona. You are not alone; do not revert others. Report saved path. Parent GitHub connector now confirmed main identical to local base. No runtime change.
```
