# Deliverable plan: the shock-by-shock opinion document (final deliverable)

Draft of 10 Dec 2026 for Michael to edit. **This is a plan, not committed content.** Nothing here changes the run artifacts. Supersedes the section plan in `outline-three-shocks-2026-12-08-v3.md` and `what-to-submit-2026-12-08-v2.2.md` *as the deliverable shape*, per Michael's instruction that the document described here is now the final deliverable. The map, thesis, branches and sub-questions from outline v3 carry over unchanged; what changes is what the document is.

## 1. What the deliverable is (as Michael described it, 10 Dec)

A Word document containing, for **every shock and every model/persona**, the requisite equivalent of an opinion on:

- **Impacts** — who does the work, who checks it, where the loss lands;
- **Causes** — the step-by-step causal chains the persona gave;
- **Likelihoods** — the likelihood judgments the models predicted (see Decision D1; the frozen prompt forbade the personas from stating likelihoods, so this needs an explicit resolution before drafting);

organized mainly around **broad overlaps**, then **divergences and what caused them**, with:

- a placeholder for Michael's own commentary, **~4 pages per scenario** (3 scenarios → ~12 pages);
- a placeholder for **methodology and process**, **~6 pages**;
- **~1 page of background** above all of it.

## 2. Review of the original plan, and what survives into this deliverable

Reviewed: `writing/plan/outline-three-shocks-2026-12-08-v3.md`, `writing/plan/what-to-submit-2026-12-08-v2.2.md`, and the run records under `process/setup-2026-12-08-shocks-exploratory/` (README, pass 1/1.5/2/2.5, cross-persona synthesis, edited memos).

**Carries over unchanged:**

- The three shocks and all seven branches with their sub-questions (outline v3 §3–5): 1a/1b/1c, 2a/2b, 3a/3b/3c, plus the one stress question (duty not fixed with licensed lawyers).
- The two-axis map (cost of checking × where the loss lands) and the three worlds — used in the background page to situate each shock.
- The thesis and its falsifier (what-to-submit v2.2) — restated in the background page, still tested by the conclusion of each scenario section.
- Evidence discipline: `verified` / `unverified` / `"not established"` marks preserved verbatim; failed runs disclosed; skill-author credit (CC BY-NC 4.0).

**Changes because the deliverable changed:**

- **The quote rule is retired.** Outline v3 quoted a handful of chosen persona arguments per shock. The new document gives every persona its own space per shock, so there is no "most compelling argument" selection to defend. The *nothing-countable* rule stays: coverage, agreement and length are never presented as frequency, weight or voting.
- **The 19-page budget is gone.** The new document is roughly 45–55 pages (estimate in §4). If the 18–22 page submission limit still applies to anything, that is a separate question for Michael (D4).
- **Rivals/juniors blocks and the standalone conclusion are folded** into the per-scenario synthesis and Michael's commentary, since the deliverable as described has no separate conclusion section (D7 asks whether one is wanted).

**What the run has already produced that this document consumes** (all on branch `synthesis-review-2026-12-10`, not yet merged to main):

- 9 gate-passed Pass 2 memos (`pass2-portable/`, `pass2-portable-truth-defenders/`);
- the Pass 2.5 review (`review/pass2.5-qwen4-35b-a3b.md`);
- the cross-persona synthesis (`synthesis/cross-persona-synthesis-qwen4-35b-a3b.md`) — already contains branch-coverage tables, per-branch overlaps, divergent causal chains, strongest objections and answers;
- 9 prose-rewritten memos under `edited/<persona>/` with fresh resolver receipts and gates passed (5/5 each), plus three batch synthesis notes (`review/independent-synthesis-note-batch{1,2,3}.md`).

## 3. Decision points — Michael decides these before drafting starts

- **D1 — Likelihoods (the one real gap).** The frozen prompt told every persona: "Do not estimate likelihood, use probability words, rank the shocks or worlds." So there are no likelihood estimates in the memos to quote. Options:
  - **(a) Author-derived likelihood posture (recommended).** For each persona × shock, derive a qualitative posture (e.g. "expects the loss to land on small parties", "expects checking to industrialize", "expects the gate to become the chokepoint") strictly from what the memo's signposts, falsifiers and objections actually commit to, each traced to a quoted sentence, and labeled in-text: *"likelihood posture derived by the author from the persona's signposts; the run protocol barred the persona from stating one."* No numbers, no ranking.
  - (b) A new bounded elicitation round asking each persona for a stated likelihood. This is a protocol deviation: new frozen prompt, new run folder, new process record, disclosure in the methodology section, and it partly undoes the design choice that kept likelihood judgment with the author.
  - (c) Leave likelihoods entirely to Michael's 4-page commentary per scenario, with the document presenting impacts and causes only.
  - **Default if no instruction: (a).**
- **D2 — Source memos.** Use the `edited/` prose memos as the base text (they are the readable rewrite, expanded with verified citations) with `pass2-portable/` as the evidence baseline, or use the raw pass-2 memos? **Default: `edited/` base, pass-2 as evidence**, which requires merging `synthesis-review-2026-12-10` to main first (its own review notes are still marked "Michael to review" — D2 includes Michael's acceptance of that review).
- **D3 — "Every model" disclosure wording.** All nine personas ran on the same base model (Qwen 4 35B A3B: local Ollama for pass 1, OpenRouter route B for pass 2, disclosed deviation). "Predicted by the models" in the document must read as *persona-lens × model*, and the document must state plainly that these are nine designed lenses on one model with one evidence sheet — not nine independent forecasters. This sentence goes in the background page and the methodology section. Confirm the wording Michael wants.
- **D4 — Relationship to the 18–22 page submission.** Is this Word document the submission, a companion/working document, or does the 19-page paper still exist alongside it? Affects whether the page-format assumptions (500 words/page, double-spaced) matter.
- **D5 — Page format for the placeholders.** "4 pages" and "6 pages" need a format to be countable: assume 12-pt, double-spaced, ~500 words/page unless Michael says otherwise.
- **D6 — DOCX tooling: resolved 10 Dec.** Michael authorized installing a DOCX mechanism. `python-docx` is installed in a dedicated venv at `~/.venvs/docx-render` (PEP 668 blocks system pip; the repo's stdlib-only rule for `scripts/` is untouched). The one-off render script lives outside `scripts/` (planned: `writing/deliverable/render_docx.py`, run with the venv's python). Placeholders are visually distinct either way (see §6).
- **D7 — Cross-cutting material.** The synthesis has a cross-cutting-themes part and a stress-question part (Shock 3). Keep them inside Scenario 3, as a short closing "across the three shocks" subsection before the methodology placeholder, or drop them? **Default: keep, inside Scenario 3.**

## 4. Document skeleton and page budget

At the D5 assumption (~500 words/page), the shape is:

| # | Section | Content | Est. pages |
|---|---|---|---|
| 1 | Background | ~1 page: the question, thesis + falsifier, the two-axis map and three worlds in brief, why these three shocks, the one-model/nine-lenses disclosure (D3) | 1 |
| 2 | Scenario 1 — Intelligence gets repriced (1a/1b/1c) | 2.1 scenario primer: branches, sub-questions, which axis it drives (~1 pg); 2.2 the nine opinions (~8 pp, see §5); 2.3 overlaps, then divergences and their causes (~2–3 pp); 2.4 **Michael commentary placeholder (~4 pp)** | ~15–16 |
| 3 | Scenario 2 — The money and the buyers move (2a/2b) | same structure | ~13–15 |
| 4 | Scenario 3 — The rule-makers move (3a/3b/3c + stress question) | same structure, plus the across-the-three-shocks closing subsection (D7) | ~15–17 |
| 5 | Methodology and process — **Michael placeholder (~6 pp)** with a scaffold of pre-drafted headings and content pointers (§7) | 6 |
| App. | Persona × branch coverage matrix and skip reasons (generated from the synthesis tables) | 1–2 |

Total ≈ 46–52 pages + appendix, of which ~18 are Michael placeholders.

## 5. The per-persona opinion block (the core of the document)

For each scenario, nine sub-sections, one per persona, each ~350–500 words, in a fixed template so the three scenarios are comparable:

1. **Header:** persona name, card one-liner, model + settings (from `manifest.json`), run route (A/B), gate status.
2. **Branches argued** and the branch **skipped, with the persona's own stated reason** (or "no reason stated", as Pass 1.5 flagged for Humanists and Truth Defenders on 1a). Every persona × branch cell is therefore accounted for — nothing silently missing. (Skips are card-fit facts, not evidence about the branch; the synthesis already says this and the document repeats it.)
3. **Impacts:** who does the work, who checks, where the loss lands — from the memo, with the persona's `verified`/`unverified`/`not established` marks preserved.
4. **Causes:** the persona's causal chain, step by step, naming actors and incentives; plus its strongest self-objection and answer where the memo has one (pass 2 added these).
5. **Likelihood posture:** per D1 option (a) — derived, quoted, labeled.
6. **Signpost by 2030** and what would show the persona wrong — kept verbatim; these feed the paper's eventual signpost list.
7. **Juniors:** the persona's junior-formation claim, one short paragraph.

Drafting rules for these blocks:

- Attribution is by persona name everywhere; no counting, no tally, no "most personas said".
- No new claims: every sentence in a block traces to a memo sentence or the frozen evidence sheet. Agent-drafted, then a full human verification pass before retention (binding project rule).
- The three batch synthesis notes under `review/` and the pass-2.5 review's flagged items (e.g. Builders' 2b-only gap, Displaced's mistyped TechCrunch URL, the one "likely" in Humanists) are carried into a per-scenario "known defects in the source memos" footnote set, so the document does not quietly launder them.

## 6. Placeholders in the DOCX

- Each Michael commentary placeholder: a shaded, bordered block reading **`[MICHAEL COMMENTARY — Scenario N — target ~4 pages]`** followed by 3–5 prompt bullets drawn from the scenario's actual divergences (e.g. "your ruling on the 1b 'trusted' split", "your judgment on who funds checking"), and a page-count marker in the margin style.
- The methodology placeholder: same convention, **`[MICHAEL METHODOLOGY & PROCESS — target ~6 pages]`**, but pre-seeded with the heading scaffold in §7 so writing into it is mostly filling.
- Placeholders are real Word paragraphs with a distinct style, so a page count with placeholders visible shows where the document stands before and after Michael's pages.

## 7. Methodology scaffold (headings inside the placeholder; body is Michael's)

Seeded from the run record so nothing has to be reconstructed later:

1. The map and shock design (from outline v3 §2).
2. Persona protocol: nine composites, one model, rotated shock order, identical prompt, no cross-reading, conditional arguments only, likelihood barred (D1 disclosure).
3. The research skill: pinned ARS commit `140a4d6`, CC BY-NC 4.0 credit, quick mode.
4. Run history: pass 1 (two gate widenings with decision cards, 90-minute cap, Truth Defenders 100-turn rerun, seven failed attempts kept), pass 1.5, pass 2 route-A vs route-B deviation disclosure, pass 2.5, cross-persona synthesis (SOP Rule 2 waiver), independent prose rewrite.
5. Verification: gates prove the lookups ran, not that content is right; what Michael checked by hand; what remains unverified.
6. Editing and judgment rules: nothing-countable, the retired quote rule, criteria for the commentary judgments.

## 8. Production sequence

- **Phase 0 — Decisions and merge (Michael).** Answer D1–D7. Merge `synthesis-review-2026-12-10` into main (ff-only per the GitBook rule, after fetch and freshness check). Append the merge to the run README.
- **Phase 1 — Opinion sheets.** Agent-assisted extraction of the nine blocks per scenario per §5 into `writing/deliverable/opinion-sheets/`, each block with line-level source references to the memo. Coverage matrix generated. **Michael spot-checks one scenario before the other two proceed.**
- **Phase 2 — Overlaps and divergences.** Draft §2.3/3.3/4.3 per scenario from the synthesis document and batch notes. Divergences get an explicit "cause of divergence" taxonomy — card fit, mechanism (price vs gate vs institution vs rule), evidence base — drawn only from what the memos actually show.
- **Phase 3 — Background page + methodology scaffold.** Draft §1 (~1 page) and seed §5's placeholder headings.
- **Phase 4 — DOCX assembly.** One-off render script `writing/deliverable/render_docx.py`, run via `~/.venvs/docx-render/bin/python` (D6), producing `output/docx/shock-opinion-document-v0.1.docx` with the placeholder styles; page-count check with placeholders visible.
- **Phase 5 — Verification and filing.** Human verification pass over every kept claim and quote (binding rule; record disposition per claim or by batch where sensible). Process record via `scripts/new_process_record.py`, Notion mirror, GitBook/Git Sync publication of the Markdown sources; DOCX binary filing per the existing convention.

## 9. Standing guardrails (unchanged from the run SOP)

- Agreement across personas is not evidence; nothing in the document counts, ranks or tallies.
- `verified`/`unverified`/`not established` marks survive into the document verbatim.
- Failed and superseded runs stay disclosed; nothing is deleted or rewritten.
- Persona text provenance (Qwen 4 35B A3B, route per pass) is stated wherever the opinions appear, per D3.
- Every claim retained in the document goes through Michael's human verification before the document is called final.

## Files this plan will create (when approved)

| Path | Contents |
|---|---|
| `writing/deliverable/opinion-sheets/shock{1,2,3}-<persona>.md` | Phase 1 blocks with source line refs |
| `writing/deliverable/coverage-matrix.md` | persona × branch table with skip reasons |
| `writing/deliverable/background-v0.1.md` | the ~1-page background |
| `writing/deliverable/deliverable-v0.1.md` | assembled Markdown (sources of truth) |
| `writing/deliverable/render_docx.py` | one-off DOCX renderer (venv `~/.venvs/docx-render`, outside `scripts/`) |
| `output/docx/shock-opinion-document-v0.1.docx` | the Word deliverable |
| `process/setup-2026-12-XX-shock-document/` | run record, verification receipts |
