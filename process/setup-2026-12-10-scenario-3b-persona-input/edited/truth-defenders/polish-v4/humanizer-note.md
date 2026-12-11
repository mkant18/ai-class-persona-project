# Polish note: truth-defenders / humanizer (v4)

Skill applied: humanizer (SKILL.md, v2.5.1). Role: editor, wording only; no claims added, removed, strengthened or weakened. Two passes: the first applied the edits below; the second swept for further patterns (AI vocabulary, filler, hedging stacks, negative parallelisms, copula avoidance, signposting) and found nothing further in the editable prose, so it stopped there.

## (a) Word count (record only)

- Before (`memo-v4-base.md`): 2188 words (`wc -w`)
- After (`polish-v4/humanizer.md`): 2183 words (`wc -w`)
- The difference is punctuation only: three em dashes (and their surrounding spacing) removed. No length target existed; nothing was shortened for its own sake.

## (b) Changes

All three are the skill's "em dash overuse" pattern (rule 14: rewrite with commas, periods or parentheses). Only prose in parts (1)-(7) outside quotations was touched.

1. Part (1):
   - before: "Loss stays with the parties — firm, ordinary cover, client; no third party takes a share (our inference, not sourced)."
   - after: "Loss stays with the parties: firm, ordinary cover, client; no third party takes a share (our inference, not sourced)."
   - pattern: em dash overuse (em dash → colon; the clause already reads as an enumeration).

2. Part (3):
   - before: "our inference is that the cure — private models — keeps that view closed, at the cost of the evidentiary split described above."
   - after: "our inference is that the cure (private models) keeps that view closed, at the cost of the evidentiary split described above."
   - pattern: em dash overuse (paired em dashes → parentheses). Wording unchanged; the "our inference" claim and its coverage untouched.

3. Part (6):
   - before: "a decision that preserves contestability — verification logs disclosable while model internals stay protected — splitting record from tool so the evidentiary split never hardens."
   - after: "a decision that preserves contestability (verification logs disclosable while model internals stay protected), splitting record from tool so the evidentiary split never hardens."
   - pattern: em dash overuse (paired em dashes → parentheses + comma). The signpost's wording and the falsifier claim are unchanged.

## (c) Changes wanted but refused (protected)

- Title line: "Truth Defenders — Scenario 3b Memo" em dash — headings and their wording are protected; left as is.
- Part (3): "not 'automatically disclosed'. 'Surveillance' is this card's own word..." — text inside quotation marks is protected; left as is.
- Part (5): the quoted ABA text "...review of its output—could violate the duty..." — inside quotation marks; left as is.
- Part (7): the quoted earlier-memo line "...and everyone else (who cannot) — sub-question 2's split..." — inside quotation marks; left as is.
- "in order to" in the Model Rule 1.6(a) quote (part 5) — filler-pattern fix refused because the text is a quotation.
- "not only guard large firms' records" (part 7) — plain coordination, not the formulaic "not only ... but ..." negative parallelism; left alone per "do not overshoot".
- Part (2) causal chain text, arrows and step order — protected; untouched.
- All "our inference" / "not established" tags and the claims they cover, all citations, URLs, status marks, the Methods section, and the assume framing — protected; untouched.

## (d) Gate

```
cd /home/micha/dev/ai_ap_outcomes && python3 -m scripts.ars_portable check-memo --memo process/setup-2026-12-10-scenario-3b-persona-input/edited/truth-defenders/polish-v4/humanizer.md --receipt process/setup-2026-12-10-scenario-3b-persona-input/edited/truth-defenders/receipt-v4.json; echo "exit $?"
```

Result: passed (all five checks ok), exit code 0. No change needed to be undone.

Scratch copy: /tmp/claude-1000/-home-micha-dev-ai-ap-outcomes/59eb1f56-6fae-45bf-ab3e-064d1d84cf08/scratchpad/work/v4-truth-defenders-humanizer/memo.md (identical to the published candidate).
