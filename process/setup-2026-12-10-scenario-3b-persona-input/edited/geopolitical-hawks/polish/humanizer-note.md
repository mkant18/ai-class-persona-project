# Humanizer polish note: geopolitical-hawks (memo-v2)

Editor: Claude Haiku 5.5 (SOP section 2 editor, not the persona). Skill: humanizer 2.5.1 (synced copy). Source: `edited/geopolitical-hawks/memo-v2.md`, unmodified. Candidate: `edited/geopolitical-hawks/polish/humanizer.md`. Working copy in scratchpad only.

## (a) Word count

- Before (memo-v2, `wc -w`): 794
- After (humanizer.md, `wc -w`): 792

## (b) Patterns fixed

1. Arrow chains as prose (Part 2). Before: "Ruling → third-party cloud AI becomes a privilege risk → firms ban it for privileged work or move to private stacks → ... → compute control shapes dependency." After: "Third-party cloud AI then becomes a privilege risk. Firms ban it for privileged work or move to private stacks. ... Compute control shapes dependency." The steps and their hedges are unchanged.
2. Boldface inline labels in Methods bullets (humanizer pattern 15). Before: "- **Resolver steps:** `verify` run ..." After: "- Resolver steps: `verify` run ...". Same for "Disclosure:". The label text and content are unchanged.
3. Clipped construction in Part 7 (humanizer pattern 27-style ceremony, colon-led clause). Before: "We add: we favor private stacks as defensive capacity only if inspectable, and reject a protectionist compute nationalism excusing national champions from inspection." After: "We add that we favor private stacks as defensive capacity only if inspectable, and we reject protectionist compute nationalism that excuses national champions from inspection."

Other sentences were already plain and were left alone, as the brief asks.

## (c) Refused as protected or out of scope

- Humanizer's "add soul" guidance (opinions, first-person reactions, feelings). It would change the persona's stated positions or add voice the persona does not carry. Refused.
- Em dashes inside quotation marks in Part 7 (the supplement quotes). Protected as quoted text.
- "not established", "our inference", "not in source"-type hedges, the Heppner wording, the Citations table, all URLs, the receipt sha256, the Methods resolver line, the post-hoc disclosure and the Claude-editor sentence. Untouched.
- Heading text and order.
- The ARS "assume-the-ruling" framing and "the professional duty stays with licensed lawyers". Untouched.
- Humanizer's two-prompt anti-AI audit was applied as a judgment check only, not as a separate visible draft. The edits are limited to the three above.

## (d) Gate

`python3 -m scripts.ars_portable check-memo --memo edited/geopolitical-hawks/polish/humanizer.md --receipt edited/geopolitical-hawks/receipt-v1.json` exited **0**. All five checks passed (receipt intact, pinned skill 140a4d60ec04, resolver calls 4 of 2 needed, Citations and Methods present, six citation links match the receipt).

## Notes

- The brief names the output `SKILL.md`; per the dispatch, the file is `humanizer.md`.
- No commit made. No other folder touched.
