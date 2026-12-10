# Polish note: disruptors, skill quiron (editor pass, Brief C)

Input: edited/disruptors/memo-v2.md (not modified). Output: edited/polish/quiron.md. Working copy and sidecar in scratchpad (work/disruptors-quiron). Originals and other persona folders not read.

## (a) Word count (wc -w)
- Before: 798 (memo-v2.md)
- After: 798 (quiron.md), at the limit, not above it.

## (b) Patterns fixed (prose of parts 2, 5 and 7 only)
1. Arrow chain (quiron: arrow-chain wording, brief allows it), part 2.
   Before: "Ruling → firms buy private stacks or drop AI for sensitive work → stack cost becomes a new entry barrier (...), handing another firm the chokepoint (our inference) → small firms rent capacity ... → hosts set price and terms ..."
   After: "Under the ruling, firms buy private stacks or drop AI for sensitive work. Stack cost becomes a new entry barrier (...), handing another firm the chokepoint (our inference). Small firms rent capacity from the same few hosts, or go without, and hosts set price and terms ..."
   The causal order and the "our inference" and "designed commitment" markers are unchanged.
2. Parenthetical aside, part 5.
   Before: "General waiver ruling: not established (sheet and resolver route found none)."
   After: "General waiver ruling: not established; sheet and resolver route found none."
3. Parenthetical aside, part 7.
   Before: "...usable exit." (Pass 1 and the supplement: none on 3b.) We now state the test
   After: "...usable exit." Pass 1 and the supplement had none on 3b. We now state the test

## (c) Refused as protected, or left on purpose
- "merely" and "not merely because ... but also because": inside the quoted Heppner text, protected.
- "explodes" (part 3): an intensifier that would change the claim's strength; left.
- "designed commitment", "our inference", "not established", the card id C103, E1/E9/E10 marks, the Citations table, URLs and receipt lines: protected, unchanged.
- Methods prose, including the Claude-editor sentence, the disclosure and the resolver and receipt details: unchanged.
- Parentheses that carry citation marks or card ids: kept. Other numeric-band features (long words, nominalizations, commas, MATTR, parentheses) were not chased, per the brief's instruction for short sourced memos.
- The assume-the-ruling framing and "the professional duty stays with licensed lawyers": unchanged.

## (d) quiron output lines (last run, round 1 of 3)
- aimeter: 12/23 features inside the human band; AI side flags on long words, nominalizations, MATTR-50, commas, lists of three; "parentheses ... overshot" (citation markers, kept on purpose).
- audit --brief / check.sh (counted, against memo-v2-original.md as --source): 33 pass, 1 fail, 4 tell, 6 READ. FAIL C1 "rates on the AI side" (8, fails at 5). Source check: "no new numbers or links; nothing new found". Result: NOT CONVERGED (streak 0). Two runs were made with the same ruling; the FAIL remains on the numeric band.
- Stop reason: brief caps at 3 rounds and says not to chase numeric bands on a short sourced memo; this run stopped at round 1 with the C1 FAIL recorded and ruled as not a content problem.

## Gate
`python3 -m scripts.ars_portable check-memo --memo edited/polish/quiron.md --receipt edited/disruptors/receipt-v1.json` returned exit 0 (receipt intact, pinned skill ARS 140a4d60ec04, four resolvers answered, Citations and Methods present, 6 links match receipt).

## Notes
- Output names follow the user's instruction (quiron.md, quiron-note.md), not the brief's SKILL.md / SKILL-note.md.
- Nothing committed. No other files edited.
