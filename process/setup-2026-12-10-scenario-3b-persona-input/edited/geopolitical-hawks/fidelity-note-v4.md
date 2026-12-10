# Fidelity note v4 — geopolitical-hawks (memo-v4.md)

Editor-in-chief: Claude Opus, merge pass under Brief D (v4). I am not the persona. Base: memo-v4-base.md. Files written: memo-v4.md, gate-v4.txt and this note. No length limit or target applied. Method: exact string replacements on the base, each asserted to occur once.

## (a) Per-candidate decisions

**quiron:** no changes to decide. `polish-v4/quiron.md` is byte-identical to `memo-v4-base.md` (`cmp` reports no difference). Its note says it made zero wording changes and reverted the one edit it tried (removing "this opinion says,"). I made a related change myself in my cold read; see (b)2.

**humanizer:** four changes, all em-dash rewrites.
1. Part (1): `third parties — firm, cover and client still bear it — but` → `third parties (firm, cover and client still bear it) but`. **Modified:** I accepted the parentheses and added a comma before "but" (`...bear it), but it shifts capacity`), which the two joined independent clauses need. The whole sentence stays under its "Our inference:" label.
2. Part (2): `private stacks — hyperscale clouds, possibly including foreign-controlled providers (not established) — or exit sensitive work` → `private stacks: hyperscale clouds, ... (not established), or exit sensitive work`. **Rejected:** after the colon, "or exit sensitive work" reads as a third item in the vendor list instead of the other branch of the step ("buy access ... or exit"). That changes the parse of a causal-chain step. Inside the arrow chain the dash pair does real work.
3. Part (3): `two axes — check cost, loss location — cannot` → `two axes (check cost, loss location) cannot`. **Accepted:** it removes a dash pair and keeps the exact words and meaning.
4. Part (6): `on equal terms — then no dependency node forms.` → `on equal terms, then no dependency node forms.` **Rejected:** the comma joins the clauses badly and leaves "then" hard to read. One dash left in a long memo is not a tell.

**unslop:** four changes, all em-dash rewrites.
1. Part (1): `third parties. Firm, cover and client still bear it, but it shifts capacity` **Rejected:** the period splits the inference into a second sentence, and "Firm, cover ... capacity" then falls outside the "Our inference:" label. That breaks a protected label scope. I used the humanizer form instead.
2. Part (2): `private stacks, namely hyperscale clouds, ... (not established), or exit sensitive work`. **Rejected:** it adds a word ("namely"), the "or exit" branch can still be misread as a list item, and the base dash pair is clearer in the arrow chain.
3. Part (3): `two axes, check cost and loss location, cannot`. **Rejected:** it adds "and" and turns the axis pair into a comma appositive. The humanizer parentheses keep the exact words, so I took those.
4. Part (6): `on equal terms. Then no dependency node forms.` **Rejected:** "Then" at the start of a sentence reads as time order, not consequence. Base kept.

Net from the candidates: 2 humanizer changes taken (1 as is, 1 modified); 0 from unslop; 0 from quiron (none offered).

## (b) My own cold-read changes

1. Part (2) arrows, step order and the "(not established)" labels are unchanged. Every "our inference" and "not established" label stays attached to the step it covers.
2. Part (5), double attribution. Base: `It also says that, because many of today's self-learning GAI tools "are designed ... of a client," this opinion says, "a client's informed consent is required ..."`. New: `Because many of today's self-learning GAI tools "are designed ... of a client," the opinion also says, "a client's informed consent is required ..."`. Reason: the base names its source twice in one sentence ("It also says that ... this opinion says"), and "this opinion" in the memo's own voice reads as if the memo were the opinion. The build note (h4) and the quiron note (c1) both flagged this sentence. Both quotations, their punctuation and "also" are kept; no content added. Fix 4 in the sourcing note asked for the join "this opinion says", so this departs from that wording. See (f).
3. Part (7), step-8 punctuation fix. Base: `"state standards could ossify into protective regulatory moats."` New: `"state standards could ossify into protective regulatory moats".` Reason: the source (pass-2 memo, `process/setup-2026-12-08-shocks-exploratory/pass2-portable/geopolitical-hawks/memo.md` line 29) reads `...regulatory moats — the card's own strongest objection`, with no period after "moats". The period goes outside the marks.
4. Not changed, by instruction: the part (5) provenance sentence "the editor checked these quotations against page images (pp. 1, 2, 6, 7) and OCR text from a law-firm copy" stays, because it discloses that the Heppner quotations were checked against images and OCR, not a text layer. Methods is byte-identical to the base. It cites `receipt_sha256` f9ab955a...627a, which matches the field in receipt-v4.json. I added no editor, model, Qwen, OpenRouter, skill or deslop wording.
5. Em dashes remain on six lines: the title (heading, protected), the pair in part (2) (kept, see (a)), the one in part (6) (kept), the ones inside quotations in parts (5) and (7) (protected), and the one in Methods (protected). I made no further changes so as not to overshoot.

## (c) Checker outputs

`python3 -I SCRATCH/tokcheck.py memo-v4-base.md memo-v4.md`: urls, quoted strings, numbers, ids, headings and the Citations table are all ok. Label counts are unchanged ('not established' 6/6, 'our inference' 6/6, 'assume' 9/9, professional-duty sentence 1/1, 'post-hoc' 1/1). **HARD CHECKS PASS** (exit 0). The moved period is outside what the checker compares, since it strips trailing punctuation from quoted strings.

`python3 -I SCRATCH/tokcheck.py memo-v1.md memo-v4.md`: HARD CHECKS FAIL (4), exit 1. These are the same four items as in the build note (f), and each one is covered:
- LOST quoted strings:
  - the Heppner "lawyer's agent" quotation in its old form: sourcing fix 7 (C18), build note (a)7;
  - "reserves the right ... 'third parties.'" (now `'third parties,' including ...`): fix 8 (C19), build note (a)8;
  - "the written privacy policy to which users of Claude consent" (now inside the longer fix-8 quotation): fix 8 (C19).
- LOST numbers:
  - 0, 04, 05, 20, 55 (old verify timestamp) and 1097995, 143, 2106, 4383, 47238, 87, 93 (fragments of the old receipt hash): fix 13, build note (a)13;
  - 9 (page 9 dropped from the reading limits): fixes 6 and 13.
- DIFF headings: the five renamed part headings, build note (b) "Structure moves".
- DIFF Citations table: the E1 and H1 rows, per the sourcing note's v4 Citations rows (section c), build note (f).
- 'our inference' 5 → 6: fix 1 (C2).

No LOST item comes from this merge pass.

## (d) Claims whose meaning or hedge strength moved

None in substance. Two wording shifts to note:
- Part (1). Before: `the ruling does not shift loss to new third parties — firm, cover and client still bear it — but it shifts capacity`. After: `the ruling does not shift loss to new third parties (firm, cover and client still bear it), but it shifts capacity`. The parenthetical makes "firm, cover and client still bear it" look slightly more like an aside, but the claim and its "Our inference:" label are unchanged.
- Part (5). Before: `It also says that, because ... "...of a client," this opinion says, "a client's informed consent is required ..."`. After: `Because ... "...of a client," the opinion also says, "a client's informed consent is required ..."`. Attribution to Opinion 512 and both quotations are unchanged. No hedge changed.

## (e) Gate, banned words, quotation spot-check

- Gate: `python3 -m scripts.ars_portable check-memo --memo E/memo-v4.md --receipt E/receipt-v4.json`: passed true. All five checks ok: receipt_intact, pinned_skill 140a4d60ec04, resolver_calls (arxiv, crossref, openalex, semantic-scholar), required_sections, citations_match_receipt (6 links, no problems). **exit 0** (gate-v4.txt).
- Banned-word grep `probab|likel|odds|\bvot|\brank|percent chance`: no hits (grep exit 1).
- Quotation spot-check (step 8, punctuation inside marks checked against the source):
  1. ABA 512 competence quotation ("a lawyer's reliance on ... Model Rule 1.1"): matches `SCRATCH/src/aba512/lawnext.txt`. The source text has a page break between "without" and "an appropriate degree" and footnote 15 after "1.1"; the memo has no punctuation inside the marks. OK.
  2. ABA 512 consent quotations ("are designed ... of a client," / "a client's informed consent ... such a GAI tool."): match lawnext.txt. The source has a comma after "client" and a period after "tool" (before fn. 34), so the punctuation inside the marks matches. Footnote 34 quotations ("as of the publication of this opinion", "may change in ways that would alter our conclusion.") also match. OK.
  3. Heppner "Had counsel directed Heppner to use Claude, ... within the protection of the attorney-client privilege.": matches `SCRATCH/src/heppner/akin.txt` (law-firm OCR copy). The period is in the source. OK.
  4. Heppner "not merely because Heppner ... 'third parties,' including 'governmental regulatory authorities.'": matches akin.txt. The ellipsis stands for "Anthropic collects data on both users' "inputs" ... to "train" Claude, and that". The comma after "third parties" and the period after "authorities" are both inside the marks in the source. OK.
  5. NALP "essentially flat, increasing by just 0.4%": matches `SCRATCH/src/nalp-recruiting/pr.txt`. OK.
  6. Part (7) supplement quotations ("The ruling itself — ... treat it as a hypothetical shock." and "capacity policy — privilege protection becomes an industrial-policy question"): match `process/setup-2026-12-08-shocks-exploratory/supplement/geopolitical-hawks/memo.md`. The source has a period after "shock", and in the second quotation the period is already outside. OK.
  7. Part (7) pass-2 quotations: "the card favors reciprocal safeguards only where compliance is inspectable" matches with no punctuation inside. "state standards could ossify into protective regulatory moats" had a period inside the marks that the source lacks. **Moved outside** ((b)3).

## (f) For Michael to decide

1. Part (5) double-attribution rewrite ((b)2). This departs from the join "this opinion says" that sourcing fix 4 specified. To revert, restore the base wording: `It also says that, because many of today's self-learning GAI tools "are designed ... of a client," this opinion says, "a client's informed consent ..."`.
2. Carried over unchanged from build-v4-note (h):
   - whether to keep the E2 and E8 Citations rows, which the body does not cite;
   - whether to keep Heppner (H1, not on the evidence sheet);
   - whether to mention that post-Heppner trial courts diverge (dossier S2; not added);
   - the fix-10 quotation ending;
   - the part (5) sentence "the editor checked these quotations ...". It is kept here on the coordinator's instruction as a provenance disclosure, but it is the memo's only editor-voice sentence in the body.
3. The em-dash pair in part (2) and the single dash in part (6) were kept on purpose ((a)). Both candidates' rewrites made the chain step ambiguous.
