# Polish note — truth-defenders / unslop (v4)

Candidate: `polish-v4/unslop.md`, from `memo-v4-base.md`. Skill: unslop (`/home/micha/.agents/skills/unslop/SKILL.md`). Wording only; no content added or removed.

## (a) Word counts (`wc -w`)

- Before: 2188
- After: 2183

## (b) Changes (before -> after, with pattern name)

1. Part (1): "Supervised lawyers still do and check the work; what moves is where it runs:" -> "Supervised lawyers still do and check the work. What moves is where it runs:" — Rule 28 (shorten or split dense sentences).
2. Part (1): "Loss stays with the parties — firm, ordinary cover, client;" -> "Loss stays with the parties: firm, ordinary cover, client;" — Rule 13 (em dash overuse; colon before a list is fine under Rule 14).
3. Part (1): "The new cost is custody infrastructure, absorbed by firms and passed to clients" -> "The new cost is custody infrastructure, which firms absorb and pass to clients" — Rule 29 (active voice; names the actor).
4. Part (3): "the cure — private models — keeps that view closed" -> "the cure, private models, keeps that view closed" — Rule 13 (em dash overuse).
5. Part (6): "a decision that preserves contestability — verification logs disclosable while model internals stay protected — splitting record from tool" -> "a decision that preserves contestability, verification logs disclosable while model internals stay protected, splitting record from tool" — Rule 13 (em dash overuse).

Patterns checked and found absent in unprotected prose: AI vocabulary (Rule 7), "serves as" (8), "not just X but Y" (9), forced rule of three (10), synonym cycling (11), false ranges (12), mid-sentence colon connectors beyond the existing list/introduction colons (14), boldface and inline-header lists (15–16), decorative emojis (18), curly quotes (19, zero occurrences), chatbot/sycophantic phrases (20, 22), filler (23), hedging stacks (24), generic conclusions (25), abstract metaphor nouns from the Rule 26 list (26), mannered prose (32), over-compression (33, part (2) arrows are protected).

## (c) Changes wanted but refused because protected

- Title heading "Truth Defenders — Scenario 3b Memo": em dash in a heading (Rule 13/17 territory), headings protected.
- Part (5) MR16 quote: "in order to carry out the representation" inside quotation marks (Rule 23 would otherwise apply); quoted text protected.
- Part (5) ABA 512 quote: "output—could violate" em dash inside quotation marks; protected.
- Part (7) quoted memo text "(who cannot) — sub-question 2's split...": em dash inside quotation marks; protected.
- Part (1) colon after "what moves is where it runs" kept: Rule 14 allows a colon before an example/explanation, and it introduces exactly that.
- "vetted private stacks" (part 4) kept: "stacks" is not on the skill's named pattern lists; changing it risked overshoot.

## (d) Gate

`python3 -m scripts.ars_portable check-memo --memo .../truth-defenders/polish-v4/unslop.md --receipt .../truth-defenders/receipt-v4.json` -> passed, all five checks ok, **exit 0**. No change needed undoing.

No commit made. Nothing written outside `polish-v4/unslop.md`, this note, and the scratch copy.
