# Humanizer polish note — Displaced, memo-v4-base

Editor pass applying the humanizer skill (v2.5.1) to the prose of parts (1)–(7). Wording only; no claims, numbers, quotes, headings, arrows or protected phrases touched. One edit pass, one clean verification pass (diff vs base shows exactly the four changes below); gate run on the final file.

## (a) Word counts (record only)

- Before (`memo-v4-base.md`): 1985 words (`wc -w`)
- After (`polish-v4/humanizer.md`): 1980 words

## (b) Changes

All four are the skill's pattern 14 (em dash overuse), rewritten to the punctuation the sentence actually needs. No claim, list content or wording inside the memo changed.

1. Part (1): "failure loss stays with the parties — firm, ordinary malpractice cover, or client." -> "failure loss stays with the parties: firm, ordinary malpractice cover, or client." (em dash -> colon introducing an enumeration)
2. Part (2), closing sentence: "workers twice over — slower formation, weaker bargaining power." -> "workers twice over: slower formation, weaker bargaining power." (em dash -> colon introducing an elaboration)
3. Part (3): "Checking cost stops being one variable — it splits by confidentiality class," -> "Checking cost stops being one variable: it splits by confidentiality class," (em dash -> colon joining two independent clauses)
4. Part (3): "transition cost lands on those least able to pay — small firms, solos, junior drafters — while capitalized buyers of compliance capture the gain." -> "transition cost lands on those least able to pay (small firms, solos, junior drafters), while capitalized buyers of compliance capture the gain." (paired em dashes -> parentheses for the parenthetical list)

Scans that found nothing to change: AI-vocabulary words (pattern 7), copula avoidance (8), negative parallelisms (9), false ranges (12), filler (23), hedging stacks (24), signposting (28), fragmented headers (29). Vocabulary, rhythm and connective prose in this memo are already plain; the brief's "do not overshoot" rule applied.

## (c) Wanted but refused (protected)

- Em dashes inside quotation marks: the ABA 512 competence quote in part (5) ("output—without an appropriate degree…—could violate"), and the pass-2 quote in part (7) ("Skipped: **3b** — the privilege split…"). Text inside quotation marks is protected.
- The em dash in the title heading (headings protected).
- The three-item lists "small firms, solos, junior drafters" and "firm, ordinary malpractice cover, or client" read as rule-of-three candidates (pattern 10), but they are the persona's own enumerations, so the claims were left intact.
- "The chain below is our inference from the premise, not a sourced finding." and every "our inference" / "not established" occurrence carry sourcing meaning and were left alone; passive/premise phrasings in the intro ("is taken as premise", "is assumed here") are protected framing.
- The skill's "add soul / opinions / first-person flourish" guidance was not applied: the brief forbids adding opinions and requires not strengthening or altering claims.

## (d) Gate exit code

Command: `python3 -m scripts.ars_portable check-memo --memo process/setup-2026-12-10-scenario-3b-persona-input/edited/displaced/polish-v4/humanizer.md --receipt process/setup-2026-12-10-scenario-3b-persona-input/edited/displaced/receipt-v4.json`

Result: passed (receipt_intact, pinned_skill 140a4d60ec04, resolver_calls arxiv/crossref/openalex, required_sections, citations_match_receipt 7 links / no problems).

Exit code: 0. No change needed undoing.
