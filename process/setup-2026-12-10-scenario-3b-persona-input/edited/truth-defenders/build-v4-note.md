# Build note v4-base: truth-defenders

Editor assembly, not the persona. Start: memo-v1.md. No length limit applied; `wc -w` of memo-v4-base.md = 2188 (record only).

## (a) Fix list (sourcing-v4-note.md section c)
- 1 (C4) applied: "(our inference, not sourced)" added to the loss sentence.
- 2 (C7) applied: "Who pays (our inference):".
- 3 (C11-C13) applied exactly; leading text "The map also implies private hosting keeps verification workable;" kept, new text lowercase.
- 4 (C32, C33, C36, C38) applied in both parts: "A real ruling, the only one I read, is narrower"; "granted from the bench on 10 February 2026"; the new memorandum sentences and the conditional p. 7 quote. Side effect: the v1 phrase "is not established by the text I read" is replaced by "is not decided" as the fix list writes it. The same claim stays labelled "Not established" under the Citations table, so the label count in the checker drops 6 to 5; the claim itself keeps its label.
- 5 (C26) applied. 6 (C29) applied. 7 (C31) applied.
- 8 (MR16 link) applied in the body and in the Citations row (Internet Archive capture 20241230033746).
- 9 (C42) applied. 10 (C43) applied.
- 11 (C50) applied with a deviation under the coordinator notes: Methods cites only the receipt's own `receipt_sha256` (e8b0eff5...8749e); the file hash and the "file hash of receipt-v4.json" parenthetical are left out; refs-v1.json became refs-v4.json and receipt-v1.json became receipt-v4.json; the "Status marks copied from receipt-v4.json:" line is in place; the "see sourcing-v4-note.md" sentence is deleted with the editor sentence (see c).
- 12 (C51) applied: hosting gap parenthetical.
- Citations rows: the six rows from section (c) as written; line after the table: "whether Heppner extends to AI use directed by counsel (the memorandum comments on it only conditionally);".
- Not applied: nothing.

## (b) Structure moves
Only heading renames: 1 -> "(1) Map placement", 2 -> "(2) Causal chain", 3 -> "(3) Where the map is wrong", 4 -> "(4) Juniors", 5 -> "(5) Professional-responsibility and privilege rules via the resolver route", 6 -> "(6) Signpost by 2030, and what would show us wrong", 7 -> "(7) Difference from our earlier memos". Text under each heading unchanged apart from the fixes. v1 had no bold run-in labels.

## (c) Methods changes
Removed: "Sourcing and claim audit by a Claude Sonnet editor, 10 Dec 2026, on Michael's instruction; persona argument unchanged; see sourcing-note.md." Also removed from the resolver line: "the editor also read E1, E4, MR16, FRCP26 and HEPPNER and compared the quoted passages." (an editor-pass sentence). Resolver line now has checked_at 2026-12-10T23:01:36Z and "arxiv, crossref, openalex (openalex for E2 only)"; semantic-scholar not listed (it did not answer). Kept: protocol line, "Verified means indexed or reachable", Assumptions, Gaps (with fix 12), post-hoc disclosure, card line, ARS claim packet deviation, original author's tools. Nothing added about editors, models, OpenRouter, polish or deslop. v1 and the original have no "hooks/tools unavailable" sentence and no designed-composite statement beyond "Card: Truth Defenders v0.1", so none added.

## (d) Persona-specific decisions
Truth-defenders has none in the brief. Per instruction: "It does not make the assumed ruling real; the assumed ruling stays hypothetical." kept; full quotations from v1 kept (fix-list corrections applied to them); v1's scope kept. Left out: the optional CourtListener docket page link (receipt does not carry it; the ECF No. 27 PDF row already identifies the source).

## (e) Restored vs v3 (v3 had cut; v4-base has, from v1)
- Part 1 content: "Loss stays with the parties ... (our inference, not sourced)."; "what moves is where it runs"; "firm or client controls"; "absorbed by firms".
- Part 2: "general counsel and risk committees"; "on-premises vendors sell compliance, not accuracy"; "Incentives (our inference): lawyers preserve privilege; firms shift cost to clients; local vendors market safety, not correctness."; "Who pays (our inference): ..."
- Part 3: "The map frames the split (sub-question 2) commercially; this card reads it evidentially."; the full "discoverable" and "Surveillance" passage; the E2 passage (now the fix-3 text with fuller quotations).
- Part 4: "The recruiting data in the evidence sheet show no AI cause:" and the full NALP sentence.
- Part 5: the ABA 512 summary sentence; full competence quote "without an appropriate degree of independent verification or review of its output—could violate ..."; "the lawyer is fully responsible ..."; the Rule 1.6 risk-evaluation quote; "The rule is a duty of confidentiality; its text does not mention AI or evidentiary waiver."; full 1.6(a) and 1.6(c) quotes; full 26(b)(3)(A), (B) and 26(b)(1) quotes; the substantial-need exception quote; the full Heppner holding quote, the "not confidential ... privacy policy" quote, the finding that the documents were not prepared at the behest of counsel because Heppner "acted on his own"; "It does not make the assumed ruling real; the assumed ruling stays hypothetical."
- Part 7: the full pass 1/pass 2 quote "splits into private-model firms (who can prove their evidence chain) and everyone else (who cannot) — sub-question 2's split, read as an evidentiary split, not a vendor choice".
- Citations: full source descriptions and the "Not established" line; Methods "Assumptions", "Gaps", the original author's tools sentence.
Count: 7 groups of restorations, about 25 passages.

## (f) Checker
LOST urls: old MR16 archive URL (fix 8). LOST quoted strings: "Large Legal Fictions" (Citations E2 title now longer), the three Dahl strings (fix 3), "Ordinarily, ... representative" (fix 5 inserts the parenthetical inside the quote; the quotation now includes it), "any nonprivileged matter ... needs of the case" (fix 6 extends the quote). LOST numbers 1203, 2025, 24, 345, 607, 78, 79, 9, 94: fragments of the old receipt hash and the old MR16/E4 descriptions replaced by the v4 hash, row text and URL. Headings and Citations table differences expected. "not established" 6 to 5: see fix 4.

## (g) Gate
exit 0 (gate-v4-base.txt); six links, no problems; resolvers answered arxiv, crossref, openalex.

## (h) For Michael to decide (from sourcing note f; v1 scope kept, no new position)
1. E2 attribution: journal text via the fix-3 quotations (applied), or the arXiv v2 abstract with a new arXiv row.
2. Whether to add the Dahl bespoke-firm-model passages (not added).
3. Whether to name other post-Heppner trial-level rulings (not added; text says "the only one I read").
4. Whether to add ABA 512's informed-consent point (not added).
5. Whether to keep the part (7) affordability inference given the supplement's "smaller actors substitute cheaper local models" (both now stated).
6. Disposition of every retained claim.
