# Tool-agnostic system work plan v0.1

Date: 2026-10-14, America/New_York. Status: proposed implementation plan; Stage 1 implemented 2026-10-19 (see [process record](../process/setup-2026-10-19-tool-agnostic-stage1.md) and [Kanban](../docs/orchestration/kanban.md)). Requested branch: `tool-agnostic`.

## Outcome and boundary

Any repository-capable coordinator should be able to discover instructions, prepare a case, freeze packets, invoke available workers, collect outputs, recover interrupted work, and file results without depending on Codex tools. Pi, Claude and Gemini are initial compatibility targets; provider/model names are configuration, not protocol logic. Distinguish the agent host (CLI/application), model backend, and isolation mechanism: changing one must not silently change the others.

Repository access is sufficient for coordinator discovery and local preparation. It cannot supply missing model credentials, Git publication rights, Notion access, or secure worker isolation. Drafting personas must receive only frozen text and phase-authorized context, never repository access. A host with only repository access can prepare/export a run; it must report unavailable execution or filing prerequisites. Secure discussions remain fail-closed. Michael must explicitly choose any instruction-only trial.

Michael retains persona adoption, synthesis and conclusions. Preserve historical rounds, baseline cards, copyrighted-source limits, default chamber procedure, sealed ballots and separate briefs.

## Observed baseline

Repository-backed workflow: `docs/README.md`, `docs/gitbook-metadata.md`, `docs/notion-process.md`, `docs/chambers.md`, `prompts/coordinator.md`, `prompts/chamber-dispatch.md`, and existing process templates. Live GitBook URL/access remains unavailable; repository publication and rendered verification are separate.

`scripts/chamber_forum.py` is a standard-library Python coordinator broker with channel/phase rules, identity capabilities, ballots and exports. Its constructor rejects every mode except `protocol`; no secure runner is implemented. `tests/test_chamber_forum.py` covers broker behavior, not current-host isolation. Keep this broker rather than building a second protocol engine.

Codex coupling appears in README startup, `.codex/agents/*.toml`, dispatch language using `fork_turns="none"`, coordinator research skill references, host tooling instructions and hourly Codex heartbeat. Persona cards and most prompts are already Markdown. Existing secure-execution handoff is a proposal, not implemented capability evidence.

Starting checkout: `802e4c5e4bdea615a2ae9319a888becd0683e1a8`. Initial fetch showed local/remote divergence and dirty navigation plus overlapping incoming round03 artifacts. Incoming metadata was inspected without resetting, stashing or merging others' work. Remote moved during preparation; recheck it before implementation. This plan does not depend on resolving historical round contents.

## Ordered work packages

### 1. Establish one portable entry point

Make root `AGENTS.md` and `prompts/coordinator.md` the concise canonical entry route, linking existing workflow documents. Clarify coordinator versus drafting-worker permissions so the no-tools paragraph cannot be misread as denying coordinator tools. Replace mandatory Codex-specific operations with behavioral requirements: fresh context, exact supplied text, no unauthorized tools, central collection and exact receipts.

Retain `.codex/agents` as optional host adapters. Add minimal host entry files only where a verified host requires them; those files point to canonical instructions instead of copying persona/process policy. Do not assume every host automatically reads AGENTS.md. Provide an explicit pasteable bootstrap prompt and relative repository paths, avoiding Michael's Windows paths and user-local skill locations.

Completion: an unfamiliar repository-capable coordinator can locate the workflow, identify capability gaps, prepare intake and explain why secure dispatch is blocked, without Codex APIs or external skill installation.

### 2. Define capability checks and neutral run artifacts

Use existing case/round templates and JSON exports. Add only missing versioned fields: protocol/run ID, stage, role, card/packet/transcript hashes, exact prompt/output paths, backend and model identifier, host/version, isolation receipt, completion/error state, retry/attempt ID and filing status. Record actual settings; unsupported parameters are unavailable, not invented equivalents. Keep credentials out of prompts, stdout archives and manifests.

Separate coordinator capabilities (repository read/write, Git transport, source preparation, filing) from worker capabilities (fresh text-only inference and controlled return). Probe supported context length, fresh-session behavior, tool denial, output limits, cancellation and isolation. Reject oversized packets before dispatch; follow the existing restricted-retrieval requirement rather than silently truncating sources or granting repository browsing.

Completion: identical protocol artifacts can be consumed by every adapter; missing capabilities stop only dependent work, with an explicit receipt. Source IDs and required Methods handoff survive every transport.

### 3. Deliver a manual reference path before automation

Document export of a complete phase-authorized prompt and import of the exact returned output using repository files. Validate identity/stage, required sections, packet versions and completed barriers before accepting submissions. One coordinator owns the ledger; participants do not read or write the checkout. Manual import alone proves neither isolation nor authorship; bind worker identity through the trusted session and record limitations.

Use this path for preparation and transport diagnostics. An instruction-only discussion still requires Michael's explicit choice; manual transport must not become an implicit secure-mode fallback.

Completion: a coordinator can prepare and recover a synthetic protocol fixture using only Python, Git and text files. No host-specific subagent API is required. No claim of a secure discussion follows from this milestone.

### 4. Add the smallest runner/backend interface

Keep orchestration, authorization and durable state in the coordinator. Define one text invocation boundary: exact frozen input plus explicit configuration produces exact output, termination reason and execution receipt. A transport may use a noninteractive CLI or provider API; avoid frameworks, plugin dependencies and a service layer until a real requirement demands them.

Implement one verified adapter first, then Pi, Claude and Gemini as needed. First establish which Pi product/CLI Michael uses and whether Claude/Gemini mean their CLI hosts, APIs or both. Inspect installed versions and official interfaces during implementation; this plan makes no current CLI-flag or sandbox-support claim. Add a generic adapter only when its input/output/error contract is demonstrated by a concrete second backend.

Adapters must use argument arrays, keep secrets in the trusted gateway, reject model-selected commands/paths, preserve Unicode and exact output, handle timeout/cancellation/nonzero exit/truncation, and record attempts separately. Never silently change models, evidence or generation settings after failure. Model choice can vary by role while packet and phase rules remain invariant. Batch sequentially when concurrency is limited.

Completion: replacing backend/model configuration requires no broker changes. Two different backends pass the same synthetic transport contract; further targets receive individual verified support status.

### 5. Implement secure execution independently of host features

Integrate an externally enforced isolated worker runner with the existing broker. Prefer text-only inference through a trusted coordinator gateway: workers receive no tools, host mounts, credentials, archives or direct network path. If a CLI must execute inside a sandbox, verify the actual process/filesystem/network boundaries; flags, a worktree and a prompt are insufficient. Restrict any gateway to inference, preventing arbitrary browsing or tool forwarding. Cloud-provider retention and infrastructure trust remain documented limits, not local sandbox claims.

Bind worker sessions to broker identity outside model text. Treat forum messages and supplied sources as untrusted content; they cannot grant new capabilities. Persist accepted/rejected operations and exact prompts/outputs before advancing phases. Add atomic writes and restart recovery with deduplicated submissions. Keep secret-bearing state separate from publishable exports and avoid sealed-ballot leakage in participant logs.

Replace the unconditional secure refusal only after real enforcement and adversarial receipts exist. Missing host primitives or credentials leave secure mode blocked.

Completion: actual workers cannot access another chamber, impersonate actors, read repository/archives, expose credentials, browse arbitrary URLs, message peers, delegate or bypass phase gates. Crash/restart tests preserve independent submissions, simultaneous argument barriers, sealed ballots, abstention decisions, strict roster majority, deadlock handling, winning author and separate briefs.

### 6. Make research and filing portable

Translate mandatory research-skill references into a repository-defined evidence contract using `docs/persona-research.md`: provenance, supporting/challenging evidence, locators, read scope, exclusions and claim classification. Academic Research Suite remains an optional implementation of those requirements when available; do not strip rigor when replacing its tooling. Coordinators research; drafting personas use the frozen packet.

Make filing use local exact archives and independent destination receipts, then Git CLI and either Notion API, supported connector or a documented human handoff. GitBook remains primary metadata; Notion remains required mirror. Unavailable access remains pending and blocks claims of complete filing. A human handoff must include exact versioned contents and require read-back evidence.

Make the hourly Codex heartbeat optional host automation around the same task-boundary checks; document manual checks for hosts without scheduling. Keep stable IDs, retry checks, read-back, navigation, Git Sync publication and live render verification. Never treat a push to a feature branch as GitBook publication through `origin/main`.

Completion: a coordinator without Codex connectors can generate a complete filing bundle, publish with authorized Git access and verify Notion through an available route, or preserve explicit pending receipts. No persona gains archive access.

### 7. Verify compatibility and document operation

Reuse broker tests; add meaningful adapter, persistence and adversarial tests as features arrive. Start with deterministic synthetic fixtures, then an actual isolated worker case for each supported execution route. Compare protocol compliance and visibility, not identical prose across models. Provider mocks verify transport logic, not live inference or isolation.

Publish installation, bootstrap, capability report, prepare/run/collect/recover/file instructions, required credentials, context limits, failure behavior and an individually evidenced support matrix for Pi/Claude/Gemini/other backends. Test a clean checkout with no Codex installation and a serial run. Preserve exact prompts, actual model IDs, outputs, failures, runtime versions and independent filing/render receipts.

Completion: another operator can reproduce one synthetic case from a clean checkout, switch at least two demonstrated backends, recover an interrupted case and verify enforced denials. Unsupported hosts remain explicitly unsupported; secure mode never downgrades itself.

## Delivery sequence and decision gates

Ship documentation/bootstrap and capability schema first; manual transport second; one adapter plus durable recovery third; verified isolation fourth; additional hosts and filing routes fifth. Steps 1–3 are useful before a secure runner exists, but cannot authorize a secure discussion. Add adapters only for demonstrated host differences; do not build a universal plugin platform.

Implementation prerequisites: resolve the dirty/divergent checkout in an isolated publication/integration checkout; identify Pi interface; inspect available runtimes and isolation primitives; obtain required model/destination access through existing secure routes. No new persona selection or substantive research question is needed for synthetic testing.

This task creates the branch and plan only. Approval of this plan does not constitute persona adoption or authorization for an instruction-only trial. Detailed provider-interface research belongs to implementation, where current official documentation and installed versions can be checked.
