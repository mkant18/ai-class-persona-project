# humanizer-note: environmental-critics, memo-v2 polish pass

Skill: humanizer (loaded from /home/micha/.claude/skills/synced/eda0289b-df2b-4812-8e86-1b96eb46fbaf_98b0d2c3-55d1-4ac0-9bef-88c057327d57/humanizer/SKILL.md). Working copy: /tmp/claude-1000/-home-micha-dev-ai-ap-outcomes/59eb1f56-6fae-45bf-ab3e-064d1d84cf08/scratchpad/work/environmental-critics-humanizer/memo.md. Input left unchanged: ../memo-v2.md (sha256 f21ab206aa2e5974d5c13394c180cd68d924ae852168b7cfed7f63537da1f663).

## (a) Word count

- Before (memo-v2.md, `wc -w`): 798
- After (polish/humanizer.md, `wc -w`): 797

## (b) Patterns fixed

1. Em dash overuse (Part of the opening paragraph). Two em-dash asides became a parenthetical.
   - Before: "We assume the ruling happens — courts hold third-party AI use waives privilege or work product — and say nothing about whether it will."
   - After: "We assume the ruling happens (courts hold third-party AI use waives privilege or work product) and say nothing about whether it will."
2. Arrow-chain wording (Part 2). The chain became two plain sentences with the same links in the same order. The "Our inference, unsourced:" marker and "(courts' acceptance: not established)" are kept.
   - Before: "waiver ruling → vendors offer reserved deployments (...) → capital-rich firms buy private inference, others cannot → protected use tiers → capacity sited by cost, not consent → unit footprints rise."
   - After: "a waiver ruling leads vendors to offer reserved deployments (...), so capital-rich firms buy private inference, others cannot. Protected use then forms tiers, capacity is sited by cost, not consent, and unit footprints rise."
3. Wordy filler (Part 4). Dropped "the text we read" in favour of the shorter "our reading". This is also the change that brings the count from 801 to 797.
   - Before: "Neither source, in the text we read, attributes these figures to AI"
   - After: "Neither source, in our reading, attributes these figures to AI"

Pattern count fixed: 3 (with 4 individual edits, counting both em dashes in item 1 as one pattern). No new facts, sources, numbers, quotations or claims were added.

## (c) Refused as protected

- The H1 title "Environmental Critics — Further Input Memo: ..." keeps its em dash. It is a heading, and headings are protected.
- All quoted text is unchanged, including "not established", "our inference", "designed commitment", "sited by cost, not consent", "smallest adequate system", "touches data locality, which my card cares about", the L1 quote "have yet to be estimated", and the Heppner passage.
- The opening assume-the-ruling sentence and "Professional duty stays with licensed lawyers" are unchanged.
- The Heppner pinpoints, the E4/E5 figures, the Citations table, and the whole Methods section (receipt sha256, ars_portable verify wording, the Claude Sonnet editor post-hoc disclosure) are unchanged.
- Declined: the skill's general "rhythm" and "add soul" guidance (asks for more personality). This memo is a sourced policy document. Adding voice would count as changing the persona's stance, so the pass kept the plain register.
- Declined: the skill's "first-person voice" suggestion. The memo's existing "We" and "I" usage is left as written.
- Declined: a further tightening of the Part 6 and Part 7 sentences. They were already plain and the brief says to leave plain sentences alone.

## (d) Gate

Command run from the repo root:
`python3 -m scripts.ars_portable check-memo --memo process/setup-2026-12-10-scenario-3b-persona-input/edited/environmental-critics/polish/humanizer.md --receipt process/setup-2026-12-10-scenario-3b-persona-input/edited/environmental-critics/receipt-v1.json; echo "exit $?"`

Result: `"passed": true`, all five checks ok (receipt_intact, pinned_skill ARS commit 140a4d60ec04, resolver_calls 4 answered, required_sections, citations_match_receipt with 5 links). Exit code: 0.

Not committed. No other files edited.
