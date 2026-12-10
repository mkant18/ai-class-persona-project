# Polish note — disruptors / humanizer

Skill applied: humanizer (v2.5.1, `/home/micha/.claude/skills/synced/eda0289b-df2b-4812-8e86-1b96eb46fbaf_98b0d2c3-55d1-4ac0-9bef-88c057327d57/humanizer/SKILL.md`). Editor pass on `memo-v4-base.md`; wording only.

## (a) Word count

- Before (`wc -w` memo-v4-base.md): 1824
- After (`wc -w` polish-v4/humanizer.md): 1820

## (b) Changes (before -> after, pattern name)

All four are pattern 14 (em dash overuse); the memo was otherwise clean of the skill's named patterns in unprotected prose.

1. Part (1): "The loss stays with the parties to the matter — firm, malpractice cover, or client." -> "The loss stays with the parties to the matter: firm, malpractice cover, or client." (em dash -> colon)
2. Part (3): "The map has two axes — checking cost and loss location." -> "The map has two axes: checking cost and loss location." (em dash -> colon)
3. Part (3): "A World-A-looking practice — cheap task-specific checks, loss on the parties — can sit entirely on a monopolist's stack." -> "A World-A-looking practice with cheap task-specific checks and loss on the parties can sit entirely on a monopolist's stack." (paired em dashes -> integrated clause)
4. Part (6): "shared, inspectable, self-hostable commons — public interoperability, portable calibration records, real exit — so entry costs fall" -> "shared, inspectable, self-hostable commons (public interoperability, portable calibration records, real exit), so entry costs fall" (paired em dashes -> parentheses)

## (c) Changes wanted but refused (protected)

- Em dashes inside quoted text (part 1 E1 quote "output—could violate"; part 7 pass-2 quote "gatekeeper — roles it does not separate"): text inside quotation marks is protected.
- Em dash in the document title and in the Citations table rows: headings and Citations rows are protected.
- The em dash in part (6) after the editor-note parenthetical ("...see part (5)) — or a statute..."): kept for clarity after the long parenthetical; a comma there reads as closing the parenthetical. Also adjacent to editor-added note text.
- "still do and check the work" awkwardness in part (1): left alone; tied to the duty-stays framing and the instruction not to overshoot.

## (d) Gate

```
cd /home/micha/dev/ai_ap_outcomes && python3 -m scripts.ars_portable check-memo --memo process/setup-2026-12-10-scenario-3b-persona-input/edited/disruptors/polish-v4/humanizer.md --receipt process/setup-2026-12-10-scenario-3b-persona-input/edited/disruptors/receipt-v4.json; echo "exit $?"
```

Result: passed (receipt_intact, pinned_skill, resolver_calls, required_sections, citations_match_receipt all ok). Exit code: 0. No undo needed.
