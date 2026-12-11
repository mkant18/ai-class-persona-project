# Polish note: safety-community, humanizer (brief C)

Editor pass, 10 Dec 2026. Input: edited/safety-community/memo-v2.md (not modified). Work copy in scratch only. Candidate: polish/humanizer.md. Edited and reviewed by a Claude Haiku editor, not the persona. Only the arrow chain in part (2) was changed; the rest of the memo was left as written because it was already plain.

## (a) Word count

- Before (memo-v2.md, wc -w): 788
- After (polish/humanizer.md, wc -w): 785

## (b) Patterns fixed

1. Arrow chain (part 2). The seven-link chain written with "→" was rewritten as plain sentences, with the same links in the same order. "The ruling lands → privileged work ..." became "The ruling lands, so privileged work ...". The causal wording ("so", "and") is the same as the arrows; no link was added, removed or made conditional. The assumed-ruling framing in part (2) is unchanged.
   - Before: "... → smaller firms must choose → a two-tier capability gap opens along privilege lines → private-model vendors gain ..."
   - After: "... Large firms build or buy private routes, and smaller firms must choose. A two-tier capability gap opens along privilege lines, and private-model vendors gain ..."

Checked and left alone:
- Em dashes. The only two are in the title (outside parts 1 to 7 and Methods) and inside a quotation in part (7), which is protected.
- Hedges. "in principle", "may", "not established" and "our inference" carry sourcing meaning and were kept.
- Rule of three, signposting, filler and copula avoidance. None found in parts 1 to 7 or the Methods prose that needed a change.
- Part (6) signpost fragment. It reads as a list of signposts, and adding a verb would add content, so it was kept.

## (c) Refused as protected

- Nothing in the arrow chain was changed in substance. The part (7) quotation of the same chain, with arrows, is inside quotation marks and was not touched, so the two passages now differ in typography only.
- Not changed: the title, all headings and their order, the Citations table, the receipt sha256, the Methods command line and resolver names, checked_at, the post-hoc disclosure, the Claude-editor sentence, the "assume the ruling" framing, "the professional duty stays with licensed lawyers", "not established", "our inference", "designed commitment" and "not read or checked".

## (d) Quiron

Not applicable (humanizer skill).

## Gate

`python3 -m scripts.ars_portable check-memo --memo process/setup-2026-12-10-scenario-3b-persona-input/edited/safety-community/polish/humanizer.md --receipt process/setup-2026-12-10-scenario-3b-persona-input/edited/safety-community/receipt-v1.json`; exit 0. All five checks passed (receipt intact, pinned skill at ARS commit 140a4d60ec04, resolver calls, required sections, citations match receipt: 8 links, no problems).

## Process notes

- Inputs read: memo-v2.md, sourcing-note.md (permitted context), the humanizer SKILL.md. No other persona folder, original, or synthesis or review folder was read.
- sourcing-note.md, in its final section, records that an earlier editor ran a shell read of edited/builders/sourcing-note.md, another persona's output that the brief forbids. This editor did not read that file or use anything from it.
- Not committed. No other file was edited.
