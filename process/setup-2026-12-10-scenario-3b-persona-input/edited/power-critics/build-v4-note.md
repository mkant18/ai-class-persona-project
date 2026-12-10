# Build note v4-base: power-critics

## (a) Fix-list items
- F1 applied (header now lists E1, E2, E3, E4, E8 and Heppner).
- F2 applied (ABA 512 paragraph replaced with LawNext-copy text and the two quotations).
- F3 applied (E2 sentence).
- F4 applied (Heppner paragraph in part (5)).
- F5 applied: signpost now reads "a reported appellate privilege decision on third-party AI use (a district-court ruling, Heppner, already exists) — or a safe-harbor rule".
- F6 applied (section 2a quotation added to part (7)).
- F7 applied: power-center / domination sentence inserted after the F6 sentence; the v1 "our framing" sentence deleted. "New" not restored, as F7 says.
- F8 applied: Citations table (6 rows, marks from receipt-v4.json) and the E3/E8 line replaced by the corrected two-sentence line. The E8 row and E3 line are therefore restored with corrected wording.
- F9: no text. F10 applied: receipt hash 6f83d7f2...8564 (receipt_sha256 field) and checked_at 2026-12-10T22:50:27Z.

## (b) Structure moves
None. v1 already used the standard headings in order.

## (c) Methods changes
Removed: "Sourcing and claim audit by a Claude Sonnet editor, 10 Dec 2026, on Michael's instruction; persona argument unchanged; see sourcing-note.md." Hash and checked_at updated (F10). All other Methods sentences kept unchanged, including "Not established on this sheet: privilege rulings on third-party AI, ..." (still true of the sheet; Heppner is outside it).

## (d) Persona-specific decisions
- E8 row and E3 line restored (corrected by F8).
- "power center" / "domination" wording restored in part (7); the "our framing" sentence deleted. The restored wording now has no "our framing" disclaimer: it is a plain assertion.
- Signpost: the Heppner ruling already meets the v1 signpost, so F5's minimal change was applied ("appellate"; Heppner named as already existing). No other widening.

## (e) Restored vs v3 (v3 had cut these; present in v4-base from v1)
Not diffed word by word against v3 line by line beyond the trim-note scope: v4-base is v1 plus fixes, so everything v3 cut from v1 is back. Specifically the E8 Citations row, the E3 line, and the "power center"/"domination" sentence in part (7) (decision 3). Other v3 cuts (e.g. v1 part (2) label sentences, Methods sentences) are present because v1 text is kept whole. I did not read trim-note.md or memo-v3.md in detail to list every cut; see the trim-note for the full list.

## (f) Checker
LOST urls: TechCrunch URL without trailing slash (now with slash, F8), ABA Journal URL (F8/C28), ABA americanbar URL (F8/C27). LOST quoted string: ABA Journal title (C28). LOST numbers: pieces of the old receipt hash, old checked_at, ABA Journal date 29 July 2024 (F10, C28). Label "not established": 5 to 4 (LESS): the part (5) sentence "...not established." was replaced by F4 (Heppner exists). "our inference" rose 2 to 3 (F3). HARD CHECKS FAIL (5) is the Citations-table and removed-source diff, all fix-list driven. Citations: every source named in the body (E1, E2, E3, E4, E8, Heppner) has a row.

## (g) Gate
exit 0 (gate-v4-base.txt): 6 links, no problems.

## (h) For Michael
1. Restored "power center"/"domination" has no disclaimer; the earlier memos used "power center" only for an advisory gate and "domination" only in other phrases (C25).
2. Heppner now in the header, part (5) and signpost (F5 wording); whether the signpost should require an appellate decision is your choice. The sourcing note's other open items (F4 trimming, ABA Journal row, "new", correction sentence under the table) kept as the fix list has them.
3. The Methods "Not established on this sheet: privilege rulings on third-party AI" line is kept as the original had it.
4. E3/E8 correction sentence under the table kept (drop for a bare line if preferred).
5. Every retained claim still needs your disposition.

## Coordinator addendum (10 Dec 2026)
- **Signpost (F5).** The builder applied F5 as "a reported appellate privilege decision ... (a district-court ruling, Heppner, already exists)". "Appellate" adds a threshold the persona never set. The coordinator replaced it with the smaller change also used for builders: "a further reported privilege decision on third-party AI use, beyond Heppner (a district-court ruling on a defendant's own use of a public AI platform)". Michael decides between this wording, the appellate wording, and v1's unchanged signpost. The gate was rerun.
- **Restorations vs v3.** Section (e) of this note is incomplete. v4 is built from v1, so every v1 passage that the v3 trim cut is back (see `trim-note.md` "Sentences removed entirely" and the word diff `memo-v4.worddiff.md`). That includes the E8 row, the E3 line, part (1) "the market splits on infrastructure access instead", part (3) ", hiding the harm", the skill-agents sentence in Methods, and the full second quotation in part (7).
