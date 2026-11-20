# Chamber-wide specialist routing, deeper evidence, and editorial agents

Approved implementation specification, 2026-11-18 America/New_York. Michael authorized implementation with Sol subagents at low reasoning effort. Base: `94e7099df02e5e7ba626b59cfda664767fcfa4b0`; branch `Cleaning_Crew-and-Potential_Qs`.

## 1. Architecture and model policy

Extend Jev and ScaleDown across research, clerk work, ballots, question development, editing, and archival maintenance. Optimize for **less frontier-model usage while preserving analytical quality**, with actual cost and latency recorded.

Adaptive routing covers **support work, clerks, and ballots**. Justice initial views, memoranda, arguments, rubric reviews, and full briefs retain their case-frozen reasoning routes. Cleaning Crew remains Claude-led; Potential Questions remains Sol-led. **No Astra anywhere.**

| Task | Starting route |
|---|---|
| Counts, deduplication, references, permissions, budgets, schemas | Deterministic code |
| Locate evidence in source text | `scaledown/extract` |
| Relevance, task suitability, semantic flags, candidate scoring | `typesafe/jev-1.14` |
| Alternative decision-model profile | `scaledown/classify-1` |
| Archive previews and discovery summaries | `scaledown/summarize` |
| Cheap query expansion, candidate questions, clerk prose | `inclusionai/ling-3.0-flash` through Novita |
| Selectable free helper profile | `inclusionai/ling-3.2-flash:free` through Ant Digital |
| Core editing | Claude Sonnet 5.5 subscription, medium effort |
| Question development | GPT-6.2 Sol subscription, medium effort; high for final agenda |
| Ballot rationale writing | Lowest-consumption qualified subscription route among Claude Haiku 5.5 and GPT-6 Luna, low effort |

Use exact model identifiers and recorded upstreams. The inexpensive paid and free helper profiles remain separately selectable; neither silently replaces the other.

Jev and ScaleDown Classify use OpenRouter's **Decisions API**. ScaleDown Extract and Summarize require their respective task interfaces; they must not be treated as interchangeable general chat models. [Decisions API](https://openrouter.ai/docs/guides/features/decisions), [Extract](https://docs.scaledown.ai/api-reference/extract-overview), [Summarize](https://docs.scaledown.ai/api-reference/summarize-overview)

Laya remains outside the initial runtime until an actual supported endpoint is identified.

## 2. Routing and ballot execution

### Routing policy

Introduce a shared task dispatcher used by the chamber and both support agents.

1. **Apply hard constraints in code:** authorized role and phase, permitted data exposure, output requirements, context capacity, qualified task coverage, provider availability, price policy, and remaining budget.
2. **Use direct routing for known tasks:** hashes go to code; span extraction goes to Extract. Avoid paying a model to rediscover an obvious assignment.
3. **Use Jev/CDM judgments for ambiguous tasks:** assess whether supplied evidence is sufficient, whether reasoning or extraction is needed, and whether a cheaper route is suitable. Include a review/no-match outcome.
4. **Select among eligible routes in code:** prefer deterministic work, then narrow specialists, then cheap/free generation, then subscription reasoning. Within a tier, compare measured consumption, latency, and reliability.
5. **Validate the result before releasing dependent work.** A cheap but unusable output is not a saving.

Store each task's input hashes, access scope, output contract, routing assessment, selected route, reservation, result, and acceptance decision. Models cannot select arbitrary endpoints, credentials, actors, or broker operations.

Automatic escalation is authorized for **known quality failures**, following a recorded path within the permitted task scope and budget. Authentication failures, route mismatches, and unknown inference outcomes pause. Preserve existing bounded repairs; never repeat a vote until it produces a preferred answer.

Use a shared **$2 OpenRouter ceiling for the entire case**, covering research, routing, clerks, ballots, questions, editing checks, and retries. Reserve before dispatch and reconcile actual charges. Unknown charges remain reserved. Subscription usage is tracked separately rather than reported as zero-cost computation.

Subscription quotas are not directly comparable from current metadata. Qualify Haiku 5.5 and GPT-6 Luna, use observed usage and latency where available, and label provisional rankings. When comparable quota data is unavailable, default to qualified Haiku 5.5 at low effort, with GPT-6 Luna as the other explicitly approved candidate. [Claude model configuration](https://code.claude.com/docs/en/model-config)

### Two-stage ballots

Implement the selected ballot method as a new, explicitly versioned protocol:

- Each justice receives its own adopted card, recorded analysis and rubric review, all frozen candidate answers, and the authorized common evidence.
- A fresh Jev decision-head invocation selects the answer and author nomination from supplied IDs. Preserve independent sealed submissions and the original majority denominator.
- Freeze that selection before drafting its rationale.
- The selected small subscription model writes the full rationale using the justice's existing record and the frozen selection. It cannot change the answer or nomination.
- Label the rationale as a **subsequent explanation**, not a disclosure of the decision model's internal reasoning.
- If the record cannot support a faithful rationale, pause that ballot for review. Do not fabricate reasons or silently change its vote.
- A decision-head review outcome is not an approved abstention. Michael retains abstention adjudication.

Confidence never weights votes. Keep tallying and winning-author selection deterministic. Archive method and route changes so comparisons with earlier hearings remain interpretable.

## 3. Deeper research with smaller shared packets

Replace the current excerpt-first flow with a source corpus, an evidence index, and **identical phase-specific packets** for the panel.

**Discovery and retrieval**

- Build a coverage matrix spanning supporting mechanisms, counterevidence, rival explanations, legal authority, institutional context, and affected groups.
- Use cheap query generation and deterministic templates instead of repeated subscription calls for routine query planning.
- Deduplicate discovery results before expensive fetching. Preserve distinct versions, amendments, corrections, and genuinely independent sources.
- Retrieve accessible primary documents and relevant full sections. Preserve actual read scope: snippet, abstract, partial text, or full text.
- Cache reusable retrieval and extraction by source version, content hash, and extraction contract. Recheck freshness rather than treating an old cache as current evidence.
- Keep access failures, excluded leads, and missing material visible.

**Extraction and analysis**

- Use ScaleDown Extract to locate requested source spans. Validate returned text and offsets against the captured source.
- Record claims, mechanisms, findings, qualifications, contrary evidence, jurisdiction, dates, study population, and methods where actually present.
- Use Jev/Classify to assess relevance and identify gaps or contradictions. Missing information remains unknown; specialist scores cannot establish legal truth or human verification.
- Preserve source dependencies so syndicated reports and repeated citations do not masquerade as corroboration.
- Use summaries as discovery aids. Evidentiary passages remain exact and traceable.

**Gap-driven research**

After extraction, inspect missing support, counterevidence, authority, currency, and unresolved contradictions. Generate targeted follow-up searches within the declared research budget.

Before the hearing, freeze the resulting common packet. During deliberation, admit newly retrieved evidence only at permitted shared barriers, before current-round submissions and candidate freezing. Later discoveries enter the next-case queue.

**Context reduction**

Give each phase a shared packet containing the evidence it needs, with exact supporting and challenging passages, locators, limitations, and an index into the retained corpus. Do not repeatedly attach the whole corpus.

Protect operative answers, material qualifications, unresolved objections, dissent, and required released arguments from compression. Never silently truncate to fit a model. Record packet selection, omissions, versions, and hashes.

All specialists inherit the caller's access restrictions. Shared source processing can be reused; private chamber analysis cannot leak through caches, summaries, or routing requests.

## 4. Cleaning Crew, Potential Questions, and review

Retain the two custom agents and integrate their helpers through the shared dispatcher.

**Cleaning Crew**

- Sonnet edits prose and structure while preserving the answer, citations, uncertainty, vote, and separate views.
- Extraction identifies protected source spans; code checks exact invariants; Jev flags possible semantic drift.
- Each original author reviews their edited brief in a fresh context.
- Allow one editor revision and a second author review, then send unresolved issues to Michael.
- Publish a lead winning brief plus full separate views. Deadlocks retain separate views without a substitute winner.

**Potential Questions**

- Ling proposes candidates; Jev scores relevance, novelty, and potential effect; Sol develops and selects the final questions.
- Before deliberation, help Michael frame and freeze the query.
- After rounds one and two, share three probes equally before the next stage.
- After deliberation, produce up to ten ranked follow-ups linked to unresolved evidence and arguments.
- Flag research needs for the coordinator; never browse independently or launch the next case.

The interactive local review page provides original/edited comparisons, edit records, author feedback, specialist flags, question dispositions, route decisions, and usage.

Approvals bind exact editions. Michael approves publication to private GitBook **Briefs** and the run reader. Process material sits behind **Archive** navigation with existing paths and frozen bytes preserved. Archive summaries link to complete records.

Keep Notion read-back, GitHub publication, and rendered GitBook verification separate. Editorial approval remains distinct from human claim disposition.

## 5. Implementation and acceptance

Work in `Cleaning_Crew-and-Potential_Qs`. Build a common dispatcher, task contracts, evidence index, packet builder, and durable usage ledger rather than separate routing logic in every module.

Preserve existing offline fixtures, historical archives, provider restrictions, and secure-admission refusal. Configure worktree runtime paths explicitly. Qualify the restricted Claude adapter and expanded native Codex model catalog without changing global settings.

Roll out in this order:

1. Fake-provider contracts, recovery, budgets, and access tests.
2. Real bounded synthetic qualification of each selected route.
3. Research extraction and packet construction on frozen material.
4. Clerk routing and ballot-method replay.
5. The `ask-002` editorial pilot and review page.
6. Future authorized cases under the new versioned workflow.

Evaluate two comparisons separately:

- **Efficiency:** matched source material and task requirements, measuring frontier calls/tokens, all generative tokens, specialist input, retries, latency, and actual API spend.
- **Research depth:** additional primary material, supported locators, counterevidence coverage, unresolved gaps, and human-reviewed source fidelity.

Acceptance requires reduced frontier usage without losing protected evidence or introducing unsupported retained claims. Do not claim savings by omitting helper costs, retries, or failed tasks. Do not score ballot quality by agreement with the historical majority.

Test changed negations, numbers, qualifications, attribution, missing sources, citation errors, misleading summaries, candidate-order sensitivity, sealed-input leakage, unsupported rationales, stale approvals, and interrupted dispatch.

Specialist probabilities remain unqualified for this domain until evaluated. Type-correct decisions can still follow labels instead of supplied definitions, so test label and option-order sensitivity. [Typed decision-model study](https://arxiv.org/abs/2609.26758)

Complete the real review-page journey and appropriate stdlib tests. Report unavailable provider or browser checks explicitly. No new substantive hearing starts automatically.
