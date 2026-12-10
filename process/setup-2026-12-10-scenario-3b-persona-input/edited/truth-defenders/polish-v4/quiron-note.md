# quiron polish note — truth-defenders, memo-v4-base

Editor pass only; wording changes in parts (1)–(7). Base file untouched. Skill: quiron (SCRATCH/ext/repo/SKILL.md, references/patterns.md, references/word-choice.md). Work copy: SCRATCH/work/v4-truth-defenders-quiron/memo.md. Two audit passes run; the second pass after a full re-read found nothing further changeable inside the protected set.

## (a) Word counts (wc -w, record only)

- before: 2188
- after: 2186

## (b) Changes

1. Part (4): "reports, for example, that total offer volume" -> "reports that total offer volume" — filler/stock connective ("for example" introducing a single data point; the claim that the recruiting data show no AI cause is unchanged).
2. Part (6): "a decision that preserves contestability" -> "a decision that keeps contestability" — B1 AI-lexicon entry (preserve); plain-word substitution, meaning identical.

Audit effect: the C1 rates FAIL cleared (32 pass, 1 fail after editing). The remaining T1 items were each ruled on and left, per (c).

## (c) Changes wanted but refused because protected (or ruled keep)

- A9 "might arguably" and B1 "merely": both inside the Heppner quotation ("not merely because ..."; "might arguably be said to have functioned") — quoted text, protected.
- A8 em/en dashes (parts 1, 3, 6 and one inside a part-7 quote): the memo's own consistent habit; the skill says match the writer's sample, and dashes appear in 22% of held-out human posts. Left as the writer's voice.
- B1 "preserve" in "lawyers preserve privilege" (part 2) and "privilege-preserving move" (part 7): legal field vocabulary (preserving privilege is a term of art); the skill says technical vocabulary is not slop, and B1 is a TELL, not a FAIL.
- A1b ", not sourced" / ", not correctness" / ", not enforced" / ", not the opinion's": sourcing markers and claim-carrying contrasts; "our inference" framing and the claims they cover are protected.
- A2b "S.D.N." fragment row: false positive on the protected case name (United States v. Heppner, S.D.N.Y.).
- A6a triads: "AI prompts, outputs and logs" and "competence, confidentiality and supervisory duties" are real three-part items; "MR16, FRCP26 and HEPPNER by a live" is in Methods (protected); "cases that are newer, more salient, and from more prominent legal jurisdictions" is quoted; "custody infrastructure, absorbed by firms and passed to clients" is a false positive (two verbs, not a triad).
- "It does not make the assumed ruling real; the assumed ruling stays hypothetical." (part 5): deliberate repetition emphasizing the card's central caveat; dropping or merging a half would touch the claim's force. Left.
- "also already say" (part 7): "also" carries the parallelism with the preceding quoted sentence; not filler here. Left.
- Never touched: all URLs, citation rows and status marks, the Methods section, all numbers/dates/percentages/case names/rule numbers/card ids, all quoted text, "not established" / "our inference" / "not read or checked" and their claims, headings and their order, the "assume" framing, "Professional duty stays with licensed lawyers.", the part (2) arrows and step order.

## (d) Gate

Command: `cd /home/micha/dev/ai_ap_outcomes && python3 -m scripts.ars_portable check-memo --memo process/setup-2026-12-10-scenario-3b-persona-input/edited/truth-defenders/polish-v4/quiron.md --receipt process/setup-2026-12-10-scenario-3b-persona-input/edited/truth-defenders/receipt-v4.json; echo "exit $?"`

Result: passed (receipt_intact, pinned_skill, resolver_calls, required_sections, citations_match_receipt all ok).

exit 0
