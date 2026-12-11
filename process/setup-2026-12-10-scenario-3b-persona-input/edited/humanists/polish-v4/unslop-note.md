# Unslop polish note — humanists, memo-v4-base

(a) Word counts (`wc -w`):
- Before: 1280
- After: 1277

(b) Changes (before -> after, with pattern name):

1. Part (1): "monetary loss stays with the parties — firm, malpractice cover, or client." -> "monetary loss stays with the parties: firm, malpractice cover, or client." — pattern: em dash overuse (rule 13; colon before a list is allowed by rule 14).
2. Part (2): "prices confidentiality out for small clients first — the access objection the card concedes, now with money attached." -> "prices confidentiality out for small clients first, the access objection the card concedes, now with money attached." — pattern: em dash overuse (rule 13).
3. Part (7): "the sharpest humanist risk is duplicated conditions of practice — juniors at firms that cannot fund private deployments lose both protected tooling and the assisted-review reps that form judgment" -> "the sharpest humanist risk is duplicated conditions of practice: juniors at firms that cannot fund private deployments lose both protected tooling and the assisted-review reps that form judgment" — pattern: em dash overuse (rule 13; colon introduces the explanation).

No other unslop patterns found in parts (1)–(7): no AI-vocabulary hits (rule 7), no "not just X, but Y" (rule 9), no synonym cycling (rule 11), no false ranges (rule 12), no filler or hedging stacks (rules 23–24), no chatbot/sycophantic phrases (rules 20, 22), no abstract metaphor nouns from rule 26 ("map" and "axis" are the memo's consistent working terms, kept). Second pass was clean; stopped after two clean passes per the brief.

(c) Changes wanted but refused because protected:

- The em dash in the title heading ("Humanists perspective — further input...") would normally be removed under rule 13, but headings, their wording and order are protected. Left unchanged.
- Dense multi-clause sentences in parts (1), (4) and (5) were candidates for splitting under rule 28, but every candidate split touched protected content (quoted opinion text, evidence IDs, "not established"/"our inference" claim frames, the part (2) arrow chain) or risked shifting claims. Left unchanged to avoid overshoot.
- Repetition of "stays with" in part (1) (rule-adjacent repetition) left alone: it is deliberate parallel structure across the three dispositions of the map, and rewording risked changing meaning.

(d) Gate exit code:

```
cd /home/micha/dev/ai_ap_outcomes && python3 -m scripts.ars_portable check-memo --memo process/setup-2026-12-10-scenario-3b-persona-input/edited/humanists/polish-v4/unslop.md --receipt process/setup-2026-12-10-scenario-3b-persona-input/edited/humanists/receipt-v4.json; echo "exit $?"
```

Output: passed=true (receipt_intact, pinned_skill ARS commit 140a4d60ec04, resolver_calls, required_sections, citations_match_receipt: 7 links, problems: none). **exit 0**. No change needed undoing.
