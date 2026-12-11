# Polish note: truth-defenders, humanizer

Input: edited/truth-defenders/memo-v2.md (unmodified). Output: edited/truth-defenders/polish/humanizer.md. Working copy in scratchpad only. Skill: humanizer v2.5.1 (routed by skill_route, needs_skill true, prob 0.95).

## (a) Word count
- Before (memo-v2.md, wc -w): 799
- After (polish/humanizer.md, wc -w): 797

## (b) Patterns fixed
1. Arrow-chain wording (Part 2, "Causal chain"). Arrow chains are not a named humanizer pattern, but the brief lists them as changeable. Before: "Waiver risk → risk committees order AI off third-party APIs → firms host local models → ...". After: "Waiver risk leads risk committees to order AI off third-party APIs, so firms host local models. The verification record then sits inside the firm, invisible to opponents and courts. ...". Same steps, same order, same "This chain is our inference" sentence.
2. Em dash pair (Part 6). Humanizer pattern 14. Before: "a decision that preserves contestability — verification logs disclosable while model internals stay protected — so the split never hardens." After: "a decision that preserves contestability (verification logs disclosable while model internals stay protected), so the split never hardens."

Other humanizer patterns were checked and not present in a form worth changing: no inflated significance words, no promotional language, no chatbot artifacts, no Title Case headings, no emoji, no bold, no sycophancy, no knowledge-cutoff disclaimers. Rule-of-three and hedging stacks were checked; the hedges that remain carry sourcing meaning and were kept.

## (c) Wanted to change but refused (protected or sourcing-bearing)
- "no source read" (Part 3) and "It does not make the assumed ruling real." (Part 5): left as written. The first carries the sourcing limit and the second is a status statement that must not be softened.
- "Surveillance" and all other quoted text: protected.
- The "our inference" and "not sourced" markers in every part: protected.
- The Methods bullets, including the receipt sha256, resolver names, checked_at, the post-hoc disclosure and the Claude-editor sentence: untouched.
- Headings and their order, the Citations table and all URLs and status marks: untouched.

## (d) Quiron output
Not applicable (SKILL = humanizer).

## Gate
`python3 -m scripts.ars_portable check-memo --memo process/setup-2026-12-10-scenario-3b-persona-input/edited/truth-defenders/polish/humanizer.md --receipt process/setup-2026-12-10-scenario-3b-persona-input/edited/truth-defenders/receipt-v1.json` exit 0. All five checks passed (receipt_intact, pinned_skill, resolver_calls, required_sections, citations_match_receipt). Baseline on unmodified memo-v2.md also exit 0.

Reading limits: I read only memo-v2.md and the humanizer SKILL.md. I did not read sourcing-note.md, any other persona folder, the originals or any synthesis or review folder.
