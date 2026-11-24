# Agent infrastructure — current execution and qualification

2026-11-17. This is the current support matrix and offline operator path. The
[coordinator guide](coordinator-guide.md) remains the project entry. The
[ranked plan](../process/setup-2026-11-17-agent-infrastructure-plan/plan-v0.1.md)
defines dependency gates; the [implementation record](../process/setup-2026-11-17-agent-infrastructure-build.md)
records exact source, tests and remaining gaps.

## Definitions and authority

`agents/` defines reusable runtime assignments and output contracts. A persona
card supplies perspective; its version/hash and Michael's adoption remain
separate from runtime identity. `.codex/agents/` supplies optional host
instructions, not enforced isolation or persona adoption. The new examples are
retained as compiler fixtures. `agents/persona-registry-v1.json` now resolves all
nine adopted v0.1 cards by canonical path, exact Git UTF-8/LF content hash and version, separately
binding each portable agent definition's LF byte hash. CRLF checkout conversion is normalized explicitly; card files and adoption are unchanged.

## Complete custom-agent operator

From the repository root, without login, credentials, Docker or model inference:

```powershell
python -m scripts.chamber_launch agent-synthetic --output .chamber-runtime/agents-001
python -m scripts.chamber_launch agent-recover --output .chamber-runtime/agents-001
```

The user-facing `scripts.chamber_ask` entry selects the same runtime with
`--agent-synthetic --output <fresh directory>` or `--agent-recover --output <existing directory>`.
Its `--self-test` also runs the registry-driven chamber. The former question/live
path bypassed the supervisor and now refuses before authentication, source reads,
research, viewer launch or provider construction. Retired `Case`/viewer helpers
were moved into `tests/legacy_chamber_ask.py`; the active operator exposes no direct
gateway runner. Test injection and software labels are not admission boundaries.
Historical cases and archived full-brief policies remain unchanged.

The first command runs nine initial submissions, eighteen independent clerk
assignments, nine memoranda, nine candidates, three simultaneous argument rounds,
nine sealed ballots, tally, winning brief and eight separate briefs: 90 declared
agent stages. These are deterministic test outputs, not simulated persona opinions
or a substantive discussion. `--scenario abstention` exercises approved fictional
abstention; `--scenario deadlock` stops at the reasoned full-roster tally without
inventing a winner. All nine exact adopted cards resolve in every scenario.

`scripts/persona_agents.py` is the runtime resolver, and
`workflows/chamber-personas-v1.json` declares 126 permitted stages, including
alternative brief kinds. Clerk supporting/opposing tasks reuse the owning card
as a perspective with an independent role assignment; they adopt no new persona.
Every invocation constructs a fresh adapter. The validated registry loop policy
drives the two-attempt format-repair bound; durable supervisor states implement
reservation, fresh dispatch, validation, broker application and accepted handoff.
Personas receive no tools or delegation. Optional `.codex/agents` projections
are not required and cannot change these portable runtime contracts.

Continuity is an explicit frozen `broker_view` with actor, phase, round, complete
authorized events and canonical hash. Supervisor compares it with the real Forum
view and requires each visible model event to have one exact durable
broker-applied supervisor source and matching broker outcome. Broker permissions
remain authoritative for independent submissions, private chambers, current-round
sealing, ballots, winning-author order and separate briefs. Coordinator alone
advances/releases, supplies common supplements and performs filing. Text in a
handoff cannot select a route, identity, operation or capability.

`--routes <JSON>` replaces the complete per-agent/per-stage route map only for a
new run. Unknown/missing stages and live routes fail before adapter construction.
OpenRouter and native Claude/Codex candidate adapters remain independently tested
seams for these offline commands. The separate [live research desk](live-research-desk.md)
uses a checked native subscription factory in explicitly NON-SECURE mode; secure
admission remains blocked. No paid inference is
performed by either agent command. Old `synthetic` / `synthetic-branch` CLI commands
now refuse the direct-gateway bypass and point here. Their historical three-actor
harness remains for archived tests, and historical chamber01 artifacts are intact.

For restart verification, add `--fault before-tally` (or the phase checkpoints in
`--help`) to the first command, then run `agent-recover` against the same directory.
Recovery validates the frozen source/card/registry hashes, routes and persisted
budget. It repairs known local completion/application/acceptance without repeated
inference or broker effects. An undispatched prepared reservation can resume
within its original deadline; a dispatched attempt without durable completion
becomes unknown and blocks. Unknown outcomes never trigger an automatic retry.
Changed implementation or malformed/torn artifacts require inspection; preserve
them and use a new versioned run rather than editing history.

Current implementation evidence and exact filing:
[persona agent loops](../process/setup-2026-11-17-persona-agent-loops.md).
This is offline integration only. Gateway filesystem/network/tool/credential
denial, current native subscription entitlement, exact OpenRouter model/upstream
privacy and bounded live qualification remain prerequisites for live operation.
Michael remains sole author; writer/jury exposure decisions remain unresolved.

## Frozen stages

`workflows/` defines stages, actor bindings, permitted operations, channels and
handoff barriers. Each dispatch freezes its definitions, authorized inputs,
exact prompt, route and limits. Every stage starts fresh. Prior outputs enter
only through explicit coordinator-admitted handoffs. No resume, private model
memory, inherited transcript or implicit peer history is supported. A route
change changes the route fingerprint, never grants input/channel authority.

The compiler validates coordinator preparation; it is not an isolation boundary.
The coordinator and artifact store remain trusted. Hashes detect changes, not a
malicious coordinator. Workers never receive credentials, broker capabilities,
archive paths, or authority to select operations. Native and provider tool
controls require independent qualification.

## Support matrix

| Route or boundary | Current functionality | Current qualification |
| --- | --- | --- |
| Offline compiler | Versioned synthetic agent/workflow definitions and immutable exact stage bundles | Software tests and real CLI fixture; no inference |
| Durable supervisor | Broker-bound attempts, explicit route selection, recovery and spend reservations | Fake routes only; no secure claim |
| OpenRouter | Candidate fixed-API text transport, explicit upstream/model/no-fallback controls; local request/response tests | No live call, credential/entitlement/privacy or upstream qualification |
| Native Codex subscription | Existing pinned app-server gateway reused by candidate wrapper | Historical calls are not current admission; effective outgoing tool denial and gateway boundary unresolved |
| Native Claude subscription | Candidate non-bare restricted/safe/no-tools command, bounded local runner and transcript checks | Local transport tested; effective native auth, managed hooks/policy, version and production integration unqualified |
| Pi | Existing legacy ChatGPT OAuth gateway retained | Historical evidence only; not OpenRouter or a new supported subscription abstraction |
| Docker worker | Launch-bound packet/completion relay | Separate relay probes; current Docker engine unavailable at build checks |
| Inference gateway | Trusted host executes inference outside relay | Same-user cwd/environment probe allows outside read/write and loopback; confinement unqualified |
| Secure admission | Existing unconditional refusals preserved | Blocked; diagnostic receipts cannot open it |

The public adapter factory accepts fake routes only. Candidate classes expose
injected test seams, not a live execution CLI. No caller-set `qualified` status
or Boolean enables production or secure execution. Adding a production factory
requires reviewed enforcement evidence and separately authorized bounded live
qualification. A passing mock never qualifies an account, upstream or OS.

## Prepare and verify without inference

Run from the existing repository on M: on this Windows machine. No installation,
login, credential changes or provider generation is needed:

```powershell
python -m scripts.project_doctor --profile coordinator --json --tier 0
python -m scripts.prepare_agent_stage --request tests/fixtures/agent-contract/request-a1.json --artifact-root . --output .chamber-runtime/agent-a1-001
python -m scripts.agent_supervisor --artifact-root . --output .chamber-runtime/agent-fixture-001
python -m scripts.agent_qualification inspect --output .chamber-runtime/agent-qualification-001
python -m scripts.agent_qualification probe-host --output .chamber-runtime/agent-host-probe-001
```

Each output directory must be fresh. The compiler writes an exact prompt and
canonical dispatch with fingerprints. Inputs exceeding a route's byte bound
fail; sources are never silently truncated. Token declarations are not evidence
of token fit or enforceable provider limits. Any unsupported limit remains
unavailable, and dependent execution must stop rather than estimate qualification.

The host probe uses only synthetic canaries and loopback HTTP. It changes no
firewall, account, approvals or credentials, and calls no provider. Its child is
a same-user Python process, not the native model tool executor; its result
establishes the scope stated in its report.

Current mechanism inventory: the Docker Linux engine pipe is absent. WSL2 Ubuntu
is installed, and a harmless fresh user/mount/network/PID namespace launches
successfully. That primitive is a candidate for further gateway work; it does
not supply a qualified native client/authentication/egress boundary. Windows
Sandbox's executable is absent. No mechanism is admitted from presence alone.

Tier 0 skips container integration and authentication. Tier 1 selects actual
Docker checks and must fail if its engine is unavailable; a lower-tier pass does
not qualify containers. Tier 2 requires an explicit selected route, with
repeatable `--provider codex` / `--provider pi` for the existing legacy checks.
Tier 2 can inspect native authentication; it does not perform the later
`verify-gateway` generation. Do not run auth or generation as a setup side effect.
The older `chamber_launch synthetic` and historical case driver can generate
models; they are not the offline path and are not authorized by preparation.

## Recovery

The provider attempt journal distinguishes prepared, dispatched, completed,
failed, unknown, validated and broker-applied. Reservations persist across
restart. A dispatched attempt without a durable completion becomes unknown;
reopening never resubmits inference. Local completion validation and exact
broker acceptance repair may resume without a provider call. Unknown/failed
attempts consume their reservations; model/provider fallback is absent.

Broker application uses a stable operation ID and exact payload. The coordinator
can look up only that exact durable outcome, including after phase advance, to
repair a missing acceptance artifact. Lookup neither reissues a session nor
applies an operation. Conflicting payloads, stale phase bindings, poison after a
write failure and incomplete journal tails fail closed. Preserve original bytes
for manual recovery; never truncate a tail automatically. Fsync is not a
hostile-host or power-loss guarantee.

Known JSON/schema rejection permits one explicit fresh-context format repair,
including both route and agent output-byte limits. The compiler validates the
effective output contract against every operation, including inherited defaults;
votes must declare the answer/nomination/rationale contract before dispatch.
Failed broker construction releases ownership without repairing stored bytes.
Repairs retain the existing limits,
matching the earlier two-attempt policy. Both attempts retain identical frozen
input/route and consume durable reservations. Unknown outcomes and route changes
are never repair retries. Phase/role/channel/duplicate permission is preflighted
through the existing Forum on an inert copy before adapter construction, then
checked again on real application. Handoffs bind the exact source workflow,
stage and agent definition versions as well as accepted output content.

Only broker-applied outputs may cross dependent release barriers. Provider
completion alone cannot release a stage. Capability tokens remain in the
coordinator process and never enter model prompts or publishable receipts.

## Independent qualification gates

The separate `support_agents` editorial store validates every proposed edition by applying its ledger rows in order. Each `before` span must be nonempty and unique in the text at that step; use surrounding context to anchor insertions or repeated phrases. An empty `after` deletes the span. The reconstructed text must equal the entire proposed edition, including whitespace. Existing citation and protected-passage checks still apply. Rejected raw outputs remain inspectable; accepting an edit does not grant author approval or qualify a provider.

`agent_qualification` fingerprints implementation, schemas, workflow/agent and
host definitions, native catalog and supplied dependency/image/execution-policy
identifiers. It records relay, inference gateway and provider controls separately.
Missing/stale/mismatched evidence remains blocked. Configured, source-reviewed,
observed and unobservable controls are distinct; no cross-boundary substitution.
The new diagnostic schema is independent of historical 1.0.0 chamber artifacts.
No current positive boundary probe suite is admitted. Hashes and caller-supplied
`observed-pass` labels cannot establish readiness, even if every file exists.
Adding a supported probe/report protocol and reviewing its actual outcomes remain
prerequisites; diagnostic validation never opens the secure gate.

Before live execution: select an enforceable gateway identity/filesystem/egress
mechanism; demonstrate denied archive/peer/broker/tool access and fresh context;
qualify exact native client/auth/tool configuration or exact OpenRouter
model/upstream/privacy policy; authorize bounded generation/spend. No credential
relocation into today's networkless relay is implied. Native OAuth stays in its
supported trusted client. API access and subscription access are separate.

Current official interfaces checked 2026-11-17:
[OpenRouter chat API](https://openrouter.ai/docs/api/api-reference/chat/create-a-chat-completion),
[provider routing](https://openrouter.ai/docs/guides/routing/provider-selection),
[Codex app-server](https://learn.chatgpt.com/docs/app-server),
[authentication](https://learn.chatgpt.com/docs/auth),
[Claude CLI](https://code.claude.com/docs/en/cli-reference), and
[Claude subscription usage](https://support.claude.com/en/articles/15036540-use-the-claude-agent-sdk-with-your-claude-plan).
Claude's subscription-compatible candidate uses native sign-in and avoids bare
mode, which excludes OAuth/keychain. Managed policy can retain hooks even in safe
mode; flags/transcripts alone cannot settle that boundary.

No new case or persona adoption follows from this infrastructure. Michael's
historical chamber01 question and explicitly non-secure simulation remain in
their original records; writer/jury exposure remains unresolved. File changes
through the [existing lifecycle](notion-process.md), tracking Notion read-back,
repository publication and live GitBook independently.
