# Fidelity note: disruptors, memo v3 (merge, Brief D)

Editor: Claude Opus editor-in-chief, 10 Dec 2026, on Michael's instruction. Base: memo-v2.md. Candidates: polish/quiron.md, polish/humanizer.md, polish/unslop.md (Haiku). Original memo (disruptors/memo.md) read only to check meaning. Nothing else edited; nothing committed.

## (a) Per-candidate decisions

All three candidates turned the part (2) arrow chain into prose. All three were rejected for that change: brief step 2 asks to keep the explicit order, and the persona was asked for a causal chain. The candidates also changed meaning. Each replaced the bare "Ruling →" with a framing ("Under the ruling", "Under the assumed ruling", "The ruling sends firms to"); unslop's "That makes stack cost..." states a causal link more firmly than the arrow; and "and hosts set price" turns a consequence step into a coordinate clause. The v2 arrows are kept as written.

**quiron (0 accepted, 3 rejected)**
- Part 2 arrows to sentences: rejected (see above).
- Part 5 "not established (sheet and resolver route found none)" to a semicolon: rejected. The parenthetical is a plain source note, not a tell.
- Part 7 "(Pass 1 and the supplement: none on 3b.)" to "Pass 1 and the supplement had none on 3b.": rejected. It reads a little more smoothly, but it costs a word and the memo is at the ceiling.

**humanizer (0 accepted, 1 rejected)**
- Part 2 arrows to sentences: rejected (see above). Humanizer found no other tells. I agree.

**unslop (0 accepted, 7 rejected)**
- Part 2 arrows to sentences ("The ruling sends firms to...", "That makes stack cost..."): rejected. It adds causal wording.
- Part 3 "tracks: checking" to "tracks. Checking": rejected. The colon marks the second clause as the explanation, so it does work here.
- Part 5 "found: ABA guidance" to "found; ABA guidance": rejected. The colon introduces a description of E1, and a semicolon reads worse.
- Part 6 "landed on" to "reached": rejected. "Landed on" is ordinary and has a slightly different sense (pressure falling on the commons, not just touching it).
- Part 7 "state the test: exit, not price" to "state the test as exit, not price": rejected. The colon is fine.
- Part 7 "into 3b: the small client ... rights too," to "into 3b. The small client ... rights,": rejected. "Too" says the small client needs exit rights in addition to the test above. Dropping it loses that.

Net: none of the candidates' changes were accepted. Their only substantive shared change (the arrows) conflicts with brief step 2, and the rest are not clear tells.

## (b) Own cold-read changes (all wording only)

1. Part 4: "no AI cause is reported, and it covers summer programs only" to "citing no AI cause and covering summer programs only". This makes the sentence plainer and saves words.
2. Part 4: "Our inference: a split like this hits entrants first, because they are the ones buying access." to "Our inference: this split hits entrants first, because they buy access." This saves words. See (d).
3. Part 5: "ABA guidance, not binding" to "guidance, not binding". "ABA" already appears in "ABA Formal Opinion 512" in the same sentence.
4. Part 7: "Our pass 2 memo answered" to "Pass 2 answered". This matches the "pass 2's 2b" and "pass 1" shorthand later in the same part.
5. Part 7: "pass 2's 2b had separated them" to "pass 2's 2b separated them". Tense only.
6. Part 3: "It also treats" to "It treats". It is still clearly the map's second fault.
7. Methods: replaced "Audited by a Claude Sonnet editor, 10 Dec 2026, on Michael's instruction." with "Claude Sonnet editors (sourcing audit, structure/trim), Claude Haiku (polish candidates: quiron, humanizer, unslop skills), Claude Opus (merge); 10 Dec 2026, on Michael's instruction; persona argument unchanged." (26 words). "Claude Sonnet editor" is kept as a literal string because the checker requires it. deslop is code-only and was not run. It is not named in the memo because it was not a pass.
8. Step 4, second item: memo-v1.md has no sentence saying the skill's Claude Code agents, hooks and tools were unavailable and the steps were done by hand (grep for "by hand", "not available", "hooks" found nothing). Nothing was restored.

Cuts 1 to 6 saved 12 words against the 14 the longer Methods line added (it went from 12 words to 26). From v2's 798, that leaves 800.

No other tells found. The memo has no AI vocabulary, filler, promotional wording or stacked hedges. The em dashes are inside the quoted E1 text, the title and the table cells, all of which are protected.

## (c) Checker and counts

- `tokcheck_b.py memo-v2.md memo-v3.md receipt-v1.json`: **HARD CHECKS PASS**. URLs dropped/added: none. Counts unchanged: "not established" 6/6, "our inference" 4/4, "designed commitment" 1/1, "verified" 13/13, Heppner 4/4. Lost quoted strings: none. Lost numbers: none. Lost ids: none. Headings identical and in order. No "dropped" or "Citations table differ" lines were printed.
  - MUST receipt sha (A=False, B=False) and MUST assume ruling (A=False, B=False) are both false in v2 as well. The memo cites the ARS run receipt hash, which differs from the hash of receipt-v1.json; the header uses "Assumed per instruction", not the literal "assume the privilege ruling". The checker does not count either as a hard failure. Both are unchanged from v2.
  - An intermediate draft failed on "lost editor sentence" because the Methods line had dropped the literal "Claude Sonnet editor". The final wording restores it.
- `wc -w memo-v3.md`: **800**. That is at the ceiling but not under the 790 aim. Getting further down would have meant touching protected text or persona phrasing.
- Gate (`gate-v3.txt`): passed, **exit 0**. The receipt is intact, the pinned skill is ARS 140a4d60ec04, four resolvers answered, Citations and Methods are present, and all 6 links match the receipt.
- Banned-word grep (probability, likelihood, odds, vote, voting, rank, ranking, percent chance): no hits. No probability, ranking or voting language was added.

## (d) Claims whose meaning or hedge moved slightly

- Part 4. Before: "Our inference: a split like this hits entrants first, because they are the ones buying access." After: "Our inference: this split hits entrants first, because they buy access." The original (disruptors/memo.md) reads "because entrants are the ones buying access". "The ones buying" stresses that entrants in particular buy access, and "they buy access" weakens that stress a little. The "Our inference" label and its scope are unchanged. "A split like this" became "this split": the reference narrows from splits of this kind to the two-tier split just described. Michael may want the v2 wording restored. That would add 3 words, so another cut would be needed to stay at 800.
- Part 4. Before: "no AI cause is reported, and it covers summer programs only". After: "citing no AI cause and covering summer programs only". The meaning is the same: the NALP release attributes no AI cause and covers summer programs only.
- No other claim, hedge or sourcing status moved.

## (e) For Michael to decide

1. Whether to keep the arrow chain in part (2) (kept here per brief step 2) or accept a prose version. All three Haiku editors flagged the arrows as a tell.
2. The part (4) wording in (d) above.
3. The memo is at exactly 800 words, so any later addition needs a matching cut.
4. The Methods line now credits Claude Sonnet, Haiku and Opus editors but does not name deslop. deslop was not applicable and was not run, and that is recorded only here.
