# Changelog — Scenario 1 v0.13 → v0.14 (shared-background retrofit), December 10, 2026

Step 5 of `process/revision-2026-12-10-scenario-3b-integration/` (run-plan Stage 3.1 + Stage 10 retrofit). Registered decisions applied: **M4 = yes** (shared background page; move the two questions, panel explanation, panel table, map definition, [SUPP] explanation and the "verified" meanings out of the scenario primers); **M5 = v0.11/v0.13 map sentence** (reused verbatim in the background page); **M10** placement ruling for the panel table (see item P below). Title kept as "The price of checking" (ruling 9). v0.13 is frozen and unchanged; v0.14 was created by copying v0.13 and applying only the changes listed here. No frozen input was touched (history guard PASS).

Outputs of this step:
- `writing/deliverable/shared-background-2026-12-10-v0.1.md` (new)
- `writing/deliverable/scenario-1-draft-2026-12-10-v0.14.md` (new, from v0.13)
- this changelog; gate outputs `gates-scenario-1-draft-2026-12-10-v0.14.md.txt` and `sentdiff-scenario-1-draft-2026-12-10-v0.14.md.txt` in this folder.

## A. Sentences removed from the Primer (moved to the shared background page)

Each removed sentence is quoted verbatim. All are carried, condensed where noted, into `shared-background-2026-12-10-v0.1.md`; none is lost.

- **A1.** "When AI drafts legal work, two questions follow it: who checks the work, and who pays when an error gets through." — Reason: M4 item "the two questions"; now the first sentence of the background page (verbatim).
- **A2.** "The positions below come from a panel of nine personas, listed in the table below." — Reason: M4 item "persona-panel explanation"; reference to the table that leaves the document (item C).
- **A3.** "Each is a composite viewpoint, written as a card of priorities such as access, control or the training of junior lawyers." — Reason: M4 panel explanation; carried into the background page (verbatim apart from joining the paragraph).
- **A4.** "None is a real person; each was played by an AI model working from its card." — Reason: M4 panel explanation; carried verbatim.
- **A5.** "Each wrote alone, without seeing the others, assumed the scenario without judging whether it would happen, and argued who does the work, who checks it and where the loss lands." — Reason: M4 panel explanation; carried into the background page with the trailing clause "and argued who does the work, who checks it and where the loss lands" dropped to hold the ~250-word budget (that clause restates the two questions already given in A1's replacement).
- **A6.** "Their agreement is not evidence; what they wrote is material for the author's judgment." — Reason: M4 panel explanation ("agreement is not evidence"); carried verbatim.
- **A7.** "They also worked from a simple frame, "the map", which sets out two axes, how costly checking is and whether the loss stays with the parties or moves to new third parties, and marks three worlds on them: scaled work, delegated work and an expert bottleneck." — Reason: M4 item "the map definition" and M5 registered wording. Carried verbatim into the background page with only the lead-in changed ("They also worked from" → "The personas worked from") so the sentence stands outside the Primer. Per run plan §6 the scenarios now use "the map" without redefining it; every later use of "the map" in the branch sections is unchanged.

## B. Sentence rewritten in place

- **B1.** Old: "Their positions on those branches were written afterward, at the project's request, and are tagged `[COVERAGE SUPPLEMENT]` ([SUPP] below)."
  New: "Their positions on those branches were written afterward, at the project's request."
  Reason: M4 item "[SUPP] explanation". The coverage/supplement fact (some branches written afterward, at the project's request) stays per the Stage 10 retrofit instruction; only the tag mechanics leave, and the meaning of `[SUPP]` / `[COVERAGE SUPPLEMENT]` is explained once on the background page. The inline `[SUPP]` tags in the branch sections are unchanged (M8 keep).

## C. Section removed with the document (moved to the background page as companion table)

- **C1.** The whole "## The panel" section: the heading, the nine-row persona table (header row plus Builders, Displaced, Disruptors, Environmental Critics, Geopolitical Hawks, Humanists, Power Critics, Safety Community, Truth Defenders rows) and the line "From each persona's v0.1 card." — Reason: M4 item "panel table". The table is reproduced byte-identically at the end of `shared-background-2026-12-10-v0.1.md` under "## Panel table (companion)". See placement decision P below.

## D. Sentence added (the single allowed pointer)

- **D1.** Added at the end of the Primer: "See the shared background page for the panel, the map and the evidence marks." — Reason: replaces the removed cross-references ("listed in the table below", "([SUPP] below)") with one pointer to the background page. This is the only new sentence in v0.14; no other text was added.

## E. Judgments recorded (no change made; flagged for Michael)

- **E1. Notes 1–3 stay in the Primer.** The M4 move list (and the task brief's removal list) does not include the study-scope sentence [^1], the fixed-duty sentence [^2] or the working-hypothesis sentence [^3], so all three were kept even though the background page also states the duty and the two questions. Keeping them avoids renumbering notes 4–37 (every marker, definition, URL, mark and "see note N" cross-reference then stays byte-identical) and preserves the sourcing of the duty statement (note 2 quotes the pass-1 prompt). If Michael rules that the Primer must carry *only* shock-specific matter, removing [^2] and [^3] requires renumbering all 34 remaining notes and their cross-references; that would be a further version, not an edit to this one.
- **E2. "Verified"/"unverified" meanings.** v0.13's Primer never defined these terms; the definitions live in the appendix (Citations preamble: "The mark means the work was found by a resolver or its link answers; it does not mean the source supports a claim."; Limits: "Resolver 'verified' means indexed or reachable, not that the source says what a persona claimed."). Both stay untouched in v0.14, and the background page now also defines verified/unverified/"not established" for the reader in plain terms, condensed from those passages and from note 10 (americanbar.org blocks automated fetch; the hosted copy S21 was read instead). "Not established" keeps its existing uses in the branch sections unchanged.
- **E3. Evidence-sheet sentences kept.** The Dahl "is verified" sentence and the Opinion 512 "was unverified" sentence are the evidence-sheet sentence the retrofit instruction says to keep; only their terms' general meanings moved, per E2.

## P. Background-page placement decision (M10)

The nine-row panel table does not fit inside the background page's ~250-word body (it is ~126 words of table). Per the M10 ruling that appendix-type material sits outside the 27-page count, the table is placed at the **end** of `shared-background-2026-12-10-v0.1.md` as a clearly labelled companion ("## Panel table (companion)"), outside both the word count and the page budget. It appears exactly once in the deliverable (run plan §6: "Panel table once").

Background page construction notes: built only from Scenario 1 v0.13's Primer/panel text, outline v3 (`writing/plan/outline-three-shocks-2026-12-08-v3.md`, lines 5, 9, 31–32) and the persona cards, as required; no new facts, sources, analogies or positions. Map sentence is the registered M5 wording reused verbatim (lead-in adjusted, see A7). American spelling and dates; no likelihood words; no "we"/"I" (checked).

## Word counts (words() as in gates.py: footnote markers and table punctuation excluded)

| Measure | v0.13 | v0.14 | Target |
|---|---|---|---|
| Primer | 518 | 362 | ~180 (see E1: keeping the three footnote-bearing framing sentences holds the Primer above target; hard gate does not enforce a number) |
| Reader layer (title through "Across the branches") | 2,084 | 1,800 | smaller than v0.13 — met (−284) |
| Appendix | — | 5,986 (unchanged from v0.13) | M10: outside the 27-page count |
| Shared background body (excl. companion table) | — | 263 | ~250 — met |
| Companion table + heading | — | 129 | outside the count per M10 |

Reader-layer pages at 250 words/page: 7.2 for v0.14 (scenario text plus the still-present MICHAEL COMMENTARY placeholder block).

## Token/name deltas in the reader layer (from the gate output)

- `[SUPP]`: 23 → 22 (the "([SUPP] below)" reference removed, item B1; all 22 inline tags unchanged).
- Each persona name −1 (the panel-table row removed, item C; every in-text mention unchanged, including the gaps paragraph, which still names all nine).
- All other tracked tokens unchanged: "not established" 4, "verified" 2, "unverified" 1, "signpost" 3, "the map" 10, "Scenario 3" 1, "Jev" 2, "Dahl" 2.

## Gates

`python3 process/revision-2026-12-10-scenario-3b-integration/step0/scripts-used/gates.py writing/deliverable/scenario-1-draft-2026-12-10-v0.13.md writing/deliverable/scenario-1-draft-2026-12-10-v0.14.md process/revision-2026-12-10-scenario-3b-integration/step5-s1-v0.14 process/revision-2026-12-10-scenario-3b-integration/step2-s1-v0.13/receipt-v0.13.json process/revision-2026-12-10-scenario-3b-integration/step0/inputs-sha256.txt`

Result: **exit 0, HARD FAILS: []** (full output in `gates-scenario-1-draft-2026-12-10-v0.14.md.txt`). URLs all in receipt with matching marks; no flagged URLs; footnotes 1..37 in first-use order, every marker defined and every def used; "see note N" directions valid; likelihood words 0; no we/I/our; no counting/ranking words; American spelling; persona sets per branch unchanged; history guard: all frozen inputs unchanged. Sentence diff (INFO, expected): 20 removed/changed, 2 added/changed — every one maps to items A1–A7, B1, C1 and D1 above (`sentdiff-scenario-1-draft-2026-12-10-v0.14.md.txt`).

Not run here (outside this step's scope): `ars_portable check-memo` rerun — no URL, mark or source changed, and the receipt is unchanged, so the v0.13 memo check still describes the citation set; the coordinator may rerun it on v0.14 if the pipeline requires a per-version stamp. DOCX render is Stage 11.