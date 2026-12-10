# quiron polish note: safety-community, memo-v2 (edited copy, wording only)

Editor: Claude Haiku 5.5, acting as editor under the brief C-polish. Not the persona. Work copy kept in scratchpad; the v2 original and the other files in E are untouched.

## (a) Word count

- memo-v2.md: 788 words (`wc -w`)
- polish/quiron.md: 788 words (`wc -w`), at the v2 count, not over it.

## (b) Patterns fixed

Two edits, both wording and punctuation only. Parts (1) to (7) and Methods otherwise unchanged. I did not chase the meter's bands: quiron's bands are tuned for blog prose and the brief says to apply patterns by judgment here.

1. Part (5), overlong sentence with a semicolon (quiron: long sentences, semicolon load). Split at the semicolon, same claim, same referent.
   - Before: "...tools they cannot inspect; the opinion does not say the second part."
   - After: "...tools they cannot inspect. The opinion does not say the second part."

2. Part (7), longest sentence in the memo, split and restated plainly (quiron: sentence-length spread, long run-on with an embedded "so" clause).
   - Before: "I add, as our inference conditional on the ruling: firm-controlled private infrastructure can in principle be auditable and revocable (no source read supports this), so for firms that can fund it the ruling may improve the control properties my card values."
   - After: "I add, as our inference conditional on the ruling, that firm-controlled private infrastructure can in principle be auditable and revocable (no source read supports this). For firms that can fund it, the ruling may improve the control properties my card values."

Left alone on purpose: the rest of the memo was already plain, and the meter's remaining flags are not prose patterns I could change without altering meaning or protected text.

## (c) Wanted to change, refused because protected

- A8 em/en dashes (TELL): the only dashes are in the title heading (`# Memo — ...`), inside the quoted Skipped/pass 2 passage in part (7), and in the card-id range "R5–R8" in the note under Citations. All are protected (heading, quoted text, card ids). Kept.
- A1b "not X but Y" (TELL): the matches are ", not a resolver match", ", not endorsed positions", ", not interviewed". These are the protected phrases "not established"-family wording and Methods/Citation status content. Kept.
- Parentheses (overshot on the meter, about 22 per 1,000 words): most are locators or sourcing content, e.g. "(p. 6)", "(p. 7)", "(E1)", "(R3)", "(Opinion 512, R3; R2 is secondary)", and "(no source read supports this)" / "(Every link: our inference ...)" which carry the protected "our inference" and "not read" meaning. Converting them would change sourcing meaning or protected text, so I did not.
- Semicolons (above band on the meter): most sit between a claim and its source or sourcing qualifier, or inside quoted/citation text. Only the one in part (5) was a plain prose join, and that is the one I split.
- Heading wording, the `## (n) Title` form, the receipt sha256, command line, resolver names, checked_at, post-hoc disclosure, Claude-editor sentence, the assume-the-ruling framing and "the professional duty stays with licensed lawyers": untouched.
- Unchanged claims: none strengthened, weakened, added or dropped. "we" and "my card" / "My supplement" kept.

## (d) Last quiron output lines

Final counted run (run 2 of 2, text unchanged between runs):

```
16/23 features inside the human band (p10-p90 of 167 human texts)
37 pass, 0 fail, 2 tell, 5 need a human read
no new numbers or links; nothing new found
CONVERGED after 2 run(s): 2 consecutive clean passes, judgement items ruled on in both, text unchanged between them.
```

Run 1 ended "CLEAN PASS 1 of 2, ruled." Remaining flags, all ruled on in both runs: A1b and A8 TELL (protected, see (c)); A25, A30, A31, V1, V2 READ (ruled: sections differ in opening move and length; no explanation added; names and locators present in source; first person and inference tags unchanged; two sentence splits and one semicolon-to-period change, no number, name, date or link changed).

Meter caveat: sentence-length CV is 0.78 against the blog band 0.43 to 0.72, and parentheses are still above band. Both are blog-tuned numbers and were not chased for this sourced memo.

Gate: `python3 -m scripts.ars_portable check-memo --memo process/setup-2026-12-10-scenario-3b-persona-input/edited/safety-community/polish/quiron.md --receipt process/setup-2026-12-10-scenario-3b-persona-input/edited/safety-community/receipt-v1.json` (run from /home/micha/dev/ai_ap_outcomes): passed true, exit 0. Receipt intact, pinned skill ARS commit 140a4d60ec04, resolvers 4 answered (need 2), Citations and Methods present, 8 links match receipt.

Skill routing note: the skills-gateway `skill_route` call returned needs_skill false for the brief's wording. The brief directed a direct read of the quiron SKILL.md from the scratchpad copy, not a skill load, so the file was read as the brief's reference material and no skill was invoked.
