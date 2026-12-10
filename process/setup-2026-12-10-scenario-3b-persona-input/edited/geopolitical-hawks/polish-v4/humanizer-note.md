# Polish note — humanizer — geopolitical-hawks

## (a) Word counts (`wc -w`)

- Before (memo-v4-base.md): 1493
- After (polish-v4/humanizer.md): 1486

## (b) Changes

All four are pattern 14 (em dash overuse) from the humanizer skill: paired em dashes used as a parenthetical insertion, rewritten with parentheses, a colon, or a comma. Wording and content otherwise unchanged.

1. Part (1)
   - Before: "the ruling does not shift loss to new third parties — firm, cover and client still bear it — but it shifts capacity:"
   - After: "the ruling does not shift loss to new third parties (firm, cover and client still bear it) but it shifts capacity:"
   - Pattern: em dash overuse → parentheses

2. Part (2)
   - Before: "buy access from the few vendors supplying private stacks — hyperscale clouds, possibly including foreign-controlled providers (not established) — or exit sensitive work"
   - After: "buy access from the few vendors supplying private stacks: hyperscale clouds, possibly including foreign-controlled providers (not established), or exit sensitive work"
   - Pattern: em dash overuse → colon. Arrows (→) and step order untouched; "(not established)" preserved verbatim.

3. Part (3)
   - Before: "The map's two axes — check cost, loss location — cannot represent this shock."
   - After: "The map's two axes (check cost, loss location) cannot represent this shock."
   - Pattern: em dash overuse → parentheses

4. Part (6)
   - Before: "so small firms obtain them on equal terms — then no dependency node forms."
   - After: "so small firms obtain them on equal terms, then no dependency node forms."
   - Pattern: em dash overuse → comma

Second pass found no remaining instances of the named patterns (AI vocabulary, filler, hedge stacks, rule of three, negative parallelism, copula avoidance, signposting, persuasive-authority tropes, curly quotes, boldface, hyphenated-pair overuse) in the non-protected prose of parts (1)–(7). The memo's plain analytical sentences were left alone per the do-not-overshoot instruction.

## (c) Changes wanted but refused (protected)

- Em dashes inside the title heading (# Scenario 3b further input — Geopolitical Hawks): headings and their wording are protected.
- Em dashes inside quoted material in part (5) (the ABA Opinion 512 quotation) and part (7) (both supplement quotations): quoted text is protected.
- Em dash in the Methods "Gaps" bullet: Methods section is protected.
- The triple list "hardware, engineering, expertise" in part (2): tempting under rule-of-three, but each item is a distinct term of the claim; dropping one would alter the claim.
- Repeated phrase "capacity good" (parts 2 and 3): repetition flagged in principle, but it is the memo's analytical term of art; synonym cycling it would weaken the claim wording.
- The skill's "add soul / opinions / first-person" guidance: refused; the brief forbids adding content, opinions, or new voice material.
- No number, date, percentage, case name, rule number, card id, URL, Citations row, status mark, "not established" / "our inference" / "designed commitment" / "not read or checked" phrase, assume-the-ruling framing, or "The professional duty stays with licensed lawyers." sentence was altered.

## (d) Gate exit code

```
cd /home/micha/dev/ai_ap_outcomes && python3 -m scripts.ars_portable check-memo --memo process/setup-2026-12-10-scenario-3b-persona-input/edited/geopolitical-hawks/polish-v4/humanizer.md --receipt process/setup-2026-12-10-scenario-3b-persona-input/edited/geopolitical-hawks/receipt-v4.json; echo "exit $?"
```

Result: passed (all 5 checks ok), `exit 0`. No change needed undoing.
