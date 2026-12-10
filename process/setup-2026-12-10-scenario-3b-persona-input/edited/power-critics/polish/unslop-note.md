# unslop polish note: power-critics (memo-v2.md)

Editor: Claude Haiku 5.5, one unslop pass, 10 Dec 2026. Input: memo-v2.md (not modified). Work copy: $SCRATCH/work/power-critics-unslop/memo.md.

## (a) Word count (wc -w)

- Before (memo-v2.md): 800
- After (polish/unslop.md): 800 (at the v2 count, not over)

## (b) Patterns fixed

Arrow chains (rule 33, arrow-chain wording). Part (2) had five "→" links. They are now full sentences in the same order, with no added steps.
- Before: "...build or buy private deployments; mid-size firms rent hosted capacity; small firms drop AI use → whoever hosts the model becomes custodian..."
- After: "...Mid-size firms rent hosted capacity, and small firms drop AI use. Whoever hosts the model becomes custodian of privileged data..."

Colon connectors (rule 14). Four mid-sentence colons were replaced.
- Part (1), before: "Our inference, not sourced: a vendor..." This was kept as it was, since it is a lead-in label. No change.
- Part (5), before: "...report (E1-secondary, verified): lawyers should have..." After: "...report (E1-secondary, verified). Lawyers should have..."
- Part (5), before: "Privilege rulings on third-party AI use: nothing found through the resolver route; not established." After: "The resolver route found no privilege rulings on third-party AI use; not established."
- Part (6), before: "Wrong-us evidence: shared or bar-sponsored deployments small firms can use..." After: "Wrong-us evidence is shared or bar-sponsored deployments that small firms can use..."

Dense sentences (rule 28). Two long sentences were split.
- Part (4), before: "...in total, and the average office had eight 2L summer associates in 2025 versus nine in 2024; the release shows no AI cause..." After: "...in total. The average office had eight 2L summer associates in 2025 versus nine in 2024. The release shows no AI cause..."
- Part (2): the "Nobody buys contestability" step became its own sentence, as did the "Firms pass costs" step.

Stacked clauses (rule 7 and 28, plain wording). Part (6), before: "C105 and C106 are designed commitments of this composite card, not evidence; under C106's reversal..." After: the semicolon became a full stop.

Part (7) opening. Before: "New here: mid-size firms..." After: "New here, mid-size firms..."

Not changed, by judgment: Part (3), Part (5) first two sentences, Methods, Citations, and the H1 and "Round:" header (outside parts 1 to 7). The H1 keeps its em dash and "C101–C106" en dash, since the brief limits edits to parts 1 to 7 and Methods prose. Rule 13 would flag them in a separate pass.

Pattern count fixed: 11 edits across the arrow chain, colon connectors, sentence splits and one semicolon.

Note on a change in meaning risk: in Part (2), the "→" arrows implied a sequence, and the chain's causal link is now carried by sentence order. The step "Nobody buys contestability" previously had no connective beyond the arrow. The new text has no "because". I did not add a causal word, so this is a faithful reading of the arrow, not a new claim. Reviewer may wish to confirm.

## (c) Refused because protected

Nothing was refused as protected. I did not touch: the "not established" phrases (5 kept), "Our inference" (2 kept), "designed commitment" (2 kept), "C105" and "C106" and card ids, the Citations table and link text, the `## (n) Title` headings and their order, the receipt sha256, the command line, checked_at, resolver names, the Methods disclosure sentences, the "professional duty stays with licensed lawyers" sentence, the quoted text in Part (7), and the assume-the-ruling framing.

Words I wanted to cut in Part (7) and Part (1) were kept, because they carry the persona's claims. Part (7), "a domination", was kept as the persona's own framing.

## (d) Quiron

Not applicable (SKILL = unslop).

## Gate

`python3 -m scripts.ars_portable check-memo --memo E/polish/unslop.md --receipt E/receipt-v1.json` exit 0. Checks passed: receipt_intact, pinned_skill, resolver_calls, required_sections, citations_match_receipt (4 links, no problems).

File naming: the brief says "SKILL.md" and gives "quiron.md" as the example, so the candidate is named `unslop.md` in polish/, and this note is `unslop-note.md`.
