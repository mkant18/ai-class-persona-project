# Polish note — disruptors / quiron (v4)

Editor pass applying the quiron skill (SCRATCH/ext/repo/SKILL.md) to `memo-v4-base.md`. Wording-only; skill text used as writing guidance only (no fetches, installs or other-tool calls). The quiron numeric bands are tuned for blog prose; this is a source-dense legal research memo, so meter numbers were read as a rough guide and every pattern was applied by judgment. Two clean passes (audit run before and after the edits: 0 FAIL both times); stopped early per the skill's overshoot rule — the base text is already plain and dense, so almost nothing was touched.

## (a) Word count

- Before (`memo-v4-base.md`): 1824
- After (`quiron.md`): 1821

## (b) Changes (before -> after, pattern name)

1. "supervised licensed lawyers still do and check the work" -> "supervised licensed lawyers still do the work and check it" — word choice / sentence rhythm (elliptical coordination resolved into plain words; claim unchanged).
2. "Through the resolver route the only professional-responsibility source found is E1" -> "The only professional-responsibility source found is E1" — pattern 23 (heading repeated in the first sentence; the heading "Professional-responsibility and privilege rules via the resolver route" already carries the resolver-route scope, and part (5) later still says "the resolver route found none").

Quiron audit rulings on remaining flags (ruled, not changed):

- A1b ", not Y" tails (", not a new monopoly", ", not price", ", not adopted", ", not enforced", "not merely because..."): protected claim wording or inside a quotation; each is a real contrast the reader needs, not a stock tail.
- A2b fragment rows: the run is the protected list of case names (Morgan v. V2X; Assini v. Hayward; Tate Group; Warner v. Gilbarco).
- A6a triads: each triad lists three real items (entry/exit/portable tools; exit rights/remedies/records — inside a pass-1 quotation; respondent count/AI cause/coverage; trial-level/not appellate/decides). Not forced triads.
- A8 em dashes: the memo's consistent voice across parts (1), (3), (6); no writer sample exists to override, and the rate is register, not a habit change here.
- B1 "merely", "remains": both occurrences are inside protected quotations (the Heppner quote; the pass-2 quote "self-hosting remains real").
- A25/A30/A31/V1/V2: ruled — sections differ in length by design, no showing-then-explaining found, specifics come from the receipt-linked sources, "we" voice kept, no fact added or lost (diff shows only the two changes above).

## (c) Changes wanted but refused (protected)

- ", not a new monopoly" and "the challenge is exit, not price" — persona claims/positions; rewording risks strengthening or weakening the claim.
- "Our inference", "(not established)", "a designed commitment of this persona" markers in part (2) — protected phrases; the arrows and step order in part (2) were left untouched for the same reason.
- "The professional duty stays with licensed lawyers." (Methods) — protected, and the Methods section was not touched at all.
- All quotation-marked text (E1, E3, E4, E9, E10 quotes and the pass-1/pass-2 memo quotations in part (7)) — protected.
- Headings, Citations rows, status marks, card ids (C103, E1, E4, E9, E10), case names, rule numbers, dates and percentages — untouched.

## (d) Gate

`python3 -m scripts.ars_portable check-memo --memo process/setup-2026-12-10-scenario-3b-persona-input/edited/disruptors/polish-v4/quiron.md --receipt process/setup-2026-12-10-scenario-3b-persona-input/edited/disruptors/receipt-v4.json` -> all checks passed (receipt_intact, pinned_skill, resolver_calls, required_sections, citations_match_receipt).

exit 0
