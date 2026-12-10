# Fidelity note: displaced, merge v2 → v3 (brief D)

Editor: Claude Opus (editor-in-chief, not the persona), 10 Dec 2026, on Michael's instruction. Base: memo-v2.md (799 words). Output: memo-v3.md (795 words). Original checked for meaning only: displaced/memo.md (not modified). Nothing committed.

## (a) Per-candidate decisions

### quiron (2 changes)
1. Part (2): "private instances, while well-capitalised AI-native firms (...)" → "private instances; well-capitalised AI-native firms (...)". REJECTED. The semicolon does not supply a predicate; the AI-native firms clause is still verbless. Fixed differently, see (b)1.
2. Part (5): "secondary summaries; neither involved" → "secondary summaries. Neither involved". ACCEPTED. Same meaning, plainer rhythm; no hedge or source status touched.

### humanizer (1 change)
1. Part (1): "Checking cost stays task-dependent" → "Checking cost is task-dependent". REJECTED. "stays" says the ruling leaves checking cost unchanged; "is" drops that comparison to the pre-ruling map. Small meaning shift; the repetition of "stays" is not a real tell.

### unslop (3 changes)
1. Part (2): arrow chain rewritten as separate sentences ("If the ruling stands, cloud AI becomes unusable... Large firms build... Small firms... Juniors..."). REJECTED. Brief D step 2: separate sentences hide that each step follows from the last, and "If the ruling stands" recasts the premise. Arrows kept.
2. Part (5): "A ruling that a lawyer's third-party AI use waives privilege: not established." → "Whether a lawyer's third-party AI use waives privilege is not established." REJECTED. The v2 sentence says no such ruling exists in the record; the candidate says the legal question is unsettled. Different scope for the protected phrase "not established".
3. Part (7): "and checking cost split by confidentiality class" → "and split checking cost by confidentiality class". ACCEPTED. Repairs an elliptical clause; same meaning (the persona's added split, also stated in part 3).

Totals accepted: quiron 1, humanizer 0, unslop 1.

## (b) My own changes (cold read and disclosures)

1. Part (2) dangling clause (known issue, inherited from v1). The original memo reads "while well-capitalised AI-native firms, launched under current rules (TechCrunch, Citations), amortise fixed costs across matters →". v1 moved the verb "amortise fixed costs" into the parenthetical as "our inference" and dropped "launched under current rules" (TechCrunch says nothing about rules). v3 restores the original verb as predicate and keeps the label attached:
   - v2: "while well-capitalised AI-native firms (our inference: capital amortises fixed costs; TechCrunch calls Crosby, ...)"
   - v3: "while well-capitalised AI-native firms amortise fixed costs (our inference; TechCrunch calls Crosby, ...)"
   No new causal claim or verb: "amortise fixed costs" is the persona's own predicate from the original and was already in v2 under "our inference". "launched under current rules" stays out (v1 sourcing decision). See (d).
2. Preamble: merged two overlapping framing sentences to make room for the Methods disclosure. "Branch 3b is taken as premise: courts hold ... The ruling is assumed here, not predicted; part 5 states ..." → "Branch 3b is assumed, not predicted: courts hold ... Part 5 states ...". The assume-the-ruling frame and "not predicted" are kept. See (d).
3. Methods, editor disclosure: replaced the Sonnet-only sentence with all passes: "On Michael's instruction, 10 Dec 2026: Claude Sonnet editors (sourcing audit, structure/trim), Claude Haiku editors (quiron, humanizer, unslop polish candidates), a Claude Opus editor (merge); persona argument unchanged." (28 words). deslop is not named in the memo to save words; it is code-only, was not applicable and was not run.
4. Methods, hand-done disclosure: v2 had kept it; shortened only: "The pinned skill's Claude Code agents, hooks and tools were not available; I did the steps by hand, a recorded protocol deviation." → "The skill's Claude Code agents, hooks and tools were unavailable; steps done by hand (recorded deviation)." The preceding sentence still names the pinned commit 140a4d6.

No other tells judged clear enough to change. Parts (3), (4), (6), the Citations table and the rest of (5) and (7) are byte-identical to v2.

## (c) Checker, gate, word count

- `tokcheck_b.py memo-v2.md memo-v3.md receipt-v1.json`: HARD CHECKS PASS (exit 0). No URLs dropped or added; no quoted strings lost; no numeric tokens lost; no ids lost; counts unchanged for "not established" 4/4, "our inference" 3/3, "verified" 9/9, Heppner 4/4; headings 1-7, Citations, Methods in order; no Citations-row difference reported. First run failed "lost editor sentence" (the check looks for the literal "Claude Sonnet editor"); fixed by rewording, then passed.
  - "MUST receipt sha A=False B=False": the checker hashes the receipt file; the memo carries the receipt's internal sha256 (eb94cab9...), unchanged from v2. Not a loss; gate confirms receipt_intact.
  - "MUST assume ruling A=False B=False": this memo never used the literal phrase "assume the privilege ruling"; the frame is "Branch 3b is assumed, not predicted". Not a loss.
  - "memo urls not in receipt: doi.org/10.1093/jla/laae003": same in v2; the gate's citations_match_receipt check passes (7 links, no problems), so the receipt matches the DOI in its own form. Informational only.
- Gate: `python3 -m scripts.ars_portable check-memo --memo E/memo-v3.md --receipt E/receipt-v1.json` → passed, exit 0 (gate-v3.txt).
- Word count: `wc -w memo-v3.md` = 795 (limit 800; target 790 missed by 5 without touching protected text).
- Banned words (probability, likelihood, odds, vote, voting, rank, ranking, percent chance): no hits in v3. No probability, ranking or voting language added.

## (d) Meaning or hedge strength that moved, even slightly

1. Part (2). Before: "well-capitalised AI-native firms (our inference: capital amortises fixed costs; ...)". After: "well-capitalised AI-native firms amortise fixed costs (our inference; ...)". The subject of "amortise" moves from "capital" to the firms, matching the original memo. The clause now reads as a step in the chain, as in the original; the whole chain stays under "Our inference, not a sourced finding". Hedge unchanged.
2. Preamble. Before: "Branch 3b is taken as premise: ... The ruling is assumed here, not predicted;". After: "Branch 3b is assumed, not predicted: ...". Same frame; "here" dropped.
3. Part (7). Before: "and checking cost split by confidentiality class". After: "and split checking cost by confidentiality class". Grammar only.

## (e) Michael must decide

1. Confirm the part (2) predicate. v3 uses the original memo's own verb ("amortise fixed costs"). If Michael wants the clause linked differently (for example, that AI-native firms also avoid the cloud problem), that is a new claim and needs a new version.
2. Spelling: British "capitalised" and "amortise" are the only spelling-variant words outside quotations ("unauthorized" sits inside a quoted ABA rule). Not mixed; left as is. Decide whether the final paper standardises to U.S. spelling.
3. deslop is not named in the memo's Methods (it was not applicable and not run); add it if Michael wants every tool considered to be listed.
