# Polish note: displaced, unslop (from memo-v2.md)

Editor: Claude Haiku 5.5 (brief C, one pass). Input: edited/displaced/memo-v2.md (not modified). Work copy: scratchpad work/displaced-unslop/memo.md. Output: polish/unslop.md.

## (a) Word count

- Before (memo-v2.md, wc -w): 799
- After (polish/unslop.md, wc -w): 798

## (b) Patterns fixed

Rule numbers refer to the unslop SKILL.md.

1. Rule 33 (over-compression, arrows) and rule 14 (colon as connector), part (2). The arrow chain is rewritten as sentences with the same order and content.
   - Before: "Our inference, not a sourced finding: ruling stands → cloud AI unusable on privileged matters → large firms build or contract private instances, ..."
   - After: "Our inference, not a sourced finding. If the ruling stands, cloud AI becomes unusable on privileged matters. Large firms build or contract private instances, ..."
   - The "→ small firms and solos pay ... → juniors ..." arrows become sentence breaks: "Small firms and solos pay a compliance premium or drop AI on client work. Juniors in private enclaves supervise machine output, and others return to manual drafting."
2. Rule 14 (colon used as connector), part (5). The closing statement is rewritten to keep its protected phrase.
   - Before: "A ruling that a lawyer's third-party AI use waives privilege: not established."
   - After: "Whether a lawyer's third-party AI use waives privilege is not established."
3. Rule 28 and grammar, part (7). An elliptical clause is made a full verb phrase.
   - Before: "...and checking cost split by confidentiality class;"
   - After: "...and split checking cost by confidentiality class;"

Parts (1), (3), (4), (6), the Methods prose and the Citations table were read and judged plain under the overshoot rule. They are unchanged.

## (c) Refused or flagged

- Part (2), dangling clause, NOT fixed. The clause "while well-capitalised AI-native firms (...)" has no verb of its own, and the arrow it replaced attached it to "small firms and solos pay". Any grammatical repair must choose a verb or a link to the next step, which changes meaning. I kept the v1 wording. For Michael or the persona to decide.
- Part (2), in the parenthetical, the quoted TechCrunch phrase is protected. Unchanged.
- Protected items kept verbatim: all URLs and the Citations table (7 rows, all status marks); the receipt sha256 and checked_at (in the Methods paragraph, unchanged); the resolver names; the post-hoc disclosure; the Claude-editor sentence; the phrases "not established" (every occurrence), "our inference" and the "Skipped:" quote in part (7); all quoted text; the case names; the headings and their order; the assume-the-ruling framing; "the professional duty stays with licensed lawyers" (in the preamble, untouched).
- Preamble (before part 1) was not in the brief's editable scope and is unchanged, including the em dash in the heading.
- Em dash in part (7) is inside the quoted "Skipped:" text. Protected, unchanged.

## Gate

`python3 -m scripts.ars_portable check-memo --memo process/setup-2026-12-10-scenario-3b-persona-input/edited/displaced/polish/unslop.md --receipt process/setup-2026-12-10-scenario-3b-persona-input/edited/displaced/receipt-v1.json`

Exit code: 0 (receipt_intact, pinned_skill, resolver_calls, required_sections, citations_match_receipt all ok).

## Pattern count

Three patterns fixed in three places (arrow chains, mid-sentence colons, one elliptical clause). Not committed.
