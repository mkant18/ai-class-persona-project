# Build note v4-base: builders

Built from memo-v1.md with the fix list (sourcing-v4-note.md section c) and Michael's restorations. No length limit applied. Files: memo-v4-base.md, gate-v4-base.txt (exit 0, first attempt, so no attempt-1 file), this note.

## (a) Fix list
1. C9 applied (E2 sentence, journal wording, 58%-88%).
2. C22 applied (E1 Citations row names the copy: "copy hosted by LawNext, byte-identical to the ABA-hosted file as archived by the Internet Archive").
3. C45 applied (Basis paragraph: LawNext copy sentence).
4. C28 applied (Heppner: memorandum of 17 Feb 2026 following a bench ruling on 10 Feb 2026).
5. C30 applied ("read one related ruling in full").
6. C25 applied ("publicly available AI platform").
7. C29 applied ("a client's own use of a publicly available AI platform").
8. C33 applied (X1 read directly from a scanned copy, OCR checked against page images).
9. C41, 10. C42, 11. C43, 12. applied exactly as written.
13. PARTLY applied. Resolver steps paragraph replaced as written, plus "(checked_at 2026-12-10T22:34:58Z)" added because Brief B rule 4 asks for checked_at. Hash: the fix list says use the file sha256sum (a67b6dbb...); Brief B rule 4 says use the receipt's `receipt_sha256` field (a6270503...). The two conflict; I followed the brief and used a6270503ef8190aab382610de54b3829207e4b88f02720448b00883fcea45f1b. The gate passes with it (it checks the internal hash). Michael or the coordinator may want the sha256sum value instead.
14. C5 applied: "Card tags C103 and C105 are not checked against the card." appended to Gaps; tags unchanged.
15. C35 no text change (decision for Michael, see (h)).
Citations rows: all six rows (E1, E2, E4, E5, X1, X1 docket) match the note; the X1 docket row is new in v4 (receipt-v4.json has it). The Basis paragraph's X1 docket mark is not discussed there (v1 text kept).

## (b) Structure moves
Only heading words changed to the standard forms: (1) "Who works, who checks, where the loss lands" to "Map placement"; (2) "The causal chain" to "Causal chain"; (5) "Rules bearing on this branch" to "Professional-responsibility and privilege rules via the resolver route"; (6) "Signpost and falsifier" to "Signpost by 2030, and what would show us wrong"; (7) "Difference from earlier memos" to "Difference from our earlier memos". (3) and (4) unchanged. No text moved.

## (c) Methods changes
- Removed: "**Editing:** Sourcing and claim audit by a Claude Sonnet editor, 10 Dec 2026, on Michael's instruction; persona argument unchanged; see sourcing-note.md."
- Removed from the Citations Basis paragraph (editor pass plus pointer): "The editor read each source and compared it to the memo (see sourcing-note.md)."
- Receipt hash and Resolver steps updated (fix 13). Kept: ARS protocol line, Assumptions, "Tools used (original run)" with the coordinator deviation, Disclosure (post-hoc), Gaps.
- Not present in v1 or the original, so not added: the "agents, hooks and tools unavailable, steps done by hand" sentence.

## (d) Persona-specific decisions
None apply to builders (power-critics, displaced, disruptors only).

## (e) Restored vs v3 (present in v4-base, cut in v3)
v3 also dropped the sentence "The editor read each source..." and Editing line; those stay deleted per rule 4. Restored passages:
- (1) "What changes is where the work can be done: sensitive matters move onto private or local model deployments that preserve confidentiality." and "The ruling moves no loss onto a new third-party payer; it moves the cost of compliance, which falls unevenly."
- (2) "clients treat vendor-hosted systems as unusable", "legal-technology vendors sell private or on-premise tiers at a premium, charging for assured confidentiality rather than capability", "large firms buy them", "small firms, sole practitioners and small clients cannot afford per-firm deployments", "Who pays: firms pay for their own deployments; individuals and small clients depend on shared infrastructure ..." and "Affordable delivery and complementary institutions convert capability into usable services [builders-C103];".
- (3) "The map assumes checking tooling is available where the work is", "exactly where the stakes are highest", "Checking cost becomes endogenous to privilege doctrine", "The error risk stays real:".
- (4) "juniors at equipped firms learn to supervise AI on the confidential work that matters; juniors elsewhere build supervision skills on older tooling or none — concentrating the skill they need to stand professionally in firms with capital"; E4/E5 full wording.
- (5) "Its text does not discuss privilege waiver or work product: the only use of "privileged" is in an e-discovery example."; the first Heppner quote "appears to answer a question of first impression nationwide"; "Nothing found through the resolver route locates a privilege rule on this point;" and the full Citations Basis paragraph (minus the editor sentence).
- (6) "so no premium tier emerges and access expands on existing infrastructure."
- (7) the full "it also already said" framing and First/Second/Third list (now with fix-list wording).
- Citations: full row descriptions; Methods: Resolver steps, Assumptions, Tools used, Gaps.

## (f) Checker (tokcheck)
ok urls, quoted strings, ids, all labels. LOST numbers: only fragments of the replaced receipt hash (fix 13). Heading diffs: expected (b). Citations diffs: E1 and X1 rows changed, X1 docket row added (fix 2, receipt-v4). "HARD CHECKS FAIL (3)" is driven by those expected heading, citation and hash differences. Unlisted lost text (words, not tokens): "LawSites", "consumer platform", "public AI platform" (fixes 3, 7, 6). The label "professional duty stays with licensed lawyers" counts 0 in both v1 and v4: v1 says "The duty stays with licensed lawyers." and I did not change it.

## (g) Gate
`gate-v4-base.txt`: passed true, exit 0 (6 links, no problems).

## (h) For Michael
1. Which receipt hash goes in Methods (field a6270503... used here; sha256sum a67b6dbb... per sourcing note).
2. Whether to add Warner, Morgan, Tate (sourcing note f.1) and whether C35 (falsifier vs rulings rejecting waiver for work product) should change; kept v1 scope, nothing added.
3. Whether to cite the Heppner docket in the body (the row is in Citations only).
4. Whether E2 keeps the journal wording (used) or the arXiv wording.
5. "The professional duty stays with licensed lawyers." (rule 2) is not v1's wording; v1's "The duty stays with licensed lawyers." kept.
