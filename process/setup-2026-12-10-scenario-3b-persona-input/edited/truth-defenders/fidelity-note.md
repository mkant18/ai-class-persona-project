# Fidelity note: truth-defenders, merge (Brief D)

Editor: Claude Opus editor (editor-in-chief, not the persona), 10 Dec 2026, on Michael's instruction. Base: memo-v2.md (799 words). Output: memo-v3.md (800 words). Original memo.md read only to check meaning; not modified. No other persona folder read.

## (a) Per-candidate decisions

### quiron (3 changes; 0 accepted)
1. "The documents were seized under a warrant" -> "A warrant seized the documents": REJECTED. A warrant does not seize; officers seize under one. Small accuracy loss on a sourced case fact.
2. "a decision that preserves contestability" -> "keeps contestability": REJECTED. "preserves" is the persona's own word in the original (part 6) and the legal idiom; not a real tell here.
3. "privilege-preserving move" -> "privilege-keeping move": REJECTED. Same reason; "privilege-keeping" is non-idiomatic.

### humanizer (2 changes; 1 accepted)
1. Part (2) arrows -> sentences ("leads ... to", "so", "then", ". Contestability ..."): REJECTED. Brief point 2: arrows mark a causal chain; splitting into separate sentences loses that each step follows the last.
2. Part (6) em-dash pair -> parentheses: ACCEPTED. Removes an em-dash tell; same content and scope.

### unslop (5 changes; 1 accepted, 1 accepted then reverted, 3 rejected)
1. Part (2) arrows -> sentences: REJECTED (brief point 2, as above).
2. "Our reading:" -> "On our reading,": first accepted, then REVERTED for length; the colon label matches the memo's own style ("What shows me wrong:", "New here:"). No meaning change either way.
3. "not a legal term; no source read, our inference is that ..." -> three sentences: ACCEPTED (modified: later shortened "Our inference is that" to "Our inference:"). Fixes a comma splice that blurred which clause the read limit covered; "no source read" and "our inference" stay attached to the surveillance point.
4. "(MR16, verified, archived copy):" -> "copy)." : REJECTED. Leaves "1.6(a) bars ..." as a sentence beginning with a numeral after a fragment; colon was clearer.
5. Part (6) "What shows me wrong:" -> "is ... with ...": REJECTED in favour of humanizer's parentheses (plainer, fewer words); colon kept.

## (b) Own cold-read and disclosure changes
- Methods: replaced "Sourcing and claim audit by a Claude Sonnet editor, 10 Dec 2026, on Michael's instruction." with one line naming every pass: "Editing (10 Dec 2026, Michael's instruction): sourcing audit, structure/trim by Claude Sonnet editors; polish candidates by Claude Haiku editors (quiron, humanizer, unslop skills); merge by a Claude Opus editor. Persona argument unchanged." (32 words; contains the exact string "Claude Sonnet editor".) The deslop remark (code-only, not run) was left out of the memo for length and is recorded here.
- Hand-steps sentence: memo-v1.md contains no sentence saying the skill's Claude Code agents, hooks and tools were unavailable and steps were done by hand (checked by grep for hand/hook/agent/available/tool). Nothing to restore.
- Part (5): dropped "It does not make the assumed ruling real." It repeated the same paragraph's opening "The assumed ruling is not established." (and the memo's opening frame). Status statement kept once in that paragraph; no hedge weakened.
- Plainer wording for room: "this card's own word" -> "this card's word"; "(Heppner is narrower and does not count)" -> "(Heppner, narrower, does not count)"; "using a third-party AI" -> "using third-party AI".
- No facts, sources, examples or maxims added. Arrows, labels and all protected items unchanged.

## (c) Checker and word count
- `tokcheck_b.py memo-v2.md memo-v3.md receipt-v1.json`: HARD CHECKS PASS, exit 0. URLs dropped/added: none. Quoted strings lost: none. Numeric tokens lost: none. Ids lost: none. Counts unchanged: "not established" 4/4, "our inference" 10/10, "verified" 14/14, Heppner 5/5. Headings 1-7, Citations, Methods in order. No "dropped" or "Citations table differ" lines printed.
- "MUST receipt sha A=False B=False": the checker hashes the receipt file bytes; the memo carries the receipt's recorded sha256 (c37c48cc...), unchanged from v2 and accepted by the gate's receipt_intact check. Same result for v2, so not a loss. "MUST assume ruling A=False B=False": the memo frames it as "Assume the ruling happens", unchanged from v2.
- `wc -w memo-v3.md`: 800 (limit 800 met; 790 aim not met, see (e)).
- Gate (gate-v3.txt): passed true, exit 0; all five checks ok.
- Banned-word grep (probability, likelihood, odds, vote, voting, rank, ranking, percent chance): no hits. The only percentages are quoted source figures (58%, 88%, 0.4%), unchanged. No probability, ranking or voting language added.

## (d) Meaning or hedge movement
- Part (5), removed sentence. Before: "... Whether it extends to counsel-directed use is not established. It does not make the assumed ruling real." After: "... Whether it extends to counsel-directed use is not established." The point survives in "The assumed ruling is not established." at the start of the same paragraph and in the opening frame; strength unchanged in my reading, but flagged because a sentence is gone.
- Part (6). Before: "(Heppner is narrower and does not count)". After: "(Heppner, narrower, does not count)". Same claim.
- Part (3). Before: "no source read, our inference is that private models keep that view closed". After: "No source read. Our inference: private models keep that view closed". Label and scope unchanged.
- No other claim moved.

## (e) For Michael
1. Word count is exactly 800, not the 790 aim. Reaching 790 would mean cutting sourcing-limit sentences or the protected frame; I did not.
2. Confirm dropping "It does not make the assumed ruling real." (part 5) is acceptable; restoring it puts the memo at 808 words.
3. The deslop not-run remark is in this note only, not in the memo's Methods.
