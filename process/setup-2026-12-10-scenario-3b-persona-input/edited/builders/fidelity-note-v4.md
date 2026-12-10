# Fidelity note v4: builders (merge of polish candidates onto memo-v4-base)

Editor-in-chief pass per Brief D (v4). Inputs: memo-v4-base.md, build-v4-note.md, polish-v4/{quiron,humanizer,unslop}.md and notes, sourcing-v4-note.md, receipt-v4.json, refs-v4.json, memo-v1.md, ../../builders/memo.md (fidelity only). All three candidates were present and well-formed; each passed its own gate. Output: memo-v4.md, gate-v4.txt, this note. No length limit applied.

## (a) Per-candidate decisions

Word-diffs run with `git diff --no-index --word-diff=plain memo-v4-base.md polish-v4/<c>.md`. Only parts (1), (2), (4) and, for humanizer, (5) were touched by any candidate.

### quiron (3 changes)
1. (1) "legal work — the firm, its cover, or the client" -> "legal work: the firm, ..." ACCEPT. Removes a list-introducing em dash; the colon carries the same apposition; meaning unchanged.
2. (2) "shared infrastructure — bar-funded, university-hosted, or public-interest private inference" -> "shared infrastructure: bar-funded, ..." ACCEPT. Same reason. The arrow chain before it is untouched; the extra colon follows the "Who pays:" label, which reads fine.
3. (4) "or none — concentrating the skill ..." -> "or none, concentrating the skill ..." MODIFY. The dash goes, but a dangling sentence-final participle stays (a tell humanizer and unslop both flag). Used the edit in (b) below instead.

### humanizer (4 changes)
1. (1) dash -> comma ("legal work, the firm, its cover, or the client") REJECT. With a comma the phrase reads as a four-item list ("the legal work" becomes a fourth party); the colon (quiron/unslop) avoids this.
2. (2) dash -> colon. ACCEPT (same as quiron 2).
3. (4) "none — concentrating" -> "none, which concentrates" MODIFY. The intent is right (resolve the -ing tail) but "which" attaches to "none", so the clause seems to say that having no tooling concentrates the skill. Replaced with the wording in (b).
4. (5) "it was read directly from a scanned copy with no text layer (the text was read by OCR checked against the page images)" -> "the editor read it directly ... (OCR text checked against the page images)" REJECT. This sentence is fix-list item 8 [C33], applied verbatim. Passive voice here is not a clear tell. The rewrite also adds a second "the editor" in body text and changes what the parenthetical says was checked.

### unslop (4 changes)
1. (1) dash -> colon. ACCEPT (same as quiron 1).
2. (2) dash -> comma ("shared infrastructure, bar-funded, university-hosted, or ...") REJECT. With a comma, "shared infrastructure" looks like the first item of a four-item list rather than the thing the three examples specify.
3. (4) "none — concentrating" -> "none, which concentrates" MODIFY (same as humanizer 3).
4. (4) "no future hiring: neither source's text discusses AI." -> "no future hiring; neither ..." REJECT. The colon gives the reason for the claim ("show no AI cause ... because neither discusses AI"). A semicolon loosens that link, and the colon is not a tell here.

Net: accepted 2 from quiron (1 modified), 1 from humanizer (2 modified/rejected in substance, 1 rejected), 1 from unslop (1 modified, 2 rejected). The (1) and (2) changes are shared across candidates.

## (b) My own cold-read changes

1. (4), the one modification: "juniors elsewhere build supervision skills on older tooling or none — concentrating the skill they need to stand professionally in firms with capital." -> "juniors elsewhere build supervision skills on older tooling or none, so the skill they need to stand professionally concentrates in firms with capital." Same causal relation (the split concentrates the skill in firms with capital). No new facts. Still labelled by the following "Inference; nothing on the sheet covers it."

Cold read of the rest of the base: no other clear tells. Protected and left alone: the title em dash, the em dashes in Citations rows, part (2)'s arrows and order, all "our inference"/"not established" labels with their scope, the frame paragraph, and all of Methods. Methods is byte-identical to the base, including the double blank line before **Gaps:** and the `receipt_sha256` value a6270503... (per instruction; the gate confirms it).

Part (2): arrows and order identical to the base (6 arrows, same steps). Labels: base 4 / v4 4 for both "our inference" and "not established", and each stays on the same step.

## (c) Checker outputs

`python3 -I SCRATCH/tokcheck.py memo-v4-base.md memo-v4.md`:
```
ok urls / quoted strings / numbers / ids / headings / Citations table identical
ok labels: 'not established' 4/4, 'our inference' 4/4, 'designed commitment' 0/0, 'not read or checked' 0/0, 'assume' 5/5, 'professional duty stays with licensed lawyers' 0/0, 'post-hoc' 1/1
HARD CHECKS PASS
```

`python3 -I SCRATCH/tokcheck.py memo-v1.md memo-v4.md`: HARD CHECKS FAIL (3). Every item is covered:
- LOST numbers "0; 08; 270826; 31; 35074; 55; 60; 705; 771; 8279; 82895; 96 ...": fragments of the old v1 receipt hash ef60be08... These were replaced under fix-list item 13 (sourcing-v4-note (c)) and build-v4-note (a) item 13.
- DIFF headings (1), (2), (5), (6), (7): build-v4-note (b), the standard heading forms.
- DIFF Citations table: E1 row = fix-list item 2 [C22] and build-v4-note (a) item 2. X1 row and the new X1 docket row are copied from "Citations rows exactly as they should appear in v4" in sourcing-v4-note (c), as recorded in build-v4-note (a) ("Citations rows ...").
- 'our inference' 3 -> 4 is a gain, not a loss: fix-list item 11 [C43] ("this memo states the consequence on our inference").
- No LOST urls, quoted strings or ids.

## (d) Claims whose meaning or hedge strength moved

None in substance. One wording change touches a claim, so it is recorded here:
- Before: "juniors elsewhere build supervision skills on older tooling or none — concentrating the skill they need to stand professionally in firms with capital."
- After: "juniors elsewhere build supervision skills on older tooling or none, so the skill they need to stand professionally concentrates in firms with capital."
The causal reading is the same, and the "Inference" label that follows still covers it. "so" makes explicit the consequence the participle already implied, so the hedge strength is unchanged.

## (e) Gate, banned words, quote spot-checks

Gate: `gate-v4.txt`, passed true, **exit 0** (receipt_intact, pinned_skill 140a4d60ec04, resolver_calls 4, required_sections, citations_match_receipt 6 links / no problems).

Banned-word grep `probab|likel|odds|\bvot|\brank|percent chance`: one hit, Methods line 52, "no likelihood estimated; no rankings". This is a disclaimer, not an estimate or ranking. Kept (Methods protected).

Quotation spot-checks (6):
1. E1 "an appropriate degree of independent verification or review of its output": 1 exact match in SCRATCH/src/aba512/lawnext.txt. OK.
2. X1 "appears to answer a question of first impression nationwide": confirmed by eye on the page image SCRATCH/src/heppner/img/p-02.png ("the Court's ruling in this case appears to answer a question of first impression nationwide"). OK. No native text layer; the OCR text file is not in SCRATCH/src.
3. X1 "[h]ad counsel directed Heppner to use Claude, Claude might arguably be said to have functioned in a manner akin to a highly trained professional who may act as a lawyer's agent within the protection of the attorney-client privilege.": confirmed by eye on p-07.png. Exact, apart from the bracketed lower-case [h]. OK.
4. Supplement "neither axis captures this shock", "privilege protection becomes a tiered good", "funded shared private infrastructure is the access answer", "Cheap checking becomes legally unusable exactly where the work matters": each matches exactly (case included) in process/setup-2026-12-08-shocks-exploratory/supplement/builders/memo.md. OK.
5. Unquoted number check: E2's "between 58% ... and 88%" with "when asked a direct, verifiable question about a randomly selected federal court case" matches SCRATCH/src/dahl/oup_ia.txt (journal abstract). E5's 16%, nearly 44%, +10.6% and 305 offices match SCRATCH/src/nalp-lateral/0526research-article-body.txt. OK.

## (f) For Michael

1. Open items from build-v4-note (h) remain unresolved: Warner/Morgan/Tate and C35, citing the Heppner docket in the body, and E2 journal vs arXiv wording.
2. Receipt hash: per the coordinator's instruction, the receipt's own `receipt_sha256` field (a6270503...) is used and was not changed. The sourcing note's fix 13 named the file sha256sum (a67b6dbb...); this conflict is recorded in build-v4-note (a) 13 and (h) 1.
3. The brief's protected phrase "The professional duty stays with licensed lawyers." does not appear. The base (and v1) says "The duty stays with licensed lawyers." I kept the base wording because protected items must match the base. Say if the standard sentence should replace it.
4. Body text keeps "The editor read one related ruling in full" in (5) (fix 5 [C30]; the "editor" there is the sourcing editor, not a polish pass). Decide whether persona body text should refer to an editor at all.

## Coordinator addendum (10 Dec 2026)
After the merge, the coordinator removed one Citations row from memo-v4.md: `| X1 docket — *United States v. Heppner*, CourtListener docket page (optional) | https://www.courtlistener.com/docket/71872024/united-states-v-heppner/ | unverified |`.
- The row was optional. The X1 row already links the ECF No. 27 opinion, which is verified.
- The docket page returned 403 to the resolver, so the row only added an "unverified" mark to a version meant to be clean.
- The Methods resolver sentence still describes the receipt as written, which includes that entry.
- The gate was rerun on the changed file, and `gate-v4.txt` holds that rerun.
