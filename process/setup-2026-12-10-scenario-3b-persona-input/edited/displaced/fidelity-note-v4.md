# Fidelity note v4: displaced (merge editor: Claude Opus, not the persona, 10 Dec 2026)

Brief: `_briefs-v4/D-merge.md`. Base: `memo-v4-base.md` (with the coordinator's Gibson Dunn Citations row and the rebuilt `receipt-v4.json`). Output: `memo-v4.md`. No length limit; `wc -w` 1985 (base) to 1980 (v4), record only.

Six edits in total: four punctuation changes taken from the candidates, and two quotation-punctuation corrections that I made. Methods, Citations, headings, URLs, numbers, labels and every quoted word are as in the base. Part (2) keeps "well-capitalised AI-native firms amortise fixed costs across matters (our inference; ...)" as written (Michael's decision, build-v4-note (d)). All arrows, the step order and every "our inference" / "not established" label are unchanged and attached to the same steps.

## (a) Per-candidate decisions

All three candidates exist and are well-formed (each note reports gate exit 0). Diffs come from `git diff --no-index --word-diff=plain memo-v4-base.md polish-v4/<c>.md`.

**quiron (3 changes)**
1. Part (1) "the parties — firm, ordinary malpractice cover, or client" to "the parties: firm, ...": ACCEPT. The em dash introduces a list and a colon does the same job. The list and the claim are unchanged.
2. Part (3) "one variable — it splits by confidentiality class" to "one variable: it splits ...": ACCEPT. Same reason; the second clause still explains the first.
3. Part (3) "can remain unreachable" to "can stay unreachable": REJECT. "remain" is a plain word here, not a clear tell, so the change is churn.

**humanizer (4 changes)**
1. Part (1) dash to colon: ACCEPT (same edit as quiron 1).
2. Part (2) closing line "workers twice over — slower formation, weaker bargaining power" to "workers twice over: slower ...": ACCEPT. This is outside the arrow chain, and the colon introduces the two items that "twice over" refers to.
3. Part (3) dash to colon: ACCEPT (same edit as quiron 2).
4. Part (3) "those least able to pay — small firms, solos, junior drafters — while" to "those least able to pay (small firms, solos, junior drafters), while": ACCEPT. Parentheses replace the paired dashes with the same word order, the same list and the same claim.

**unslop (4 changes)**
1. Part (1) dash to colon: ACCEPT (same edit as above).
2. Part (2) closing line dash to colon: ACCEPT (same edit as humanizer 2).
3. Part (3) "one variable — it splits" to "one variable. It splits": REJECT in favour of the colon. The colon keeps the explanatory link between the two clauses, and the other two candidates agree on it.
4. Part (3) "lands on those least able to pay — small firms, solos, junior drafters — while" to "lands on small firms, solos, junior drafters, who are least able to pay, while": REJECT. It reorders the persona's "decisive fact": the main object becomes the list, and "least able to pay" becomes a relative clause. Humanizer 4 removes the same dashes without reordering.

Net from the candidates: 4 edits (part 1 colon; part 2 "twice over" colon; part 3 colon; part 3 parentheses). Every remaining em dash in v4 is in the title heading or inside a quotation (ABA 512 competence quote; pass-2 "Skipped" quote), so all are protected.

## (b) Own cold-read changes

Quotation punctuation, following the coordinator's instruction that a comma or period inside the quotation marks must match the source. Each quotation was compared with its source; results are in (e). Two did not match and were corrected:

1. Part (7) `"access follows privilege-risk tolerance and capital," that small firms` to `"access follows privilege-risk tolerance and capital", that small firms`. In the source (`setup-2026-12-08-shocks-exploratory/supplement/displaced/memo.md` line 25), "capital" is followed by a colon, not a comma. The comma was moved outside the marks.
2. Part (7) `"pay premiums they cannot spread or drop AI leverage," that formation paths` to `"pay premiums they cannot spread or drop AI leverage", that formation paths`. The source (supplement line 23) has " → the efficiency gap ..." after "leverage", not a comma. The comma was moved outside the marks.

Not changed, because the source has the same punctuation at that point:
- `"diverge by employer capital,"`: the supplement (line 27) reads "formation paths diverge by employer capital, and no source ...". The comma is in the source.
- Periods inside the marks that the source also has: ABA 512 "...as required by Model Rule 1.1." (p. 4, followed by footnote 15); "...into such a GAI tool." (followed by footnote 34); "These concepts also apply to GAI providers and tools."; "segregate privileged documents."; Rule 1.6(c) "...of a client."; supplement "...not on any vendor." (line 21); pass-2 "the map treats checking cost as one variable." (line 15); pass-2 "Skipped: ... who bears loss." (line 71).
- Every other quotation in v4 closes its marks with no punctuation inside, or puts the comma or period outside the marks. Moving punctuation outside never misquotes. Example: Heppner "did not direct [Heppner] to run Claude searches", where the source has `."` and the memo keeps the period outside.

No other cold-read change. I found no AI vocabulary, filler, stacked hedges or signposting outside protected text. The nested parenthesis in part (2) is awkward, but it is Michael's protected wording, so I left it.

## (c) Checker outputs

**`tokcheck.py memo-v4-base.md memo-v4.md`**: HARD CHECKS PASS (exit 0). urls, quoted strings, numbers, ids and headings ok; Citations table identical; labels "not established" 5/5, "our inference" 4/4, "assume" 1/1, "post-hoc" 1/1. The two quotation-punctuation moves do not register as a change to quoted strings, because only the comma moved.

**`tokcheck.py memo-v1.md memo-v4.md`**: HARD CHECKS FAIL (5), exit 1. Every LOST item is covered:
- LOST urls: federalstatelaw.com (sourcing fix 5 and fix 13), harvardlawreview.org (fix 7, fix 13), proskauer.com (fix 8, fix 13). gibsondunn.com is no longer lost, because the coordinator addendum in build-v4-note.md restored its row.
- LOST quoted strings: "not protected" (fix 7: the opinion's own words replace the HLR wording); "ChatGPT (and other generative AI programs) are tools, not persons" (fix 8: extended with the court's qualifying clause); "to an adversary or in a way likely to get in an adversary's hand" (fix 8: now inside the longer quotation "the work-product waiver has to be ..."); the outsourcing quote "when outsourcing ..." (fix 2: now begins "recognize that when outsourcing ..."). The same explanations are in build-v4-note (f).
- LOST numbers: 028079, 04, 0899, 318, 64562667, 81, 830, 842309, 915 are digit runs of the old v1 receipt hash (fix 11, plus the coordinator addendum's new hash d79bf3b5...). 23 comes from the HLR "23 March 2026" row, which fix 13 removed. (20 is no longer lost: the restored Gibson Dunn row carries "20 February 2026".)
- DIFF headings: build-v4-note (b), standard headings.
- DIFF Citations table: fix 1 (LawNext label), fix 5 and fix 13 (Rule 1.6 row), fix 13 (TechCrunch label; HLR and Proskauer rows removed), and the sourcing-note coordinator addendum (Heppner ECF 27 row). The build-note coordinator addendum covers the Gibson Dunn row, and build-v4-note (a) item 12 / (h) 1 covers the Dahl row (kept).
- Labels: "our inference" 3 to 4 (added by fix 4, build-v4-note (f)); none lost.

## (d) Claims whose meaning or hedge strength moved

None in substance. The closest is part (3):
- before: "transition cost lands on those least able to pay — small firms, solos, junior drafters — while capitalized buyers of compliance capture the gain."
- after: "transition cost lands on those least able to pay (small firms, solos, junior drafters), while capitalized buyers of compliance capture the gain."
The words, order and claim are the same. Parentheses make the list read as slightly more of an aside than the dashes did. I judged that this does not weaken the claim, because "those least able to pay" is still the object and the list still names who they are.

## (e) Gate, banned words, quotation spot-checks

- Gate: `gate-v4.txt`, passed true (receipt_intact; pinned_skill 140a4d60ec04; resolvers arxiv, crossref, openalex; required sections; 7 links, no problems). **exit 0.**
- Banned-word grep (`probab|likel|odds|\bvot|\brank|percent chance`): one hit, part (5), "in a way likely to get in an adversary's hand". It is inside the Warner quotation and is the court's wording, not a forecast. Acceptable.
- Quotation spot-checks, using `qfind` over the extracted text after normalising quote marks and whitespace (SCRATCH/src/ and the earlier memos). All words match. Checked:
  - ABA 512 (lawnext.txt): the task-dependent quote, the competence quote (lines 136 and 170-171, across a footnote break, ending "Model Rule 1.1.15"), the informed-consent quote, the outsourcing quote ("recognize ... representation", source followed by ".53"), "These concepts also apply to GAI providers and tools", "segregate privileged documents": all found.
  - Rule 1.6(c) (rule16/aba_ia_20241230_raw.txt): found, followed by a period.
  - Heppner (heppner/akin.txt, OCR): "publicly available AI platform", "were not protected ... work product doctrine", "communicated with a third-party AI platform", the nested "could have had no "reasonable expectation ..." with Claude", "did not direct [Heppner] to run Claude searches", the "Had counsel directed ..." dicta, "prepared by or at the behest of counsel", footnote 3 "even if certain information ... any other third party": all found.
  - Gibson Dunn (gibson/page.txt): "may have been different": found.
  - Warner (warner/cl94.txt): the "work-product waiver" quote and the "tools, not persons, even if ..." quote: both found, each followed by a period in the source, with the memo's punctuation outside the marks.
  - TechCrunch (techcrunch/tc.txt): "$5.8 million seed round led by Sequoia", "an actual law firm using AI to provide legal services", "has hired lawyers who use its internally developed AI software": all found.
  - Earlier memos: supplement lines 21, 23, 25, 27 and pass-2 lines 15, 71 confirm the part (7) quotations word for word. Two trailing commas were not in the source and were corrected; see (b).

## (f) For Michael to decide

1. "diverge by employer capital," keeps its comma inside the marks because the source has a comma there. The other part (7) quotations now put the comma outside, so if you want one consistent style, move this comma outside too. Either form is accurate.
2. The open items in build-v4-note (h) still stand and are untouched here: whether to keep the Dahl row (no body claim cites it); Heppner footnote 3; the Warner closing sentence; the Internet Archive capture of Op. 512; and C45 ("The map names vendors only as World B indemnitors"), which is unchecked against the map.
3. The header says "The duty stays with licensed lawyers." That is v1 wording and is kept as in the base. The protected-items list in the brief uses "The professional duty stays with licensed lawyers." I did not change it, and tokcheck counts 0/0 for that label in both files. Decide whether the standard sentence is wanted.
4. Every retained claim still needs your own disposition (retain, revise or reject).
