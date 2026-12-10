# quiron polish note — geopolitical-hawks, memo-v4-base

Editor pass applying the quiron writing skill (scratch copy: `SCRATCH/work/v4-geopolitical-hawks-quiron/memo.md`; skill at `SCRATCH/ext/repo/`, patterns applied by judgment since the numeric bands are tuned for blog prose).

Result: **zero wording changes.** The candidate `quiron.md` is byte-identical to `memo-v4-base.md`. Every pattern the skill's audit flagged in this memo either sits inside protected material (quotations, card ids, Citations rows, Methods, the part (2) arrows, the "our inference"/"not established" phrases) or is a meaningful contrast, a true triad, or the persona's consistent voice. One candidate edit was attempted and reverted; it is listed under (c).

## (a) wc -w (record only)

- before: 1493
- after: 1493

## (b) changes made

None. See (c) for what was wanted and refused.

## (c) changes wanted but refused (protected or ruled out)

1. **Redundant double attribution, part (5)** — `It also says that, because many of today's self-learning GAI tools "are designed … client," this opinion says, "a client's informed consent … tool."` Attempted removal of `this opinion says,` (pattern: repetition / redundant attribution, quiron word choice). Reverted: the deletion left the quoted sentence's closing quotation mark unpaired, and the mid-sentence re-attribution is the original editor's structural choice around protected quoted text. Protection covers "any text inside quotation marks"; the brief says do not overshoot. Reverted to base bytes.
2. **B1 AI-lexicon "merely" and A9 stacked qualifier "might arguably", A1b "not merely … but also", Kobak "akin"** — all inside protected quotations from the Heppner memorandum and the court's hedged aside (part 5). Refused: protected text.
3. **A1b "rather than" (x2)** — `used of his own volition rather than at counsel's direction` (factual description of H1) and `lateral hires move already-practicing lawyers rather than adding new ones` (an "Our inference" claim). Refused: pattern 1's own rule keeps a contrast the reader really holds the negated belief against (counsel-directed use; lateral hiring adding new lawyers), and the second sentence is a protected claim.
4. **A6a triads** — `firm, cover and client` and `control of compute, models and expertise` are true triads (the meaning has three items each; pattern 6 rule keeps them). The triads `crossref, openalex and semantic-scholar`, `E4, E8 and H1`, `E5, E8 and H1` are in the Methods section, which is protected.
5. **A8 em dashes (8 lines)** — the persona's consistent aside punctuation across the whole memo; quiron's voice rule lets the writer's own usage override the pattern, and many dashes sit inside protected claim structures. Left alone.
6. **A2b "dramatic fragment rows: S.D.N."** — false positive from the case citation `No. 25 Cr. 503 (JSR) (S.D.N.Y.)`. Protected citation string.
7. **C1 AI-side rates** (long words 289.9/1k, mean word length, nominalizations, MATTR-50 0.856, plain words 26.4/1k, semicolons 18.8/1k, parentheses 16.6/1k) — the band file is tuned for blog prose; this is a dense legal/research memo where the elevated words are the domain vocabulary (privilege, representation, work product), the parentheses are card ids and citations, and the semicolon density is the memo register. Skill: "Technical vocabulary is not slop"; brief: apply patterns by judgment. Refused by judgment; no sprinkling of plain words to move numbers.
8. **Repeated "Our inference" openings, part (1)** — "Our inference" is a protected phrase; removing or varying one instance would drop a claim marker. Left alone.
9. **Repeated "NALP's … NALP's …" openers, part (4)** — repeated-openers rate is inside the human band (6.4/100 vs 0–11.9); changing the second to "Its" would make the referent ambiguous (the recruiting release vs NALP). Kept for clarity.
10. **Part (3) `; but`** — plain and grammatical; left alone per "do not overshoot".

## (d) gate

```
cd /home/micha/dev/ai_ap_outcomes && python3 -m scripts.ars_portable check-memo --memo process/setup-2026-12-10-scenario-3b-persona-input/edited/geopolitical-hawks/polish-v4/quiron.md --receipt process/setup-2026-12-10-scenario-3b-persona-input/edited/geopolitical-hawks/receipt-v4.json; echo "exit $?"
```

`passed: true` (receipt_intact, pinned_skill 140a4d60ec04, resolver_calls, required_sections, citations_match_receipt: 6 links, no problems). **exit 0**

No change broke the gate; nothing to undo. Audit ran two clean passes on the edited copy (identical results both passes: 31 pass, 2 fail, 5 tell, 6 read — all fail/tell/read items ruled on above as protected, meaningful, or register-driven).
