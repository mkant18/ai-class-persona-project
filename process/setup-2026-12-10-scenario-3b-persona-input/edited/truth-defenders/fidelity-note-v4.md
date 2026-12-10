# Fidelity note v4: truth-defenders

Editor-in-chief merge (Opus), not the persona. Base: memo-v4-base.md. Output: memo-v4.md. No length limit or target; `wc -w` not used as a criterion. Methods is byte-identical to the base (including the receipt's own `receipt_sha256` e8b0eff5...8749e, which matches the `receipt_sha256` field in receipt-v4.json).

Candidates present: polish-v4/quiron.md, polish-v4/humanizer.md (attempt 2; attempt 1 failed upstream and wrote nothing), polish-v4/unslop.md. All three are whole and gate-clean per their notes. Quiron skill file read at SCRATCH/ext/repo/SKILL.md (the brief's ext/quiron/repo path does not exist).

## (a) Per-candidate decisions (word diff against the base)

### quiron (2 changes; 0 accepted)
1. Part (4) "reports, for example, that total offer volume" -> "reports that ...": REJECT. "for example" marks the 0.4% figure as one illustration of the release's contents; dropping it narrows scope (reads as if that one figure is the whole basis for "no AI cause"). Not a tell.
2. Part (6) "a decision that preserves contestability" -> "keeps contestability": REJECT. In the legal register "preserve" means protect against loss (as in "preserve privilege", a term of art used in parts 2 and 7); the falsifier is a decision that stops contestability from being lost. "Keeps" weakens that sense and reads less naturally. Not a clear tell.

### humanizer, attempt 2 (3 changes; 3 accepted)
1. Part (1) "Loss stays with the parties — firm, ordinary cover, client;" -> "parties: firm, ...": ACCEPT. Em-dash tell; the colon introduces the same list; meaning unchanged. (Same change as unslop 2.)
2. Part (3) "the cure — private models — keeps that view closed" -> "the cure (private models) keeps ...": ACCEPT. Em-dash pair; the parenthetical keeps the same apposition. Preferred to unslop's commas (see unslop 4).
3. Part (6) "preserves contestability — verification logs disclosable while model internals stay protected — splitting record from tool" -> "preserves contestability (verification logs disclosable while model internals stay protected), splitting record from tool": ACCEPT. Em-dash pair; the parenthetical keeps the gloss attached to "contestability"; the falsifier is unchanged.

### unslop (5 changes; 1 accepted, 1 modified, 3 rejected)
1. Part (1) "check the work; what moves is where it runs:" -> "check the work. What moves is where it runs:": REJECT (accepted at first, then reverted). In the base, the sentence-final "(our inference, not sourced)" covers the whole sentence, including "Supervised lawyers still do and check the work". After the split, that clause would stand as its own unlabelled sentence, which changes the label's scope.
2. Part (1) em dash -> colon after "parties": ACCEPT (same as humanizer 1).
3. Part (1) "custody infrastructure, absorbed by firms and passed to clients" -> "which firms absorb and pass to clients": REJECT. The participial phrase is not a tell; the change only rewrites working prose (overshoot).
4. Part (3) "the cure, private models, keeps": MODIFIED to humanizer's parentheses. Same tell removed; commas would read close to a list.
5. Part (6) "contestability, verification logs disclosable while model internals stay protected, splitting record from tool": REJECT in favour of humanizer 3. With commas the gloss becomes an ambiguous absolute phrase and could read as a separate condition.

Refusals recorded by the candidates (quotations, Methods, "might arguably"/"merely" inside the Heppner quote, the title's em dash, "privilege-preserving"/"preserve privilege" as legal vocabulary, "It does not make the assumed ruling real; the assumed ruling stays hypothetical.") all agree with the protected list. No candidate touched a protected item.

Part (2): unchanged. The arrows, step order and the labels "This chain is our inference; no step in it is sourced or established", "Incentives (our inference)", "Who pays (our inference)" stay attached as in the base.

## (b) Own cold-read changes
- Part (5) Heppner: `"acted on his own."` -> `"acted on his own".` (coordinator note, step 8). The source sentence goes on: "Here, there is no dispute that Heppner acted on his own when he created the AI Documents." (Memorandum p. 12; OCR text in SCRATCH/src/heppner/akin.txt, page image viewed by the sourcing editor). The period is not in the source at that point, so it moved outside the marks. The quoted words are unchanged.
- No other change. A cold read found no further clear tells outside quotations and protected text. Left on purpose: "It does not make the assumed ruling real; the assumed ruling stays hypothetical." (Michael's decision 2, protected); v1's full quotations; "Our reading:" / "Our inference:" run-ins (labels); the title's em dash (heading).

## (c) Checker outputs
1. `tokcheck.py memo-v4-base.md memo-v4.md`: HARD CHECKS PASS. urls, quoted strings, numbers, ids, headings and Citations table all ok. Label counts unchanged: not established 5/5, our inference 12/12, assume 7/7, professional duty 1/1, post-hoc 1/1, designed commitment 0/0, not read or checked 0/0. (The checker strips a trailing period from quoted strings, so the "acted on his own" fix leaves the string set unchanged.)
2. `tokcheck.py memo-v1.md memo-v4.md`: HARD CHECKS FAIL (6). This output is byte-identical to `tokcheck.py memo-v1.md memo-v4-base.md`, so the merge adds no LOST item. Each LOST item and what covers it:
   - LOST url `web.archive.org/web/2024/...rule_1_6...`: fix-list item 8 (MR16 link replaced by the 20241230033746 capture); build note (a) 8.
   - LOST quoted "Large Legal Fictions": the E2 Citations row in sourcing-v4-note section (c) (full title); build note (a) "Citations rows".
   - LOST quoted "between 58% of the time with ChatGPT 4 and 88% with Llama 2", "specific, verifiable questions about random federal court cases", "varying performance across jurisdictions, courts, time periods, and cases": fix-list item 3 (C11-C13, journal-text quotations); build note (a) 3.
   - LOST quoted "Ordinarily, ... or its representative": fix-list item 5 (C26; the quote now runs on through the parenthetical); build note (a) 5.
   - LOST quoted "any nonprivileged matter ... needs of the case": fix-list item 6 (C29; the quote is extended); build note (a) 6.
   - LOST numbers 1203, 24, 345, 607, 78, 79, 9, 94: fragments of the v1 receipt hash c37c48cc...; fix-list item 11 (C50, new receipt hash); build note (a) 11. LOST number 2025: from the old E4 row "NALP press release on 2025 law-student recruiting", replaced by the section (c) E4 row; build note (a) "Citations rows" and (f).
   - DIFF headings: build note (b) (heading renames only).
   - DIFF Citations table: the six rows from sourcing-v4-note section (c); build note (a) "Citations rows".
   - LESS "not established" 6 -> 5: fix-list item 4 (C38, "is not established by the text I read" -> "is not decided" plus the conditional p. 7 quote); build note (a) 4. The same claim stays labelled under "Not established:" after the Citations table.

## (d) Claims whose meaning or hedge strength moved
None. All four changes in memo-v4.md are punctuation only (three em-dash replacements plus the quotation-mark period). The "(our inference, not sourced)" labels and the claims they cover stay attached as before:
- "Loss stays with the parties: firm, ordinary cover, client; ..." keeps its sentence-final label.
- "the cure (private models) keeps that view closed" sits inside "our inference is that ..." as before.
- The part (6) falsifier: same condition, same gloss.
- The Heppner quote change moves a period only.

## (e) Gate, banned words, quotation spot-check
- Gate: `python3 -m scripts.ars_portable check-memo --memo .../truth-defenders/memo-v4.md --receipt .../truth-defenders/receipt-v4.json` -> passed; receipt_intact, pinned_skill (140a4d60ec04), resolver_calls (arxiv, crossref, openalex), required_sections, citations_match_receipt (6 links, no problems) all ok. **exit 0** (gate-v4.txt).
- Banned words (`grep -niE 'probab|likel|odds|\bvot|\brank|percent chance'`): 1 hit, part (5): "outweighs its likely benefit" inside the verbatim FRCP 26(b)(1) quotation. That is the rule's text, not a probability claim. Kept.
- Quotation spot-check (grep against SCRATCH/src/, whitespace normalized), with the punctuation at the closing mark:
  1. ABA 512 (aba512/lawnext.txt): "the lawyer is fully responsible for the work on behalf of the client." Source has the period. Match. "Before lawyers input ... outside the firm." Source has the period. Match. "...competent representation as required by Model Rule 1.1" (source has "1.1" and then footnote 15; the memo's comma sits outside). Match.
  2. Model Rule 1.6 (rule16/aba_ia_20241230_raw.txt): 1.6(c) "...relating to the representation of a client." Source has the period. Match. 1.6(a) ends "paragraph (b)" with the comma outside (source has a period). Match.
  3. FRCP 26 (frcp26/lii_rule26.txt): "...insurer, or agent)" (comma outside; source "agent). But"), "...under Rule 26(b)(1)" (source ";"), "...by other means." , "...concerning the litigation." and "...outweighs its likely benefit." (source has a period each time). Match.
  4. Dahl (dahl/oup_ia.txt, journal text): "...more prominent legal jurisdictions" (comma outside; source has a comma) and "trends across ... and cases" (period outside; source has a period). Match.
  5. NALP (nalp-recruiting/pr.txt): "essentially flat, increasing by just 0.4%" (comma outside; source continues "as c..."). Match.
  6. Heppner (heppner/akin.txt, OCR of ECF No. 27): "...or the work product doctrine." , "sets forth the reasons for the Court's ruling." , "Had counsel directed ... attorney-client privilege." , "inapplicable on its face" all match, with the source's periods. **"acted on his own."** had a period that the source does not have at that point (source: "acted on his own when he created the AI Documents"). Fixed to `"acted on his own".` (see b).
  7. Part (7): "an evidentiary caste system" matches the original `truth-defenders/memo.md` line 35 wording ("evidentiary caste system"). The other part (7) quotations come from the earlier memos the sourcing note checked (C34-C37); unchanged from the base and all with punctuation outside the marks.

## (f) For Michael to decide
- Nothing new from this merge. Open items carry over from build-v4-note.md (h): E2 attribution route; Dahl bespoke-firm-model passages; naming other post-Heppner trial-level rulings; ABA 512 informed-consent point; part (7) affordability inference next to the supplement's "smaller actors substitute cheaper local models"; disposition of every retained claim.
- Optional: the brief's PROTECTED list writes "The professional duty stays with licensed lawyers."; the base (and v1 and the original) read "Professional duty stays with licensed lawyers." Kept as in the base.
