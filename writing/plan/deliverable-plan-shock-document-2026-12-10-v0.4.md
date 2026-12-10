# Deliverable plan v0.4: the shock-by-shock opinion document (final deliverable)

Draft of 10 Dec 2026, replacing v0.3. Records Michael's 10 Dec follow-up decisions (supplement round GO; full-fidelity opinions via cross-pass unification; **27-page hard limit**) and the decision record `process/decision-2026-12-10-shock-document-deliverable.md`. v0.1–v0.3 and the section plans in `outline-three-shocks-2026-12-08-v3.md` / `what-to-submit-2026-12-08-v2.2.md` are superseded. Map, thesis, branches and sub-questions from outline v3 carry over unchanged.

## 0. Decision state

| # | Decision | Status |
|---|---|---|
| D1 | Likelihoods excluded entirely; shocks taken as given. | Resolved |
| D2 | `synthesis-review-2026-12-10` merged, treated as reviewed; dual-baseline rule (§2). | Resolved |
| D3 | Model disclosure lives in the methodology section only. | Resolved |
| D4 | 12-pt Times New Roman, double-spaced (~250 words/page). | Resolved |
| D5 | `python-docx` in venv `~/.venvs/docx-render`; renderer outside `scripts/`. | Resolved |
| D6 | Cross-cutting themes and stress question inside ALL three scenarios (handling per §4.4). | Resolved |
| D7 | **Coverage supplement round: GO** with the tagging safeguards of §3. | **Resolved 10 Dec** |
| D8 | **Full-fidelity opinions via unification:** one unified belief statement per persona per branch, synthesized across pass 1, pass 2, the `edited/` generation and the supplement. Unification consultations run on `pi/openrouter/qwen4-35b-a3b` sub-agents (Michael-authorized, recorded in the decision record). | **Resolved 10 Dec** |
| D9 | **NEW — page allocation inside the 27-page hard limit.** Michael's placeholders (~18 pp) + background (~1 pp) leave only ~8 pp for the whole shock × model analysis, which cannot hold per-persona opinion blocks. Three concrete allocations in §4b; Michael picks one. | **Open — the only decision left** |

## 1. Why branches were skipped (carried from v0.3)

The frozen prompt required each persona to argue 2 of 3 branches per shock and name the skip. 18 persona×branch cells have no text (each persona owes exactly two; Shock 2 is complete). Two cautions stand: Humanists (1a, 3b) and Truth Defenders (1a) stated **no** skip reason in pass 2 — their recorded reasons are reviewer-supplied and must be labeled so; and `packet.json` remains the pre-freeze exploratory packet, so the supplement does not upgrade exploratory arguments to post-freeze evidence.

## 2. Source baselines (dual-baseline rule, carried from v0.3)

1. **Blind-round baseline:** `pass2-portable/` (+ truth-defenders folder), receipts E1–E8 — authority for what each persona argued.
2. **Prose baseline:** `edited/` memos + receipts — readability text with N1–N12 secondary citations (all *link-check-only, content unread*); not pure persona output (reviewers read synthesis/batch notes, added framing and the reviewer-supplied skip reasons); disclosed in methodology.
3. **Synthesis:** cross-persona synthesis + batch notes — drafted before `edited/` existed; Phase 3 reconciles every evidence statement against `edited/*/receipt.json` before reuse.

## 3. Coverage supplement round (D7: GO — authorized, ready to execute)

One round of nine runs into `process/setup-2026-12-08-shocks-exploratory/supplement/`. Each persona writes its two owed branches (~700–900 words total). Safeguards (frozen into the run):

- Inputs strictly: persona card + frozen `packet.json` + that persona's **unedited** `pass2-portable/` memo. Never `edited/`, synthesis or batch notes.
- Exact provenance frozen pre-dispatch into `supplement/manifest.json`: model/route `pi/openrouter/qwen4-35b-a3b` via `ars_portable` (SOP Rule 2 deviation class, recorded), packet hash, cards, exact prompt, base commit, settings; pre-dispatch freshness gate (fetch, `HEAD...origin/main`, ff-only).
- Single-pass + `verify`/`check-memo` gate; **no self-revision loop** — disclosed in methodology.
- Prompt states: the shock is given; argue this branch for your card as fully as your pass-2 branches; no likelihood words; cite and mark as before; disclose that this is a supplement requested after the main run.
- Document rendering carries a per-branch tag: `[COVERAGE SUPPLEMENT — post-hoc run; originally skipped in the blind run: "<verbatim pass-2 skip reason, or the reviewer-supplied caveat>"]`.
- Failures kept, at most one retry, process record via `scripts/new_process_record.py`, run-README update.

## 4. Unification process (D8) — how "full fidelity" is achieved

For each persona × branch, one **unified belief statement** replaces generation-by-generation enumeration:

1. **Inputs:** that persona's own materials only — its pass-1 memo, pass-2 memo, supplement memo (when it exists), its `edited/` memo, plus the packet and evidence sheet. **No other persona's text** (lens preservation), no cross-persona synthesis (that would import the reviewers' framing into the persona's voice).
2. **Runner:** `pi/openrouter/qwen4-35b-a3b` sub-agents, one consultation per persona (nine consultations), fresh sessions.
3. **Output:** a unified position per branch — impacts, causal chain, signpost/falsifier, juniors — stating what the persona's materials consistently hold, noting explicitly where the passes moved (pass 1 → pass 2 corrections are part of the persona's own record and may be summarized), and preserving `verified`/`unverified`/`not established` marks. Output is a **working synthesis artifact** (`writing/deliverable/unified-beliefs/<persona>.md`), drafted for Michael's verification, never presented as a verbatim persona quote.
4. **Provenance line** on every unified statement: which generations it draws on (P1 / P2 / edited / supplement).
5. These unified sheets are the content source for the document blocks at whatever length D9 selects; they also remain in the repo as the full-fidelity record even if the document condenses them.

## 4b. The 27-page arithmetic and D9 (open)

27 pp × ~250 words ≈ **6,750 words total**. Michael's placeholders: 3 × ~4 pp commentary + ~6 pp methodology = **~18 pp (4,500 words)**; background ~1 pp. That leaves **~8 pp (~2,000 words)** for all three scenarios' shock × model analysis — enough for coalition/divergence prose, **not** for nine per-persona opinion blocks per scenario (nine blocks × 3 scenarios at even 250 words each = 20 pp). The knobs are the placeholder sizes and the per-persona treatment. Three coherent allocations:

| | **A — placeholders as planned** | **B — balanced (recommended)** | **C — persona-first** |
|---|---|---|---|
| Commentary | 4 pp × 3 = 12 | 2 pp × 3 = 6 | 3 pp × 3 = 9 |
| Methodology | 6 | 4 | 5 |
| Background | 1 | 1 | 1 |
| Analysis budget | 8 pp (~2,000 w) | 16 pp (~4,000 w) | 12 pp (~3,000 w) |
| Per scenario | ~2.7 pp: **branch-level coalition/divergence prose only**; all nine personas named inside each branch section with their unified positions; no individual persona blocks | ~5.3 pp: nine unified mini-positions (~110 w each) + divergence/coalition paragraph (~350 w) + primer & cross-cutting (~150 w) | ~4 pp: nine ultra-short persona lines (~80 w) + divergence (~250 w) + primer/cross-cutting |
| Full-fidelity unified sheets | in repo only (appendix-style companion, not counted) | condensed into mini-positions | condensed into lines |
| Trade-off | your commentary stays as you planned; personas appear by name but have no visible slot of their own | every persona gets a visible unified position; your commentary is halved | middle; personas compressed hardest |

Under every option: nothing-countable holds; coalition membership by name; the full-fidelity unified belief sheets live in the repo regardless; Michael spot-checks Scenario 1 before the rest proceed.

**Recommendation: B** — it is the only option where "every shock, every model" is visible on the page as a per-persona treatment while the divergence analysis still has real space; the commentary placeholders keep the same structure and prompt bullets, just at 2 pp. But A is the right pick if the 4/6-page commentary sizes are themselves hard. **Michael picks A, B, or C (or sets his own split) and the document plan is final.**

## 5. Scenario section structure (fixed across all options)

1. **Primer:** branches, sub-questions, axis driven, what was known going in.
2. **Per-persona treatment** at the length D9 selects, from the unified belief sheets (§4), with supplement tags per §3.
3. **Coalitions, divergences, causes** (spine): coalitions by named membership and claim content; divergences within coalitions; cause taxonomy — (a1) card salience, (a2) normative red line / legitimacy criterion, (b) mechanism, (c) evidence & epistemic posture (incl. falsifier-polarity inversions and unequal N1–N12 coverage), (d) map-forced framing, (e) unresolved empirical counterfactuals. Shared branch selection is card fit, never a coalition.
4. **Cross-cutting themes + stress-question linkage for this shock:** shock-specific themes (juniors, signpost tensions, map breaks within that shock) plus targeted linkage where each persona's stress answer or in-shock duty arguments intersect the shock. The full nine-persona stress treatment appears **once, in Scenario 3**, with links from 1–2.
5. **`[MICHAEL COMMENTARY — Scenario N — target <D9 pp>]`** placeholder with prompt bullets from that scenario's divergences.

## 6. Methodology scaffold (seeded headings inside Michael's placeholder)

As v0.3 §7: map and shock design + pre-freeze boundary; persona protocol and why the skips happened; the supplement and its deviations; ARS skill pin and credit; **full deviation log per stage with exact model/route and isolation status** (pass 1 local Ollama; pass 2 OpenRouter route B; pass 1.5/2.5; synthesis waiver; `edited/` rewrites breaking blind isolation; unification consultations; supplement); nine-lenses-on-one-model disclosure; verification status (E1, E3–E6 unverified; E7/E8, N1–N12 link-only); editing/judgment rules incl. the definition of the retired quote rule.

## 7. Production sequence

- **Phase 0 — DONE:** merge, tooling, decisions recorded (`process/decision-2026-12-10-shock-document-deliverable.md`).
- **Phase 1 — Supplement round (authorized):** freeze prompt + manifest with freshness gate; nine runs; receipts/gates; process record. *Ready to start on Michael's word — it does not depend on D9.*
- **Phase 1b — Unification consultations (authorized with D8):** nine fresh `pi/openrouter/qwen4-35b-a3b` sessions per §4 → `writing/deliverable/unified-beliefs/`. Runs after Phase 1 so supplement text is included.
- **Phase 2 — Opinion sheets at D9's length**, line-level source refs against the dual baseline; Michael spot-checks Scenario 1.
- **Phase 3 — Drafting:** spine (§5.3) with synthesis reconciliation, cross-cutting/stress subsections, background, methodology scaffold.
- **Phase 4 — DOCX assembly:** `render_docx.py` (venv) → `output/docx/shock-opinion-document-2026-12-XX-v0.1.docx`; TNR 12 double-spaced; placeholder styles; **page-count check against the 27-pp cap with placeholders visible**.
- **Phase 5 — Verification and filing:** claim-disposition register (retain/revise/reject with reasons); three separate filing receipts (Notion read-back, GitHub publication, GitBook rendering); process record + `process/SUMMARY.md` / `writing/SUMMARY.md` links; DOCX filed per convention.

## 8. Standing guardrails

Agreement is not evidence; no counting/ranking/tallying; marks verbatim; failed runs disclosed; nothing deleted or rewritten; exploratory status preserved; every retained claim passes Michael's human verification; supplement and unification provenance always visible.

## Files (when approved)

| Path | Contents |
|---|---|
| `process/setup-2026-12-08-shocks-exploratory/supplement/` | Phase 1 runs, frozen inputs, receipts, gates |
| `writing/deliverable/unified-beliefs/<persona>.md` | Phase 1b unified belief sheets (full-fidelity record) |
| `writing/deliverable/opinion-sheets/shock{1,2,3}-<persona>.md` | Phase 2 document blocks at D9 length, with source refs |
| `writing/deliverable/coverage-matrix.md` | 9×8 matrix, per-cell provenance (blind / supplement / declined) |
| `writing/deliverable/background-2026-12-XX-v0.1.md` | background (~1 pp) |
| `writing/deliverable/deliverable-2026-12-XX-v0.1.md` | assembled Markdown (source of truth) |
| `writing/deliverable/render_docx.py` | one-off DOCX renderer |
| `output/docx/shock-opinion-document-2026-12-XX-v0.1.docx` | the Word deliverable |
| `process/setup-2026-12-XX-shock-document.md` (+ folder) | run record, claim dispositions, filing receipts |
