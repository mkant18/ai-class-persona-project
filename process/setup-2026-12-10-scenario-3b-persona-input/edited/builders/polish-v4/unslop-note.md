# Polish note — builders / unslop

(a) Word counts (`wc -w`):
- before (memo-v4-base.md): 1479
- after (unslop.md): 1477

(b) Changes (before -> after, with pattern name):
1. (1) "the parties to the legal work — the firm, its cover, or the client." -> "the parties to the legal work: the firm, its cover, or the client." — Rule 13 em dash (replaced with colon introducing the list; rule 14 permits colons before a list).
2. (2) "depend on shared infrastructure — bar-funded, university-hosted, or public-interest private inference." -> "depend on shared infrastructure, bar-funded, university-hosted, or public-interest private inference." — Rule 13 em dash (comma; a second colon in the same "Who pays:" sentence would have doubled colons).
3. (4) "older tooling or none — concentrating the skill they need to stand professionally" -> "older tooling or none, which concentrates the skill they need to stand professionally" — Rule 13 em dash combined with rule 3 superficial -ing phrase (expanded to a relative clause).
4. (4) "show no AI cause and no future hiring: neither source's text discusses AI." -> "show no AI cause and no future hiring; neither source's text discusses AI." — Rule 14 colon as mid-sentence connector (semicolon).

Two clean passes: the second pass found no remaining rule-7/8/12/23/24/26/31 vocabulary or phrase patterns in parts (1)-(7); remaining colons introduce lists or label a protected phrase, and remaining em dashes are in the protected heading and Citations rows.

(c) Changes wanted but refused because protected:
- Em dash in the title heading ("Builders perspective — branch 3b...") — headings protected (rule 13 refused).
- Em dashes in the six Citations rows — Citations rows protected.
- Colon constructions labeling "not established" and "our inference" statements in (5) and elsewhere — those phrases and claims are protected; the colons carry the protected labels.
- Dense multi-clause ruling sentence in (5) about X1/Heppner (rule 28 tempting split) — refused: it contains protected case names, dates and a quotation, and splitting risks altering the claim's scope; left alone per "do not overshoot".
- "endogenous to privilege doctrine" in (3) (rule 26/31 pull) — refused: it is the memo's precise economic claim wording, not a named jargon noun; changing it could shift the claim.

(d) Gate: `python3 -m scripts.ars_portable check-memo --memo .../builders/polish-v4/unslop.md --receipt .../builders/receipt-v4.json` -> passed: true, exit 0.
