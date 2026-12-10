# Deliverable plan v0.3: the shock-by-shock opinion document (final deliverable)

Draft of 10 Dec 2026, replacing v0.2 the same day. v0.2 incorporated Michael's 10 Dec decisions; v0.3 folds in an independent review (Gemini 4 Hydrogen, 10 Dec) that found three blockers and four should-fixes, all addressed below. Supersedes v0.1/v0.2 and the section plan in `outline-three-shocks-2026-12-08-v3.md` / `what-to-submit-2026-12-08-v2.2.md` as the deliverable shape. Map, thesis, branches and sub-questions from outline v3 carry over unchanged.

## 0. Decisions recorded

| # | Decision | Status |
|---|---|---|
| D1 | **Likelihoods are out of the document entirely.** Shocks taken as given. | Resolved |
| D2 | `synthesis-review-2026-12-10` merged (PR #10); treated as reviewed. Dual-baseline rule per §2a. | Resolved |
| D3 | Model disclosure lives in the methodology section only; opinion-block headers stay lean (§5). | Resolved |
| D4 | **12-pt Times New Roman, double-spaced (~250 words/page).** Submission-limit question moot. | Resolved |
| D5 | `python-docx` in venv `~/.venvs/docx-render`; renderer `writing/deliverable/render_docx.py` outside `scripts/`. | Resolved |
| D6 | Cross-cutting themes and the stress question appear inside ALL three scenarios (handling rules in §4.4 per review). | Resolved |
| D7 | Branch-coverage completion (the 18 skipped persona×branch cells). **Open — see §3.** | **Open** |
| D8 | **New (from review): opinion-block length.** Full-fidelity (~850–1,000 words per persona per 3-branch scenario, ~2 pp) vs condensed (~500 words, ~1 pp with explicit condensation rules). Full-fidelity implies a ~90–110 pp document; condensed ~60–75 pp. **Default: full-fidelity** — this is a working research document, and condensation would drop memo content Michael wants discussed. | **Open** |

## 1. Why branches were skipped

The frozen prompt in outline v3 required it: *"For each shock, choose the two branches that your card bears on most and name the branch you skipped."* Skips were card-fit judgments (e.g. Geopolitical Hawks on 3b: "a branch built on an unestablished ruling is weak"). Two cautions the review surfaced:

- **Humanists (1a, 3b) and Truth Defenders (1a) stated no skip reason in pass 2.** Their "reasons" in the record were later supplied by the independent-review prose rewrites under `edited/`. Any document text presenting a skip reason for these cells must say the reason is reviewer-supplied, not persona-stated.
- `packet.json` is the **pre-freeze exploratory packet**. Completing the matrix does not convert exploratory arguments into post-freeze evidence; the document keeps the exploratory label.

## 2. Source baselines (dual-baseline rule, per review)

Three artifact generations exist and they are not interchangeable:

1. **Blind-round baseline:** `pass2-portable/<persona>/memo.md` (+ `pass2-portable-truth-defenders/`), receipts E1–E8. This is the authority for what each persona argued and for packet-evidence status. No persona saw another's output.
2. **Prose baseline:** `edited/<persona>/memo.md` + its `receipt.json`. Prose rewrites with expanded secondary citations (N1–N12, all **link-check-only, content unread** — marked as such wherever used). These are *not* pure persona outputs: the rewriting reviewers read the cross-persona synthesis and batch notes and added framing (data residency, infrastructure split, access) plus the reviewer-supplied skip reasons above. Disclosed in methodology.
3. **Synthesis:** `synthesis/cross-persona-synthesis-qwen4-35b-a3b.md` + batch notes — drafted from generation 1 **before** `edited/` existed, so some evidence statements (e.g. E3 status) are stale relative to generation 2. Phase 3 explicitly reconciles every evidence statement in the synthesis against `edited/*/receipt.json` before reuse.

Usage rule: persona arguments and quotes come from generation 1 (with generation 2's prose where Michael wants readability); coalition/divergence drafts may start from generation 3 only after that reconciliation.

## 2a. D2 as recorded

`edited/` is the base text for readability; `pass2-portable/` is the evidence baseline for arguments and E1–E8. N1–N12 claims always carry "link check only; content unread".

## 3. Coverage completion (D7 — open)

**Gap:** 18 persona×branch cells have no persona text (each persona owes exactly two branches; Shock 2 is complete). Full table in v0.2 §1, unchanged.

**Option A (recommended): one coverage-supplement round of nine runs.** Each persona writes its two owed branches (~700–900 words total), with these safeguards from the review:

- **Confirm with Michael first** (this turn) that, knowing the skips were mandated by the frozen prompt, he still wants post-hoc completion.
- Inputs are strictly: the persona card + frozen `packet.json` + that persona's **unedited** `pass2-portable/` memo. **Never** `edited/` or any synthesis/batch note (blind-isolation hazard).
- Exact provenance frozen before dispatch: model/route `pi/openrouter/qwen/qwen4-35b-a3b` via `ars_portable` (an explicit SOP Rule 2 deviation, same class as pass 2, recorded in the process record), single-pass + `verify`/`check-memo` gate; the supplement **lacks pass 2's self-revision loop** and says so in methodology.
- Pre-dispatch freshness gate per repo rules: fetch `origin`, `HEAD...origin/main` check, ff-only merge, freeze exact inputs (packet hash, cards, exact prompt, base commit, settings) into `supplement/manifest.json`.
- **Per-branch marking in the document**, not just headers: each supplement branch carries `[COVERAGE SUPPLEMENT — post-hoc run; originally skipped in the blind run: "<verbatim pass-2 skip reason, or 'no reason stated in pass 2; reason later supplied by independent review'>"]`. Supplement text is never presented at parity with organically chosen branches without that tag.
- Runs land in `process/setup-2026-12-08-shocks-exploratory/supplement/` with receipts, gates and a process record; failures kept, never auto-retried beyond one attempt.

**Option B (fallback): present skips as data.** Declined cells render as "the persona did not argue this branch" with the stated caveat about reviewer-supplied reasons (§1). Coalition/divergence discussion is built only on covered cells. No new run.

## 4. Document skeleton (12-pt TNR, double-spaced, ~250 words/page)

Per review, budgets are computed per scenario shape (Scenarios 1 and 3 have three branches; Scenario 2 has two), at D8 full-fidelity:

| # | Section | Est. pages |
|---|---|---|
| 1 | **Background** (~500 words — 1 pp is not enough for question + thesis + falsifier + two axes + three worlds + shock rationale + document scope) | ~2 |
| 2 | **Scenario 1 — Intelligence gets repriced** (1a/1b/1c): primer ~1.5 + nine opinions ~27–36 + coalition/divergence spine ~6–8 + cross-cutting & stress linkage ~2–3 + Michael placeholder 4 | ~41–53 |
| 3 | **Scenario 2 — The money and the buyers move** (2a/2b): primer ~1 + nine opinions ~18–24 (two branches each) + spine ~4–6 + cross-cutting & stress ~2 + placeholder 4 | ~29–37 |
| 4 | **Scenario 3 — The rule-makers move** (3a/3b/3c): as Scenario 1, plus the single full nine-persona stress-question treatment (§4.4) | ~43–55 |
| 5 | **Methodology and process — Michael's placeholder (~6 pp)** with seeded scaffold (§7) | 6 |
| App. | Coverage matrix, per-persona settings/route/receipt table (moved here per review nit), supplement disclosure, known-defects log (pass 1/1.5/2/2.5, batches 1–3, stale-synthesis reconciliations), N1–N12 link-only list | ~3–5 |

**Total: ~90–110 pp at full-fidelity (D8), of which ~18 pp are Michael's placeholders; ~60–75 pp if D8 picks condensed.** Michael should pick D8 knowing the document is this size; it is a working research document, not the submission.

Each scenario section, identically structured:

1. **Primer:** branches, sub-questions, axis driven, what was known going in.
2. **Nine opinions** (~850–1,000 words each, fixed template §5): with Option A, every persona covers every branch, each supplement branch tagged per §3.
3. **Coalitions, divergences, causes** (spine, §6).
4. **Cross-cutting themes and stress-question linkage for this shock** (~2–3 pp), per the review's anti-repetition rule: shock-specific themes only (juniors, signpost tensions, map breaks *within that shock*), plus a targeted linkage showing only where each persona's stress answer or in-shock duty arguments (1b/1c gate and triage accountability; 2a/2b insurer/client duty clawback; 3a/3c certification and ownership) actually intersect that shock. The **full nine-persona stress-question treatment appears once, in Scenario 3**, with forward/back-links from Scenarios 1–2. (Alternative if Michael prefers: add a shock-specific stress prompt to the Option A supplement — his call, not assumed.)
5. **`[MICHAEL COMMENTARY — Scenario N — target ~4 pp]`** placeholder with prompt bullets drawn from that scenario's divergences.

## 5. Per-persona opinion block (fixed template)

Lean headers per review nit: persona name, card one-liner, and per-branch supplement tag where applicable. Per-persona model/settings/route/receipt-hash details live in the Appendix table, not repeated 27 times.

Per branch: impacts (who works, who checks, where loss lands); causes (causal chain, actors, incentives; strongest self-objection and answer); 2030 signpost and falsifier; juniors effect. `verified` / `unverified` / `"not established"` marks preserved verbatim. No likelihoods (D1), no ranking, no counting. Every sentence traces to a memo sentence or the evidence sheet; agent-drafted; human-verified before retention.

## 6. Coalition/divergence spine, per branch

1. **Coalitions:** named membership and precise claim content — never counts or proportions ("the six personas X, Y, Z…", never "six of nine"). Shared *branch selection* (card fit) is **not** a substantive coalition and is never presented as one (review correction: the old "3b arguers = coalition" line is removed; 3b's small arguer set is a card-fit pattern, and Option A would erase it anyway).
2. **Divergences within coalitions:** same convergence, different mechanisms or loss-bearers.
3. **Causes of divergence — expanded taxonomy (per review):**
   - (a1) **card salience / scope** — what the card makes relevant;
   - (a2) **normative red line / legitimacy criterion** — e.g. the insurer-as-regulator split (speed and loss-tracking vs appealability and public reason), and access-expansion vs deliberative-capacity protection;
   - (b) **mechanism** — price vs gate vs institution vs rule;
   - (c) **evidence and epistemic posture** — how each persona treated the same unverified items (E1 dropped as finding vs anchored via R4 vs treated as binding baseline), whether unestablished premises (3b, 3c) were argued as hypotheticals or declined, falsifier/signpost polarity (the same 2030 event confirming one persona and falsifying another), and unequal N1–N12 secondary coverage;
   - (d) **map-forced framing** — the two-axis map's own gaps ("no axis for metric power"; "cheap checking does not distribute agency");
   - (e) **unresolved empirical/behavioral counterfactuals** — where the sheet is silent (does review work rebuild or destroy junior formation; do warranties survive correlated claims; does 2b break or confirm billable-hour inertia by client tier).
4. Nothing-countable applies throughout.

## 7. Methodology scaffold (headings seeded; body is Michael's)

1. Map and shock design; pre-freeze exploratory packet boundary. 2. Persona protocol: identical prompt, rotated order, no cross-reading, conditional arguments, likelihood barred, branch choice delegated to the card (and why that produced skips). 3. The coverage supplement and why it exists (Option A, with its deviations). 4. Research skill: pinned ARS `140a4d6`, CC BY-NC 4.0 credit, quick mode. 5. **Full deviation log with exact model/route and isolation status per stage:** pass 1 local Ollama `qwen4-35b-a3b-abliterated:iq4_xs` (route A); pass 2 `pi/openrouter/qwen4-35b-a3b` via `ars_portable` (route B, approved deviation); pass 1.5/2.5 reviews; cross-persona synthesis (SOP Rule 2 waiver, 10 Dec); `edited/` prose rewrites (OpenRouter Qwen; **broke blind isolation** by reading the synthesis and batch notes); this deliverable's drafting pipeline. 6. Model disclosure: nine lenses on one base model. 7. Verification: what gates prove; what was checked by hand; what remains unverified (E1, E3–E6 unverified; E7/E8 and N1–N12 link-only). 8. Editing and judgment rules, including a definition of the **retired quote rule** (outline v3's rule that only a chosen few persona arguments were quoted per shock, selected by "most compelling" criteria — retired because this document gives every persona its own space).

## 8. Placeholders in the DOCX

As v0.2 §7: distinct Word paragraph styles; commentary blocks with prompt bullets and page markers; methodology placeholder pre-seeded with §7 headings.

## 9. Production sequence

- **Phase 0 — DONE:** merge (D2), tooling (D5), decisions recorded.
- **Phase 1 — Coverage supplement** *only if D7 = Option A*: confirm with Michael; pre-dispatch freshness + input freeze (§3); nine runs into `supplement/` with receipts, gates, process record (`python -m scripts.new_process_record.py`), run-README update. Fallback Option B skips this phase.
- **Phase 2 — Opinion sheets:** nine blocks per scenario per §5 into `writing/deliverable/opinion-sheets/`, line-level source refs against the dual baseline. **Michael spot-checks Scenario 1 before the rest proceed.**
- **Phase 3 — Drafting:** spine per §6 (with synthesis reconciliation per §2), cross-cutting/stress subsections per §4.4, background (~2 pp), methodology scaffold.
- **Phase 4 — DOCX assembly:** `render_docx.py` via venv → `output/docx/shock-opinion-document-2026-12-XX-v0.1.docx`, TNR 12 double-spaced, placeholder styles, page-count check.
- **Phase 5 — Verification and filing, itemized per review:**
  - Human claim-disposition register (retain/revise/reject with reasons per claim, via `scripts/claim_disposition.py` conventions) — required because most empirical claims are link-only or unverified;
  - Three **separate** filing receipts: Notion read-back (URL/date), GitHub publication (commit/branch), live GitBook rendering check (or `pending`);
  - Process record `process/setup-2026-12-XX-shock-document.md` + links in `process/SUMMARY.md` and `writing/SUMMARY.md` (including the v0.1–v0.3 plan files);
  - DOCX filed per existing convention.

## 10. Standing guardrails (unchanged)

Agreement is not evidence; no counting/ranking/tallying; marks survive verbatim; failed runs stay disclosed; nothing deleted or rewritten; exploratory status preserved; every retained claim passes Michael's human verification.

## Files (when approved)

| Path | Contents |
|---|---|
| `process/setup-2026-12-08-shocks-exploratory/supplement/` | Phase 1 runs, frozen inputs, receipts, gates (Option A only) |
| `writing/deliverable/opinion-sheets/shock{1,2,3}-<persona>.md` | Phase 2 blocks with source line refs |
| `writing/deliverable/coverage-matrix.md` | final 9×8 matrix with per-cell provenance (blind run vs supplement vs declined) |
| `writing/deliverable/background-2026-12-XX-v0.1.md` | the ~2-pp background |
| `writing/deliverable/deliverable-2026-12-XX-v0.1.md` | assembled Markdown (source of truth) |
| `writing/deliverable/render_docx.py` | one-off DOCX renderer |
| `output/docx/shock-opinion-document-2026-12-XX-v0.1.docx` | the Word deliverable |
| `process/setup-2026-12-XX-shock-document.md` (+ folder) | run record, claim-disposition register, filing receipts |
