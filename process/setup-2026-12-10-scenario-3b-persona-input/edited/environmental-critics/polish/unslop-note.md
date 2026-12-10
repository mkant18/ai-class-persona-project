# unslop note: environmental-critics, memo-v2 to unslop.md

Editor: Haiku (brief C-polish). Skill: unslop (/home/micha/.agents/skills/unslop/SKILL.md). Working copy: scratchpad work/environmental-critics-unslop/memo.md. Input memo-v2.md not modified. No quiron run, so no aimeter/audit/check output.

## (a) Word count

- Before (memo-v2.md, wc -w): 798
- After (polish/unslop.md, wc -w): 797

## (b) Patterns fixed

Rule numbers refer to unslop's list.

1. Rule 13, em dashes (preamble). Before: "We assume the ruling happens — courts hold third-party AI use waives privilege or work product — and say nothing about whether it will." After: "We assume the ruling happens. Courts hold third-party AI use waives privilege or work product. We say nothing about whether it will."
2. Rule 14, colon as mid-sentence connector (section 1). Before: "Lawyers still do the work and owe the checks: E1's duties do not depend on privilege doctrine (E1 does not discuss waiver)." After: "Lawyers still do the work and owe checks. E1's duties do not depend on privilege doctrine. It does not discuss waiver."
3. Rule 33, arrow chain turned into prose (section 2). Before: "waiver ruling → vendors offer reserved deployments (courts' acceptance: not established) → capital-rich firms buy private inference, others cannot → protected use tiers → capacity sited by cost, not consent → unit footprints rise." After: "Unsourced inference: a waiver ruling makes vendors offer reserved deployments. Courts' acceptance is not established. Capital-rich firms buy private inference, others cannot, and protected use tiers form. Capacity is sited by cost, not consent; unit footprints rise."
4. Rule 14, colon before a restatement (section 2). Before: "not tested by L1, which compares model types; private versus shared: not established." After: "L1 does not test it. It compares model types. Private versus shared is not established."
5. Rule 14, colon as connector (section 3). Before: "...the ruling may only redistribute who can afford protected use; which dominates: not established." After: "The ruling may only redistribute who can afford protected use. Which dominates is not established."
6. Rule 28, dense sentence split (section 5). Before: "In the pages we read (1, 6–8, 11–12) it does not address reserved or enterprise deployments; whether they would fare differently: not established." After: "The pages we read (1, 6–8, 11–12) do not address reserved or enterprise deployments. Whether they would fare differently is not established."
7. Rule 14, colon label and filler (section 5). Before: "Privilege doctrine specific to third-party AI hosting: not established through the resolver route." After: "Privilege doctrine for third-party AI hosting is not established through the resolver route."
8. Rule 14 and 29, colon before a demand (section 7). Before: "And a demand: passes 1 and 2 skipped 3b because it..." After: the demand label was dropped and the sentence restated as "Passes 1 and 2 skipped 3b because it..." (see (c) for the deleted sentence).
9. Rule 30 or 31, plain word (section 4). Before: "firms of 250 or fewer lawyers saw the largest gains (nearly 44%)." After: "firms of 250 or fewer lawyers gained most (nearly 44%)."
10. Rule 14, colon before a finding (section 4). Before: "AI-caused training effects: not established." After: "AI-caused training effects are not established."
11. Rule 28, colon-led sentence (section 7). Before: "We add a test, from my pass 1 and 2 'smallest adequate system' commitment: a ruling-driven build-out..." After: "We add a test from my pass 1 and 2 'smallest adequate system' commitment. A ruling-driven build-out..."

Editing note: one sentence was removed from section 7 ("We also make a demand."). It is a framing label, not a claim, and the claim it introduced (consent extends to model siting) is kept. Flagging it so the coordinator can restore it if the persona's stance label matters.

## (c) Wanted to change but refused (protected or outside the brief)

- Title line (H1): still contains the em dash. Headings are protected by the brief.
- Quoted text is unchanged, including the colon inside the quote "whether vendors offer ... that courts accept: not established." and the comma inside "touches data locality, which my card cares about,".
- The phrases "not established", "our inference", "designed commitments", "not read or checked" and the assume-the-ruling framing are kept. "designed commitments" is kept in the plural.
- "E4 (NALP, 26 January 2026):" and "E5 (NALP Bulletin+, May 2026):" keep their colons because they introduce a list of figures, which the skill allows.
- "I am wrong if..." (section 6) and "My supplement..." (section 7) keep their first-person singular. The brief asks for "we" only where the memo uses it. Changing the voice would alter the persona's text.
- "Capacity is sited by cost, not consent" (passive, section 2) is left passive. The actor is not named in the source text.
- Citations table, Methods paragraph, receipt sha256, command line, resolver names, checked_at, post-hoc disclosure and the Claude-editor sentence are unchanged.
- Parentheses in citations and page references (for example "(opinion p. 6)") are kept. They carry sourcing meaning, and the rule targets dashes.

## Gate

`python3 -m scripts.ars_portable check-memo --memo process/setup-2026-12-10-scenario-3b-persona-input/edited/environmental-critics/polish/unslop.md --receipt process/setup-2026-12-10-scenario-3b-persona-input/edited/environmental-critics/receipt-v1.json` exited 0 (passed: receipt_intact, pinned_skill, resolver_calls, required_sections, citations_match_receipt).
