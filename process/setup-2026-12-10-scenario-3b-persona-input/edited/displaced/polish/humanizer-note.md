# Polish note: displaced x humanizer (brief C)

Input: edited/displaced/memo-v2.md (unchanged). Working copy: scratchpad work/displaced-humanizer/memo.md. Skill: humanizer v2.5.1 (synced copy, SKILL.md read in full). Editor: Claude Haiku 5.5, acting as editor, not as the persona.

## (a) Word count

- Before (memo-v2.md, wc -w): 799
- After (polish/humanizer.md, wc -w): 799 (no lengthening)

## (b) Patterns fixed

1. Repeated verb (humanizer: "is" over copula/verb repetition; repetition), Part (1). "Checking cost stays task-dependent; failure loss stays with firm, malpractice cover or client." became "Checking cost is task-dependent; failure loss stays with firm, malpractice cover or client."
   - Before: "Checking cost stays task-dependent"
   - After: "Checking cost is task-dependent"
   - Meaning unchanged; "stays" now appears once in the sentence.

Only one edit was made. I scanned the other humanizer categories (significance inflation, promotional words, -ing tails, vague attributions, AI vocabulary, rule of three, em dashes, boldface, curly quotes, emojis, title case, signposting, filler, hedging stacks, tailing negations, false ranges) and found no further instances in the prose of Parts (1) to (7) or the Methods prose. Hedges that carry sourcing meaning ("Our inference", "not established", "may", "were read only through secondary summaries") were left alone, as the brief requires. Further rewriting would have been the over-clean tell the brief warns about.

## (c) Wanted to change but refused (protected)

- Part (2), the arrow chain and the "while well-capitalised AI-native firms (...)" clause. It has no predicate. This is the dangling clause the coordinator flagged. See (d).
- Spelling "capitalised", "amortises" (British) in Parts (2) and elsewhere. This is not a humanizer pattern and the brief does not cover spelling. Left unchanged. Flag for Michael if the memo should be U.S. spelling throughout.
- "Disclosure: post-hoc round written after the original run..." and the Claude-editor sentence in Methods: protected, untouched.
- "The duty stays with licensed lawyers." and the Part (1) "not established" and "Our inference" phrases: protected, untouched.
- Citations table, URLs, receipt sha256, resolver names and checked_at: untouched.

## (d) Dangling clause in v2 Part (2): fixed or not

Not fixed. The brief allows a grammar fix only if the meaning is unchanged. The clause "large firms build or contract private instances, while well-capitalised AI-native firms (our inference: ...; TechCrunch calls Crosby ... says nothing about its rules) → small firms and solos pay a compliance premium" has no verb for the AI-native firms. Any predicate I supplied (for example "do the same" or "avoid the premium") adds a causal claim the sourcing does not carry. So the clause is left exactly as in v2. Michael or the coordinator should decide the intended predicate. Once that is decided, the fix is one clause in a new version, not a silent edit here.

## (e) Gate

Command: `python3 -m scripts.ars_portable check-memo --memo process/setup-2026-12-10-scenario-3b-persona-input/edited/displaced/polish/humanizer.md --receipt process/setup-2026-12-10-scenario-3b-persona-input/edited/displaced/receipt-v1.json; echo "exit $?"`

Result: exit 0. All five checks passed (receipt_intact, pinned_skill ARS commit 140a4d60ec04, resolver_calls 4 of 2 needed, required_sections, citations_match_receipt with 7 links and no problems).

## Notes on process

- The humanizer skill's full draft / audit / revise loop (its steps 5 to 9) was not run as a separate visible pass. The brief asked for judgment-based patterns on a sourced memo, and the one-edit result reflects that.
- Output file names follow the dispatcher's instruction (humanizer.md, humanizer-note.md) rather than the brief's SKILL.md pattern.
- Nothing committed. Original memo-v2.md, memo-v1.md and the other persona folders were not read or changed.
