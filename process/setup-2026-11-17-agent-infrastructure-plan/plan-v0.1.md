# Agent infrastructure improvement plan v0.1

2026-11-17, America/New_York. Planning only; no runtime changes or admission.

## Recommendation

Retain the chamber broker and its protocol. Introduce a small, offline stage-contract compiler before adding providers. Bind each dispatch to a frozen agent, workflow stage, authorized packet, route, budget and attempt. Extend the existing gateway interface rather than introduce an orchestration framework. Qualify the relay, inference gateway and provider separately. Secure refusal stays until implementation-bound evidence is admitted in a later task.

The first useful implementation slice is **WP1: prepare and validate a two-stage synthetic workflow without inference**. WP0's small preflight repair makes its verification reliable. A mixed-provider live exercise is a later qualification gate, not the first engineering change: routing before enforceable packet and attempt contracts would reproduce the current coupling.

Michael has already decided: every stage starts fresh; continuity comes only from explicit authorized handoffs. No private persistent model memory, resumed sessions, inherited host transcripts or implicit cross-case continuity. Nine adopted v0.1 composites, historical cases, sole authorship, unresolved writer/jury exposure and secure refusal are protected. Runtime definitions do not adopt personas or authorize discussions.

## Evidence and freshness

Current implementation inspected at local HEAD `8b5e847a61ce83e617116ac860e91b77ddd89f02`. Authenticated connector compared that base to main: two documentation commits ahead. It separately confirmed main identical to `e86d6f0dec070528715d27ceb66efeb9958afc6b`. No intervening runtime changes appear in that comparison. Remote coordinator guide was read; it matches the local guide. CLI `git fetch origin` still fails HTTPS authentication. Integration was not attempted past that failure; no reset, stash, overwrite, credential change or force-push. Publication can use the existing authenticated connector with an expected-head check.

Local SUMMARY and prior task-state have the same normalized Git blob IDs as remote. Prior filing-receipt JSON has identical parsed content and differs only by trailing whitespace; retain local bytes. Its `b8d6ae1...` commit is the content publication; `e86d6f0...` is its later receipt/state publication. The prior overview still says pending: its separate receipt supersedes that frozen status, rather than proving a new pending failure.

Current `project_doctor --profile coordinator --json --tier 0` exits 1: 74 tests, one Docker setup error (Linux engine pipe unavailable); scripted protocol/recovery and chamber01 software self-test pass. Exact report and console are adjacent. These are software checks, with no inference or current isolation qualification. Doctor's Notion environment skip is not a connector-access verdict; the connected Notion parent was readable.

Installed help/version checks: Claude Code 2.1.316, global Codex 0.169.0. Project pin remains 0.162.1; current auth/entitlement and actual model execution were not probed. October receipts describe earlier completed OAuth generations and isolation probes; they are historical evidence, not admission for today's client/configuration. Live GitBook was unavailable through the web tool; repository-backed requirements were used.

## Ranked intervention points

| Rank | Problem and consequence | Intervention | Disposition |
| --- | --- | --- | --- |
| P0.1 | Docker secures a relay, while inference runs on a credential-bearing host. Relay denials cannot prove model execution denial. | `SyntheticRun.stage`, `DockerWorker`, `CodexOAuthGateway._session`, `OAuthGateway._call`; WP2/WP5 | Keep relay enforcement; qualify gateway separately. Do not move credentials into relay containers. |
| P0.2 | No frozen per-stage agent/workflow/route contract; one run-wide gateway and fixture-specific rules. | `select_session`, `session_gateway`, `SyntheticRun.__init__/stage/run`; WP1/WP3 | Add one validated dispatch contract and route lookup; retain chamber protocol. |
| P0.3 | Broker recovery is durable, but provider dispatch/reply/application are not one recoverable lifecycle. A crash can leave paid work uncertain. | `SyntheticRun.stage`, `BrokerRuntime._invoke/_recover`, `save`; WP2 | Add a supervisor attempt ledger; reuse broker request deduplication. Never claim exactly-once inference. |
| P0.4 | Qualification is not bound to all policy/config/dependency inputs; native outgoing tool surface remains unobserved. | `identity_digest`, gateway checks, schemas, secure constructors; WP5/WP6 | Complete invalidation fingerprints and independent receipts before admission. |
| P1.1 | OpenRouter and native Claude adapters absent; Pi is ChatGPT OAuth, not a general provider route. | `chamber_gateway.py`, `project_config.py`, launch factory; WP3/WP4 | Add explicit adapters; quarantine Pi as legacy pending supported-interface review. |
| P1.2 | Tier-0 isolation tests run against an unavailable Docker engine, and the prepared skip environment is unused. | `project_doctor.run_unittest/build_report/evaluate_tier`, `tests/test_project_doctor.py`; WP0 | Separate software and container checks with truthful skips. |
| P1.3 | Runtime agent identity, persona adoption and host TOML can be mistaken for the same thing. | `.codex/agents`, personas, dispatch template, new definitions; WP1 | Reference cards by immutable version/hash; host files remain convenience pointers. |
| P2 | Operator/docs claims are duplicated and sometimes contradictory; board does not describe all available implementation. | coordinator hub, operator/OAuth/setup pages, roadmap/cards; WP7 | One support matrix and canonical procedure; preserve dated historical records. |

### What exists and should be reused

`Forum.post/read/advance/candidate/supplement/vote/tally/brief` already enforce chamber identity, phase, release, voting and brief rules. Hearing deliberately releases **all initial thoughts, clerk notes and memoranda**; research requests remain private. Arguments/candidates are sealed until round barriers and ballots until tally. Changing those exposures is a protocol decision, not a routing optimization.

`BrokerRuntime` already provides single-store ownership, fsynced intent/results, poisoned-write refusal, phase/round-bound capability sessions, exact request deduplication and replay. `_invoke` returns a captured prior read rather than gaining later context on retry. Keep these semantics. BrokerServer's loopback transport is coordinator infrastructure; do not expose it directly to participants or call loopback an OS sandbox.

`save` creates immutable artifacts. `DockerWorker.start/complete` binds launch IDs and exact packet bytes; `inspect_configuration` and `verify_isolation` explicitly qualify the container only. Retain those tests and scoped receipts. `CodexOAuthGateway` already creates ephemeral threads, checks account/model/config/instruction sources and refuses unexpected capability events. Those are valuable controls, but detecting an event after execution is not proof an unsafe tool could never execute.

The historical `process/chamber01/run_case.py` contains useful batch freezing, transcripts, bounded formatting retries and separate rubric-review artifacts. It invokes the host gateway directly, without Docker; do not generalize its non-secure authorization. Preserve that historical driver and run artifacts. Use its patterns in a new current supervisor only when needed, without copying its question, roster, evidence or hardcoded candidates.

## Current official interfaces and corrections

Sources checked 2026-11-17. Documentation establishes supported surfaces, not local qualification, account entitlement or guaranteed OS isolation.

**S1 — Codex authentication:** native ChatGPT login and API-key billing are different routes. Use native login/account checks; no exported bearer or invented subscription endpoint. API access is not implied by a subscription. [Official authentication](https://learn.chatgpt.com/docs/auth).

**S2 — Codex app-server:** supported local integration provides fresh `thread/start`, separate resume/fork operations and instruction-source reporting. Keep app-server and a pinned tested version. No resume/fork for stage continuity. Empty dynamic tools alone does not remove built-ins; qualify effective controls and executor boundary. Current docs may differ from pinned 0.162.1. [Official app-server](https://learn.chatgpt.com/docs/app-server).

**S3 — Claude plan usage:** current official guidance explicitly supports Agent SDK and `claude -p` drawing on subscription limits when signed in with the plan; API-key use is a distinct billing path, including linked credits where eligible. The prior investigation's broad third-party-usage caution is not a sufficient reason to reject the personal native route. Local eligibility remains untested. [Official plan guidance](https://support.claude.com/en/articles/15036540-use-the-claude-agent-sdk-with-your-claude-plan).

**S4 — Claude bare mode:** removes discovery but excludes OAuth/keychain subscription credentials and retains built-in tools. Thus `--bare` cannot satisfy the requested subscription route. [Official headless guide](https://code.claude.com/docs/en/headless).

**S5 — Claude candidate launch:** investigate ordinary native `-p` with safe mode, restricted mode, no built-in tools, strict empty MCP configuration, no persistence, fresh session and exact model. `allowedTools` controls approval, not the full tool set. Managed policy can still affect execution. Installed help exposes these controls; their combination, effective startup hooks, fallback behavior and empty-list argument handling need tests. Do not publish the candidate as a qualified command yet. [CLI reference](https://code.claude.com/docs/en/cli-reference).

**S6 — Claude credential precedence:** competing environment credentials/provider switches can change the effective billing route. Scrub overrides and verify native authentication without reading/copying tokens. A fresh cwd does not isolate a user credential store. [Authentication](https://code.claude.com/docs/en/authentication).

**S7 — OpenRouter:** use its documented API with its own credential. Exact model plus an allowed provider/endpoint, `allow_fallbacks:false` and `require_parameters:true` constrain routing. Record actual returned route; refuse mismatches. Default provider routing can ignore unsupported parameters. Disable server tools/plugins, model fallback, transforms and presets that change the frozen request. [Quickstart](https://openrouter.ai/docs/quickstart), [provider routing](https://openrouter.ai/docs/guides/routing/provider-selection).

**S8 — Provider privacy:** provider retention/data policy must be selected and evidenced independently. Network isolation cannot establish upstream confidentiality or statistical independence. Do not assume all OpenRouter upstreams have one retention policy. [Data collection](https://openrouter.ai/docs/guides/privacy/data-collection).

The existing Pi adapter calls a Pi-managed `openai-codex` route and pins a ChatGPT backend URL. Historical success does not establish first-party support for that subscription integration. Prefer native Codex for requested subscription work; keep historical Pi receipts and do not silently relabel Pi as OpenRouter. Removing Pi from current supported choices can wait until callers migrate; no deletion of archived code or evidence.

## Dependency-ordered work packages

All packages below are proposals. Each ends with exact artifacts, passing scoped checks and required filing. No package authorizes paid inference, login changes, a discussion or opening secure mode during this planning task.

### WP0 — Repair the software-only verification entry (small prerequisite)

Problem: `run_unittest` constructs `env` and never supplies it to `subprocess.run`. It also selects Docker skipping from executable presence rather than the chosen tier; an installed CLI with no daemon breaks the promised software-only tier. `build_report` can probe provider auth below tier 2 when a provider is supplied; `evaluate_tier` requires both legacy OAuth routes at tier 2.

Files/functions: `scripts/project_doctor.py:run_unittest/build_report/evaluate_tier`, `tests/test_project_doctor.py`, Docker test suite selection, `docs/getting-started.md`.

Smallest fix: explicitly select software-only tests at tier 0 (or pass the existing skip environment correctly); reserve actual Docker tests for tier 1. Report not-run versus failed distinctly. Make optional auth checks explicit and route-scoped; secure qualification still requires every selected route. No Docker startup/repair, installs or auth changes as a side effect.

Dependencies: none. Gate: real tier-0 command with Docker executable present/engine absent passes software checks and records container/auth qualification not run; tier-1 still fails without engine. Regression asserts child invocation receives intended environment or suite. Secure refusals still tested. No inference traffic. This fixes measurement, not security readiness.

### WP1 — Offline agent/stage/route compiler (first useful slice)

Problem: `.codex/agents/placeholder-*.toml` are host instructions, not a reusable execution registry; fixture routing/packet construction is embedded in `SyntheticRun`. The old proposal's private-state option conflicts with Michael's confirmed fresh-stage rule.

Affected/proposed files: new `agents/` JSON definitions, `workflows/` JSON definitions, one `scripts/agent_contract.py`, one `scripts/prepare_agent_stage.py` CLI, focused tests; extend existing schema machinery only as needed. `personas/` and `.codex/agents/` remain untouched. Reuse `chamber_schema.validate_document` where its supported subset suffices; do not assume full JSON Schema support or add a library for ordinary checks.

Smallest fix: pure compiler accepts an explicit agent/version, workflow/stage, authorized artifact IDs/hashes, route map and limits; emits immutable canonical dispatch JSON plus exact prompt/hash. Agent definition references card version/hash, assignment and output contract. Workflow defines stage inputs, message types/recipients and barrier prerequisites. Frozen route map is keyed by agent and stage, independent of identity/permissions. Support one two-stage fixture first, then encode chambers without a second protocol engine.

Enforce freshness as a required invariant, not a selectable memory mode. A handoff is an immutable coordinator-admitted artifact with sender, recipient/channel, source stage/version, hash and release barrier; path references stay coordinator-side. Provider receives exact authorized text only. Reject missing/extra inputs, duplicate IDs, mismatched hashes, unknown routes, forbidden channels, cycles, unsatisfied barriers and oversized inputs before constructing an adapter. Reject traversal/symlink references outside permitted artifact roots. Do not silently summarize/truncate evidence. Token capacity and output reservation are route-specific; conservative byte/character bounds alone cannot certify token fit.

Dependencies: WP0 for reliable full software gate. Exact completion criteria: CLI prepares fixture A-stage1, B-stage1, then fresh A-stage2 only after the authorized handoff exists. Unique canaries prove B-stage1 and A-stage2 omit forbidden peer/prior material; A-stage2 includes only its explicitly released handoff. Frozen route differences alter no authorization. Invalid inputs exit nonzero and emit sanitized failure evidence without provider construction, credential lookup, subprocess inference or network. Changed inputs require new version/directory; no overwrite. Existing broker tests and secure refusals pass; nine cards and historical cases retain hashes. Exact CLI artifacts, rejection cases and filing receipts are reviewable. This slice does not run models or claim isolation.

### WP2 — Durable supervisor attempt binding and bounded recovery

Problem: broker operations are recoverable, but a crash between dispatch, completion save, broker acceptance and `accepted.json` can leave an ambiguous or partially recorded stage. Session scope is actor/phase/round; it does not itself bind model route, prompt hash or supervisor attempt. Generation/time counters are not a durable provider-spend ledger.

Files/functions: `SyntheticRun.stage/save`, `BrokerRuntime.issue_session/call/_invoke/_recover`, new supervisor ledger module only if it keeps launch code small; stage receipt schema and emitters. Preserve existing broker journal formats for historical replay.

Smallest fix: persist `prepared -> dispatched -> completed|failed|unknown -> validated -> broker-applied` with stable attempt and operation IDs, packet/route hashes, deadline and reserved generation/token/cost bounds. Supervisor holds capabilities; models supply body/declared ballot fields only. Narrow each new dispatch to intended operation/channel and attempt. Reuse broker idempotency to repair a missing acceptance file without resubmitting inference. Record schema/length rejection and retain the existing bounded fresh-context format repair; no silent provider/model change or cumulative retries across restart.

Dependencies: WP1. Gate: fault injection at each fsync boundary, disk full, termination, duplicate request with altered payload, stale session and reopened store. Replay preserves sealed visibility and exact accepted content. An uncertain provider outcome is marked unknown and never automatically billed again. Supervisor cannot release a dependent stage until completion/acceptance artifacts are durable. Preserve existing manual-recovery refusal for incomplete journal tails; provide inspect/reconcile instructions, not automatic truncation. Credentials excluded from publishable artifacts; launch/session epochs and recovery policy tested.

### WP3 — Freeze per-agent/per-stage routing behind existing gateway seam

Problem: `SESSION_PROVIDERS`, `select_session`, `session_gateway`, `SyntheticRun.gateway` select one route per run; adapters have different prompt limits and omit common termination/usage metadata.

Files: `scripts/chamber_launch.py`, `scripts/chamber_gateway.py`, `scripts/project_config.py`, run/stage schemas and tests. Historical chamber01 driver remains frozen; a future current entry consumes contracts.

Smallest fix: resolve a prevalidated route for each dispatch, then call a bounded request-to-result adapter with exact input, immutable route and deadline/limits. Return text or preserved error, termination category, effective model/provider/auth class, versions and observed usage. Unsupported limits and unavailable cost are explicit unknowns. No plugin registry, autonomous model selector, fallback chooser or general workflow engine. Preserve existing `complete(prompt)` compatibility while migrating active callers; remove duplicated active wrappers only after migration.

Dependencies: WP1/WP2. Gate: two fake routes run a complete staged fixture through the real supervisor; routes vary per actor/stage and packets/permissions do not. Unknown/unqualified route, response route mismatch, nontext/tool output, cancellation, oversized output, context overflow and quota failures stop dependent work. Frozen fingerprints cover project config, schemas, definitions, workflow, catalog, adapter/dependency versions and image/config, rather than only `chamber_*.py`. No actual model call for this gate.

### WP4a — Add OpenRouter text adapter

Files: one adapter in gateway module (split only if readability demands), explicit non-secret local config references, contract tests and setup matrix. Use stdlib HTTPS before adding an SDK dependency unless a demonstrated transport need justifies it.

Fix: one documented API endpoint, exact model/provider allowlist, separate credential handle, explicit no-fallback/no-tools request, bounded bytes/output/deadline, sanitized errors and route/usage receipt. Refuse unsupported policy parameters and tool calls. Do not accept model-supplied endpoints or read native subscription stores. Reserve maximum spend before dispatch; local cancellation cannot promise remote billing cancellation. Preserve unknown costs/partial generations.

Dependencies: WP3; live qualification additionally WP5. Gate: local fake HTTP server captures exact request and tests Unicode, 401/403/429, truncation, unexpected tool calls, provider substitution, malformed usage and timeouts. No secret in artifact/log. Later explicitly authorized bounded real call verifies effective upstream/model, usage and privacy policy; mock success alone does not qualify a route.

### WP4b — Qualify native Codex; add native Claude candidate

Files/functions: `CodexOAuthGateway._args/_session/check`, project pins/bootstrap, new Claude adapter, launch factory and tests. Do not globally upgrade either client. Separate proposal for changing project pin, with reviewed configuration/catalog differences and requalification.

Fix: native clients manage their own subscription login. Fresh process/context each stage; no continue/resume/fork. Codex retains supported app-server. Claude candidate uses documented subscription-compatible controls from S3–S6, empty tool/MCP surface and a controlled cwd; do not use bare mode, copy OAuth tokens or synthesize HTTP subscription calls. Native auth presence is distinct from effective route and billing verification. Prevent managed hooks/config from adding capabilities or fail closed when they cannot be excluded.

Dependencies: WP3; live qualification WP5. Gate: stub client transcripts prove request/account/model/context/event checks, child environment scrubbing, no discovery, cancellation and errors. Then effective auth/tool/discovery evidence and an authorized bounded native generation for each exact route/version. Provider token stores remain only in trusted native processes. If no enforceable text-only subscription configuration can be demonstrated, mark that adapter unavailable; keep coordinator-native use separate. Pi remains legacy/unqualified until its documented support is settled.

### WP5 — Qualify relay and inference gateway as distinct boundaries

Files/functions: `chamber_isolation.DockerWorker/verify_isolation`, `runtime/chamber-worker/worker.py`, gateway subprocess launch/environment, provider adapter tests and new qualification receipts.

Smallest fix: preserve relay probes. Add gateway-specific qualification with a controlled execution identity/cwd, least filesystem access, permitted credential-store access for native auth and restricted provider egress. The inference process must not gain coordinator archives, broker/store access, other-stage contexts, shells/MCP/hooks or peer messaging. Native process access needed for authentication belongs in the trusted computing base; it is not participant capability. Child environment allowlists alone are not filesystem/network isolation.

First assess enforceable Windows/WSL process/account and egress controls using harmless synthetic canaries; select the smallest supported mechanism. Do not assert a Windows permission flag supplies Linux container semantics. Do not relocate inference into today's networkless relay: that breaks native auth/network and changes the trust design. If OS controls cannot protect the host from a compromised gateway, explicitly retain trusted-host residual risk and leave any stronger admission claim blocked.

Dependencies: WP2/WP3 plus candidate adapters. Offline checks precede any real request. Gate: actual canary read/write, repository/archive/peer access, command execution, unauthorized DNS/HTTP, direct broker access and context contamination probes fail at the boundary they test. Allowed provider transport works only for the frozen request. Evidence separates configured, observed, source-reviewed and unobservable controls. Native outgoing zero-tool evidence remains a blocker until captured through a supported inspection surface or replaced by equivalent reviewed prevention plus actual denied-execution proof; never log OAuth payloads to obtain it. Relay, gateway and upstream privacy remain separate receipt sections.

### WP6 — Bind qualification and admission; run mixed-route synthetic gate

Files: qualification schema/validator, `chamber_schema.py`, doctor/reporting, `identity_digest`, secure entry points (`Forum`, `BrokerRuntime`, launch `secure-start`) and adversarial tests. Do not introduce caller-set verified booleans.

Fix: qualification names exact implementation/config/catalog/dependencies, execution boundary, provider/model/auth class, input/output controls, probe versions/results and limitations. Any material mismatch invalidates it. Store integrity is protected from participants; hashes are not evidence against a malicious trusted coordinator. Preserve historical schema bytes; new required fields get the version bump required by `docs/chamber-artifacts.md`. Validate newly emitted receipts at every write, not merely example fixtures.

Dependencies: WP0–WP5. Gate: missing, stale, forged, partial or mismatched receipts keep all secure entry points closed. Later separately authorized synthetic execution mixes OpenRouter and at least one qualified native subscription route, with fresh stages, legal handoff, hostile-channel attempts, quota/auth failure, crash recovery and cost reconciliation. Additional native route qualifies independently. No adopted personas, real question or forced research conclusion. A passing synthetic gate still does not settle writer/jury exposure or authorize a real case. Implementing admission requires its own reviewed task after this evidence exists; until then keep unconditional refusal.

### WP7 — Consolidate operator entry and documentation

Files: `docs/coordinator-guide.md` as hub; `docs/getting-started.md` for setup; runtime/operator/OAuth pages for deep references; `docs/chamber-artifacts.md`; `prompts/coordinator-*.md` and bootstrap; `docs/orchestration/kanban.md` plus `cards.json`; current work plan and root instructions only after conflict reconciliation.

Fix: one support matrix distinguishes host, model/provider/auth, relay, gateway, observed qualification and admission. Clearly label fixture/manual transport, non-secure historical case, documented candidate and qualified route. Tier 2 checks selected routes, not mandatory Codex+Pi. Remove duplicated active setup instructions by replacing them with pointers; preserve dated plans/receipts. Do not install manual transport or generic multi-host features unless a current use needs them. Reuse the existing filing lifecycle; do not build a second archive service.

Dependencies: current evidence can be annotated early; final support claims require relevant gates. Gate: second operator from a clean M: checkout can prepare offline fixture, see unavailable capabilities, recover from retained artifacts and file through available destinations without inference or credential changes as setup side effects. All commands state whether they spend money or use credentials. Notion, repository publication and live GitBook statuses remain independently recoverable.

## Unresolved decisions and limits

Confirmed choices are not reopened: fresh stages, explicit handoffs, planned enforced channels, OpenRouter alongside supported native subscription routes, adopted nine-card baseline and Michael's sole authorship.

Engineering qualification must settle which Windows execution/egress boundary can actually protect the gateway, which exact project-native client version is supportable, whether managed Claude policy permits a no-tools/no-discovery route, and which provider controls are observable. These require evidence before a design choice, not a speculative framework now.

Before live qualification Michael still needs an exact OpenRouter model/upstream/privacy policy and bounded spend authorization; native account entitlement must be checked through supported interfaces. No model is chosen from a popularity list. Writer assignments, writer/jury exposures, persona revisions/additions and authorization for any substantive case remain separate research decisions. No question is invented.

The root/project-brief text saying no first task was supplied conflicts with later chamber01 records; chambers.md and the historical driver document the actual case. Flag for an explicit scoped documentation reconciliation; do not erase history or use that contradiction to launch another case. The existing roadmap's manual-transport ordering and historical OAuth pages are evidence of earlier plans, not reasons to rebuild working broker/gateway primitives.

## Verification and filing gate for this planning task

This plan is complete when exact request, plan, current doctor evidence, freshness/provider observations and changed state/navigation are saved with hashes; the same stable-ID record is read back from Notion and published to existing remote main without force. Live GitBook rendering is a separate status. No runtime code, credentials, cards, case outputs or secure entry behavior changes. Current test failures and unavailable destinations remain explicit.
