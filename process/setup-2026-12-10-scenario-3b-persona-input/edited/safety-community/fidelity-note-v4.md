# Fidelity note v4 — safety-community, branch 3b

Editor-in-chief: Claude Opus (Brief D v4, merge step). Not the persona. Input: memo-v4-base.md and the polish candidates in polish-v4/. Output: memo-v4.md, gate-v4.txt, this note. No length limit. Word count (`wc -w`, record only): base 1875, memo-v4 1873.

## Candidates available

Only two candidates exist: polish-v4/quiron.md and polish-v4/humanizer.md (each with its -note.md). There is no unslop candidate. The coordinator reports that the unslop pass failed twice with an upstream provider error (Chutes: malformed Qwen4 tool call) and wrote nothing; the coordinator did not retry a third time and did not substitute another model. The merge therefore uses the two candidates that exist.

## (a) Per-candidate decisions

Word diffs: `git diff --no-index --word-diff=plain memo-v4-base.md polish-v4/<candidate>.md`.

quiron (1 change):
1. Part (1): "The loss lands first on the client's case — waived privilege is an evidentiary loss, not a measurable error — then on the market:" → "The loss lands first on the client's case (waived privilege is an evidentiary loss, not a measurable error), then on the market:". ACCEPT: removes the only em-dash pair in editable prose; the aside, its wording and its scope are unchanged.

humanizer (2 changes):
1. Part (1): the same em-dash → parentheses change as quiron (byte-identical). ACCEPT (same change, same reason).
2. Part (7): "(no source read supports this), so for firms that can fund it the ruling may improve ..." → "(no source read supports this). So for firms that can fund it the ruling may improve ...". REJECT: the sentence is introduced by "as our inference and conditional on the assumed ruling:"; splitting it detaches the consequence ("the ruling may improve the control and correction properties my card values, while the harm concentrates ...") from that label and condition. Protected label scope; also not a tell removal.

Net: memo-v4.md = base + the one part (1) change (memo-v4.md is byte-identical to polish-v4/quiron.md).

## (b) Own cold-read changes

None. I read the base end to end. The remaining em dashes are in the title line, the assume-the-ruling frame and the quoted pass 1 line (all protected), plus the en dash in "E1–E8" in Methods (protected). The "My ..." openings in part (7), the negated contrasts ("outsources rather than self-hosts"; "not for private routes") and the single hedges ("in principle", "may improve", "may matter") carry meaning; no clear tell left to fix. Part (2) arrows, step order and the "(Every link in this chain is our inference; no source we read tests it.)" label are unchanged; the "R1 tests public-facing models ... that the same verification need holds on private routes is our inference" sentence is unchanged. Methods is identical to the base, including the receipt's own `receipt_sha256` field value ff74e6abc1e334d27785917b8b9dba13633f18e1a7e021982ad38b581cae5a7f (confirmed against receipt-v4.json).

## (c) Checker outputs

1. `tokcheck.py memo-v4-base.md memo-v4.md`: urls, quoted strings, numbers, ids, headings ok; Citations table identical; labels equal ("not established" 3/3, "our inference" 5/5, "designed commitment" 0/0, "not read or checked" 0/0, "assume" 7/7, professional duty 1/1, post-hoc 1/1). HARD CHECKS PASS, exit 0.
2. `tokcheck.py memo-v1.md memo-v4.md`: HARD CHECKS FAIL (4), exit 1. Identical to the v1 vs v4-base result recorded in build-v4-note.md (f); every item is covered:
   - LOST quote "Had counsel directed ... a lawyer's agent": fix list F6 (sourcing-v4-note.md (c)); extended to "... agent within the protection of the attorney-client privilege"; build note (a) F6.
   - LOST "across jurisdictions, courts, time periods, and cases": F3; now inside "trends across jurisdictions, courts, time periods, and cases"; build note (a) F3.
   - LOST "between 58% of the time with ChatGPT 4 and 88% with Llama 2, ...": F3, replaced by the journal's section 1 wording; build note (a) F3.
   - LOST "must fully consider ... supervise their employees and agents": F4, ellipsis added inside the quote; build note (a) F4.
   - LOST supplement chain ending "... inspect": F7, " → ..." added; build note (a) F7.
   - LOST numbers 0, 20, 305, 35, 394, 414, 43, 494095, 51, 59, 820351, 90: fragments of the v1 receipt hash and timestamps removed with the Methods replacement, F10; build note (c) and (f).
   - DIFF headings: standard headings; build note (b).
   - DIFF Citations rows R2, R3, R4, R6, R8: F10; build note (a) F10.
   - Labels all equal to v1.

## (d) Claims whose meaning or hedge strength moved

None. The one accepted change swaps punctuation around an aside; no word changed.

## (e) Gate, banned words, quotations

Gate: `check-memo --memo memo-v4.md --receipt receipt-v4.json`: passed, exit 0 (receipt_intact, pinned_skill 140a4d60ec04, resolver_calls, required_sections, citations_match_receipt: 8 links, no problems). Output in gate-v4.txt.

Banned-word grep (`probab|likel|odds|\bvot|\brank|percent chance`): no hits.

Quotation spot-check (all against source text in SCRATCH/src/ or the persona's earlier memos, whitespace-normalized grep). Every quotation in the body was checked, not only three:
- R3 (aba512/lawnext.txt): "need not become GAI experts"; "must have a reasonable understanding of the capabilities and limitations of the specific GAI technology" (split by footnote 3 in the PDF text; words match); "must fully consider ... to supervise their employees and agents, ..." (source continues "agents, to advance only meritorious claims", so the comma inside the marks is the source's); "lawyers may not abdicate ... professional judgment" (source has a period after "judgment"; the memo puts none inside the marks); "also apply to GAI providers and tools"; "segregate privileged documents". All match.
- R1 (dahl/oup_ia.txt): "when asked a direct, verifiable question about a randomly selected federal court case, LLMs hallucinate between 58% (ChatGPT 4) and 88% (Llama 2) of the time" and "trends across jurisdictions, courts, time periods, and cases". Match.
- R4 (heppner/akin.txt): "of his own volition"; the p. 6 policy quote, including the comma inside 'outputs,' (present in the source: "outputs,"); the memo ends the quote at 'third parties' without the source's trailing comma, so nothing is added inside the marks; the n. 3 quote "waived the privilege ... any other third party"; the p. 7 quote "Had counsel directed ... within the protection of the attorney-client privilege" (no period inside the marks). All match.
- Earlier memos (process/setup-2026-12-08-shocks-exploratory/): pass 1 line 19 and pass 2 line 71 (bold markers aside, words match; the pass 2 quote's closing period is in the source); supplement line 23 chain (words match; the memo ends with " → ..." to mark continuation, per F7); pass 1 line 25 "permission scoping, revocation, logged evaluation". All match.
Coordinator punctuation rule: no comma or period sits inside quotation marks where the source has none. No move needed; nothing changed.

## (f) For Michael

- Open items carried from build-v4-note.md (h), not touched here: D1 (Warner v. Gilbarco as R9), D2 (Opinion 512 "same firm" sentence, F9), F8 (government disclosure in the p. 6 quote, optional), D3 (R1 journal wording kept; arXiv v2 not taken), D4 (claim dispositions), and the dropped "see sourcing-v4-note.md" pointer under Citations.
- Missing unslop candidate: decide whether a third pass is wanted. The two existing candidates found only one tell (the part (1) em-dash pair), so I expect a third pass to add little; this is recorded, not acted on.
- Michael's decision 2 (the two "Not established" repeats under Citations) is preserved unchanged.
