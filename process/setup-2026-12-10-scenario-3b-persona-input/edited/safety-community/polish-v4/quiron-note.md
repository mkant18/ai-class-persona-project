# quiron note — safety-community, memo-v4-base → polish-v4/quiron.md

Editor pass, not the persona. Skill: quiron (SCRATCH/ext/repo/SKILL.md). Input: `memo-v4-base.md`, unmodified. Scratch copy edited at SCRATCH/work/v4-safety-community-quiron/memo.md, then copied to `polish-v4/quiron.md`.

## (a) wc -w

- before: 1875
- after: 1873

Record only; no length target applied.

## (b) Changes

1. Pattern 8 (em dashes, TELL — the only em-dash pair in editable text; the other four are inside protected material):
   - before: `The loss lands first on the client's case — waived privilege is an evidentiary loss, not a measurable error — then on the market:`
   - after: `The loss lands first on the client's case (waived privilege is an evidentiary loss, not a measurable error), then on the market:`

That is the whole candidate. `audit.py --brief` on the copy flagged: A8 em/en dashes (only the part-(1) pair was editable; see refusals), A9 stacked qualifier "might arguably" (inside the Heppner quotation), A6a triads (ruled below), A25/A30/A31/V1/V2 READ items (ruled below), and C1 rates on the AI side (genre artifact, ruled below). No AI-lexicon entries, sales language, chatbot residue, sincerity markers or staged run-ups were present. One pass; the text is already plain and specific, and the skill's own rule is not to overshoot.

READ rulings:
- A6a triads: "competence, supervision and independent verification or review of output" — three real Opinion 512 duties, meaning has three; keep. "crossref, openalex and arxiv" — sits with the Citations status explanation and Methods-adjacent text; untouched. Others are two-item or sourcing language, not triads.
- A25 structural uniformity: section lengths vary widely (part (4) is two sentences, part (5) runs long); no uniformity fix needed.
- A30/A31: the memo is specific throughout (case names, quotations, locator-level sourcing); nothing generic to replace, and nothing specific to add — adding would breach the no-new-facts rule.
- V1/V2: voice and every fact preserved; the only edit is punctuation.

C1 (rates on the AI side: long_words_1k, mean_word_len, nominalizations_1k, triads_1k, plain_words_1k): genre artifact. This is a dense legal-sourcing memo, not blog prose; the brief says the bands are tuned for blog prose and patterns apply by judgment. Padding it with plain words would be overshoot and would risk the protected claims, so the rates were left alone.

## (c) Wanted but refused (protected)

- Em/en dashes elsewhere (pattern 8): title line (heading, protected), "Assume the privilege ruling happens — …" (assume framing, protected), "Skipped: 3b (privilege ruling) — …" in part (7) (inside quotation marks, protected), "E1–E8" in Methods (protected).
- "might arguably" (pattern 9, stacked qualifier): inside the Heppner quotation, protected.
- "outsources rather than self-hosts" and "but for the case where the duty-bearer is removed, not for private routes" (pattern 1, negated contrast): the contrast is load-bearing — the memo explicitly distinguishes self-hosting from outsourcing firms, so the reader really holds the negated belief; keep per the pattern's own rule.
- "ties AI use to competence …" (pattern 13, vague connection): names the relationship the source (Opinion 512) gives; keep.
- "My …" sentence openings ×3 in part (7) (pattern 7, repeated openings): natural in a paragraph comparing the author's own earlier memos; humans repeat openings more than rewrites do, so no variation forced.
- All sourcing sentences ("our inference", "not established", "did not read them", "Our reading, not the court's holding", "no source read supports this"): protected.
- "in principle", "may improve", "may matter" (pattern 9): single hedges that carry sourcing/conditional meaning; keep.

## (d) Gate

```
cd /home/micha/dev/ai_ap_outcomes && python3 -m scripts.ars_portable check-memo --memo process/setup-2026-12-10-scenario-3b-persona-input/edited/safety-community/polish-v4/quiron.md --receipt process/setup-2026-12-10-scenario-3b-persona-input/edited/safety-community/receipt-v4.json
```

exit 0 (passed: true; receipt_intact, pinned_skill, resolver_calls, required_sections, citations_match_receipt all ok). No undo needed.

Nothing else written; no commit.