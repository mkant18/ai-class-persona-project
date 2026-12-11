# unslop-note: geopolitical-hawks, memo-v2

Brief C-polish. Editor pass only. Persona claims unchanged. Work copy in the scratchpad; the only file written here is `unslop.md`.

## (a) Word count

- memo-v2.md: 794 words (`wc -w`)
- unslop.md: 794 words (`wc -w`), at the limit, not over

## Gate

`python3 -m scripts.ars_portable check-memo --memo process/setup-2026-12-10-scenario-3b-persona-input/edited/geopolitical-hawks/polish/unslop.md --receipt process/setup-2026-12-10-scenario-3b-persona-input/edited/geopolitical-hawks/receipt-v1.json` exit code: 0 (passed: receipt_intact, pinned_skill, resolver_calls, required_sections, citations_match_receipt)

## (b) Patterns fixed (unslop rule ids)

Colon connectors (rule 14):
1. Line (1): "Our inference, no outside source: large firms ..." became "Our inference, with no outside source, is that large firms ..."
2. Line (1): "not loss: who can lawfully hold privileged work" became "not loss; it decides who can lawfully hold privileged work"
3. Line (4): "Our inference: lateral hires move ..." became "Our inference is that lateral hires move ..."
4. Line (5): "Our inference: as conduct guidance it is separate ..." became "Our inference is that, as conduct guidance, it is separate ..."
5. Line (5): "Our inference: reasoning on provider terms ..." became "Our inference is that reasoning on provider terms ..."
6. Line (7): "We add: we favor private stacks ..." became "We also favor private stacks ..."

Over-compressed arrow chain (rules 33, 28):
7. Line (2): "Ruling → third-party cloud AI becomes a privilege risk → firms ban it ... → compute control shapes dependency." became five plain sentences with the same content: "After the ruling, third-party cloud AI becomes a privilege risk. Firms ban it ... Compute control shapes dependency."

Filler and hedging stacks (rules 23, 30, 24):
8. Line (2): "Firms then ban" became "Firms ban"; "Compute control then shapes" became "Compute control shapes"
9. Line (3): "World A assumes cheap checking; but if privileged work ..." became "World A assumes cheap checking. If privileged work ..."
10. Line (3): "the checking toolchain is itself a capacity good" became "... is a capacity good"
11. Line (5): "The court relied in part on" became "The court partly relied on"
12. Line (5): "A narrower real ruling" became "A narrower ruling"
13. Line (5): "and we keep" became "; we keep"
14. Methods: "the editor also read E1, E4, E5 and H1" became "the editor read E1, E4, E5 and H1"
15. Line (5): "a LawSites-hosted copy of the PDF" became "a LawSites-hosted PDF copy"

Judgment calls, flagged for Michael:
- "persists whatever a court does" became "persists whatever courts do". Same generic claim as far as I can tell, but it is a wording change, so please check it.
- Dropping "real" from "A narrower real ruling" and "also" from the Methods resolver line removes emphasis. Both are optional and easy to restore if you want them back, at a cost of 1 word each (the memo is then 796 words, over the 794 limit, so one other word would have to go).
- Methods bold labels ("**Resolver steps:**", "**Disclosure:**") are kept. They name a category and are followed by new detail, so they are not restating tells (rule 16).

## (c) Refused because protected (or left deliberately)

- The em dash in the title line ("Scenario 3b further input — Geopolitical Hawks") is a heading, so it stays. The em dashes inside quoted text (the ABA Opinion 512 quote and the Supplement quote in part (7)) stay because quoted text is protected.
- "Our inference", "not established", "assume-the-ruling frame", "not read or checked" and the other protected phrases are unchanged in wording and meaning. "assume-the-ruling frame" is kept as written.
- Headings, their order, the Citations table, all URLs and status marks, all numbers, dates, card ids and case names, the receipt sha256, command line, resolver names, checked_at, the post-hoc disclosure and the Claude-editor sentence are unchanged.
- "Private stacks", "capacity good", "sovereignty-critical" and similar technical terms are kept. They are the memo's vocabulary, not slop (brief: technical vocabulary is not slop).
- Not changed: "possibly foreign-controlled; not established" and "(not established; no source read)". These hedges carry sourcing meaning.

## (d) quiron

Not applicable.

## Notes on process

- Skill routing: skills-gateway `skill_route` returned unslop (prob 0.86, status ok, not degraded). `skill_load` read /home/micha/.agents/skills/unslop/SKILL.md.
- Output name: the brief said `SKILL.md`; the dispatch said `unslop.md`, so the file is `polish/unslop.md`.
- Nothing else in the folder was modified. No commit made.
