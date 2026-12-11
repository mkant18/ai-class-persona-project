# Quiron polish note: displaced, from memo-v2.md

Editor: Claude Haiku 5.5 (brief C, one pass). Input: edited/displaced/memo-v2.md (unchanged). Output: edited/displaced/polish/quiron.md. Work copy and check.sh sidecar in the scratchpad, not in the repository.

## (a) Word count

- memo-v2.md: 799 words (wc -w)
- quiron.md: 798 words (wc -w). Not longer than v2.

## (b) Patterns fixed

1. Dangling "while" clause in part (2) (grammar fix requested by the dispatcher; meaning unchanged). The "while" clause had no main clause.
   - Before: "large firms build or contract private instances, while well-capitalised AI-native firms (...) → small firms ..."
   - After: "large firms build or contract private instances; well-capitalised AI-native firms (...) → small firms ..."
   - Parenthetical, quotation, arrow chain and "our inference" wording are unchanged.
2. Semicolon joining two sentences in part (5) (sentence rhythm; the meter flags semicolons at 22.1 per 1k against a human band of 0 to 3.4; not one of the 33 named quiron patterns).
   - Before: "Both read only through secondary summaries; neither involved a lawyer's vendor-side tool."
   - After: "Both read only through secondary summaries. Neither involved a lawyer's vendor-side tool."

Parts (1), (3), (4), (6), (7) and the Methods prose already read as plain text, so they were left alone.

## (c) Wanted to change but refused (protected or not supported by the text)

- "isolation designed, not enforced" (Methods; the meter's A1b contrast). It is a status statement, and a rewrite would change how the claim's status is worded. Kept.
- The em dash in the title line (A8). The title is a heading, and headings are protected.
- "S.D.N." (A2b). Court abbreviation inside a case name.
- "tools, not persons". Inside quotation marks.
- Parentheses in parts (2) and (7) and in the Methods (17.96 per 1k against a band of 0 to 10.99). They carry sourcing qualifications ("our inference", source attributions). Turning them into sentences would restructure sourced claims.
- Long words, mean word length, MATTR, first person and plain-word rate (the C1 driver). Legal and technical vocabulary, and the register of a sourced reference memo. Quiron says not to invent a narrator and not to add plain words to move a number. Not chased.
- Triads, structural uniformity (A25), "showing then explaining" (A30) and "generic where a specific exists" (A31): the resolver names, the protected seven-part structure, and no source detail to restore without adding facts. Left as READ items with rulings in the check.

## (d) Last quiron output lines

Run: one counted round on the work copy, with the v2 file as --source. Round 2 repeated the same text and ruling, so it is not an independent reading. Convergence was not reached.

aimeter (last lines):
```
14/23 features inside the human band (p10-p90 of 167 human texts)
  C2   rates overshot                          PASS   2 (fails at 6): cv_sentence_len 1.132, parens_1k 17.96
  T1   tells together                          PASS   3 (fails at 5): A1b, A2b, A8
```

audit (last lines):
```
!!C1   rates on the AI side                    FAIL   5 (fails at 5): long_words_1k 324.59, mean_word_len 5.18, mattr50 0.877, first_person_1k 2.76, plain_words_1k 19.34
34 pass, 1 fail, 3 tell, 6 need a human read
```

check.sh (last lines):
```
=== against the source (new numbers or links fail; the rest need a ruling)
no new numbers or links; nothing new found
NOT CONVERGED: 1 fail(s) above. Fix them and run again. Streak reset to 0.
```

The one FAIL is C1 at its threshold of 5. It is the sourced vocabulary and register described in (c). The brief says not to chase numbers, so the run stays unconverged and is reported that way.

## Gate

`python3 -m scripts.ars_portable check-memo --memo E/polish/quiron.md --receipt E/receipt-v1.json` exited 0. All five checks passed (receipt intact, pinned skill, resolver calls, required sections, citations match receipt).
