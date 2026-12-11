# Build note v4: disruptors memo-v4-base.md (editor, 10 Dec 2026, Brief B v4)

Built from memo-v1.md plus the fix list of sourcing-v4-note.md section (c). No length limit applied; no style polish. `wc -w` of memo-v4-base.md: 1824 (record only).

## (a) Fix-list items
All applied exactly as written; each old string occurred exactly once.
- F1 (C4): E1 Citations row replaced by the row in the note (LawNext faithful mirror).
- F2 (C2): "reliance on, or submission of, a generative-AI tool's output". The optional locator "(E1, pp.3-4; verified)" was NOT applied (optional).
- F3 (C14): trailing " ..." added inside the E1 summary quote.
- F4 (C16): "ABA guidance on the Model Rules, not binding law by itself".
- F5 (C5): "established in the sources read for this memo". (The note's heading calls this F5 for C5; the NALP fix is F6.)
- F6 (C12): "and, separately, for summer 2025 programs, ... the release gives no respondent count, reports no AI cause". Optional 80/20 comparability addition NOT applied.
- F7 (C19-C21): Heppner memorandum/bench-ruling wording and full privacy-policy quote, with inner quotes as single quotes as the note specifies.
- F8 (C19, C26): "the federal district ruling on point is"; E10 sentence replaced and the four named rulings added (Morgan, Assini, Tate, Warner). Shealy and Fontainebleau NOT named (Michael's open choice; see (h)).
- F9 (C28): part (6) editor note replaced ("district-court memorandum ... 820 F. Supp. 3d 292, not checked against a reporter").
- F10 (C29, C32): "true unless" lower case; "had already noted the split".
- F11 (C38): Methods receipt, refs-v4.json, receipt-v4.json references. See (c) for the hash.
- Citations table: rows exactly from the note, except the optional E9d row (see (d)).

## (b) Structure moves
Bold run-in labels converted to `## (n) Title` with the brief's standard titles; label words dropped, body text unchanged: "Work, checks, loss." -> (1) Map placement; "Where the map's predicted direction is wrong." -> (3) Where the map is wrong; "Junior hiring and training." -> (4) Juniors; "Professional-responsibility and privilege rules bearing on the branch." -> (5); "Signpost and disconfirmation." -> (6); "Where this differs from or adds to our earlier 3b memos." -> (7); "Causal chain." -> (2). Title line and header paragraph kept.

## (c) Methods changes
- Removed sentence: "Sourcing and claim audit by a Claude Sonnet editor, 10 Dec 2026, on Michael's instruction; persona argument unchanged; see sourcing-note.md." (and thus F11's "see sourcing-v4-note.md" has no target and was not applied).
- Hash: protocol line uses the receipt's `receipt_sha256` field (7b4fd539...a017), as the brief says. The sourcing note says to cite the file `sha256sum` (20a81519...5b7c). The two differ; the gate checks the field and passes. F11's literal replacement was therefore changed to the field value, and the "(receipt-v4.json)" parenthetical was not added. Michael to confirm which hash convention he wants.
- "receipt-v1.json" mentions changed to "receipt-v4.json" (two places). refs line now says "refs-v4.json (E1-E4, E9, E9d, E10)" per F11; E9d was checked by the receipt but is not cited in the memo.
- No sentence about the Claude Code agents/hooks/tools being unavailable exists in v1 or the original; nothing added. No coordinator-deviation disclosure exists in the original either. Kept: assumptions line, "not established" list, post-hoc disclosure, isolation line, card/version.

## (d) Persona/Michael decisions applied
- disruptors part (4): "because entrants are the ones buying access" kept as in v1.
- E9d docket link: the receipt marks it unverified (HTTP 403), and the opinion link already identifies the case, so the docket link and the optional E9d Citations row are left out of the memo. Links in the memo (6) match the receipt (gate: 6 links, no problems).

## (e) Restored vs v3 (present in v4-base, cut in v3)
- Header: "Position unchanged: entry, exit and portable tools first; openness counts only if it produces usable agency, not a new monopoly." and "The ruling's existence and status: not established."
- (1) "regardless of the level of review the lawyer selects, the lawyer is fully responsible for the work on behalf of the client"; "firm, malpractice cover, or client"; Crosby "has secured"; Testudo "backed by Lloyd's of London"; "the page does not state the policy's scope, limits or exclusions, and it concerns Crosby's own agents, not private-stack hosts or privilege waiver".
- (2) "who pays: firms fund stack capital and operation; small clients without in-house teams pay through prices; error loss still lands on the parties, who now bear it while renting the tools from a gatekeeper"; "low-cost tools weaken one monopoly, and on that commitment the ruling hands another firm the chokepoint"; "a designed commitment... not a source".
- (3) "A World-A-looking practice — cheap task-specific checks, loss on the parties"; "roles the map does not separate".
- (4) "80% of offers resulted from employer sponsored recruiting"; the "eight in 2025, down from nine in 2024" figure (now with the F6 separation); "covers summer programs, not all entry-level hiring".
- (5) "The duty frame is therefore already in place before any ruling."; the full E1 summary quote; "and on work product that the documents "were not prepared at the behest of counsel""; "the text treats independent verification or review of output as part of competence"; the not-a-lawyer's-supervised-tool distinction in full.
- (6) "(public interoperability, portable calibration records, real exit)" and "openness producing usable agency, which is our own standard".
- (7) full quoted text of pass 2 and pass 1 passages and the exit-not-price paragraph.
- Citations: full row descriptions for all sources.
- Methods: "Isolation is self-reported, not enforced"; the E2 sentence ("E2 appears ... as checked; no body argument depends on it..."); "nothing is reported verified beyond it"; "the ruling happens exactly as stated, though its status is not established".

## (f) Checker output (tokcheck, memo-v1 vs v4-base)
urls ok; ids ok; labels ok (not established 9/9, our inference 5/5, designed commitment 1/1, assume 3->4, professional duty 1/1, post-hoc 1/1). LOST items, all explained:
- Quote "This is not merely ... users of Claude consent": now continues inside the quotation marks (F7); text unchanged, closing mark moved.
- Quote "True unless the private route ...": now "true unless" (F10, C29).
- Quote "must fully consider ... agents": now ends "agents ..." (F3).
- Numbers 0, 10457, 36, 495, 6691422, 71, 7555728, 893, 95849: fragments of the old receipt hash (F11).
Heading and Citations diffs expected. "HARD CHECKS FAIL (4)" is the tool's summary of those four explained diffs; no unexplained loss.

## (g) Gate
exit 0 (receipt intact, ARS 140a4d60ec04, four resolvers, Citations and Methods present, 6 links, no problems). See gate-v4-base.txt. No attempt-1 file.

## (h) Michael must decide
1. Names Shealy and Fontainebleau (contrary trial-level rulings) in part (5)? Not added.
2. Which receipt hash to cite in Methods (`receipt_sha256` field, used, versus file `sha256sum` the sourcing note suggests).
3. Header "ruling's existence and status: not established" kept as is; E9d row dropped (could be restored as unverified).
4. Optional: F2 page locators, NALP 80/20 comparability caveat, quoting Heppner footnote 3.
5. Methods still mentions "Editor addition" and "read by the editor" in parts (5) and Citations (v1 body text, kept); only the Methods editor-pass sentence was deleted.
