# Polish note — humanists / humanizer (v4)

## (a) Word counts (record only, no length target)

- Before (`memo-v4-base.md`): `wc -w` = 1280
- After (`polish-v4/humanizer.md`): `wc -w` = 1275

## (b) Changes (before -> after, with pattern name)

1. Em dash overuse (pattern 14):
   - "monetary loss stays with the parties — firm, malpractice cover, or client." -> "monetary loss stays with the parties: firm, malpractice cover, or client."
2. Em dash overuse (pattern 14):
   - "prices confidentiality out for small clients first — the access objection the card concedes, now with money attached." -> "prices confidentiality out for small clients first, the access objection the card concedes, now with money attached."
3. Em dash overuse (pattern 14):
   - "the sharpest humanist risk is duplicated conditions of practice — juniors at firms that cannot fund private deployments lose..." -> "the sharpest humanist risk is duplicated conditions of practice: juniors at firms that cannot fund private deployments lose..."
4. Signposting/announcement phrase (pattern 27/28 family, stock phrase):
   - "Stated plainly, this extends the supplement's capability-split and training-divergence points..." -> "This extends the supplement's capability-split and training-divergence points..."

Second pass audit: no AI-vocabulary hits (grep for "underscor|highlight|pivotal|landscape|crucial|delve|foster|showcase|testament|tapestry|interplay|vibrant|not only|in order to|at its core|serves as|stands as|boasts" found none), no copula avoidance, no rule-of-three forcing, no negative parallelism, no promotional language. The remaining prose is plain and was left alone.

## (c) Changes wanted but refused because protected

- The em dash in the H1 title ("Humanists perspective — further input..."): headings and their wording are protected, so the last remaining em dash was left in place.
- Everything else in the memo was already free of the patterns the skill names; no further edits were made to avoid overshooting.

## (d) Gate exit code

```
cd /home/micha/dev/ai_ap_outcomes && python3 -m scripts.ars_portable check-memo --memo process/setup-2026-12-10-scenario-3b-persona-input/edited/humanists/polish-v4/humanizer.md --receipt process/setup-2026-12-10-scenario-3b-persona-input/edited/humanists/receipt-v4.json; echo "exit $?"
```

Result: all five checks passed (receipt_intact, pinned_skill, resolver_calls, required_sections, citations_match_receipt); **exit 0**. No change had to be undone.
