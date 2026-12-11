# Quiron polish note: truth-defenders (brief C-polish)

Source: edited/truth-defenders/memo-v2.md (sha256 prefix e9399767b862, unmodified). Candidate: polish/quiron.md. Work copy and sidecar kept in scratch, not in the repository.

## (a) Word count
- Before (v2, wc -w): 799
- After (quiron.md, wc -w): 797
- Meter body count (aimeter): 725 before and after

## (b) Patterns fixed (wording only)
1. AI-lexicon word "preserves" (Kobak/AI-lean list, fails B1 threshold only in combination): "a decision that preserves contestability" -> "a decision that keeps contestability"
2. Same lexicon stem in a compound: "the privilege-preserving move" -> "the privilege-keeping move"
3. Passive voice overshoot (rate 12.4 per 1k vs band to 11.3): "The documents were seized under a warrant" -> "A warrant seized the documents" (same fact, one word fewer)

Measured effect: checklist C1 rates-on-AI-side went from FAIL (5 rates) to PASS (0 FAIL). Human-band features went from 14/23 to 16/23. Final: 35 pass, 0 fail, 3 TELL, 6 READ (all ruled).

## (c) Wanted to change but refused (protected or judged not worth it)
- Parentheticals "(our inference, not sourced)" and similar (about 36 per 1k, band to 11): the phrase "our inference" and "not sourced" are protected sourcing markers. Not moved to sentences, since that would add words and risk the protected meaning.
- "Isolation observed, not enforced" and the disclosure sentence in Methods: protected.
- H1 title "Truth Defenders — Scenario 3b Memo" em dash (A8 TELL): heading, protected.
- "not established" uses and "(HEPPNER, verified)" markers: protected.
- Arrow chain in part (2): left as written; the arrows carry the causal structure and changing them would add length.
- Semicolons above band (about 28 per 1k): sentence structure in a legal memo; left alone.
- Plain-word rate below band: not sprinkled, per the skill's own warning.
- Long-word and nominalization rates above band (verification, contestability, disclosure, infrastructure): technical vocabulary, kept.
- Structural uniformity (A25): headings and the seven-part order are fixed by the brief.

## (d) Quiron output, last lines
- aimeter: 16/23 features inside the human band (p10-p90 of 167 human texts)
- audit --brief: 35 pass, 0 fail, 3 tell, 6 need a human read
- check.sh --ruled --source memo-v2.md, pass 1: CLEAN PASS 1 of 2, ruled
- check.sh --ruled --source memo-v2.md, pass 2: "no new numbers or links"; CONVERGED after 2 run(s): 2 consecutive clean passes, judgement items ruled on in both, text unchanged between them.
- Cold read: not run (the brief does not require it; stopped after two clean runs, one round).

## ARS gate
`python3 -m scripts.ars_portable check-memo --memo edited/truth-defenders/polish/quiron.md --receipt edited/truth-defenders/receipt-v1.json` -> passed: true, exit 0 (receipt intact, pinned ARS commit 140a4d60ec04, 4 resolvers answered, Citations and Methods present, 6 links match receipt).

## Notes on the run
- skill_route suggested line-editor and unslop for this turn, not quiron; the brief and the dispatcher named quiron, so quiron was used.
- Only truth-defenders folder files were read (memo-v2.md, receipt via the gate). No other persona folder, original, or synthesis folder was read.
