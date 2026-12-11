# humanizer polish note: humanists, memo-v2 (persona: humanists; skill: humanizer v2.5.1)

Input: edited/humanists/memo-v2.md (read only, unchanged). Work copy: scratch work/humanists-humanizer/memo.md. Output: edited/humanists/polish/humanizer.md.

## (a) Word count
- Before (memo-v2.md, wc -w): 799
- After (polish/humanizer.md, wc -w): 797

## (b) Patterns fixed
1. Arrow chain (brief-permitted arrow-chain wording), part (2). Before: "Ruling → firms choose between waiver and infrastructure → large firms fund private or local deployments (...) → small firms and solos cannot → they either use third-party AI ... → tooling capability splits along firm resources." After: "The ruling leaves firms to choose between waiver and infrastructure. Large firms fund private or local deployments (...). Small firms and solos cannot, so they either use third-party AI with waived privilege or forgo assistance. Tooling capability splits along firm resources." The parenthetical, the sequence and every claim are kept.
2. Em dash overuse (humanizer pattern 14), part (7). Before: "the sharpest humanist risk is duplicated conditions of practice — juniors at firms ..." After: "...practice: juniors at firms ..."

Nothing else changed. I looked for AI vocabulary words, filler, rule-of-three and hedging stacks and found no further tells that were not sourcing hedges. I left the rest alone, following the skill's warning against over-polishing.

## (c) Considered but refused (protected or sourcing meaning)
- "Assume the ruling happens; I do not say whether it will." (assume-the-ruling framing, protected).
- "(whether firm capital or client fees bear the transition cost is not established)" and "not established" phrases in parts (2), (4), (5) and (7) (protected phrases and sourcing hedges).
- Fragmentary signpost and scope sentences in parts (5) and (6), such as "Other privilege or work-product rules ... not established on the evidence sheet." They are fragments, but they carry the sourcing limit, so I kept them.
- "Training diverges." (part 4) is short and plain, so I left it.
- Citations table, URLs, quoted text, numbers, dates, case name, E/R card IDs, receipt sha256, command line, resolver names, checked_at, post-hoc disclosure, Claude-editor sentence and "professional duty stays with licensed lawyers": all untouched.

## (d) Gate
`python3 -m scripts.ars_portable check-memo --memo process/setup-2026-12-10-scenario-3b-persona-input/edited/humanists/polish/humanizer.md --receipt process/setup-2026-12-10-scenario-3b-persona-input/edited/humanists/receipt-v1.json; echo "exit $?"`
Result: exit 0 (receipt_intact, pinned_skill ARS commit 140a4d60ec04, resolver_calls: arxiv, crossref, openalex, required_sections, citations_match_receipt: 5 links, no problems).
Extra check: the set of http(s) URLs in humanizer.md is identical to memo-v2.md.

Not committed. No other files edited.
