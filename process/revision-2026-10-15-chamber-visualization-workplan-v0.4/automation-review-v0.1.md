# Automation, provenance, and permissions planning review v0.1

Read-only review complete. No files changed, app built, personas run, external destinations used, or current implementation verified.

## Repository grounding

Read `AGENTS.md`, all four requested writing files, `docs/chambers.md`, relevant runtime documentation, `templates/chamber-case.md`, and existing broker code.

Existing capabilities:

- `scripts/chamber_forum.py:47` creates case-local integer event IDs, with actor/channel/phase/round/kind/body.
- `Forum.read` at line 83 enforces broker participant visibility, including simultaneous argument barriers. This is a participant API, not a viewer-audience export policy.
- `Forum.advance` at line 99 checks independent submissions before transition.
- `Forum.tally` at line 165 requires every frozen-roster ballot; uses strict majority of entire roster; publishes tally containing ballots; selects author using winning-voter nominations and frozen roster tie order.
- `Forum.export` at line 198 writes coordinator-only `events.json` and readable `README.md`. Top-level fields are `mode`, `phase`, `roster`, `clerks`, `events`; export identifies itself as instruction-only protocol. Export contains unrestricted coordinator events.
- `scripts/chamber_runtime.py:278` authenticates coordinator export and locks the runtime; durable operation receipts exist separately.
- `process/chamber00/archive-manifest-v0.1.json` hashes archived files. This is historical infrastructure evidence, not an implemented case projection schema.

**New work must be labeled proposed:** completed-phase export envelope, viewer-safe authorization adapter, automatic processing/completion hook, immutable passage schema, source registry, interpretation pipeline, annotation review/version store, replay projection, and UI. No browser app/package or existing `DESIGN.md` surfaced in narrow file inventory. Do not claim established frontend stack.

## Proposed trigger/completion/reprocess contract

Keep protocol, processing, release, and review as independent states. A phase can be protocol-complete, sealed, projection-ready for Michael, and still unreviewed.

Proposed state fields:

| Axis | States |
| --- | --- |
| Protocol | awaiting Michael trigger / running / barrier unmet / completed / interrupted / deadlocked / closed |
| Projection | not started / queued / preparing / ready / partial / failed / superseded |
| Release | policy-controlled; audience and release-receipt version, never a client-side toggle |
| Review | unreviewed / in progress / reviewed with remaining gaps / reviewed |

Michael triggers every protocol stage through trusted coordinator/broker controls. Viewer should show authoritative broker state and the next permitted action. It must not advance a phase, dispatch participants, reopen ballots, or adjudicate abstention because preparation finished. Initial prototype may simulate those controls with synthetic receipts; label simulation clearly. An embedded production trigger requires a separately authenticated coordinator adapter; no coordinator bearer capability enters the browser.

After broker completion, trusted adapter captures immutable export snapshot plus completion receipt. It checks case/attempt, frozen roster/card references, protocol/channel version, phase/round, required artifacts, manifest hashes, release receipt, and archive references. Then automatically queues projection. Reject unknown schema versions, inconsistent references, invalid hashes and credential-bearing bundles. Export existence alone does not prove a completed phase.

Suggested identity for deterministic preparation:

`case + attempt + completed phase/round + export hash + extractor version + release-policy version`

Repeat notification returns existing preparation result. Duplicate trigger while in progress returns same receipt. Stale expected phase/version is rejected. Queue recovery checks durable job receipts before restarting work; no automatic next-phase trigger.

When ready, retain Michael’s current reading position and offer “Prepared changes available.” Do not move focus or autoplay. Prepared replay includes artifact arrival, exact citations, candidate links, issue changes, gaps and earlier/later pairs. Michael can review next/previous, skip, jump to released material, and correct results without arranging any board.

Reprocess unchanged export/rules reuses deterministic result. Changing export, extractor, policy, model or prompt creates a new projection attempt linked to its predecessor. Model output is not reproducible merely because sampling settings are fixed: persist exact accepted output by input/prompt/model/version; intentional regeneration gets a new attempt. Never silently overwrite reviewed results.

## Proposed records and immutable passage anchors

Preserve original export bytes and hashes separately from viewer projections. Namespace existing integer event IDs by case/attempt. Keep candidate IDs exactly as supplied by broker; do not equate different operative answers.

Minimum proposed records:

- Manifest: schema/protocol versions; case/attempt; synthetic/historical/secure classification; frozen roster and order; card versions; source-packet/supplement versions; export hash; phase/round; completion/release receipts.
- Artifact version: stable logical artifact ID, immutable version ID, source event ID, actor, kind, exact archive path, content hash, provenance and visibility policy reference.
- Passage: artifact-version ID; field path into original body; declared offset unit; start-inclusive/end-exclusive offsets; exact quote; quote hash; optional page/paragraph locator.
- Source: source ID/version; bibliographic metadata, jurisdiction/date/status where supplied; read scope/access limits; admitted excerpt/locator; human verification/disposition.
- Derived annotation: ID/version; kind; input passage IDs; issue/dimension; deterministic/proposed origin; extractor or model/prompt version; production attempt; review events; permissions dependency set.
- Review event: reviewer identity, annotation/version, prior review revision, confirm/correct/reject action, replacement content if any, reason, time and source/version references.
- Processing receipt: input hash, step status, exact output refs, failures/limits, timestamps and superseded relation.

Use offsets against immutable original strings—not rendered DOM, mutable Markdown, normalized whitespace, or screen coordinates. Specify Unicode scalar offsets or another single tested unit; JavaScript slicing must honor that contract. Validate quote and offsets agree. Repeated quotation must resolve by offsets and field path; a fuzzy text search cannot silently choose one occurrence.

Proposed record paths might be `viewer/<case>/<attempt>/<projection-version>/manifest.json`, `artifacts/`, `passages/`, `annotations/`, `reviews/`, `replay.json`, and `processing.json`. They are new adapter outputs, not existing implemented paths. Browser receives authorized record IDs/URLs, never arbitrary local filesystem paths.

Unresolvable citations become explicit gaps: cited source absent, locator ambiguous, source version unavailable, excerpt access restricted, or passage checksum mismatch. Preserve cited string and originating passage; do not manufacture a pin into another document.

## Deterministic versus interpretation

Deterministic preparation includes exact artifact indexing, known structured fields, literal citation token detection, matching valid source IDs/locators, frozen candidate references, byte/text comparisons, phase ordering, tally arithmetic and rules, and explicit schema-supplied positions.

**Free-text meaning remains interpretation.** Existing arguments and rationales are free text. Extracting “J5 supports A,” linking an objection, assigning scope, labeling concession, or explaining why a position changed is proposed unless a validated structured field establishes it. A literal source mention is a citation, not proof that the source supports the claim.

Automatically prepare proposed links with exact supporting passage pairs and concise uncertainty/reason. Mark unsupported relationships unresolved. Suggestions must cover answer, rationale, evidence weighting, scope, qualifications, remedy, and reservations separately; unknown stays unknown. Coincident votes imply agreement only on the frozen operative answer. Temporal order supports “earlier/later”; causation needs a passage explicitly connecting the change and evidence, followed by review.

Interpretation worker—if Michael later approves one—reads only authorized, bounded input packet, has no broker/tools or release authority, and returns schema-constrained proposals. Do not import an LLM dependency to build the first clickable prototype: checked-in synthetic proposed annotations can demonstrate review. Later automation slice must prepare them itself against frozen inputs.

Corrections append a new review/replacement version. Reject stale-write conflicts with recoverable draft and exact version comparison. Reprocessing reattaches reviews only when exact annotation input passages and semantics are unchanged; otherwise mark “needs reconciliation,” retaining prior review visibly. Rejected proposals must not repeatedly reappear as fresh unreviewed work without explanation. Source verification, annotation confirmation and manuscript retention remain separate decisions.

## Authorization, including derived leakage

Trusted service filters before delivery using authenticated principal plus current release-policy version. Missing policy fails closed. “Public” in broker means Michael and panel inside this private project—not internet publication.

Authorize every original artifact and every derived record against **all** dependencies. An annotation using one sealed passage and one released passage remains unavailable unless policy explicitly permits a separately reviewed public derivative. This includes issue membership, counts, search snippets, graph edges, node labels, replay steps, author names, gap descriptions, source trails, alignment cells, exports and errors. Safe withheld status is allowed only if policy authorizes that fact; no automatic item counts or sequential-ID gaps.

Authorization applies to direct detail URLs, search, export, downloads, streaming/job status, logs and caches. Do not ship the unrestricted export in JS bundles, source maps, static hosting assets, browser storage or service-worker caches. Cache keys include audience and release-policy version; revocation clears affected client state and prevents further fetches. Historical replay must use current authorization even when it depicts older release state.

Runtime credentials and raw session/operation logs stay outside viewer storage. Treat imported text and generated output as untrusted content: plain escaped text by default, safe links, no executing HTML, embedded instructions or arbitrary filesystem paths. Prompt text cannot change workflow permissions.

First secure connection remains blocked until independently verified isolated runner and release controls exist. A functioning synthetic viewer does not demonstrate worker isolation.

## Partial failures and acceptance

Partial state must say what is ready, what failed and what remains unknown. Example: “Artifact index ready; 24 of 27 permitted citation references resolved; interpretation preparation failed; replay contains verified extraction only.” Denominator derives only from authorized manifest facts.

Keep last complete projection available with prominent version/status. Do not combine newer pins with older alignments without identifying mixed coverage. Retry failed steps against same frozen input; preserve errors/attempts. Missing required broker submissions means barrier unmet, not completed with fabricated abstention or silence. Deadlock is a valid protocol result, not a projection failure.

Recommended slices/dependencies:

1. Freeze synthetic manifest and proposed adapter schema; map every existing broker field versus new metadata.
2. Deterministic importer/index/passage anchors plus authorization boundary; no graph required.
3. Ledger/reader and prepared replay using deterministic extraction and synthetic proposals.
4. Persisted review/correction/reprocess/conflict handling; issue matrix and bounded board consume same records.
5. Interpretation worker and automatic phase-completion integration only after audited input boundaries.
6. Decision arithmetic, release transitions, authorized export and security/resilience checks before real data.

Meaningful acceptance checks:

- One Michael trigger plus completed synthetic export automatically prepares all artifact/pin/trail/link/alignment/change/gap/replay outputs or explicit failure statuses; no pin arrangement.
- Duplicate completion/retry produces one deterministic projection; interrupted processing resumes without lost reviews.
- Repeated quotes, Unicode, CRLF/LF, long notes and revised source text cannot move an old pin.
- Updating candidate wording creates new ID/ballot attempt; tally for nine requires five; abstentions do not reduce denominator.
- Change-only board distinguishes J5’s answer change from continuing reservation; five A voters never become five shared rationales.
- Correct/reject persists after reload and reprocess; concurrent stale correction conflicts safely.
- Missing/malformed inputs, timeouts, authorization loss and failed review save show usable recovery with honest persisted state.
- Unauthorized direct URLs, altered IDs, search, export, job status and caches reveal neither sealed content nor derived facts.
- Current real-app verification later observes request, persisted state and rendered consequence; absence of console errors is insufficient. Record unknown/unwatched channels honestly.
- No implemented isolation claim follows from software fixtures.

## Skill ledger for coordinator

Exact consulted files; guidance informs proposal only. No skill audit/test passed.

| Skill file | Decision informed / prescription deferred |
| --- | --- |
| `C:/Users/micha/.codex/skills/create-design-md/SKILL.md` | Keep proposal separate from adopted design evidence. Defer `DESIGN.md` and token schema until implementation/shared owners exist; no invented normative tokens or export claim. |
| `C:/Users/micha/.codex/skills/baseline-ui/SKILL.md` | Reuse accessible primitives, visible local errors, meaningful empty-state action, restrained motion, tabular tally numerals. Do not impose Tailwind, Motion, `cn`, truncation or fixed stack on nonexistent app. Exact source text remains complete. |
| `C:/Users/micha/.codex/skills/improve-ui/SKILL.md` | Evidence-led, self-contained plan and reuse existing ownership. No rendered runtime findings claimed. Its `design-plans/` output restriction belongs to its execution workflow; user explicitly requested coordinator’s versioned writing files. |
| `C:/Users/micha/.codex/skills/design-system-compliance/SKILL.md` | Future computed-token/usable-control check; zero tokens means no compliance verdict. Not accessibility proof; no check run now. |
| `C:/Users/micha/.codex/skills/pick-ui-library/SKILL.md` | Inspect installed dependencies first; CSS for simple fades; add primitive only for concrete need. Do not force curated libraries, virtualization or charts. Inspection only; lookup workflow not activated. |
| `C:/Users/micha/.codex/skills/code-security/SKILL.md` | Validate import boundary; escape text; ID-based allowlisted archive access; credentials server-only. |
| `C:/Users/micha/.codex/skills/llm-security/SKILL.md` | Proposed interpretation untrusted and passage-grounded; least privilege; no broker authority; human confirmation. No LLM requirement in first prototype. |
| `C:/Users/micha/.codex/skills/test-error-states/SKILL.md` | Planned malformed/500/empty/timeout/session-loss/save-failure checks must prove recovery and persisted state. Reticle network mocking requires driven/leased browser; no implied setup. |
| `C:/Users/micha/.codex/skills/debug-broken-ui/SKILL.md` | Future trigger/save flow verification follows click→request→store→UI; unregistered state is unobserved, not unchanged. |
| `C:/Users/micha/.codex/skills/false-green-tests/SKILL.md` | Synthetic/mock passes explicitly scoped; automatic preparation requires observed outcome; unknown verdict never pass. |

Supporting rule files consulted within declared read scope:

- `C:/Users/micha/.codex/skills/code-security/rules/xss.md`: first 80 lines; escaped text rendering.
- `C:/Users/micha/.codex/skills/code-security/rules/path-traversal.md`: first 80 lines; manifest allowlist instead of client paths.
- `C:/Users/micha/.codex/skills/llm-security/rules/prompt-injection.md`: first 100 lines; imported evidence is data, not authority. Reject regex filtering as a sufficient security boundary.
- `C:/Users/micha/.codex/skills/llm-security/rules/output-handling.md`: first 80 lines; generated annotations remain untrusted structured content.
- `C:/Users/micha/.codex/skills/llm-security/rules/excessive-agency.md`: first 55 lines; interpretation receives no broker mutation tools.
- `C:/Users/micha/.codex/skills/llm-security/rules/misinformation.md`: first 65 lines; exact grounding and human disposition, no probability/confidence-as-truth substitute.
- `C:/Users/micha/.codex/skills/llm-security/rules/sensitive-disclosure.md`: first 60 lines; server authorization before processing/delivery, no regex secret detector guarantee.

Michael still owns audience/release policy, retrospective versus live dashboard, whether phase controls live in viewer or trusted coordinator, approval of interpretation service/model/data handling, and final review/adoption. Proposed synthetic fixture does not supply first substantive case or change adopted persona cards.

## Methods and filing handoff

Tool-using planning reviewer, not chamber persona. Read local project instructions, named source plans, broker/runtime source and documentation, and listed installed skills. No runtime checks, app implementation, chamber execution, or external publication performed. Other agents share this codebase; their edits were not reverted. This saved report is the sole owned file. Opening sentence preserves the exact review-time statement; this subsequent archival save is the only file change by this reviewer.

Handoff exact report to coordinator for process archival and required Notion mirror, preserving version, source/read-scope limits and pending filing status. Coordinator owns final workplan and skill-use ledger. GitBook publication/rendering is excluded by Michael’s explicit instruction for this branch task. Proposal remains unadopted.
