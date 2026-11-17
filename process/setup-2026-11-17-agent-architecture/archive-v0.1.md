# Exact task artifact archive v0.1

Snapshot before filing; destination receipts maintained separately.

## process/setup-2026-11-17-agent-architecture.md

`````text
# setup-2026-11-17-agent-architecture — Current runtime and custom-agent redesign

Date and timezone: 2026-11-17, America/New_York.
Kind: setup / investigation and proposal.
Status: sync pending; runtime unchanged.
Notion parent: https://app.notion.com/p/3f9550ccf4a7813a8e4dc51ccc582f48
Notion child URL / last verified sync: separate filing receipt.
Repository and base commit: mkant18/ai-class-persona-project, 8b5e847a61ce83e617116ac860e91b77ddd89f02.

## Request and scope

Exact user request:

```text
Can we please rework the way that this project works, we need to create a bunch of custom agents that have their own work-flows, calling OpenRouter based models in tandem with my Claude or Codex subscription. Please start by figuring out HOW the system works, as well as how to make them independent and isolated but-for the planned communication methods.
```

Investigation first. No new card, case, inference, credential migration, provider adapter, global setting or secure admission change. Michael remains sole author. Nine adopted v0.1 cards and historical outputs preserved. Proposed architecture is not adopted policy. Inherited no-first-question text conflicts with later chamber01 records; no case is invented or dispatched.

## Changes and rationale

Saved [architecture v0.1](setup-2026-11-17-agent-architecture/architecture-v0.1.md), current task-state.md and this process record/navigation entry. Exact investigation dispatches and outputs are archived beside the report. Hash manifest freezes attributable artifacts; record and receipt metadata are separate to avoid recursive archiving.

Current runtime has a chamber-specific broker and one run-wide Codex/Pi gateway. Pi is ChatGPT OAuth, not OpenRouter. Docker workers relay packets; inference runs in the trusted host gateway. Reuse staged visibility and durable recovery; propose versioned agents/workflows, per-stage model routes and explicit communication permissions. Host custom-agent TOML alone cannot establish isolation.

## Methods and verification

Read global harness once and local workflow/method documents. Applied how skill: two scoped read-only coordinator explorers, then an explainer continuation. These are shared-workspace implementation collaborators, not chamber participants. Skill-named external model slugs/Task API unavailable; inherited available model/collaboration API substituted. OpenAI docs manual route and official provider documentation informed interface observations. Notion knowledge-capture workflow used for required archival mirror.

Git CLI fetch failed for missing usable HTTPS authentication; gh reports mkant18 token invalid. Authenticated GitHub connector compare of base against main returned identical, ahead_by 0, behind_by 0, total_commits 0. Connector fetched docs/coordinator-guide.md matched local. No incoming changes needed integration at that check. CLI fetch is not marked successful.

Current preflight command: python -m scripts.project_doctor --profile coordinator --json --tier 0.
Overall fail. Existing test suite ran 74 tests with one error in DockerIsolationTests.setUpClass: Docker Linux engine pipe absent. Scripted chamber broker/recovery and chamber01 software orchestration self-test passed. These exercised no model inference and establish no current isolation qualification. Doctor produced its own synthetic broker evidence under .chamber-runtime/doctor-verify-d9c5e3ff47444d7d. Prior production/OAuth reports are inherited evidence only.

Current global codex-cli: 0.169.0; Claude Code: 2.1.316. Project adapter still pins Codex 0.162.1. No upgrades, provider-auth probes, credential reads/copies or model calls. Installed Claude help shows relevant controls but does not establish effective tool removal/auth. Docker was not started or repaired.

Official sources/read limits are recorded in architecture-v0.1.md. Manual downloaded under ignored tmp/openai-docs-cache. rg launcher failed; used tracked-file inventory and scoped PowerShell reads/searches. Failed absent workflow.md/pstack-rule reads were corrected using the tracked workflow index; no result relies on absent files.

Rendered GitBook root redirected to inaccessible administration URL through web tool. Live freshness/rendering unavailable. Notion parent fetched; returned as-of timestamp 2026-10-19, so it supplies archival context, not current live GitBook proof.

Optional question exact text: For the redesign, should each agent retain private memory across stages, or start fresh each stage with only explicitly released material?
Options: Fresh stages with explicit handoffs (Recommended); Private memory within each case; Private memory across cases.
Michael's exact answer on 2026-11-17: “Fresh stages with explicit handoffs (Recommended)”. This adopts the redesign memory rule: fresh provider context for every stage, continuity solely through explicit authorized artifacts. No runtime implementation is claimed.

## Exact inputs and artifacts

Complete authored report, explorer prompts/outputs, root task-state snapshot and navigation change are frozen in archive-v0.1.md and manifest-v0.1.json. The architecture explanation is the explainer output, with separate appended coordinator source/control notes. Summaries in this overview do not replace exact archived output. No raw secrets or unrelated private data included.

## Filing recovery

Fetch established Notion parent before child creation. Read back exact artifact blocks, not only titles. Preserve stable ID and contents if either destination fails. Existing origin/main remains Git Sync destination. CLI authentication unavailable; connector publication, if used, must preserve branch and verify exact files without force.

GitBook record path: process/setup-2026-11-17-agent-architecture.md.
Notion sync: pending; separate receipt records actual read-back.
GitBook repository publication: pending; separate receipt records actual commit.
Publication target: origin/main.
Archive: setup-2026-11-17-agent-architecture/archive-v0.1.md and manifest-v0.1.json.
Navigation: process/SUMMARY.md.
Live GitBook verification: unavailable via web tool; independent pending status.

Next proposed engineering milestone: qualify OpenRouter plus native subscription routes behind one bounded text contract, then run a mixed-provider synthetic workflow with actual capability denials and replay. Runtime definitions do not adopt new personas or resolve writer/jury exposure.


`````

## task-state.md

`````text
# Current task — agent architecture investigation

Date: 2026-11-17, America/New_York.

Objective: explain the current system and propose independent custom-agent workflows combining OpenRouter with native Codex/Claude subscription routes. Investigation precedes implementation.

Constraints: preserve nine adopted v0.1 composites, historical cases, sole authorship, secure refusal, owner policies and unrelated untracked `.reticle/`, `.skillopt-sleep/`, `tmp/`. No substantive discussion or paid model call authorized by this investigation. No credential copying or global configuration changes.

Verified: local base 8b5e847a61ce83e617116ac860e91b77ddd89f02. Git CLI fetch failed authentication; authenticated GitHub connector compare reports main identical to base. Two read-only coordinator explorers inspected provider/runtime and broker/isolation slices. These collaborators share workspace and are not chamber participants. Current gateway selection supports only codex/pi and is run-wide. Pi uses ChatGPT OAuth. Docker workers relay packets; model inference runs in trusted host gateway. Secure entry points refuse unconditionally.

Current checks: project_doctor coordinator tier0 ran 74 tests with one Docker setup error (engine pipe unavailable). Scripted broker/recovery and chamber01 software self-test passed. This is not current model or isolation evidence. Global Codex 0.169.0 and Claude Code 2.1.316 detected; project Codex pin remains 0.162.1. Rendered GitBook unavailable through web tool (redirects to administration site).

Evidence: investigation record `process/setup-2026-11-17-agent-architecture.md` and linked architecture-v0.1.md. Official OpenAI manual downloaded under ignored `tmp/openai-docs-cache/`; source URLs retained in the report. Notion process parent fetched; GitHub connector is readable despite CLI token failure.

Confirmed steering: Michael selected fresh stages with explicit handoffs. Unresolved: Claude subscription-compatible context/tool isolation needs qualification; OpenRouter adapter and per-stage routing absent. No runtime changes made.

Next action: archive exact investigation inputs/outputs, mirror to Notion with read-back and publish through existing origin/main destination using the authenticated connector if possible. Independent filing receipt records outcome without changing the frozen report. Engineering continuation begins with per-stage route and workflow contracts; no runtime implementation/admission claimed.

`````

## process/SUMMARY.md

`````text
# Table of contents

* [Custom-agent architecture and isolation investigation](setup-2026-11-17-agent-architecture.md)

* [Word planning document and Zotero import](revision-2026-10-15-planning-word-zotero.md)

* [AI Outcomes planning document v0.1](revision-2026-10-15-planning-document.md)

* [Process records](README.md)
* [Tool-agnostic platform Stage 1 — portable entry and schemas](setup-2026-10-19-tool-agnostic-stage1.md)
  * [Capability report v1 JSON](setup-2026-10-19-tool-agnostic-stage1/capability-report-v1.json)
  * [Pre-commit quick snapshot (not the audit-fix receipt)](setup-2026-10-19-tool-agnostic-stage1/capability-report-v1-precommit-quick-snapshot.json)
* [Secure launch computer-setup session prompt](setup-2026-10-15-secure-launch-session-prompt.md)
  * [Exact reusable prompt](setup-2026-10-15-secure-launch-session-prompt/prompt-v0.1.txt)
  * [Exact navigation change](setup-2026-10-15-secure-launch-session-prompt/navigation-v0.1.json)
  * [Destination receipt](setup-2026-10-15-secure-launch-session-prompt-receipt.md)
* [OAuth launch routes and sandbox requirements](setup-2026-10-15-oauth-chamber-launch.md)
  * [Exact inputs and plan archive](setup-2026-10-15-oauth-chamber-launch/archive-v0.1.md)
  * [Destination receipt](setup-2026-10-15-oauth-chamber-launch-receipt.md)
* [AI Outcomes research direction and safeguards](revision-2026-10-15-proposal-alignment.md)
  * [Destination receipt](revision-2026-10-15-proposal-alignment-receipt.md)
  * [Exact artifact archive](revision-2026-10-15-proposal-alignment/archive-index-v0.1.md)
    * [Exact archive part 1](revision-2026-10-15-proposal-alignment/archive-part1-v0.1.md)
    * [Exact archive part 2](revision-2026-10-15-proposal-alignment/archive-part2-v0.1.md)
    * [Exact archive part 3](revision-2026-10-15-proposal-alignment/archive-part3-v0.1.md)
    * [Exact archive part 4](revision-2026-10-15-proposal-alignment/archive-part4-v0.1.md)
* [MAIN_Chamber infrastructure, verification and roster adoption](chamber00.md)
  * [Publication and filing receipt](chamber00-receipt.md)
  * [Runtime invocation and blockers](https://github.com/mkant18/ai-class-persona-project/blob/main/docs/chamber-runtime.md)
  * [Michael's exact roster adoption](https://github.com/mkant18/ai-class-persona-project/blob/main/personas/roster-adoption-2026-10-15.md)
  * [Roster proposal](chamber00/roster-proposal-v0.1.md)
  * [Final integration and current checks](chamber00/integration-final-v0.1.md)
  * [Adversarial evidence and limits](chamber00/adversarial-scope-v0.1.md)
  * [Exact archive index](chamber00/archive-index-v0.1.md)
  * [Exact archive part 1](chamber00/archive-part1-v0.1.md)
  * [Exact archive part 2](chamber00/archive-part2-v0.1.md)
  * [Exact archive part 3](chamber00/archive-part3-v0.1.md)
  * [Exact archive part 4](chamber00/archive-part4-v0.1.md)
  * [Exact archive part 5](chamber00/archive-part5-v0.1.md)
  * [Exact archive part 6](chamber00/archive-part6-v0.1.md)
  * [Exact archive part 7](chamber00/archive-part7-v0.1.md)
  * [Exact archive part 8](chamber00/archive-part8-v0.1.md)
  * [Exact archive part 9](chamber00/archive-part9-v0.1.md)
  * [Exact archive part 10](chamber00/archive-part10-v0.1.md)
* [Merge all project work into main and verify GitBook](revision-2026-10-15-main-gitbook-sync.md)
  * [Publication and verification receipt](revision-2026-10-15-main-gitbook-sync-receipt.md)
  * [Exact publication archive part 1](revision-2026-10-15-main-gitbook-sync/archive-part1-v0.1.md)
  * [Exact publication archive part 2](revision-2026-10-15-main-gitbook-sync/archive-part2-v0.1.md)
  * [Exact publication archive part 3](revision-2026-10-15-main-gitbook-sync/archive-part3-v0.1.md)
  * [Exact publication archive part 4](revision-2026-10-15-main-gitbook-sync/archive-part4-v0.1.md)
  * [Exact publication archive part 5](revision-2026-10-15-main-gitbook-sync/archive-part5-v0.1.md)
  * [Exact publication archive part 6](revision-2026-10-15-main-gitbook-sync/archive-part6-v0.1.md)
  * [Final publication navigation](revision-2026-10-15-main-gitbook-sync/publication-navigation-v0.2.md)
* [Michael confirmed sole authorship](revision-2026-10-15-sole-authorship.md)
* [GitBook readability and persona navigation](revision-2026-10-14-gitbook-readability.md)
  * [Exact before/after archive](revision-2026-10-14-gitbook-readability/artifacts-v0.1.md)
  * [Publication and filing receipt](revision-2026-10-14-gitbook-readability-receipt.md)
* [Secure execution implementation handoff](setup-2026-10-14-secure-execution-handoff.md)
* [Chamber series setup and broker verification](setup-2026-10-14-chamber-series.md)
  * [Exact setup artifacts](setup-2026-10-14-chamber-series/artifacts-v0.1.md)
  * [Independent filing receipt](setup-2026-10-14-chamber-series-receipt.md)
* [GitBook primary metadata and recurring freshness](revision-2026-10-14-gitbook-primary.md)
* [Repository adoption](setup-2026-10-14-repository-adoption.md)
* [Persona intake revision](revision-2026-10-14-persona-intake.md)
* [Default Notion and GitBook filing](revision-2026-10-14-dual-process-filing.md)
* [Roberts / Dragonfly AI narratives source intake](source-intake-2026-10-14-roberts-dragonfly-ai.md)
* [Nine proposed composite personas](revision-2026-10-14-nine-composite-personas/README.md)
  * [Review roster](revision-2026-10-14-nine-composite-personas/roster-v0.1.md)
  * [Work and geopolitics exact archive](revision-2026-10-14-nine-composite-personas/archive-work_power-v0.1.md)
  * [Institutions and truth exact archive](revision-2026-10-14-nine-composite-personas/archive-institutions_truth-v0.1.md)
  * [Environment, safety and human agency exact archive](revision-2026-10-14-nine-composite-personas/archive-planet_human_safety-v0.1.md)
  * [Intake, audit and review plan exact archive](revision-2026-10-14-nine-composite-personas/archive-common-v0.1.md)
  * [Confirmed filing receipt](revision-2026-10-14-nine-composite-personas/revision-2026-10-14-nine-composite-personas-receipt.md)
  * [Whitespace check clarification](revision-2026-10-14-nine-composite-personas/revision-2026-10-14-nine-composite-personas-whitespace-receipt.md)
* [Four candidate overlooked lenses](revision-2026-10-14-missed-lenses/README.md)
  * [Candidate review overview](revision-2026-10-14-missed-lenses/overview-v0.1.md)
  * [Exact prompt and research archive](revision-2026-10-14-missed-lenses/archive-v0.1.md)
  * [Filing receipt and Michael's later feedback](revision-2026-10-14-missed-lenses/revision-2026-10-14-missed-lenses-receipt.md)
* [Twelve further lens alternatives and diagnostic prompt](revision-2026-10-14-more-missed-lenses/README.md)
  * [Candidate overview](revision-2026-10-14-more-missed-lenses/overview-v0.1.md)
  * [Exact research and new-session prompts](revision-2026-10-14-more-missed-lenses/archive-v0.1.md)
* [Deep persona and group library](revision-2026-10-14-persona-library.md)
* [GitBook persona-library YAML mapping](revision-2026-10-14-gitbook-persona-mapping.md)

* [Round03 — independent missing-lenses diagnostic](round03.md)
  * [Candidate map and Michael interview questions](round03/candidate-map-v0.1.md)
  * [Exact inputs, outputs and verification](round03/README.md)
  * [Verified Notion and repository publication receipt](round03-receipt.md)
* [Tool-agnostic execution work plan](revision-2026-10-14-tool-agnostic.md)

* [Historical Notion import access limitation](setup-2026-10-14-notion-import-access-blocked.md)

* [Codex/ChatGPT and Pi runtime setup](setup-2026-10-15-secure-runtime.md)
  * [Exact runtime archive](setup-2026-10-15-secure-runtime/archive/index.md)
  * [Publication and live-rendering receipt](setup-2026-10-15-secure-runtime-receipt.md)

* [ChatGPT gateway completion validation](revision-2026-10-15-chatgpt-workability.md)
  * [Filing receipt](revision-2026-10-15-chatgpt-workability-receipt.md)
* [ChatGPT launcher acceptance test](verification-2026-10-15-chatgpt-launch.md)
  * [Launch test filing receipt](verification-2026-10-15-chatgpt-launch-receipt.md)
* [Proposed fictional question rehearsal](proposal-2026-10-15-question-rehearsal.md)
* [Approved AI contract review rehearsal](rehearsal-2026-10-15-ai-contracts.md)
  * [Rehearsal filing receipt](rehearsal-2026-10-15-ai-contracts-receipt.md)
* [Nine-persona activation and transport repair](rehearsal-2026-10-15-nine-personas.md)
  * [Nine-persona filing receipt](rehearsal-2026-10-15-nine-personas-receipt.md)
* [2027 hiring simulation preparation](setup-2026-10-15-chamber01-preparation.md)
  * [Full-answer format revision](revision-2026-10-15-chamber01-format.md)
  * [Practical output-budget revision](revision-2026-10-15-chamber01-format-v0.3.md)
* [pstack installation and ponytail repository audit](verification-2026-10-15-pstack-ponytail.md)

* [Interrupted login check and barrier recovery](revision-2026-10-16-chamber01-recovery.md)
* [Official Cursor pstack source correction](revision-2026-10-16-official-cursor-pstack.md)

* [2027 large-firm hiring — completed nine-chamber simulation](chamber01.md)
  * [Readable findings and vote](chamber01/report.md)
  * [Methods and limitations](chamber01/methods.md)
  * [Common evidence with read scopes](chamber01/evidence-v0.1.md)
  * [Immutable final candidates](chamber01/final-candidates.md)
  * [Released sealed ballots](chamber01/sealed-ballots.md)
  * [Independent rubric reviews](chamber01/jury-review.md)
  * [Nine reasoned deadlock briefs](chamber01/deadlock-briefs.md)
  * [Human claim and recommendation dispositions — pending](chamber01/claim-dispositions.md)
  * [Exact broker docket](chamber01/run-004/forum/README.md)
  * [Exact archive and reconstruction guide](chamber01-final-archive/README.md)
  * [Verified filing and live-rendering receipt](chamber01-receipt.md)

`````

## process/setup-2026-11-17-agent-architecture/architecture-v0.1.md

`````text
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


`````

## process/setup-2026-11-17-agent-architecture/isolation-exploration-v0.1.md

`````text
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

`````

## process/setup-2026-11-17-agent-architecture/runtime-exploration-v0.1.md

`````text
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

`````
