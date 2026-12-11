# quiron-note: builders, one writing-polish pass (Brief C)

Editor: Claude (Haiku 5.5), named by Michael per SOP section 2. Not the persona. Wording only.
Input: `edited/builders/memo-v2.md` (not modified). Candidate: `edited/builders/polish/quiron.md`.
Working copy and quiron sidecar: scratchpad `work/builders-quiron/` (not in the repo).

## (a) Word count

- Before (memo-v2.md, `wc -w`): 795
- After (quiron.md, `wc -w`): 795
- Limit: at or under v2. Met.

## (b) Patterns fixed, one before/after each

1. Arrow chain in part (2) (arrow-chain wording is permitted to change). Claims, order and content unchanged.
   - Before: "…waives protection → clients treat hosted systems as unusable … → vendors sell private tiers at a premium → large firms buy → small firms and clients forgo AI …"
   - After: "…waives protection. Clients then treat hosted systems as unusable … and vendors sell private tiers at a premium. Large firms buy them. Small firms and clients forgo AI …"
2. Word choice in part (1), filler-level preposition.
   - Before: "Sensitive matters move onto private or local models."
   - After: "Sensitive matters move to private or local models."
3. AI-lexicon word ("preserve" is on the lexicon list) in part (6). Meaning kept.
   - Before: "vendor confidentiality commitments preserve protection on hosted systems"
   - After: "vendor confidentiality commitments keep protection on hosted systems"

One drafting error was caught and fixed during the work: an added "that" after "The court holds" pushed the count to 796. It was removed, and the count returned to 795.

No other edits. The memo was already plain, so I did not chase the meter's numeric bands (see the quiron output below and the protected list).

## (c) Wanted to change but refused, or left as protected

- "might arguably" in part (5): inside the quoted Heppner passage. Quoted text is protected. Left as is. The audit's TELL on it is ruled as a quotation.
- "S.D.N.Y." (part 5): a court abbreviation in a case name, not a dramatic fragment. Left as is.
- "not established" (parts 3, 5), "our inference", "not in source", the assume-the-ruling framing and "The duty stays with licensed lawyers": protected phrases, untouched.
- "through infrastructure instead of rules" (part 2): a contrast pattern, but the sentence is plain and carries the claim. Left as is.
- Citations table, all five links and status marks, the receipt hash, the command line, resolver names, the checked_at date, the post-hoc disclosure and the Claude-editor sentence in Methods: untouched.
- Meter numeric bands not chased. Sentence-length CV (0.761 against a band of 0.427 to 0.719) and semicolons (22 per 1k against 0 to 3.4) are above band. Chasing them would mean rewriting a sourced memo to fit blog-prose bands, which the brief says not to do.

## (d) Last quiron output lines

Aimeter (final copy):
- `18/23 features inside the human band (p10-p90 of 167 human texts)`

Audit (final copy, `audit.py --brief`):
- `36 pass, 0 fail, 2 tell, 6 need a human read`
- TELL remaining: A2b (S.D.N.Y., ruled: court abbreviation), A9 (might arguably, ruled: inside the Heppner quotation).

Check (`check.sh --ruled ... --source edited/builders/memo-v2.md`), two counted passes:
- Pass 1: `CLEAN PASS 1 of 2, ruled.`
- Pass 2: `36 pass, 0 fail, 2 tell, 6 need a human read` and `no new numbers or links; nothing new found`
- `CONVERGED after 2 run(s): 2 consecutive clean passes, judgement items ruled on in both, text unchanged between them.`

Gate, from the repo root:
- `python3 -m scripts.ars_portable check-memo --memo edited/builders/polish/quiron.md --receipt edited/builders/receipt-v1.json` returned `passed: true` (all five checks ok, citations match receipt).
- Exit code: 0

## Notes on the run

- The skill was read from its SKILL.md on disk, as the brief directs. The skills gateway route for the turn returned `needs_skill: false`, so the skill was not loaded through the skill loader.
- The quiron sidecar (`.memo.md.quiron.json`) sits in the scratchpad working folder, not beside the candidate.
- Nothing committed. No other file in `edited/` was modified. The originals and v2 are unchanged.
