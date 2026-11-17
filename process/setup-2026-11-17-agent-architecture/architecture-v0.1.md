# Agent architecture investigation v0.1

Date: 2026-11-17, America/New_York. Base: 8b5e847a61ce83e617116ac860e91b77ddd89f02.
Status: investigation and proposal; runtime unchanged.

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

## Official interface observations and proposed controls

Accessed 2026-11-17. Documentation is not local adapter qualification.

- [OpenRouter quickstart](https://openrouter.ai/docs/quickstart): own API authentication; account and billing route separate from subscription-native sessions. Never export subscription credentials to OpenRouter.
- [Provider routing](https://openrouter.ai/docs/guides/routing/provider-selection): explicitly select model and provider/endpoint; disable provider fallback with `allow_fallbacks: false`; require supported controls with `require_parameters: true`; record actual returned route and observed usage. Disable plugins, server tools, silent transforms and automatic model fallback. Qualify cancellation, context limits and budget enforcement rather than assuming support.
- [OpenRouter data policy](https://openrouter.ai/docs/guides/privacy/data-collection): qualify acceptable upstream retention separately. Local sandboxing does not prove provider-side confidentiality, statistical independence or absence of shared infrastructure.
- [Codex authentication](https://learn.chatgpt.com/docs/auth) distinguishes subscription sign-in and API billing. [App-server](https://learn.chatgpt.com/docs/app-server) is the existing local integration surface; do not offer native subscription auth as a hosted proxy.
- [Codex custom agents](https://learn.chatgpt.com/docs/agent-configuration/subagents) inherit parent permissions, provider and MCP configuration. Model settings and feature disables alone do not establish independent provider or OS boundaries.
- [Claude headless](https://code.claude.com/docs/en/headless): bare mode skips automatic discovery and subscription credentials; built-in tools remain unless independently removed.
- [Claude authentication](https://code.claude.com/docs/en/authentication) and [SDK overview](https://code.claude.com/docs/en/agent-sdk/overview): distinguish native personal use from offering subscription login/rate limits in third-party products. The latter requires approval. This investigation does not settle a particular personal wrapper's entitlement. Use the native session for coordinator work while qualifying any automated participant adapter; no token copying or unofficial subscription endpoints.

## Concrete redesign contract proposed

Agent definition: ID/version, existing adopted card, workflow version, authorized inputs, permitted message types/recipients, output schema, private-state lifetime and budgets. A separate frozen run route map chooses backend/model by agent and stage.

Workflow: explicit stages, transition prerequisites and release barriers. Retain chambers as one workflow. Existing hearing disclosure of all initial work must remain explicit; narrower exposure would be a versioned protocol change.

Memory: Michael confirmed “Fresh stages with explicit handoffs (Recommended)” on 2026-11-17. Each provider stage starts fresh and receives only coordinator-selected, versioned artifacts authorized for that stage. No implicit cross-stage or cross-case model memory. This is the redesign requirement; the current runtime was not changed by recording it.

Communication envelope: sender and recipient/channel bound outside model text; case, stage, message type, payload bounds and delivery barrier validated before admission. No peer workspace, arbitrary network, archives, direct agent messaging or participant-selected routing. Coordinator performs research; evidence supplements release equally at the authorized barrier.

Provider contract: frozen request produces exact output/termination/receipt or preserved error. Record implementation and dependency versions, input hashes, effective route and context/tools, unsupported limits, usage/cost where observed. No fallback on auth/quota errors.

Admission: current-code-bound hostile checks for cross-agent reads, impersonation, stale sessions, premature release, tools/discovery, credentials, network, malformed outputs, cancellation, crash/replay and changed dependencies. No secure flag supplied by an operator or model opens admission. Existing unconditional refusal stays until implementation and evidence qualify.

Text-only stateless inference is the minimal participant. Tool-using workflows require a sandbox enclosing the actual tool executor; the current container relay cannot provide that guarantee. Independent fresh contexts do not establish statistical independence.

## Code pointers and limits

- Forum policy: scripts/chamber_forum.py:14, :60, :93.
- Durable broker: scripts/chamber_runtime.py:36, :198, :261, :287.
- Fixed providers / gateway / stage / host inference / operation / refusal: scripts/chamber_launch.py:23, :98, :149, :180, :202, :404.
- Pi request / native adapter / incomplete tool evidence: scripts/chamber_gateway.py:39, :55, :192, :396.
- Docker config / IPC / probes: scripts/chamber_isolation.py:101, :147, :304; runtime/chamber-worker/worker.py:34, :102.
- Dependency pin/discovery: scripts/project_config.py:10, :54. identity_digest omits some dependencies/configuration; it is not a complete admission fingerprint.
- process/chamber01/run_case.py is a separate case-specific non-secure driver. Earlier no-first-question text conflicts with subsequent chamber01 records; no new case is inferred.

