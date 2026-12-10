# Polish note: geopolitical-hawks, skill quiron (Brief C)

Source: edited/geopolitical-hawks/memo-v2.md (not modified). Candidate: polish/quiron.md. Working copy and quiron sidecar kept in the scratchpad, not in the repo.

## (a) Word count

- Before (memo-v2.md, `wc -w`): 794
- After (polish/quiron.md, `wc -w`): 794 (at the v2 count, not over it)

## (b) Patterns fixed

1. Arrow chain in part (2) (quiron: arrow-chain wording; brief rule). Same claims, written as sentences.
   - Before: "Ruling → third-party cloud AI becomes a privilege risk → firms ban it for privileged work or move to private stacks → firms without capacity buy access ... or exit sensitive work → compute control shapes dependency."
   - After: "The ruling makes third-party cloud AI a privilege risk. Firms then ban it for privileged work or move to private stacks. Firms without capacity buy access ... or exit sensitive work. Compute control then shapes dependency."
2. "X rather than Y" in part (4) (quiron pattern 1).
   - Before: "lateral hires move practicing lawyers rather than adding new ones"
   - After: "lateral hires move practicing lawyers and do not add new ones"

No other edits. Most sentences were already plain and were left alone.

## (c) Refused because protected or kept on purpose

- "rather than at counsel's direction" in part (5): a real contrast with a belief the reader may hold; kept (pattern 1 allows this).
- Dramatic fragment flag (A2b), "3 verbless fragments ... '503 (S.D.N.Y.": these are the case citation (No. 25 Cr. 503, S.D.N.Y. filed 17 Feb 2026). Case names and numbers are protected.
- Triad flag (A6a), "E4, E5 and H1": citation IDs and a source list, not a forced triad. Not changed.
- Em dash flag (A8): only the dash in the H1 title line ("Scenario 3b further input — Geopolitical Hawks"). Headings are protected. The dash in the quoted ABA sentence is inside quotation marks, also protected.
- Sentences with "not established", "no source read", "Our inference", "The professional duty stays with licensed lawyers", the assume-the-ruling framing, the Citations table, quotations, and the Methods receipt, resolver, disclosure and editor sentences: left exactly as in v2.
- Aimeter band items not chased, per the brief: plain words below band, parentheses above band (the parentheses carry source IDs and "not established" qualifiers), semicolons above band, long words and MATTR slightly above band. Changing these would have altered sourcing wording.

## (d) Last tool output lines (quiron)

- aimeter: `16/23 features inside the human band (p10-p90 of 167 human texts)`
- audit --brief: `35 pass, 0 fail, 3 tell, 6 need a human read` (remaining TELL: A1b the one "rather than" in part 5, A2b the case citation fragments, A8 the title dash; READ items ruled as above)
- check.sh --source memo-v2.md, round 1: `CLEAN PASS 1 of 2, ruled.` Round 2 after a re-read: `CONVERGED after 2 run(s): 2 consecutive clean passes, judgement items ruled on in both, text unchanged between them.` The second run is on unchanged text, so the re-read between runs is the only fresh reading.
- source comparison: `no new numbers or links; nothing new found`

## Gate

`python3 -m scripts.ars_portable check-memo --memo process/setup-2026-12-10-scenario-3b-persona-input/edited/geopolitical-hawks/polish/quiron.md --receipt process/setup-2026-12-10-scenario-3b-persona-input/edited/geopolitical-hawks/receipt-v1.json; echo "exit $?"` run from /home/micha/dev/ai_ap_outcomes: `passed: true` (receipt_intact, pinned_skill ARS commit 140a4d60ec04, resolver_calls 4 of 2 needed, required_sections, citations_match_receipt 6 links). **exit 0**

Not committed. No other files edited.
