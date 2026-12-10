# Polish note — humanizer (environmental-critics, memo-v4-base)

## (a) wc -w before and after (record only)

- before: 1772
- after: 1766

## (b) Changes (before -> after, with pattern name)

1. (1) "the physical burdens of new private inference — water, energy, land, grid load — land on host communities" -> "the physical burdens of new private inference (water, energy, land, grid load) land on host communities" — em dash overuse (pattern 14: parenthetical pair rewritten with parentheses).
2. (2) "private capacity is sited by cost — power, water, permitting — not consent" -> "private capacity is sited by cost (power, water, permitting), not consent" — em dash overuse (pattern 14). Arrow chain, step order and all wording untouched.
3. (6) "keep protection without rerouting — no new footprint, no tier split — and our material objection has no trigger." -> "keep protection without rerouting (no new footprint, no tier split), and our material objection has no trigger." — em dash overuse (pattern 14) plus tailing-negation fragment rewritten as a parenthetical clause (pattern 9). Words inside the fragment unchanged.

Pass 2 audit: no AI-vocabulary words, filler phrases, -ing analyses, promotional language, rule-of-three padding or curly quotes remain in parts (1)-(7); remaining em dashes are in the title (protected heading), the intro assume framing (protected) and one single emphasis dash in (6) (left alone; do not overshoot).

## (c) Changes wanted but refused because protected

- Intro: "We assume the ruling happens — courts hold third-party AI use waives privilege or work product — and say nothing..." The dash pair could become parentheses, but this sentence carries the protected "assume" framing of the ruling; left untouched.
- Part (2) em dashes inside the long "(our inference: ...)" parenthetical and the arrow (→) chain: the chain's step order and arrows are protected, and the parenthetical's wording carries "our inference" claims; left untouched.
- Citations-section dashes before URLs and all Methods text: protected, untouched.
- Part (6) single emphasis dash "...privileged work — above all, prices...": a single dash, not overuse; converting it would change rhythm without removing a tell; left alone (do not overshoot).

## (d) Gate exit code

```
cd /home/micha/dev/ai_ap_outcomes && python3 -m scripts.ars_portable check-memo --memo process/setup-2026-12-10-scenario-3b-persona-input/edited/environmental-critics/polish-v4/humanizer.md --receipt process/setup-2026-12-10-scenario-3b-persona-input/edited/environmental-critics/receipt-v4.json
exit 0
```

All five checks passed (receipt_intact, pinned_skill, resolver_calls, required_sections, citations_match_receipt). No change had to be undone.
