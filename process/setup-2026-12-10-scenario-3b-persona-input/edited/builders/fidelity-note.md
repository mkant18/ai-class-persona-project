# Fidelity note: builders, merge to memo-v3 (Brief D)

Editor-in-chief: Claude Opus, 10 Dec 2026, on Michael's instruction (SOP section 2). Not the persona. Base `memo-v2.md`; candidates `polish/quiron.md`, `polish/humanizer.md`, `polish/unslop.md`; original `../../builders/memo.md` read only for meaning. Nothing committed; no other file edited.

## (a) Per-candidate decisions

All three candidates converted the part (2) arrows to sentences. All three versions are rejected (Brief D point 2). The persona was asked for a causal chain; the original uses arrows; joining steps with "and" or "," (quiron: "matters, and vendors"; humanizer: "matters, vendors ..., and large firms"; unslop: "premium; large firms buy") drops the stated sequence between some steps. The arrows stay unchanged.

**quiron** (3 changes; 0 accepted)
- Arrows to sentences: rejected (above).
- "move onto" to "move to": rejected. Not a tell; the original also says "onto".
- "preserve protection" to "keep protection": rejected. "Preserve" is the standard legal verb for privilege and is the persona's own word in the original; "keep" is weaker.

**humanizer** (1 change; 0 accepted)
- Arrows to sentences, with "so" before the last step: rejected (above). The "so" also states the last link more strongly than the arrows do.

**unslop** (7 changes; 3 accepted, 1 accepted with modification, 3 rejected)
- Arrows to sentences: rejected (above).
- "lands with the firm or the client" to "lands on the firm or client": accepted. Plainer, one word shorter, same meaning.
- "on the evidence sheet" to "on the sheet": accepted. Matches "nothing on the sheet" in part (4); the scope of "not established" is unchanged.
- Heppner citation colon to full stop ("2026): a defendant's" to "2026). A defendant's"): accepted. Removes a colon used as a label.
- Heppner holding "used on his own and not at counsel's direction": modified. Unslop left this alone; I shortened it to "not at counsel's direction" to make room for Methods. "His own use" is still stated in the next sentence ("a client's own consumer use"). See (d).
- "E2:" to "E2 reports that": rejected. E-labels with a colon are the memo's citation style (E1, X1); costs two words with no gain.
- Part (4) parenthesis split into two sentences: rejected. The meaning was kept, but it adds about six words, and v2 reads correctly. Budget was needed for the Methods disclosure.
- Part (5) "guidance, binding force ... not established, and does not" split into three sentences: rejected. Same reason (adds words); v2 keeps "not established" scoped correctly.
- "instead of rules" to ", not rules": rejected. "X, not Y" is itself a listed tell; the original says "instead of rules".

Count: quiron 0, humanizer 0, unslop 4 (3 as proposed, 1 modified).

## (b) My cold-read changes

1. Methods: replaced "Sourcing audit by a Claude Sonnet editor; argument unchanged." with "Claude Sonnet editors (sourcing audit, structure/trim), Claude Haiku editors (quiron, humanizer, unslop polish candidates), Claude Opus editor (merge), on Michael's instruction, 10 Dec 2026; persona argument unchanged." (28 words, under the ~35 limit). deslop is a code-only tool. It did not apply and was not run, so the memo does not name it.
2. Methods: "The card's "no tools" clause was overridden by the coordinator's mandatory resolver instruction" changed to "The coordinator's mandatory resolver instruction overrode the card's "no tools" clause". Active voice. The quoted text and "(recorded deviation)" are unchanged.
3. Part (7): dropped three "that"s ("argued that", "and that" twice). The four quotes are unchanged.
4. Part (4): "show no AI cause and no future hiring: neither source discusses AI" to "show no AI cause or future hiring: neither discusses AI". The meaning is the same; this was done for length.
5. Restored "tools unavailable / done by hand" sentence: not applicable. memo-v1.md never had one (grep confirmed; trim-note says the same).

No facts, sources, examples or maxims were added. Arrows, "our inference" labels (3/3), "not established" (3/3), quotes, numbers, ids, links, Citations rows, headings, receipt hash, post-hoc disclosure, the assume-the-ruling frame and "The duty stays with licensed lawyers" are unchanged.

## (c) Checker, gate, count

- `tokcheck_b.py memo-v2.md memo-v3.md receipt-v1.json`: **HARD CHECKS PASS**. URLs dropped/added: none. Quoted strings lost: none. Numeric tokens lost: none. Ids lost: none. Memo URLs not in receipt: none. Banned-word hits: none. Counts: not established 3/3, our inference 3/3, verified 6/6, Heppner 4/4. No "dropped" or "Citations table differ" lines.
  - `MUST receipt sha A=False B=False`: the checker looks for the sha256 of the receipt *file*. The memo carries the receipt's own `receipt_sha256` field (ef60be08..., receipt-v1.json line 175), unchanged from v2. The result is the same in v2 and not a regression.
  - `MUST assume ruling A=False B=False`: the checker looks for the literal phrase "assume the privilege ruling". The memo's frame is "We assume the ruling has happened: a court holds ...", unchanged from v2.
  - `MUST editor sentence`: True in both (the new Methods line contains "Claude Sonnet editors").
- Gate: `gate-v3.txt`, `passed: true`, all five checks ok, **exit 0**.
- `wc -w memo-v3.md`: **799** (v2: 795). This is under the 800 cap but above the 790 aim: the Methods disclosure added 19 net words, and I found no further cuts that did not touch protected text or the persona's claims.
- Banned words (probability, likelihood, odds, vote, voting, rank, ranking, percent chance): no hits. No probability, ranking or voting language was added.

## (d) Claims whose wording moved

- Heppner holding. Before: "a defendant's exchanges with a public AI platform, used on his own and not at counsel's direction, were protected by neither ...". After: "A defendant's exchanges with a public AI platform, not at counsel's direction, were protected by neither ...". "On his own" now comes only from the next sentence ("a client's own consumer use"). The hedge and holding are unchanged.
- Part (4). Before: "no AI cause and no future hiring: neither source discusses AI". After: "no AI cause or future hiring: neither discusses AI". The meaning is the same.
- Part (1). Before: "lands with the firm or the client". After: "lands on the firm or client". The meaning is the same.
No hedge was strengthened or weakened.

## (e) For Michael to decide

1. Word count is 799, above the 790 aim. To reach it, one option is to accept unslop-style cuts elsewhere or shorten the Citations basis line. I did not do either, because both touch protected or sourcing text.
2. The arrows are kept against all three polish passes, which each flagged them. If you want prose, use an explicit sequence ("then ... so ...") and not the candidates' versions.
3. Items still open from earlier notes: C103 tag dropped in v2; Heppner versus the "not established" sheet line; the E5 sheet error (sourcing-note).
