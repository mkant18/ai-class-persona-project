# Unslop polish note — power-critics memo (v4)

## (a) Word counts (`wc -w`)
- Before (memo-v4-base.md): 1430
- After (polish-v4/unslop.md): 1424

## (b) Changes (before -> after, with pattern name)

1. "so checking stays lawyer review — now on privilege-safe infrastructure" -> "so checking stays lawyer review, now on privilege-safe infrastructure" — Rule 13 (em dash overuse): replaced with a comma.
2. "The map's axes — cost of checking, location of loss — have no infrastructure-access axis" -> "The map's axes, cost of checking and location of loss, have no infrastructure-access axis" — Rule 13 (em dash overuse): appositive dashes replaced with commas.
3. "beyond Heppner (a district-court ruling on a defendant's own use of a public AI platform) — or a safe-harbor rule" -> "...public AI platform), or a safe-harbor rule" — Rule 13 (em dash overuse): dash replaced with a comma.
4. "access logs, retention and subpoena exposure would be shaped at least in part by negotiated contract rather than by a settled rule (not established)" -> "negotiated contract rather than a settled rule would shape access logs, retention and subpoena exposure at least in part (not established)" — Rule 29 (passive voice): the actor (negotiated contract) is named in the sentence, so the passive was converted to active. The "not established" phrase and its covered claim are unchanged.
5. "That verification needs depend on task and jurisdiction is our inference from this variation, not the paper's finding." -> "Our inference from this variation, not the paper's finding, is that verification needs depend on task and jurisdiction." — Rule 28 (dense sentence): reordered so the reader need not backtrack over the verbless subject. Meaning and the "our inference / not the paper's finding" attribution are unchanged.
6. "The hosting contract is a power center: custodianship of privileged data under negotiated, non-public terms is a domination the map never counts, whatever world the loss lands in." -> "The hosting contract is a power center. Custodianship of privileged data under negotiated, non-public terms is a domination the map never counts, whatever world the loss lands in." — Rule 14 (colon as mid-sentence connector): split into two sentences; the persona's claim wording is unchanged.

No other pattern matches were found in parts (1)–(7): no AI vocabulary (rule 7), no "not just X but Y" (rule 9), no forced rule of three (rule 10), no superficial -ing phrases (rule 3), no vague attributions (rule 5), no abstract metaphor nouns needing replacement (rule 26 — "power center", "custodian", "domination" are the persona's own claims, not filler metaphors), no curly quotes (rule 19), no chatbot or filler phrases (rules 20, 22, 23). Remaining colons (e.g. "Signpost:", "Wrong-us evidence:", "Privilege rulings on third-party AI use:") are topic labels followed by new detail, which rule 14/16 allow, so they were left alone.

## (c) Changes wanted but refused because protected

- The em dash in the H1 title ("# Power Critics — Branch 3b further-input memo ...") would be fixed under rule 13, but headings and their wording are protected. Left unchanged.
- Passive constructions elsewhere (e.g. "were not protected by attorney-client privilege", "is not in the TechCrunch article") name no relevant actor or sit inside quoted/sourced statements, so rule 29 does not apply.

## (d) Gate

Command: `cd /home/micha/dev/ai_ap_outcomes && python3 -m scripts.ars_portable check-memo --memo process/setup-2026-12-10-scenario-3b-persona-input/edited/power-critics/polish-v4/unslop.md --receipt process/setup-2026-12-10-scenario-3b-persona-input/edited/power-critics/receipt-v4.json; echo "exit $?"`

Result: all checks passed (receipt_intact, pinned_skill, resolver_calls, required_sections, citations_match_receipt). Exit code: 0. No change needed undoing.
