# Compact implementation handoff

Updated 2026-11-18 America/New_York. Approved plan: [chamber-specialist-workflow-plan-v0.1.md](chamber-specialist-workflow-plan-v0.1.md). This handoff preserves working context; it does not itself compact the host conversation.

## Objective and authorization

Michael authorized saving the approved plan and implementing it with cheap Sol subagents at low reasoning effort. Work only in `M:/Coding_Projects/ai_ap_outcomes/.worktrees/Cleaning_Crew-and-Potential_Qs`, branch `Cleaning_Crew-and-Potential_Qs`. Initial clean base and fetched origin/main: `94e7099df02e5e7ba626b59cfda664767fcfa4b0`. Do not modify other worktrees or globally installed agent configuration.

## Accepted decisions

- No Astra. Implementer workers: `gpt-6.2-sol`, low effort, fresh task context.
- Two nonvoting support roles: Cleaning Crew (Sonnet 5.5 medium) and Potential Questions (GPT-6.2 Sol medium; high final agenda).
- OpenAI and Claude subscription routes plus OpenRouter only for inexpensive/free helpers and specialists. Ling 3.0 Flash/Novita paid and Ling 3.2 Flash free/Ant Digital are explicit separate profiles. No silent profile substitution.
- Jev 1.14/TypeSafe Decisions API; ScaleDown Extract, Classify-1, Summarize. CDM here means ScaleDown Constrained Decoding Models; schema constraints are separate. Laya has no verified OpenRouter route and is not an initial dependency.
- Router minimizes frontier usage subject to task-specific quality, access, context, and budget. Known tasks route by code; Jev/CDM judges ambiguous suitability. Scope: support + clerks + ballots, not justice reasoning/full briefs. Known quality failures may escalate automatically with a recorded reason; auth/unknown outcomes stop.
- $2 aggregate OpenRouter cap per case, including all helpers, routing, retries and editorial cycle. Unknown charges retain reservations. Native usage is unknown where unobserved, never zero.
- Ballot decision head selects vote and nomination first, then cheapest qualified subscription model writes a source-grounded rationale. Starting small writer candidates Haiku 5.5 low and GPT-6 Luna low. No rerolling votes, invented reasons, confidence weighting or automatic abstention approval.
- Deeper gap-driven primary-source retrieval; exact located spans and shared phase packets. Preserve counterevidence, qualifications, dissent, frozen candidates, source/read-scope/freshness provenance. No model-based truth or human-verification claims.
- Edit prose/structure, preserve actual argument; every author reviews own edit, one revision and second author review, then Michael. Lead winning brief + full separate views; no invented deadlock winner.
- Question framing before freeze; three equally released probes after rounds 1/2, before final candidates; ten ranked follow-ups afterward. No autonomous next-case launch.
- Interactive local review UI; final human edition approval; GitBook Briefs + run reader. Archive navigation only: existing historical paths and bytes remain.

## Current implementation facts and limits

- Python stdlib only; no root build/package manifest. unittest suite historically 302 tests with 4 Docker skips; rerun current suite.
- `scripts/chamber_ask.py` is the actual NON-SECURE live entry, nominal 117 successful generative calls. Its `Case.batch` freezes jobs, applies broker results after collection, enforces a 200-call budget and two format attempts. Metadata-only viewer must stay separate.
- `scripts/chamber_research.py` is keyless coordinator retrieval: keyword relevance, 60 admitted items, 1,000-char excerpts; whole common packet is repeatedly attached. This is the depth/context bottleneck.
- `scripts/chamber_forum.py` + `chamber_runtime.py` own phases, sealing, credentials, durable effects and tally. Add shared question events only at permitted barriers; never hand worker models credentials or broker objects.
- `scripts/chamber_agents.py`/agent-supervisor are fake/offline; public provider factory intentionally accepts fake routes only. Do not globally enable candidates through a caller-set qualified Boolean. Secure admission remains blocked.
- Native gateway pins Codex 0.162.1 and gpt-6-sol with frozen historical text catalog. Keep old catalog bytes unchanged. New model/effort profiles require separate validation. Pi reaches ChatGPT OAuth, not an independent provider, and its 2,048-token request is inadequate for full edited lead briefs.
- Worktree runtime is absent; main project has dedicated pinned Codex CLI/home. Set explicit operator paths without copying auth or falling back globally. Claude Code 2.1.316 reports first-party Pro login; no live task qualification yet. Candidate Claude adapter includes unsupported `--max-turns`; current parser/auth receipts need repair before real use.
- OPENROUTER_API_KEY and ANTHROPIC_API_KEY were absent in this session. Do not invent live validation; use injected fake seams first and expose missing credential status.
- `scripts/run_library.py`/web are strict immutable readers, currently ask-002-centric. Existing browser acceptance remains unverified after a prior URL-confidence refusal; do not bypass browser restrictions. No hosting or phone delivery is authorized here.

## Ownership and integration contracts

Workers are implementation collaborators, not chamber personas. They share files: never revert another worker's changes. Root owns existing-module integration, broker/ballot changes, review UI, canonical docs/navigation, process/Notion filing, publication, and overall verification.

1. Routing worker owns new `scripts/specialist_routing.py`, `scripts/specialist_adapters.py`, `agents/support-routes-v1.json`, and matching new tests. Deliver pure task routing, durable reservations, strict cheap model policy, explicit live candidate adapters and qualification reporting; no paid calls or global factory changes.
2. Evidence worker owns new `scripts/evidence_index.py` and matching new tests. Deliver exact source/span provenance, scoped cache keys, gap/coverage metadata and phase-common packets; injected retrieval/extraction only at first, no unrelated network searches.
3. Support worker owns new `scripts/support_agents.py`, `agents/support-agents-v1.json`, `workflows/brief-maintenance-v1.json`, and matching new tests. Deliver typed editorial/question task contracts and durable hash-bound review/revision states; no UI, publication or existing-module edits.

Each worker sends its exported API early. Root adapts the integration to those APIs. All fresh imports and validation stay offline, credential-free and side-effect-free. Save exact worker prompts/results and test logs in the process record. A fixture proves only its scope.

## Next actions

Dispatch the three bounded workers, integrate their components into the real entry point and review journey, run meaningful tests, record gaps honestly, and file exact artifacts. Do not publish an unreviewed brief or launch a substantive hearing. Maintain `task-state.md` as the current checkpoint.
