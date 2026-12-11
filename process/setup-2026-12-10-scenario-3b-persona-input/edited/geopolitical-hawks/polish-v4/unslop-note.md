# Polish note — geopolitical-hawks, unslop (Brief C v4)

Skill: unslop (`/home/micha/.agents/skills/unslop/SKILL.md`). Input: `memo-v4-base.md` (unmodified). Candidate: `polish-v4/unslop.md`. Editor role; wording only. Two passes (edit, then verify: diff, pattern rescan, gate).

## (a) wc -w before and after (record only)

- Before: 1493 (`memo-v4-base.md`)
- After: 1488 (`polish-v4/unslop.md`)

The 5-word drop is mechanical: the seven spaced em dashes each counted as a word under `wc -w`, and two connective words ("namely", "and") were added. No content removed.

## (b) Changes (before -> after, with pattern name)

All four changes are unslop rule 13 (em dash overuse: avoid em dashes entirely; use periods or commas). No other unslop pattern had a hit in parts (1) to (7) that was not protected (see (c)).

1. Part (1) — rule 13, dash pair -> period.
   Before: "the ruling does not shift loss to new third parties — firm, cover and client still bear it — but it shifts capacity:"
   After: "the ruling does not shift loss to new third parties. Firm, cover and client still bear it, but it shifts capacity:"
   The dash-bracketed clause becomes its own sentence; the "Our inference:" framing and the claims it covers are unchanged.

2. Part (2) — rule 13, dash pair -> comma apposition, plus one connective word.
   Before: "buy access from the few vendors supplying private stacks — hyperscale clouds, possibly including foreign-controlled providers (not established) — or exit sensitive work"
   After: "buy access from the few vendors supplying private stacks, namely hyperscale clouds, possibly including foreign-controlled providers (not established), or exit sensitive work"
   "namely" replaces the identification work the dashes carried, so "or exit sensitive work" cannot be misread as a third vendor option. The part (2) arrows (→) and step order are untouched; "(not established)" untouched.

3. Part (3) — rule 13, dash pair -> comma apposition, plus one connective word.
   Before: "The map's two axes — check cost, loss location — cannot represent this shock."
   After: "The map's two axes, check cost and loss location, cannot represent this shock."
   "and" added so the two-item apposition reads without the dashes; the two axes are unchanged.

4. Part (6) — rule 13, dash -> period.
   Before: "or if private stacks commoditize so small firms obtain them on equal terms — then no dependency node forms."
   After: "or if private stacks commoditize so small firms obtain them on equal terms. Then no dependency node forms."
   The result clause stands as its own sentence; the wrongness test is unchanged.

## (c) Changes wanted but refused because protected

- Title heading "# Scenario 3b further input — Geopolitical Hawks": em dash left in place; headings, their wording and order are protected (rule 13 would otherwise apply; the heading is already sentence case per rule 17).
- Part (5): em dashes inside the E1 quotation ("a GAI tool's output—without an appropriate degree of independent verification or review of its output—could violate..."): any text inside quotation marks is protected.
- Part (7): em dashes inside the two quoted supplement lines ("The ruling itself — that using a third-party AI waives privilege or work product — is not established..."; "capacity policy — privilege protection becomes an industrial-policy question"): protected quoted text.
- Methods, Gaps row: "who can host private stacks — all 'not established'": anything in the Methods section is protected.

Considered and left alone (not protected, but no overshoot warranted):

- Rule 10 (rule of three): the part (2) lists "hardware, engineering, expertise", "compute, models and expertise", and the three "Who pays" clauses are substantive enumerations, not forced triads; dropping an item would drop a claim.
- Rule 29 (passive voice): "were not protected by attorney-client privilege or work product" (part 5) is cited-holding phrasing and the agent is named in the phrase ("by attorney-client privilege or work product"); rule 29 allows passive when the actor is stated or does not matter. The rest of parts (1) to (7) is active.
- Rule 24 (excessive hedging): every hedge in scope ("possibly including", "may treat", "may change", "not established") carries sourcing meaning, which the brief protects.
- Rule 33 (over-compression): the part (2) arrows (→) would be spelled out under this rule, but the brief protects the arrows and step order; domain abbreviations (2L, GAI, NALP, solos, S.D.N.Y., ECF, RECAP, OCR) are source- or audience-specific terms, and expanding them would add wording and drift from source terminology.
- Rule 14 (colons): every colon in parts (1) to (7) ("Our inference:", "a capacity good:", "Incentives:", "Who pays:", "Signpost by 2030:", the part (5) and (7) introduction colons) introduces a list, quotation or content, which rule 14 allows; no mid-sentence connector colons found.
- Rules 3, 5, 7, 8, 9, 11, 12, 15, 16, 18, 19, 20, 22, 23, 25, 26, 27, 30, 31, 32: scanned, no hit in parts (1) to (7). The only vocabulary-list match in the file ("harness") is in Methods and is literal (the test harness), not metaphorical. No curly quotes, en dashes, or hyphen-as-dash substitutes exist in the file, so rules 13's substitutes and 19 need no action.
- The dense one-sentence causal chain in part (2) (rule 28) was left intact because its arrows and step order are protected.

## (d) Gate exit code

Command (Brief C v4, run against the final candidate):

    cd /home/micha/dev/ai_ap_outcomes && python3 -m scripts.ars_portable check-memo --memo process/setup-2026-12-10-scenario-3b-persona-input/edited/geopolitical-hawks/polish-v4/unslop.md --receipt process/setup-2026-12-10-scenario-3b-persona-input/edited/geopolitical-hawks/receipt-v4.json; echo "exit $?"

Result: `exit 0` (`passed: true`; all five checks ok: receipt_intact, pinned_skill, resolver_calls, required_sections, citations_match_receipt with 6 links and no problems). The same gate also passed on the scratch copy before the final write. No change had to be undone.
