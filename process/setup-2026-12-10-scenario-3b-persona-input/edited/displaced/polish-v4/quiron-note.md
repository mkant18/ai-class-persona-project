# Quiron polish note — displaced, memo-v4-base

Editor (not the persona). Wording-only pass applying the quiron skill by judgment; its numeric bands are tuned for blog prose, so the meter was used as a guide, not a target. Two passes; the second pass made no changes. No length target applied.

## (a) Word counts (wc -w, record only)

- before (memo-v4-base.md): 1985
- after (polish-v4/quiron.md): 1983

## (b) Changes

1. Part 1: "failure loss stays with the parties — firm, ordinary malpractice cover, or client." -> "failure loss stays with the parties: firm, ordinary malpractice cover, or client." — pattern 8 (em dash -> colon; the dash introduced a simple list, a colon carries it without the dash).
2. Part 3: "Checking cost stops being one variable — it splits by confidentiality class" -> "Checking cost stops being one variable: it splits by confidentiality class" — pattern 8 (em dash -> colon; same list-introduction use).
3. Part 3: "can remain unreachable" -> "can stay unreachable" — pattern word-choice / B1 ("remain" is in the ai-lean lexicon; "stay" is the plain word the memo itself already uses twice in part 1).

## (c) Wanted but refused (protected or meaning-carrying)

- All other em/en dashes in parts 1–7 (part 2 chain and "twice over" gloss, part 3 "least able to pay — small firms, solos, junior drafters —", part 5 case-description dashes, part 7 quoted passage): kept. They are the memo series' house punctuation and carry structural, not decorative, work; converting them would churn rhythm and risk protected list/arrow structure. Quiron's own rule: match the writer's voice, do not overshoot.
- Part 5 "might arguably be said to have functioned": stacked-qualifier pattern 9 refused — the hedge is sourcing-meaning (it frames conditional dicta, and the memo immediately says "that is conditional dicta, not a holding"). Trimming it would weaken a claim.
- A1b negations ("our inference from the premise, not a sourced finding"; "conditional dicta, not a holding"; "not the court's wording"; "rather than matter type"; "not who owes the duty"; "it does not correct a prior single-variable reading"): kept — each is a meaningful contrast the reader genuinely needs, several sit inside or adjacent to protected "our inference"/"not established" phrasings.
- B1 "increasingly" (part 2): kept — single occurrence, inside the human band, and it carries real temporal meaning (gradual shift of supervision inside enclaves).
- Triads flagged by the audit ("parts 2, 5 and 7"; "arxiv, crossref and openalex"; "task changes/protected training/transition funding" is not flagged but card content; "3a and 3c bear directly"): all in the Methods/Citations sections or inside a quotation — protected.
- A2b fragment row near "2:24-cv-12333, ECF No.": case citation numbers — protected.
- Semicolons, words-per-paragraph, long-words rates outside the blog bands: genre of a sourced legal memo, not slop; the brief forbids adding content or restructuring protected material.

## (d) Gate

```
cd /home/micha/dev/ai_ap_outcomes && python3 -m scripts.ars_portable check-memo --memo process/setup-2026-12-10-scenario-3b-persona-input/edited/displaced/polish-v4/quiron.md --receipt process/setup-2026-12-10-scenario-3b-persona-input/edited/displaced/receipt-v4.json; echo "exit $?"
```

exit 0 (passed: true; all checks ok). No change broke the gate; nothing needed undoing.
