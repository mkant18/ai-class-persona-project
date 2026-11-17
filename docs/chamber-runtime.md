# Chamber runtime v0.2 — restricted workers, secure admission blocked

Current status (2026-11-17): use [agent infrastructure](agent-infrastructure.md) for offline contracts, durable supervision, support and qualification. The observations below are dated implementation history, not current host admission. Docker relay and trusted host inference require separate evidence. No live route or secure case is enabled by the new offline path.

Effective: 2026-10-15, America/New_York. Coordinator entry and three-axis host/backend/isolation model: [coordinator guide](coordinator-guide.md). Artifact schemas: [chamber-artifacts.md](chamber-artifacts.md). Implementation and receipts: [chamber00](https://github.com/mkant18/ai-class-persona-project/blob/main/process/chamber00.md). This is infrastructure preparation, not Michael's first case. Michael accepted the proposed nine v0.1 roster cards during this task; [exact adoption record](https://github.com/mkant18/ai-class-persona-project/blob/main/personas/roster-adoption-2026-10-15.md). No persona has been run.

Current continuation: [operator commands and session selection](chamber-operator.md), [exact setup record](../process/setup-2026-10-15-secure-runtime.md). Docker's Linux engine now launches restricted UID65534 workloads. `chamber_isolation` implements packet-only container workers with launch-bound stdio and actual hostile syscall/filesystem/network probes. `chamber_gateway` supplies a separate trusted, fresh, text-only Pi SDK request surface. Pi initially returned HTTP401; supported native refresh repaired it, and a subsequent real ChatGPT OAuth generation completed. Local ready metadata alone does not prove inference. Native Codex0.146 still has unremoved tools; project-local0.162.1 controls are checked separately. V1 asks Codex/ChatGPT or Pi at startup, then a specific Pi model; Claude and Grok are V2. Secure gates remain closed. The first substantive [chamber01 simulation](../process/chamber01.md) completed in explicitly authorized non-secure mode with all nine ballots and reasoned deadlock briefs; this is not a secure case.

## Available implementation

Python standard library only; tested on Python 3.14.0 / Windows build 26300. `scripts/chamber_runtime.py` wraps the coordinator-only `Forum` in a durable broker and authenticated loopback JSON-line transport. Random session capabilities map to one configured actor and phase/round; actor names in request text confer no authority. Coordinator authority is in-process and is never accepted from the worker socket. Sessions expire at each phase/round transition. This authenticates bearer possession, not an isolated model process.

Central public hearing channel: `MAIN_Chamber`. Shared questions, released arguments/candidates, evidence supplements, tallies and briefs use that exact channel; private chamber IDs remain separate. Michael deferred the first-case question/task to a follow-up session. Do not invent it or repeat the intake request during this infrastructure task.

Case configuration records the central-channel version. Pre-rename software-test stores that used `public` are version-specific evidence and are refused by this runtime without alteration; replay would require version-matched code. No automatic migration, record replacement or real-case conversion occurs. Historical exported events remain intact. Complete final source is archived; not every transient development source version was independently frozen. No real case existed at the rename.

An exclusive OS store lock prevents two live broker owners. Fsynced intents precede state mutation; fsynced outcomes precede success responses. Reopen replays accepted/rejected operations, completes a durable unfinished intent, and checks recorded results. Actor/request-ID retries return the original captured response only for the same payload. A durable write failure stops further work until reopening. A torn final JSON line fails closed for manual recovery: preserve original bytes and investigate the last complete intent/outcome; never truncate it automatically. No power-loss or hostile-host guarantee is claimed.

Exact accepted/rejected operation parameters and results reside in `operations.jsonl`; invalid-session/prevalidation attempts retain sanitized reasons without supplied credentials/body. `sessions.jsonl` contains token digests, never bearer tokens. Known raw credentials in request fields are rejected before archival, including request IDs and tokens from prior sessions. Encoded secrets or arbitrary sensitive content are not comprehensively detectable; never place credentials in model text. Export exact events with `BrokerRuntime.export`. Keep case store, private prompts and outputs coordinator-only until authorized archival release. `.chamber-runtime/` is ignored by Git; this is not an access-control boundary.

## Invocation and recovery

Run from the repository root:

```powershell
python -m unittest discover -s tests -v
python -m scripts.chamber_verify --output .chamber-runtime/check-001
python -m scripts.chamber_worker --secure
```

Manual file transport (`python -m scripts.chamber_manual`) exports and imports one phase at a time through this same broker. It is a coordinator file path, not a Cursor subagent and not a secure run. Contract: [manual transport](chamber-manual-transport.md).

The second command runs deterministic fixture actors through a real local broker socket: independent justice thoughts and two clerk notes per chamber, memoranda, shared supplement, three simultaneous argument rounds, frozen candidates, sealed ballots, strict majority, winning author and three separate briefs. It checks store close/reopen and exports exact evidence to a new directory. It invokes no model and supplies no isolation evidence. Existing output directories are never overwritten. The third command deliberately refuses secure invocation with a nonzero exit status. The new operator launcher has build, diagnostics, isolation, gateway and synthetic commands; secure-start still refuses admission. Its synthetic orchestration is not a completed real OAuth case until recorded live evidence passes.

Trusted coordinator API, protocol tests only:

```python
from scripts.chamber_runtime import BrokerRuntime

broker = BrokerRuntime(".chamber-runtime/fixture-store", ["fixture-a"],
                       {"fixture-clerk": "fixture-a"}, "SYNTHETIC", mode="protocol")
try:
    session = broker.issue_session(broker.coordinator_key, "fixture-a")
    broker.call(session, "initial-001", "post", channel="fixture-a",
                kind="initial", body="SYNTHETIC initial submission")
finally:
    broker.close()

reopened = BrokerRuntime(".chamber-runtime/fixture-store", mode="protocol")
reopened.close()
```

Never pass tokens on command lines, in prompts, source files or publication bundles. `BrokerServer` binds an ephemeral port on 127.0.0.1; `chamber_worker.request` accepts one authenticated request. Ordinary local processes retain host capabilities. No justice/clerk model should be connected to this transport before the actual isolation boundary exists. The user has not authorized substituting an instruction-only persona trial.

## Protocol additions

Current-round candidate bodies are sealed with arguments until every justice contributes and the coordinator advances. A candidate cannot serve as a side channel around simultaneous replies. Contributions may address one another only through the released prior public transcript; their text cannot change authority, roles, tools or phase access.

`Forum.supplement` admits a unique coordinator-supplied shared evidence ID/body only at the start of an argument round, before any argument or candidate is submitted. Coordinator freezes the same updated packet/transcript for all participants. Evidence discovered mid-round waits at the barrier; if immediate reconsideration is necessary, preserve the interrupted attempt and restart under a new manifest/version. Blind-packet changes require fresh independent drafts. Ballot/brief changes require a new hearing/ballot version; this implementation does not silently reopen a finished attempt. Requests and excluded leads remain archived in their authorized chamber. Michael alone adjudicates compelling abstention; protocol checks cannot judge its semantic merits.

## Required secure boundary and current blockers

Historical chamber00 host receipts: Docker's engine was unavailable, a WSL namespace probe failed, the tested Codex Windows sandbox read AGENTS.md, and Bubblewrap did not launch its payload. These historical observations do not describe the current repaired Docker host. Current engine29.6.2/Desktop4.85 launches Linux workers with verified denial receipts. No global security setting or approval was changed. Model gateway, authentication and full synthetic admission remain separate gates.

Complete gateway/authentication and full-flow verification before changing the unconditional secure refusal. Each justice/clerk stage needs a fresh model context and a separate inaccessible filesystem/memory boundary, no host mounts or coordinator secrets, no shell/tools/browser/archive access, no arbitrary network, and no direct peer route. Worker model text cannot choose identity or destination. Gateway must expose only the frozen phase inputs and authorized broker operations; coordinator alone performs research and publishes shared evidence supplements. A credential's presence or a tool-free prompt is insufficient. Current containers relay frozen packets/completions; inference executes in the trusted gateway with its independently restricted model tool surface, not inside a local container model engine.

Worker probes cover host-canary reads/writes, read-only root, fresh private scratch, shell/process/io_uring denial, socket/peer denial and GitBook/Notion HTTPS setup with a TEST-NET dial target; EPERM occurs before HTTP bytes. Ten actual hostile-worker frames for channel/identity/session/phase/configuration/credential/peer abuse are rejected before any gateway/broker operation. Malformed frames and stale IPC after an actual worker crash fail closed. Codex/ChatGPT and Pi each completed35 real model generations across full main, abstention and deadlock fixtures, all stores replayed. Pi wire request shape is observed; native model tool removal is catalog/source-derived with effective config and live hostile event checks, not an intercepted outgoing tools array. Native request-surface proof and implementation-bound secure admission remain incomplete. Exact artifacts and failures are retained; no synthetic result is Michael's research conclusion.

Only after those receipts pass, Michael supplies the real question/task and approves exact roster/card versions, and freshness/filing gates pass may `chamber01` run. Michael remains sole author and owns synthesis/conclusions. No question is invented here.
