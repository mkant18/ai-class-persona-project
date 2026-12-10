# Humanizer polish note — safety-community, memo-v4-base

## (a) Word counts

- Before (`memo-v4-base.md`): 1875 words (`wc -w`)
- After (`polish-v4/humanizer.md`): 1873 words (`wc -w`)

## (b) Changes (before -> after, pattern name)

1. **Em dash overuse (humanizer pattern 14)** — part (1):
   - before: `The loss lands first on the client's case — waived privilege is an evidentiary loss, not a measurable error — then on the market:`
   - after: `The loss lands first on the client's case (waived privilege is an evidentiary loss, not a measurable error), then on the market:`
2. **Sentence rhythm — one long sentence split (humanizer process: vary sentence structure; not a removal, wording/punctuation only)** — part (7):
   - before: `...can in principle be auditable and revocable (no source read supports this), so for firms that can fund it the ruling may improve...`
   - after: `...can in principle be auditable and revocable (no source read supports this). So for firms that can fund it the ruling may improve...`

No other changes. The memo in parts (1)-(7) was already terse and specific; no AI-vocabulary, filler, hedging-stack, rule-of-three, promotional, passive-voice, or signposting patterns were found in the editable prose. Hyphenated compounds (third-party, two-tier, private-model, etc.) are technical modifiers and were left per the skill's own exception.

## (c) Changes wanted but refused (protected)

- The em dash in the quoted pass 1 line in part (7) (`"Skipped: 3b (privilege ruling) — that is a market-segmentation..."`): inside quotation marks, refused.
- The arrows (→) and step order in the part (2) causal chain and the quoted chain in part (7): protected, refused.
- `not established`, `our inference`, `not read or checked` phrasings and their claims: protected, untouched.
- All Citations rows, status marks, numbers, dates, case names (Heppner, R4), card ids, headings, and the Methods section: untouched.

## (d) Gate

```
cd /home/micha/dev/ai_ap_outcomes && python3 -m scripts.ars_portable check-memo --memo process/setup-2026-12-10-scenario-3b-persona-input/edited/safety-community/polish-v4/humanizer.md --receipt process/setup-2026-12-10-scenario-3b-persona-input/edited/safety-community/receipt-v4.json; echo "exit $?"
```

Result: `passed: true` (all 5 checks ok), exit code **0**. No change needed to be undone.
