# Polish note: builders, humanizer

Editor: Claude Haiku 5.5, 10 Dec 2026, under brief C. Input: `edited/builders/memo-v2.md` (not modified). Candidate: `humanizer.md` in this folder. Working copy: scratchpad `work/builders-humanizer/memo.md`.

Skill read in full from `/home/micha/.claude/skills/synced/eda0289b-df2b-4812-8e86-1b96eb46fbaf_98b0d2c3-55d1-4ac0-9bef-88c057327d57/humanizer/SKILL.md` (version 2.5.1). Used for its content-pattern list only. Its draft-and-audit output format, its "add soul" instruction (opinions, first-person reactions, rhythm variation) and its personality rewrites were not applied, because the brief forbids adding opinions or voice that the persona memo does not already carry.

## (a) Word count

- Before (memo-v2.md, `wc -w`): 795
- After (humanizer.md, `wc -w`): 795

The rewrite removes four arrow tokens and adds "then", "them", "that" and "so", so the count is unchanged. It is at the v2 count, not above it.

## (b) Patterns fixed

1. Arrow chain (skill: "arrow-chain wording" in the brief; humanizer pattern 23-style filler and 3-style chains). Part (2) used five arrows in one sentence, which reads as a generated flow diagram. Rewritten as connected prose with the same order of steps.
   - Before: "The court holds third-party AI use waives protection → clients treat hosted systems as unusable for privileged matters → vendors sell private tiers at a premium → large firms buy → small firms and clients forgo AI or use hosted tools carrying waiver risk → privilege protection becomes a tiered good."
   - After: "The court holds third-party AI use waives protection. Clients then treat hosted systems as unusable for privileged matters, vendors sell private tiers at a premium, and large firms buy them. Small firms and clients forgo AI or use hosted tools that carry waiver risk, so privilege protection becomes a tiered good."
   - The causal order, the "holds" framing under the assumed ruling, and the citation tag are unchanged.

No other edits were made. The rest of the memo was already plain prose under the skill's rules: it has no em dashes in prose, no curly quotes, no emoji, no boldface, no inline-header lists, no signposting, and its hedges carry sourcing meaning (for example "on our inference", "not in source", "not established").

## (c) Considered and left alone (protected or outside the brief)

- Part (2) list "(bar-funded, university-hosted, or public-interest private inference)": a three-item list that the skill's rule-of-three pattern would flag. It names the funders the argument depends on, so trimming it would change content. Left as is.
- Part (3) "Neither axis captures this shock. On our inference, ...": plain sentence, sourcing hedge carries meaning. Left as is.
- Part (6) "I am wrong if ..." and the first-person "I": persona voice. Changing it to "we" would change the persona's claim stance, which the brief says not to do.
- Part (5) "not established", "binding force across jurisdictions not established": protected phrase.
- Part (5) quotations from *Heppner* and the ABA opinion: protected quoted text.
- Part (7) quotations from the supplement ("neither axis captures this shock", "funded shared private infrastructure is the access answer", "privilege protection becomes a tiered good"): protected quoted text.
- Methods paragraph (receipt sha256, ars_portable command line, 140a4d6, the coordinator deviation sentence, the post-hoc disclosure, and "Sourcing audit by a Claude Sonnet editor; argument unchanged."): protected. Not touched.
- Citations table rows, URLs and status marks: protected. Not touched.
- Headings `## (1)` to `## (7)` and `## Citations`, `## Methods`: protected. Not touched.
- "the professional duty stays with licensed lawyers" and the assume-the-ruling opening: protected framing. Not touched.

## (d) Gate

Command: `python3 -m scripts.ars_portable check-memo --memo process/setup-2026-12-10-scenario-3b-persona-input/edited/builders/polish/humanizer.md --receipt process/setup-2026-12-10-scenario-3b-persona-input/edited/builders/receipt-v1.json; echo "exit $?"`

Result: exit 0. All five checks passed: receipt_intact, pinned_skill (ARS commit 140a4d60ec04), resolver_calls (arxiv, crossref, openalex, semantic-scholar; need 2), required_sections (Citations and Methods present), citations_match_receipt (5 links, no problems).

Not committed. No other files were edited.
