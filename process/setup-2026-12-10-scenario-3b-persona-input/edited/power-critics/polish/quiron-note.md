# Power Critics, quiron polish pass (Brief C)

Editor: Claude (Haiku 5.5), 10 Dec 2026, under brief `edited/_briefs/C-polish.md`. Wording only. Not committed.

## (a) Word count

- Before (memo-v2.md, `wc -w`): 800
- After (polish/quiron.md, `wc -w`): 800 (at the v2 count; not longer)

## (b) Patterns fixed (one before/after each)

1. Arrow-chain wording, Part 2. Five "→" steps became plain sentences in the same order. No step added, removed or reordered.
   - Before: "...sensitive matters → large firms and in-house departments build or buy private deployments; mid-size firms rent hosted capacity; small firms drop AI use → whoever hosts..."
   - After: "...sensitive matters. Large firms and in-house departments build or buy private deployments, mid-size firms rent hosted capacity, and small firms drop AI use. Whoever hosts..."
2. Clipped ", not Y." tail, Methods. Restated without the contrast tail.
   - Before: "The card is read as a designed composite, not endorsed positions."
   - After: "The card is read as a designed composite; its positions are not endorsed."
3. Compressed stock phrasing, Part 1.
   - Before: "so checking stays lawyer review."
   - After: "so checking stays with lawyers."
4. AI-lexicon word (B1 flagged "preserving"), Part 6 signpost.
   - Before: "a safe-harbor rule preserving privilege without private infrastructure"
   - After: "a safe-harbor rule that keeps privilege without private infrastructure"

Pattern count fixed: 4 (one of them is a multi-step arrow chain).

## (c) Wanted to change but refused (protected or meaning-bearing)

- ", not evidence." (Part 6, C105/C106) and ", not settled rule." (Part 5). Kept. They are sourcing qualifiers, not stylistic tails.
- "a domination" and "a power center" (Part 7). Kept. Persona framing; rewording risks changing the claim.
- "Wrong-us evidence" (Part 6). Kept. Label wording.
- "triads" flagged by A6a ("drafts, reviews and signs"; "logs, retention and subpoena"; "use and govern..."). Kept. Each is a real list of three items.
- Protected and untouched: all URLs and Citations rows and status marks; "not established", "our inference", "designed commitment", "not read or checked"; card ids (C101–C106, C105, C106, E1, E2, E4, E1-secondary); all numbers and dates; quoted "private"; the Methods receipt sha256, command line, resolver names, checked_at, the post-hoc disclosure and the Claude-editor sentence; "the professional duty stays with licensed lawyers"; the assume-the-ruling sentence; headings and their order.
- Numeric bands: not chased (brief: short sourced memo, judgment over bands). Chosen not to lengthen or add words to move rates.

## (d) Quiron output (last run, round 2)

Commands run from the skill directory on the scratch copy only, with `--source` pointing at the original v2.

```
$ python3 scripts/aimeter.py .../memo.md
13/23 → 14/23 features inside the human band (round 1 → round 2 after the lexicon fix)
  (last run) 14/23 features inside the human band (p10-p90 of 167 human texts)
$ python3 scripts/audit.py --brief .../memo.md
  35 pass, 1 fail, 2 tell, 6 need a human read
  !!C1   rates on the AI side   FAIL   6 (fails at 5): long_words_1k 289.97, mean_word_len 4.97,
                                       nominalizations_1k 35.23, mattr50 0.857, commas_1k 62.33, plain_words_1k 25.75
$ bash scripts/check.sh .../memo.md --ruled "..." --source .../source-v2.md
  against the source: no new numbers or links; nothing new found
  NOT CONVERGED: 1 fail(s) above. Fix them and run again. Streak reset to 0.
```

Not converged on C1 only. Per brief, the numeric bands are tuned for blog prose and were not chased. Nothing else in the checklist is a FAIL. Remaining READ items (A25, A30, A31, V1, V2) and TELL items (A1b, A8, B1 is now clear) were ruled on in the counted run.

## Gate

`python3 -m scripts.ars_portable check-memo --memo E/polish/quiron.md --receipt E/receipt-v1.json; echo "exit $?"` → exit 0 (receipt intact, pinned ARS commit 140a4d60ec04, 4 resolver answers, Citations and Methods present, 4 links match receipt).

## Notes on process

- Work copy and sidecar state were in the scratch folder only. The original memo-v2.md and sourcing-note.md were not modified.
- Round count: 2 counted rounds of check.sh, which is inside the brief's limit of three.
- Brief's Step 1 asked to read quiron from the scratch clone. The skills-gateway route returned `needs_skill: false` for the user's named skill both times. The brief names the file path directly, so I read that file as the brief directed.
