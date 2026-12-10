# Quiron polish note — power-critics, memo-v4-base → polish-v4/quiron.md

Editor pass, 10 Dec 2026. Skill: quiron (SCRATCH/ext/repo/SKILL.md, read in full). Wordings-only; no length target. The skill's numeric bands are tuned for blog prose and were applied by judgment, per the brief; the memo is a dense, sourced legal research memo with heavy protected text.

## (a) wc -w before and after (record only)

- before: `memo-v4-base.md` — 1430 words
- after: `polish-v4/quiron.md` — 1431 words

## (b) Changes made

1. Pattern B1 (AI-lexicon: "preserve" → plain word), part (6):
   - before: "or a safe-harbor rule preserving privilege without requiring private infrastructure"
   - after: "or a safe-harbor rule that keeps privilege without requiring private infrastructure"
   - Claim unchanged: the wrong-us evidence is still a safe-harbor rule that keeps privilege without requiring private infrastructure. "keeps" is the plain natural word; the participial "preserving" was the only B1 lexicon hit outside quoted/Methods text.

That is the whole edit set. Two measurement passes were run (aimeter.py + audit.py --brief on the scratch copy); after the edit B1 cleared and T1 fell below the FAIL threshold. C1 remains FAIL (see (c)).

## (c) Changes wanted but refused (protected or ruled out by the skill)

- ", not the paper's finding" tail, part (5) (pattern 1 / A1b): attached to the protected "our inference" claim and its sourcing meaning; rewording would alter what is attributed to the paper. Refused.
- ", leaving a tier that cannot afford private models at all", part (7) (pattern 14 / A14b): inside quoted text from the earlier memos. Protected. Refused.
- ", not endorsed positions." (A1b): in the Methods section. Protected. Refused.
- Em dashes, parts (1), (3), (6) (pattern 8 / A8): functional appositions and an alternative separator ("— or a safe-harbor rule") after a long parenthetical; the memo uses dashes consistently as its own punctuation. Quiron's "when not to act" and voice rules cover this; changing only some would be overshoot. Refused.
- "is not tied to this case", part (5) (pattern 13 / A13): part of the protected "assume" framing sentence ("Our assumption of a ruling here is not a forecast and is not tied to this case."); pattern 13 also allows keeping vague wording. Refused.
- "made in connection with a pending criminal investigation" (A13): close paraphrase of the Heppner holding as stated in the record. Refused.
- Triads (A6a): "drafts, reviews and signs" (part 1), "access logs, retention and subpoena exposure" (part 2), "task, court level and circuit" (part 5), "agents, hooks and tools" (Methods, protected). Each list genuinely has three members; quiron keeps three when the meaning has three. Ruled: keep.
- "at least in part", part (2) (pattern 9): hedge carries sourcing meaning (how far contract shapes the exposure is not settled). Refused.
- Semicolons and parentheses above band: structural — part (2) step separators inside the protected arrows/step order, card ids (C105, E4 …), E-references, "(HTTP 403)", hedging parentheticals attached to protected claims. Refused.
- A2b "dramatic fragment rows" flagged "S.D.N.": false positive on the case name "United States v. Heppner, S.D.N.Y." Case names are protected. Refused.
- C1 FAIL (long words, mean word length, first person, triads, plain words below band): inherent to the legal-research register and protected content (case names, rule numbers, percentages, card ids). Fixing it would mean sprinkling plain words or inventing a narrator, both of which quiron itself forbids ("do not sprinkle plain words to move a number"; "never invent a life to hit a number"). Left as is.
- "shows … the release shows" repetition, part (4): humans repeat plain words; high lexical variety is the AI marker, repetition is not a defect. Left as is.
- First person below band: the memo's "we"/"our" are kept where the memo uses them; no narrator invented.

## (d) Gate

```
cd /home/micha/dev/ai_ap_outcomes && python3 -m scripts.ars_portable check-memo --memo process/setup-2026-12-10-scenario-3b-persona-input/edited/power-critics/polish-v4/quiron.md --receipt process/setup-2026-12-10-scenario-3b-persona-input/edited/power-critics/receipt-v4.json; echo "exit $?"
```

Result: all five checks ok (receipt_intact, pinned_skill, resolver_calls, required_sections, citations_match_receipt). Exit code: **0**. No undo needed.

Scratch copy: SCRATCH/work/v4-power-critics-quiron/memo.md (identical to polish-v4/quiron.md). memo-v4-base.md unmodified. Nothing else written; no commit.
