# Deliverable plan v0.2: the shock-by-shock opinion document (final deliverable)

Draft of 10 Dec 2026, replacing v0.1 the same day, incorporating Michael's decisions. Supersedes the section plan in `outline-three-shocks-2026-12-08-v3.md` and `what-to-submit-2026-12-08-v2.2.md` as the deliverable shape. The map, thesis, branches and sub-questions from outline v3 carry over unchanged.

## 0. Decisions recorded (10 Dec)

| # | Decision | Status |
|---|---|---|
| D1 | **Likelihoods are out of the document entirely.** The shocks are taken as given; no likelihood discussion anywhere. | Resolved |
| D2 | The `synthesis-review-2026-12-10` branch is merged (done 10 Dec; `origin/main` already carried it via PR #10) and treated as reviewed. `edited/` memos are the base text; `pass2-portable/` memos are the evidence baseline. | Resolved |
| D3 | Model-disclosure wording: not a document-level concern; it lives in the methodology and process section (Michael's placeholder, seeded scaffold provided). | Resolved |
| D4 | Page format: **12-pt Times New Roman, double-spaced** (~250 words/page). The 18–22 pp submission-limit question is moot for this document. | Resolved |
| D5 | DOCX tooling: `python-docx` in venv `~/.venvs/docx-render`; one-off renderer `writing/deliverable/render_docx.py` outside `scripts/`. | Resolved |
| D6 | **Cross-cutting themes and the stress question appear inside ALL three scenarios**, not only Scenario 3. | Resolved |
| D7 | **Branch coverage must be complete** (Michael, 10 Dec: "why were things skipped????"). See §2 — this needs one supplemental model run, pending Michael's go. | **Open — the only decision left** |

## 1. Why branches were skipped (answer to Michael's question)

Nothing was dropped by the run or the synthesis — the skips are a design feature of the frozen prompt in outline v3: *"For each shock, choose the two branches that your card bears on most and name the branch you skipped."* Each persona argued 2 of 3 branches per shock (Shock 2 has only two branches, and pass 2 fixed the one pass-1 gap: Builders now argues both 2a and 2b). The stated reasons were card-fit judgments, e.g. Geopolitical Hawks skipping 3b because "a branch built on an unestablished ruling is weak."

Resulting gaps in the persona × branch matrix — **18 cells where no persona text exists**:

| Branch | Argued by | Missing (skipped) |
|---|---|---|
| 1a tokens dearer | Displaced, Env. Critics, Geopol. Hawks, Power Critics | Builders, Disruptors, Humanists, Safety Community, Truth Defenders |
| 1b trusted tiny models | Builders, Disruptors, Humanists, Power Critics, Safety Community, Truth Defenders | Displaced, Env. Critics, Geopol. Hawks |
| 1c free generation / costly checking | all but Power Critics | Power Critics |
| 2a shared vendor failure | all nine | — |
| 2b bypass the billable hour | all nine | — |
| 3a certified verification | all but Disruptors | Disruptors |
| 3b privilege ruling | Disruptors, Power Critics, Truth Defenders | Builders, Displaced, Env. Critics, Geopol. Hawks, Humanists, Safety Community |
| 3c AI-native firms allowed | Builders, Displaced, Disruptors, Env. Critics, Geopol. Hawks, Humanists, Safety Community | Power Critics, Truth Defenders |

Per-persona the gaps are exactly two branches each (e.g. Builders owes 1a + 3b; Truth Defenders owes 1a + 3c).

## 2. Fix for complete coverage (D7 — needs Michael's go)

**Recommended: a coverage-supplement round.** One short run per persona (nine runs, each covering that persona's two owed branches, ~700–900 words total each), same model and protocol as pass 2 (Qwen 4 35B A3B, route B `ars_portable`, frozen receipts and gates), with a frozen supplement prompt stating: *the shock is given, argue this branch for your card as fully as the pass-2 branches, no likelihood words, cite and mark as before, disclose this is a supplement requested after the main run.* Every artifact lands in `process/setup-2026-12-08-shocks-exploratory/supplement/` with its own record; the methodology section discloses it as a post-hoc coverage completion (the personas wrote it knowing they had skipped the branch in the main run — itself an interesting divergence datum, but that framing is Michael's to write).

Alternatives, both worse for the deliverable:
- (b) Present the skips as data ("the persona declined this branch, here is why") — Michael has rejected this as the main structure.
- (c) Have other personas' arguments stand in for the missing cells — prohibited: never fabricate speaker statements.

**If Michael says go**, this is Phase 1 and everything downstream assumes a complete 9 × 8 matrix. **If not**, the fallback is (b) limited to the affected cells, with the coalition/divergence discussion built only on covered cells.

## 3. Document skeleton (12-pt Times New Roman, double-spaced, ~250 words/page)

| # | Section | Est. pages |
|---|---|---|
| 1 | **Background** — the question, thesis + falsifier, two-axis map and three worlds in brief, why these three shocks, what the document is | ~1 |
| 2 | **Scenario 1 — Intelligence gets repriced** (1a/1b/1c) | ~24–28 |
| 3 | **Scenario 2 — The money and the buyers move** (2a/2b) | ~20–24 |
| 4 | **Scenario 3 — The rule-makers move** (3a/3b/3c) | ~20–24 |
| 5 | **Methodology and process — Michael's placeholder (~6 pp)** with seeded heading scaffold (§6) | 6 |
| App. | Persona × branch coverage matrix, supplement disclosure, known defects in source memos | 1–2 |

Each scenario section, identically structured:

1. **Primer (~1–1.5 pp):** branches, sub-questions, which axis the shock drives, what was already known going in.
2. **The nine opinions (~18–22 pp, ~500 words each):** one sub-section per persona, fixed template (§4). With the supplement, every persona covers *every* branch of the shock — no skips remain.
3. **Where they agree, where they form coalitions, where they diverge, and why (~4–5 pp):** the analytical spine of the document (§5).
4. **Cross-cutting themes and the stress question, for this shock (~1–1.5 pp)** (D6): the themes that run through this shock's material, plus the stress question ("if duty did not stay with licensed lawyers") as each persona's memos answer it — the stress answers currently live mainly in Shock 3 material, so Scenarios 1–2 get their stress treatment from the same memo section, attributed per persona.
5. **`[MICHAEL COMMENTARY — Scenario N — target ~4 pp]`** placeholder with prompt bullets drawn from that scenario's actual divergences.

## 4. Per-persona opinion block (fixed template, all three scenarios)

1. **Header:** persona, card one-liner, model + settings, run route, gate status, and — where applicable — "branch argued in the coverage supplement".
2. **Per branch:** impacts (who does the work, who checks, where the loss lands); causes (the causal chain, actors, incentives; strongest self-objection and answer where the memo has one); 2030 signpost and falsifier; juniors effect. All with `verified` / `unverified` / `"not established"` marks preserved verbatim.
3. **No likelihoods anywhere** (D1). No ranking, no counting, no "most personas".
4. Every sentence traces to a memo sentence or the frozen evidence sheet; agent-drafted, human-verified before retention.

## 5. The coalition/divergence spine (replaces the old "overlaps then divergences" sketch)

Per scenario, drafted from the cross-persona synthesis and the three batch notes, organized **by branch**:

1. **Coalitions:** which personas converge, and on what precise claim (not vague agreement). Examples already visible in the synthesis: on 2a all nine trace the same loss-landing order but split into the *insurer-as-de-facto-regulator* coalition (Builders, Disruptors, Humanists, Power Critics, Safety Community, Truth Defenders) vs the *indemnity-insolvency counter-chain* (Displaced, with Disruptors' conditional-warranty caveat); on 1b the "trusted" split (audited accuracy / insurer acceptance / court acceptance / habit) is shared by Safety Community, Humanists and Truth Defenders; on 3b the three control/infrastructure/contestability cards (Disruptors, Power Critics, Truth Defenders) are the only arguers, which is itself a coalition fact.
2. **Divergences within coalitions:** where agreeing personas give different mechanisms or different loss-bearers.
3. **Causes of divergence — a fixed taxonomy applied explicitly:** (a) card fit (what the persona's card makes salient); (b) mechanism (price vs gate vs institution vs rule); (c) evidence base (which sheet items each persona leaned on and how they marked them); (d) framing errors the map itself forces (e.g. "the map has no axis for metric power" — Power Critics; "cheap checking does not distribute agency" — Disruptors). Every divergence in the document gets one or more of these labels, so Michael's commentary can argue with causes, not just positions.
4. **The nothing-countable rule applies hard here:** coalitions are described by named membership and claim content, never by count or proportion; a 6–3 split is written as "the six personas X, Y, Z…", never "six of nine".

## 6. Methodology scaffold (headings seeded inside Michael's placeholder; body is his)

1. The map and shock design. 2. Persona protocol: nine composites, identical prompt, rotated order, no cross-reading, conditional arguments, likelihood barred, branch choice delegated to the card. 3. The coverage supplement and why it exists (§2). 4. The research skill: pinned ARS commit `140a4d6`, CC BY-NC 4.0 credit, quick mode. 5. Run history: pass 1 (gate widenings, 90-min cap, Truth Defenders 100-turn rerun, seven failed attempts kept), pass 1.5, pass 2 route-B deviation, pass 2.5, cross-persona synthesis (SOP Rule 2 waiver), prose rewrite, this deliverable's own drafting pipeline. 6. Model disclosure (D3 lives here): nine lenses on one base model. 7. Verification: what gates prove, what was checked by hand, what remains unverified. 8. Editing and judgment rules; the retired quote rule; the nothing-countable rule.

## 7. Placeholders in the DOCX

- Commentary placeholders: shaded, bordered block `[MICHAEL COMMENTARY — Scenario N — target ~4 pp]` + 3–5 prompt bullets from that scenario's divergences + page-count marker.
- Methodology placeholder: `[MICHAEL METHODOLOGY & PROCESS — target ~6 pp]` pre-seeded with §6 headings.
- Placeholder style is a distinct Word paragraph style, so page counts are visible before and after Michael's pages.

## 8. Production sequence

- **Phase 0 — DONE:** branch merged (D2); tooling installed (D5); decisions recorded (§0).
- **Phase 1 — Coverage supplement (pending Michael's go, §2).** Nine fresh single-perspective runs into `supplement/`, receipts + gates per persona, process record. Fallback if declined: skips presented as data.
- **Phase 2 — Opinion sheets.** Nine blocks per scenario per §4 into `writing/deliverable/opinion-sheets/`, with line-level source references. Michael spot-checks Scenario 1 before the rest proceed.
- **Phase 3 — Coalition/divergence drafts** per §5, plus per-scenario cross-cutting + stress subsections, plus the ~1-pp background.
- **Phase 4 — DOCX assembly** via `writing/deliverable/render_docx.py` (venv `~/.venvs/docx-render`) → `output/docx/shock-opinion-document-v0.1.docx`, 12-pt TNR double-spaced, placeholder styles, page-count check.
- **Phase 5 — Verification and filing.** Human verification pass over every kept claim/quote; process record, Notion mirror, GitBook/Git Sync publication of the Markdown sources; DOCX filed per existing convention.

## 9. Standing guardrails (unchanged)

- Agreement is not evidence; no counting, ranking, tallying — coalitions by name and claim, never by number.
- `verified` / `unverified` / `not established` marks survive verbatim.
- Failed/superseded runs stay disclosed; nothing deleted or rewritten.
- Supplement runs are disclosed as post-hoc coverage completion in the methodology section.
- Every retained claim passes Michael's human verification before the document is called final.

## Files (when approved)

| Path | Contents |
|---|---|
| `process/setup-2026-12-08-shocks-exploratory/supplement/` | Phase 1 supplement runs, receipts, gates (if approved) |
| `writing/deliverable/opinion-sheets/shock{1,2,3}-<persona>.md` | Phase 2 blocks with source line refs |
| `writing/deliverable/coverage-matrix.md` | final 9 × 8 matrix with supplement provenance |
| `writing/deliverable/background-v0.1.md` | the ~1-pp background |
| `writing/deliverable/deliverable-v0.1.md` | assembled Markdown (source of truth) |
| `writing/deliverable/render_docx.py` | one-off DOCX renderer |
| `output/docx/shock-opinion-document-v0.1.docx` | the Word deliverable |
| `process/setup-2026-12-XX-shock-document/` | run record, verification receipts |
