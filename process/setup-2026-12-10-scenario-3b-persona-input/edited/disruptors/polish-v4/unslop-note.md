# Unslop polish note — disruptors memo v4 base

## (a) Word counts (wc -w, record only)

- Before (memo-v4-base.md): 1824
- After (polish-v4/unslop.md): 1819

## (b) Changes

All changes are the em-dash pattern (skill rules 13/14: avoid em dashes; use periods, commas, or a colon before a list). No quoted text, headings, citation rows, numbers, or claims touched.

1. before: "The loss stays with the parties to the matter — firm, malpractice cover, or client." -> after: "The loss stays with the parties to the matter: firm, malpractice cover, or client." (rule 13, em dash replaced by colon before list)
2. before: "The map has two axes — checking cost and loss location." -> after: "The map has two axes: checking cost and loss location." (rule 13, em dash replaced by colon)
3. before: "A World-A-looking practice — cheap task-specific checks, loss on the parties — can sit entirely on a monopolist's stack." -> after: "A World-A-looking practice, with cheap task-specific checks and loss on the parties, can sit entirely on a monopolist's stack." (rule 13, paired em dashes replaced by commas)
4. before: "...see part (5)) — or a statute that does the opposite..." -> after: "...see part (5)), or a statute that does the opposite..." (rule 13, em dash replaced by comma)
5. before: "...self-hostable commons — public interoperability, portable calibration records, real exit — so entry costs fall..." -> after: "...self-hostable commons: public interoperability, portable calibration records, real exit, so entry costs fall..." (rule 13, paired em dashes replaced by colon/comma)

Pass 2 scan found no remaining occurrences: no AI vocabulary (rule 7), no "serves as"-type verbs (rule 8), no filler/hedging stacks (rules 23/24), no abstract metaphor nouns from rule 26 in unprotected prose, no passive constructions worth converting without disturbing claims.

## (c) Changes wanted but refused because protected

- Em dash inside the E1 quotation in part (1) ("...of its output—could violate...") — quoted text is protected.
- Em dash inside the quoted pass-2 memo line in part (7) ("...risk-bearer and gatekeeper — roles it does not separate") — quoted text is protected.
- Em dashes in the title line — headings are protected.
- Em dashes in the Citations table rows (E2–E10 and the two "—" link cells) — Citations rows are protected.
- "chokepoint" in part (2) — rule 26-adjacent metaphor, but it is the card's committed claim wording (C103, designed commitment); changing it risks altering a claim. Left alone.
- "entirely" in "can sit entirely on a monopolist's stack" (rule 30 adverb) — carries meaning; left alone per no-overshoot instruction.

## (d) Gate exit code

```
cd /home/micha/dev/ai_ap_outcomes && python3 -m scripts.ars_portable check-memo --memo process/setup-2026-12-10-scenario-3b-persona-input/edited/disruptors/polish-v4/unslop.md --receipt process/setup-2026-12-10-scenario-3b-persona-input/edited/disruptors/receipt-v4.json; echo "exit $?"
```

Exit 0 (passed: true). No change needed to be undone.
