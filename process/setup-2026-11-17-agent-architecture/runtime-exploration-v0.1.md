# Runtime exploration and architecture explanation v0.1

Date: 2026-11-17, America/New_York.
Agent: `/root/runtime_map`.
Scope: coordinator read-only investigation and explanation; subsequently authorized archival write to this file only. Inherited available model used; the how skill's named models and Task tool were unavailable. This was not a chamber participant run and makes no chamber isolation claim. No model-provider inference, credential inspection or runtime reconfiguration was performed by this agent. Local base: `8b5e847a61ce83e617116ac860e91b77ddd89f02`.

The following dispatches, intermediate message and returned outputs are preserved exactly as available in this agent's transcript. Tool results remain source observations rather than new runtime qualification. Parent-owned verification supplied in the second dispatch is attributed to the parent.

## Exact exploration dispatch

```text
Read-only coordinator architecture investigation, NOT blind persona. User asks how current system works and future isolated custom workflows with OpenRouter + Claude/Codex subscription. Own angle: scripts/chamber_gateway.py, chamber_launch.py, project_config.py, bootstrap_codex.py; current provider/auth/context/tool boundaries, gaps adding adapters. Do not modify files or call models, no credentials. Read global harness once. Git fetch already failed auth at base 8b5e847a61ce83e617116ac860e91b77ddd89f02; label metadata stale/unverified. rg launcher broken, use git grep or Python. Report components, runtime flow, files read, boundaries, gotchas, exact lines and open questions. You're not alone; preserve others' edits. This exploration is coordinator work, no chamber participant isolation claim. how skill's named models/Task tool unavailable; use inherited available model.
```

## Exact intermediate message

```text
Current code confirms only SESSION_PROVIDERS=('codex','pi') at chamber_launch.py:23; Pi is pinned ChatGPT OAuth, not OpenRouter. One gateway selected for entire SyntheticRun (:98), no per-agent routing. .codex custom agents are only two placeholder prompt/config files, not runtime personas. Gateway generates in trusted host process; Docker stage is packet/completion relay. Fresh native app-server process/thread per call, tool/config checks robust but outgoing Codex tools array unobserved. secure-start unconditional refusal at :404-405. Preparing exact references and gaps.
```

## Exact findings output

Current runtime is a fixed chamber supervisor with two ChatGPT routes, not a general custom-agent platform. Findings are from local commit `8b5e847a61ce83e617116ac860e91b77ddd89f02`; remote freshness remains unverified after parent’s failed fetch. No files changed, credentials read, or model calls made.

**Components and flow**

- `scripts/chamber_launch.py:23-28`: only `codex` and `pi` providers, two Pi model names, three synthetic justices, their clerks, and an invented fixed question/evidence.
- `select_session()` (`:50-65`) chooses one provider/model for a session. `session_gateway()` (`:68-73`) constructs either native Codex or Pi. Claude/OpenRouter are absent.
- `SyntheticRun.__init__()` (`:98-142`) receives a single gateway for the entire run, constructs/reopens the broker, freezes implementation digests and writes its manifest.
- `stage()` (`:149-217`) builds a packet from broker-authorized visibility, saves the exact prompt, starts one Docker relay, calls the trusted host gateway, saves completion/receipt, verifies implementation digest, relays completion back through worker, validates JSON, then applies a supervisor-selected broker operation.
- Models supply analytical text and constrained ballot fields. They cannot select identity, operation, channel, endpoint, path or phase (`parse_output()`, `:76-92`; operation mapping `:197-215`).
- `run()` (`:219-273`) hardcodes initial submissions → clerk notes → memoranda → three argument rounds → ballots → tally → winning and separate briefs → durable replay. It is sequential, with visibility barriers despite sequential generation.
- `secure-start` always throws (`:404-405`). Successful model inference cannot open that gate.

**Gateway boundaries**

`OAuthGateway` (`scripts/chamber_gateway.py:115`) is specifically Pi’s `openai-codex` ChatGPT OAuth route—not generic Pi provider access.

- Its embedded JS loads `AuthStorage`, demands OAuth and the exact ChatGPT endpoint/API/model (`:39-49`).
- Each call launches a fresh Node process, sends one user message, `tools: []`, forces `tool_choice='none'`, rejects a tools field or previous-response reference in the built request (`:55-81`).
- Only plain-text completion blocks accepted (`:101-108`).
- Child environment permits only process-launch/home variables; API keys, routing overrides and `NODE_OPTIONS` excluded (`:127-132`).
- Accepted model names are hardcoded; 30,000-character prompt limit (`:118-124`, `:181-187`).
- `maxTokens: 2048` is requested, but the checked wire receipt shows whether it survived translation. Existing docs correctly avoid claiming proven server-side token enforcement.
- Errors stop without provider/model fallback (`:147-159`).

`CodexOAuthGateway` (`:192`) invokes the project’s pinned native Codex app-server, using its dedicated subscription login.

- Pins model `gpt-6-sol`, Codex CLI `0.162.1`, dedicated `.chamber-runtime/codex-oauth-home`, and a SHA-256-pinned catalog (`:219-235`; `scripts/project_config.py:10-11`).
- Requires exact version and ChatGPT login status (`:243-265`), then verifies effective `account/read` type (`:366-368`).
- Each inference starts a fresh app-server process in a temporary empty directory and a fresh ephemeral thread (`:277-289`, `:383-390`).
- Disables shell, images, multi-agent, hooks, plugins/apps, memories, skill discovery, browser/computer tools and other features; disables project-document ingestion (`:201-217`, `:267-275`).
- Checks effective config, no MCP servers, a single model, no instruction sources, empty environments/dynamic tools (`:369-396`).
- Rechecks account identity; rejects account/route/capability events, nontext/tool items, mismatched turn/thread completion, malformed and oversized transport (`:330-349`, `:391-419`).
- Crucial limit: its receipt labels tool evidence `"catalog-and-source"` (`:396`). It does **not** observe native outgoing Responses tool JSON. Rejecting a later tool event is useful detection but does not prove a forbidden host capability never executed.

Both gateways run inference in the **trusted coordinator-side process**, which retains credentials and host access. The Docker worker is a packet/completion relay. Container isolation does not itself sandbox the host gateway. Tool-surface enforcement there is a separate boundary.

**Custom-agent status**

`.codex/agents/placeholder-a.toml` and `placeholder-b.toml` are two temporary prompt lenses with selected feature disables. They are optional host adapters, not the nine adopted persona cards and not an isolation boundary.

`docs/coordinator-guide.md` explicitly separates host, backend, and isolation; its “Host-specific entry” section says canonical instructions live in the repository. Its permissions section explicitly treats shared-tool Cursor subagents as implementation collaborators rather than isolated chamber workers.

**What the requested redesign needs**

Preserve the broker, frozen packets, phase barriers, create-only artifacts and no-fallback policy. Add:

1. Versioned agent definitions separate from backend definitions: role/card, workflow, allowed inputs/tools/messages, own state retention, output schema and budgets.
2. Per-agent/per-stage provider routing. Today a run has one gateway and one session-level selection.
3. A provider adapter interface covering effective authentication, fresh context, capability/request evidence, bounded completion and sanitized receipt. OpenRouter needs its own API adapter; Claude needs its supported native subscription path. Neither fits the current Pi adapter’s hardcoded OAuth assertions.
4. Declarative workflows or a small explicit workflow engine. Current stages, fixture IDs, candidate labels and voting paths are hardcoded into `SyntheticRun`.
5. Enforcement tests for each adapter, alongside OS containment. Message permissions must remain supervisor-owned; agent text cannot expand its authority.
6. Admission bound to the complete implementation/dependency/config/policy bundle, with fresh host evidence before actual secure use.

**Additional gotchas**

- `identity_digest()` hashes `scripts/chamber_*.py` and worker files (`chamber_launch.py:43-47`) but excludes `project_config.py`, schema files, provider package contents, Codex binary and catalog. Catalog integrity is checked separately, but the current digest is not a complete admission fingerprint.
- Pi discovery chooses the newest installed release by modification time (`project_config.py:54-72`). `OAuthGateway` checks existence of its runtime file, not package version/hash. Future qualification should bind the actual installed dependency.
- Native Codex fallback discovery can find global CLI (`project_config.py:147-160`), but gateway version/catalog checks then refuse incompatible installations. Discovery success is not qualification.
- Current manifests have one `provider` and `model`; no required per-stage route map. Native selected model can be `null` at session level even though actual gateway pins it; completion receipts preserve actual model.
- Format validation allows one fresh same-packet retry, then stops. Auth/quota failures do not retry or fall back.
- Existing current tests are software evidence, largely mocked for gateways. I inspected test names and relevant architecture but ran none; no current OAuth/Docker claims are made.

Files read: global harness; four assigned scripts; `.codex/agents/placeholder-a.toml`; `.codex/agents/placeholder-b.toml`; `schemas/chamber-run-manifest.schema.json`; `docs/coordinator-guide.md`. Test symbol searches: `tests/test_chamber_gateway.py`, `tests/test_chamber_launch.py`.

Open questions: actual installed/provider-supported subscription routes today; enforceable native request surface; intended per-agent workflows and persistent-memory permissions; whether “independent” means fresh stage contexts or private longitudinal agent memory; desired communication topology beyond existing chambers.

## Exact explainer dispatch

```text
Now act as how explainer. Synthesize your findings + isolation_map summary: Forum authorizes role/chamber/phase; BrokerRuntime journals/fsync/replay, phase-bound capabilities, duplicate retries return original captured view. Forum.read initial blind; own clerks at memo; ALL initial/clerk/memos intentionally release at hearing start; research requests private; current arguments/candidates sealed until barrier; ballots sealed until tally. Docker no network/mounts UID65534 RO root tmpfs seccomp hostile probes, only relay; inference host gateway. All secure entry points unconditionally refuse; schema excludes secure claims. Parent current checks: project_doctor tier0 ran 74 tests error1 Docker unavailable, scripted protocol/recovery+self-test passed. Git CLI auth invalid; GitHub connector compare confirms main identical to local 8b5e847a61ce83e617116ac860e91b77ddd89f02. Global Codex0.169.0 Claude2.1.316 present (pinned project0.162.1 unchanged). OpenRouter no adapter; Claude absent. New official Claude headless docs say --bare excludes discovery BUT does not use subscription OAuth (API auth only), so cannot recommend bare+subscription. Claude SDK third-party subscription offering limited; personal route needs qualification. Write user-facing architecture explanation + proposed redesign, 600-900 words max, concrete paths and small mermaid flow, no implementation claim; preserve nine cards and author decisions, no new case. How sections may be omitted per user's terse/no unasked headings preference. No files changed; return exact explanation for parent to save.
```

## Exact explanation output

The project already has a useful communication broker and a restricted worker design. What it lacks is a general system for defining agents, assigning different model providers to them, and running their individual workflows. Today it runs a largely fixed chamber sequence through one selected ChatGPT backend. OpenRouter and Claude adapters do not exist.

The system has three distinct parts. The trusted coordinator prepares evidence, selects identities and models, freezes prompts, and archives results. The broker controls what each participant may see and submit. A model gateway performs inference using credentials held outside the worker. Keeping these responsibilities separate is the right foundation for the redesign.

```mermaid
flowchart LR
    M[Michael: assignment and decisions] --> C[Coordinator and workflow runner]
    C --> B[Broker: permissions and release barriers]
    B --> P[Frozen agent packet]
    P --> W[Restricted worker relay]
    W --> G[Trusted model gateway]
    G --> R[Selected provider]
    R --> G
    G --> V[Validate output and launch identity]
    V --> B
    B --> A[Exact prompts, outputs and receipts]
```

`scripts/chamber_forum.py` implements the chamber rules. Initial submissions are blind. Clerks’ notes become available to their own justice at the memorandum stage. At the hearing, the existing protocol deliberately releases **all initial submissions, clerk notes and memoranda**. Research requests stay private. Arguments and candidates remain sealed until the round barrier; ballots remain sealed until tally. Independence therefore depends on the release schedule as well as the technical isolation.

`scripts/chamber_runtime.py` wraps those rules in a durable broker. Session capabilities bind requests to an actor and current phase; naming another actor in model text grants no authority. The journal records operations before acknowledging success and supports replay after reopening. Repeated identical requests return their original captured response, preventing retries from becoming a way to obtain newly released information.

`scripts/chamber_launch.py` supplies the supervisor, but its `SyntheticRun` is a hardcoded infrastructure fixture: fixed participants, invented evidence, stage sequence and candidate labels. It selects one gateway for the entire run. This is not yet an agent registry or a workflow engine.

`scripts/chamber_gateway.py` contains two adapters. Native Codex uses a pinned project-local app-server and dedicated ChatGPT login. Pi also uses ChatGPT OAuth; selecting Pi does not currently unlock arbitrary Pi providers. Each adapter starts fresh inference context and checks authentication, model routing and a restricted text-only surface. Native Codex additionally checks effective configuration, instruction sources and unexpected capability events. Its outgoing tool request remains unobserved, so its tool-removal evidence is incomplete.

`scripts/chamber_isolation.py` launches separate unprivileged Docker workers with no network or host mounts, read-only roots, private scratch space and syscall restrictions. Hostile probes test denied capabilities. However, those containers relay packets and completions: inference executes in the trusted host gateway. The gateway’s restrictions require their own evidence. Separate prompts or ordinary Codex subagents cannot substitute for that boundary.

Current checks do not establish secure readiness. The protocol and recovery checks passed, but the broader run encountered a Docker-unavailable error. All secure entry points still refuse admission. GitHub’s connector confirmed the repository’s main branch matches local commit `8b5e847a61ce83e617116ac860e91b77ddd89f02`; Git CLI authentication remains unavailable.

I recommend building the new system around versioned **agent definitions**, **workflows**, and **provider adapters**, while retaining the broker.

An agent definition would name its role, card version, workflow, private state, allowed tools, permitted communication, output schema and budget. Its model assignment would be separate: the same role could use OpenRouter, native Codex or a qualified Claude route without changing its communication rights. The existing placeholder TOML files under `.codex/agents/` are host conveniences, not that registry.

Each workflow would specify explicit stages and release barriers. Every stage would receive a constructed packet containing only its authorized inputs. Private continuity, where useful, would come from that agent’s own recorded state; a fresh provider session would prevent inherited host transcripts from introducing unintended context. The broker would mediate every message and reject unauthorized recipients, premature releases and model attempts to change identity or capabilities.

OpenRouter should receive a dedicated API adapter with explicit model and provider routing, credential separation, cost limits and recorded effective settings. Codex should retain its supported subscription login path. Claude needs separate qualification: current headless `--bare` mode removes discovery but uses API authentication rather than subscription OAuth. It therefore cannot simply provide the requested subscription-backed isolation route. Subscription entitlement and sandbox enforcement must be verified independently.

The first implementation milestone should be a small mixed-provider infrastructure exercise that proves private state, permitted communication, denied cross-agent access, recovery and exact accounting. It should precede a substantive chamber run. The nine adopted cards, Michael’s sole authorship, historical records and unresolved research-design decisions remain intact; creating runtime definitions does not adopt new personas or authorize a new case.

## Exact archival dispatch

```text
Filing task. Own ONLY process/setup-2026-11-17-agent-architecture/runtime-exploration-v0.1.md. Save exact exploration prompt, exact findings output, exact followup explainer prompt and exact explanation output you returned, plus substantive intermediate messages if retained. Label unavailable exact content instead of invented verbatim. Note inherited model used; no chamber isolation. You're not alone; do not revert others. This is coordinator archival work only. Parent saved your explanation verbatim in architecture-v0.1.md with appended source notes. Report saved path.
```

## Archival verification and limits

This file is the only artifact written by this agent. Its parent coordinator owns manifest inclusion, exact-content mirroring to Notion, repository publication and live GitBook verification. Those filing destinations are not verified by this agent. Earlier “no files changed” statements are preserved as the exact pre-filing outputs, not assertions that this later archival write did not occur.
