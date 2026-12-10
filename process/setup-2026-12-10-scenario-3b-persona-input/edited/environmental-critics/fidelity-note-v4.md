# Fidelity note v4: environmental-critics (merge editor: Claude Opus, 10 Dec 2026)

Inputs: memo-v4-base.md, build-v4-note.md, polish-v4/{quiron,humanizer,unslop}.md and their notes, sourcing-v4-note.md, receipt-v4.json, refs-v4.json, memo-v1.md, ../../environmental-critics/memo.md (original), the persona's own earlier memos (pass1/round1, pass2-portable, supplement of the 2026-12-08 run) for the Part 7 quotations, and the extracted source texts under the scratchpad `src/`. No other persona's folder or output was opened. Files written: memo-v4.md, gate-v4.txt, this note.

All three candidates exist and each passed check-memo. Unslop is attempt 2 (attempt 1 failed upstream and wrote nothing). The merged memo-v4.md is byte-identical to polish-v4/humanizer.md: the three changes accepted are exactly humanizer's three, and the matching quiron changes are the same edits.

## (a) Per-candidate decisions

Quiron (4 changes)
- Q1. Part 1 dash pair "inference — water, energy, land, grid load — land on" to parentheses. ACCEPT: removes an em-dash pair; same words, same list, same claim (identical to H1).
- Q2. Part 5 "configured to preserve confidentiality and security" to "protect". REJECT: E1 itself says "configured to preserve the confidentiality and security of information" (lawnext.txt); the change moves the paraphrase away from the source wording and removes no tell.
- Q3. Part 6 "privileged work — above all, prices showing" to "privileged work, above all prices showing". REJECT: a single emphasis dash is not overuse, and dropping the comma after "above all" lets "above all prices" misread as "higher than all prices".
- Q4. Part 6 dash pair "rerouting — no new footprint, no tier split — and" to "rerouting (no new footprint, no tier split), and". ACCEPT: removes a dash pair; the wrong-if condition and its two named effects are unchanged (identical to H3).

Humanizer (3 changes)
- H1. Same as Q1. ACCEPT.
- H2. Part 2 arrow step "sited by cost — power, water, permitting — not consent" to "sited by cost (power, water, permitting), not consent". ACCEPT: removes a dash pair inside the step; arrows, step order and step wording unchanged; power, water and permitting stay components of cost.
- H3. Same as Q4. ACCEPT.

Unslop, attempt 2 (8 changes, each checked for scope, hedge and label drift)
- U1. Part 1 "owe the checks: E1's competence ..." to "owe the checks. E1's ...". REJECT: the colon tells the reader that the E1 sentence is the reason the checks stay; splitting it loosens that link. Not a tell.
- U2. Part 1 "Our inference, not a sourced finding: loss lands on three bearers." to "Our inference, not a sourced finding, is that loss lands on three bearers." REJECT: the label-then-colon form is the memo's consistent labelling convention (also "...: not established"); rewriting it changes the form of a protected label and removes no tell. Scope did not move, but there is no gain.
- U3. Part 1 "inference — water, energy, land, grid load — land on" to "inference, water, energy, land and grid load, fall on". REJECT: the comma apposition can read as five separate burdens ("new private inference" becoming a list item), and "land" to "fall" is an unneeded word change. Q1/H1 parentheses do the job without ambiguity.
- U4. Part 2 "sited by cost — power, water, permitting — not consent" to "sited by cost, by power, water and permitting, not consent". REJECT: meaning drift. The repeated "by" makes power, water and permitting separate siting criteria next to cost, rather than the components of cost. H2 accepted instead.
- U5. Part 3 "Our inference: the ruling also need not shrink AI use; it can simply redistribute" to "Our inference is that the ruling ...; it can redistribute". REJECT: label form as in U2, and dropping "simply" weakens the contrast the sentence draws (a mere redistribution, not a shrinkage). This sentence is restoration item 7 in build-v4-note (e), quoted with "simply"; Michael's restoration is protected.
- U6. Part 3 "the infrastructure reading: rerouting compute changes" to "the infrastructure reading. Rerouting compute changes". REJECT: the colon introduces what the reading is; the trailing "(our inference)" label still covered the sentence either way, but the change removes no tell.
- U7. Same as Q3. REJECT (same reason).
- U8. Part 6 "rerouting — no new footprint, no tier split — and" to "rerouting, with no new footprint and no tier split, and". REJECT: superseded by Q4/H3, which keep the original two-item wording; "without rerouting, with no ..." reads awkwardly.

Totals: quiron 2 of 4 accepted, humanizer 3 of 3, unslop 0 of 8.

## (b) My own cold-read changes

None. Remaining em dashes after the merge: the title (heading, protected), the intro pair in the assume-the-ruling sentence (protected frame), the single emphasis dash in Part 6 (not overuse), and the Citations rows (protected). I read the rest for clear tells and found none worth a change; the dense nested parenthetical in Part 2 carries "our inference", "not established" and the L1 figures and stays as is. Methods untouched.

## (c) Checker outputs

1. `tokcheck.py memo-v4-base.md memo-v4.md`: urls, quoted strings, numbers, ids, headings, Citations table all ok; labels "not established" 10/10, "our inference" 9/9, "designed commitment" 1/1, "assume" 5/5, "professional duty stays with licensed lawyers" 1/1, "post-hoc" 1/1. HARD CHECKS PASS (exit 0).
2. `tokcheck.py memo-v1.md memo-v4.md`: HARD CHECKS FAIL (4), all expected and covered:
   - LOST quoted "touches data locality, which my card cares about": F17 (sourcing-v4-note) extends the quote to "...more directly."; build-v4-note (a) records the sentence split.
   - LOST quoted "whether vendors offer ... not established": F15 makes it "[w]hether ..."; build-v4-note (f).
   - LOST numbers "16%": F8 gives 16.4%. 18009, 21, 30, 325, 51, 63, 719721216, 7941, 87, 88933: fragments of the v1 receipt hash, replaced by the receipt-v4 `receipt_sha256` under F19 and coordinator instruction 2 (build-v4-note (c), (f)).
   - DIFF headings: standard headings, build-v4-note (b).
   - DIFF Citations: rows from sourcing-v4-note (c) "Citations rows exactly as they should appear in v4" (F12 for the Heppner row text, F18 label for Dahl); docket row omitted per build-v4-note (d).
   - Labels: "our inference" 6 to 9 (added by F2, F5, F6); all others equal.

## (d) Claims whose meaning or hedge strength moved

None. The three accepted changes swap em-dash pairs for parentheses and leave every word in place:
- Part 1, before: "the physical burdens of new private inference — water, energy, land, grid load — land on host communities"; after: "the physical burdens of new private inference (water, energy, land, grid load) land on host communities". The sentence stays under "Our inference, not a sourced finding:".
- Part 2, before: "private capacity is sited by cost — power, water, permitting — not consent"; after: "private capacity is sited by cost (power, water, permitting), not consent". The step stays under "The chain below is our inference, not a sourced finding."
- Part 6, before: "keep protection without rerouting — no new footprint, no tier split — and our material objection has no trigger."; after: "keep protection without rerouting (no new footprint, no tier split), and our material objection has no trigger."
Every "our inference" / "not established" label in Part 2 stays on the step it covers; arrows and order unchanged.

## (e) Gate, banned words, quotations

- Gate: `check-memo --memo memo-v4.md --receipt receipt-v4.json`: passed, exit 0 (receipt_intact, pinned_skill 140a4d60ec04, resolver_calls, required_sections, citations_match_receipt: 7 links, no problems). Output in gate-v4.txt. Methods cites a0187c5f...fa48, which equals the receipt's `receipt_sha256` field; unchanged.
- Banned words (probab|likel|odds|vot|rank|percent chance): one hit, Methods line 49, "no probability words, ranking, or shock/world comparison". It is the disclaimer itself and sits in protected Methods. Fine.
- Punctuation inside quotation marks (coordinator note): every quotation with a comma or period inside the marks was checked. The Part 7 ones match their sources: "...higher unit cost," (supplement line 21 has a comma there), "[w]hether ... not established." (supplement line 21 ends with a period), "...more directly." (pass 1 line 67, pass 2 line 71 end with a period). No change was needed. Two cases that are not source quotations were left alone: the header's "not established." (the persona's own label, written the same way in the original memo.md), and the comma inside quoted article titles in the Citations rows (citation style; the rows are protected). Both are listed for Michael in (f).
- Quotation spot-check (grep against extracted text, whitespace normalised). All six match exactly:
  1. E1: "evaluate the risks that the information will be disclosed to or accessed by others outside the firm" (aba512/lawnext.txt). Match.
  2. L1: "have yet to be estimated" (luccioni/arxiv_latest.txt, "... water and mining of rare earth minerals, have yet to be estimated."). Match; the memo's period is outside the marks.
  3. Heppner: "might arguably be said to have functioned in a manner akin to a highly trained professional who may act as a lawyer's agent" (heppner/akin.txt, OCR; source continues "within the protection of the attorney-client privilege"). Match; the memo closes the quote before ";".
  4. E4: "essentially flat, increasing by just 0.4%" (nalp-recruiting/pr.txt). Match.
  5. E5: "may fluctuate from year-to-year" (nalp-lateral/0526research-article-body.txt). Match.
  6. Part 7 quotations against the persona's own earlier memos: "an infrastructure rerouting", "a two-tier market", "rebuilds the data-center footprint at smaller scale and higher unit cost,", "[w]hether vendors offer ... not established.", "sited by cost, not consent" (supplement line 21/23), "smallest adequate system" (pass 1 lines 11, 87; pass 2 lines 7, 93), "touches data locality ... more directly." (pass 1 line 67; pass 2 line 71). Match.

## (f) For Michael to decide

1. Header label `marked "not established."`: the period sits inside the marks. It is the persona's own label, not a source quotation, and the original memo.md writes it the same way, so I left it. If the punctuation rule should apply to labels too, it becomes `"not established".`
2. Citations rows put a comma inside quoted titles ("Large Legal Fictions," and others) in citation style. The rows are protected and were left alone; say if you want logical punctuation there too.
3. Open items carried from build-v4-note (h): Dahl/E2 row (keep, label or drop); naming Warner v. Gilbarco; ABA 512 LawNext link; Heppner docket row left out (deliberately, per coordinator); frozen-sheet E5 errata; Heppner on OCR and L1 on arXiv preprint; your disposition of every retained claim.
