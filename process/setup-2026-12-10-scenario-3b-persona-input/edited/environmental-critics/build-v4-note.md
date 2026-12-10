# Build note v4-base: environmental-critics (editor: Claude Sonnet, 10 Dec 2026)

Built from memo-v1.md plus the fix list in sourcing-v4-note.md section (c). No length limit applied. Only new files written: memo-v4-base.md, gate-v4-base.txt, build-v4-note.md.

## (a) Fix-list items
Applied exactly as written, each OLD string matched once in memo-v1: F1 (C2, C3), F2 (C5), F3 (C4), F4 (C6), F5 (C8), F6 (C9), F7 (C11, C12), F8 (C13, C14), F9 (C16), F10 (C21), F11 (C22), F12 (C23-C27), F13 (C28), F14 (C29), F15 (C34), F16 (C35), F17 (C36, C37, with a punctuation adjustment, see below).
- F16: the comma after `"smallest adequate system"` moved outside the closing quotation mark (the source has no comma there), per coordinator instruction 5.
- F17: the fix text ended the quote with `more directly,"`; the source (pass 1 line 67, pass 2 line 71) has a period there. Sentence split so the quote ends `more directly."` and a new sentence begins "The supplement said private infrastructure is "sited by cost, not consent";". Quoted words unchanged.
- Part 7: `"a two-tier market,"` became `"a two-tier market",` because the supplement has a colon after "market" (comma moved outside the quote). `"...higher unit cost,"` kept: the supplement has a comma there.
- F18 (Dahl/E2): not decided; v1 scope kept, row kept (see (h)).
- F19 (Methods): applied only in part, per coordinator instruction 2 (see (c)).

## (b) Structure moves
Headings renamed to the standard text, body text unchanged under each: (1) Work, checks, loss -> Map placement; (3) Where the map's direction is incomplete -> Where the map is wrong; (5) Rules bearing on the branch -> Professional-responsibility and privilege rules via the resolver route; (6) Signpost -> Signpost by 2030, and what would show us wrong; (7) Difference from earlier memos -> Difference from our earlier memos. (2) and (4) unchanged. Title line and header paragraph unchanged.

## (c) Methods changes
- Removed (quoted): "Sourcing and claim audit by a Claude Sonnet editor, 10 Dec 2026, on Michael's instruction; persona argument unchanged; see sourcing-note.md." Removed from the Tools bullet: "the sourcing editor opened and read E1, E4, E5, L1 and Heppner." Removed from the resolver bullet: "; see sourcing-note.md" (and the F19 pointer to sourcing-v4-note.md).
- ARS line now cites only `receipt_sha256` of receipt-v4.json (a0187c5f...fa48). No file sha256, no attempt-file mention (coordinator instruction 2). The F19 file-hash clause was not used.
- Resolver bullet: F19 text, plus checked_at 2026-12-10T22:46:02Z and the resolvers answered (arxiv, crossref, openalex, semantic-scholar); the v1 sentence "Skill steps requiring agents or tools I lack were run inline." kept. The F19 clause about the docket being marked unverified was dropped with the docket row (see (d)). The F19 clause "every claim was checked ... in sourcing-v4-note.md" was dropped as a pointer to an editor pass.
- Kept: round/card/assumptions bullet, Tools-used bullet (minus the editor clause), post-hoc disclosure. The original has no "not established on this sheet" Methods list and no coordinator-deviation disclosure beyond the post-hoc line, so none added.

## (d) Persona/coordinator decisions
- Heppner CourtListener docket row (receipt mark unverified, HTTP 403) left out of Citations, per coordinator instruction 1. The ECF No. 27 storage row (verified) identifies the case. The memo body does not name the docket page. The receipt still lists heppner_docket as unverified; check-memo passes with 7 links.
- Every source named in the body has a Citations row: E1, E4, E5, L1 (two rows), Heppner (storage row). Dahl/E2 has a row but no body use (see (h)). Warner is not named in the body, so no row.
- Punctuation inside quotation marks checked against sources (see (a)). The header's `"not established."` is the persona's label, not a source quotation; left as in v1.
- power-critics / displaced / disruptors rules: not applicable to this persona.

## (e) RESTORED vs v3 (present in v4-base, cut in v3)
1. "What moves is where inference runs."
2. Loss-bearer sentence in full: "clients lose the protection their materials held; firms pay the migration; and the physical burdens of new private inference ... land on host communities who never see the filings."
3. Part 2 "Firms pay capex and opex; clients pay tier access; host communities carry the uncounted material cost."
4. Part 2 chain steps "in-house counsel face client-confidentiality demands" and "private capacity is sited by cost — power, water, permitting — not consent".
5. Part 2 "siting that concentrates burdens away from beneficiaries is likewise our inference" and the separate inference label on siting.
6. L1 description "which compares energy and carbon per 1,000 inferences across model types" (with the F4 correction).
7. Part 3 "Which dominates is a measurement question; not established here." and "The ruling also need not shrink AI use; it can simply redistribute who can afford protected use."
8. Part 4 "how much depends on vendor tooling and procurement, not doctrine." and "E4 and E5 describe hiring shapes only." and E4 "per office ... down from nine in 2024" (corrected by F7).
9. Part 5 "E1 ties generative-AI use to competence, confidentiality, supervision and independent review of output; it does not discuss privilege or waiver." and the sentence on "evaluate the risks ...", terms of use and privacy policy, vendor-hosted tools (corrected by F10).
10. Part 6 "...and our material objection has no trigger."
11. Part 7 full text of v1 (the "does not claim the supplement held back single-firm migration" sentence, test and demand), with F15-F17.
12. Citations: Dahl/E2 row; full descriptive row text (authors, titles, dates, docket number).
13. Methods: round/card/assumptions bullet, Tools-used bullet (minus editor clause), resolver detail.

## (f) Checker output (tokcheck, memo-v1 vs memo-v4-base)
- LOST quoted strings: "touches data locality, which my card cares about" (F17 extends the quote to "...more directly."); "whether vendors ... not established" (F15 makes it "[w]hether ..."). Both explained.
- LOST numbers: "16%" (F8 gives 16.4%); 18009, 21, 30, 325, 51, 63, 719721216, 7941, 87, 88933 are fragments of the old receipt hash, replaced by the receipt-v4 hash. Explained.
- urls ok; ids ok; labels: "not established" 10 vs 10, "our inference" 6 vs 9 (F2, F5, F6 add), others equal.
- DIFF headings: expected (standard headings). DIFF Citations: expected (sourcing-note rows, docket row not added).

## (g) Gate
gate-v4-base.txt: `check-memo` passed, exit 0 (7 links, problems none). No failed attempt.

## (h) For Michael to decide
1. Dahl/E2: row kept with label "cited, not relied on in the body"; no body sentence uses it (C39, F18). Keep, label or drop?
2. Warner v. Gilbarco (E.D. Mich.): not named; F12 says only that other rulings exist and were not read. Name it (with a Citations row) or not?
3. ABA 512 link: LawNext copy (byte-identical to the Internet Archive capture of the ABA PDF) kept; ABA canonical URL returns 403 to scripts.
4. Docket row omitted; add later if the docket page is reachable.
5. Frozen evidence sheet E5 line "mostly larger firms" is wrong; memo uses the right figures; sheet untouched (errata-E5).
6. Heppner text rests on OCR plus image checks of pages 1 and 11; L1 on an arXiv preprint.
7. Every retained claim still needs your own disposition.
