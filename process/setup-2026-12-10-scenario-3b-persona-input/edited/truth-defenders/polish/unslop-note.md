# unslop polish note: truth-defenders

Input: edited/truth-defenders/memo-v2.md (read only, unchanged). Working copy: scratchpad work/truth-defenders-unslop/memo.md. Output: edited/truth-defenders/polish/unslop.md. Editor: Claude Haiku 5.5, acting as editor under Brief C, not as the persona.

## (a) Word counts and gate

- Words before: 799 (`wc -w`, memo-v2.md). Words after: 799 (`wc -w`, polish/unslop.md). Not longer.
- Gate: `python3 -m scripts.ars_portable check-memo --memo process/setup-2026-12-10-scenario-3b-persona-input/edited/truth-defenders/polish/unslop.md --receipt process/setup-2026-12-10-scenario-3b-persona-input/edited/truth-defenders/receipt-v1.json`; exit 0, passed: true (receipt_intact, pinned_skill, resolver_calls, required_sections, citations_match_receipt all ok).
- Rounds: one pass only. No quiron loop applies.

## (b) Patterns fixed

1. Rule 33, arrow chain (part 2). Before: "Waiver risk → risk committees order AI off third-party APIs → firms host local models → ... → the market splits ...". After: "Waiver risk makes risk committees order AI off third-party APIs. Firms then host local models, and the verification record sits inside the firm, invisible to opponents and courts. Contestability drops for everyone but the well-resourced, and the market splits into firms that can prove their evidence chain and those that cannot."
2. Rule 14, colon as connector (part 3). Before: "Our reading: privilege protects candid fact-building." After: "On our reading, privilege protects candid fact-building."
3. Rule 28, dense sentence split (part 3). Before: "...not a legal term; no source read, our inference is that private models keep that view closed, at the cost of the split." After: "...not a legal term. No source read. Our inference is that private models keep that view closed, at the cost of the split."
4. Rules 13 and 14, em dashes and colon (part 6). Before: "What shows me wrong: a decision that preserves contestability — verification logs disclosable while model internals stay protected — so the split never hardens." After: "What shows me wrong is a decision that preserves contestability, with verification logs disclosable while model internals stay protected, so the split never hardens."
5. Rule 14, colon in the Model Rule citation (part 5). Before: "Model Rule 1.6 (MR16, verified, archived copy): 1.6(a) bars revealing ..." After: "Model Rule 1.6 (MR16, verified, archived copy). 1.6(a) bars revealing ..."
6. Word trim to stay at or under 799 after fix 1 (arrow rewrite added a word). Before: "Waiver risk leads risk committees to order" After: "Waiver risk makes risk committees order".

## (c) Changes refused as protected or judgment calls

- H1 title "Truth Defenders — Scenario 3b Memo": headings are protected, so the em dash stays. The em dash rule in the skill would change it.
- "Assume the ruling happens:" (opening line): the assume-the-ruling framing is protected, so the colon stays.
- Parentheses around sourcing tags such as "(our inference, not sourced)", "(E1, verified)" and "(Heppner is narrower and does not count)": these carry sourcing meaning and the citation format. Rule 13 mentions parentheses as an em dash substitute; I kept them because they are not substitutes for dashes here.
- Methods bullets (receipt sha256, command line, resolver names, the "Disclosure:" label, the Claude-editor sentence): protected, not edited.
- "the split never hardens": figurative, but it carries the persona's claim about the split. I left it unchanged rather than risk changing meaning.
- Quoted text, including "contestability drops for everyone but the well-resourced" in part 7, "Surveillance", and the NALP and Model Rule quotes: unchanged.
- Citations table, URLs, status marks, numbers, dates, case names and card ids: unchanged.

Diff against memo-v2.md touches only parts (2), (3), (5) and (6) of the body. Heading lines, the Citations table and the Methods section are byte-identical.
