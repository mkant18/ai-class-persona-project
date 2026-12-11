# Polish note — humanists / quiron (v4)

## (a) Word counts (record only)

- Before (`memo-v4-base.md`): 1280
- After (`polish-v4/quiron.md`): 1277

## (b) Changes

All three are pattern 8 (em dashes: "Replace unless the writer's sample uses them"), applied to the parts (1)–(7) prose only. Each was a parenthetical or appositive dash; a colon carries the same relation.

1. Part (1): "monetary loss stays with the parties — firm, malpractice cover, or client." -> "monetary loss stays with the parties: firm, malpractice cover, or client." (pattern 8, em dash -> colon)
2. Part (2): "prices confidentiality out for small clients first — the access objection the card concedes, now with money attached." -> "prices confidentiality out for small clients first: the access objection the card concedes, now with money attached." (pattern 8, em dash -> colon)
3. Part (7): "the sharpest humanist risk is duplicated conditions of practice — juniors at firms that cannot fund private deployments lose both protected tooling…" -> "the sharpest humanist risk is duplicated conditions of practice: juniors at firms that cannot fund private deployments lose both protected tooling…" (pattern 8, em dash -> colon)

No other text was changed. The part (2) arrows and step order, all quoted text, numbers, dates, case names, rule numbers, card ids, headings, Citations rows and the Methods section are byte-identical to the base.

## (c) Changes wanted but refused because protected

- Title heading em dash ("Humanists perspective — further input…"): headings are protected; left as is. (audit A8 still shows it in the heading line context.)
- Methods en dash ("E1–E8"): Methods is protected; left as is.

## (c2) Flags ruled and kept (not protected, but judged correct for this register)

- B1 "preserves" (AI-lexicon, November 2026 list; single entry, TELL only, fails at 3+): it is the verb of the card's distinction ("assistance that keeps confidential work inside trusted relationships preserves the relational and cognitive work in which judgment forms"). Replacing it with a plain synonym risks strengthening, weakening or rewording a card claim; the brief forbids touching claims. Kept.
- A1b "as our inference rather than a sourced finding" (part 7): a contrast that carries sourcing meaning, covering the protected phrase "our inference". Kept.
- A1b ", not real-person endorsements." (design note): the contrast is the point of the note (card positions, not endorsements). Kept.
- A1b ", not predictive." (Methods): protected section. Untouched.
- A2b "S.D.N." fragment row: false positive from the court abbreviation "S.D.N.Y." in a protected case name. Kept.
- A6a triads ("competence and independent review", "existing duties, including…"): two-item and real lists, not forced triads. Kept.
- C1 rates FAIL (long words, nominalizations, mean word length, MATTR, commas, plain words): the meter's bands are tuned for blog prose; this is a dense evidence memo whose legal terminology (case names, rule numbers, citation table) is protected. The skill itself says technical vocabulary is not slop and not to chase bands in the wrong register. Per the brief, patterns were applied by judgment; the bands were not. Kept.
- A25/A30/A31/V1/V2 (READ): sections differ in length and opening; no showing-then-explaining added; specifics are the sourced ones; no facts added or lost — the only edits are the three punctuation swaps above.

Process: two audit rounds (initial, then post-edit) on the scratch copy `work/v4-humanists-quiron/memo.md`; stopped after the second clean pass per the brief.

## (d) Gate

`python3 -m scripts.ars_portable check-memo --memo process/setup-2026-12-10-scenario-3b-persona-input/edited/humanists/polish-v4/quiron.md --receipt process/setup-2026-12-10-scenario-3b-persona-input/edited/humanists/receipt-v4.json`

Result: passed (receipt_intact, pinned_skill, resolver_calls, required_sections, citations_match_receipt all ok).

Exit code: 0
