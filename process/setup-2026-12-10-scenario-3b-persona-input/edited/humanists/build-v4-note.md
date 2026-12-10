# Build note v4-base: humanists (editor, Brief B v4, 10 Dec 2026)

Files: memo-v4-base.md (built from memo-v1.md by a script; no v2/v3 wording used), gate-v4-base.txt (exit 0), gate-v4-base-attempt-1.txt (exit 2, kept). `wc -w` memo-v4-base.md: 1290 (record only).

## (a) Fix-list items (sourcing-v4-note.md section c)
1. [C3] applied (part 1): "reliance on AI output "without ... output" could violate the competence duty in Model Rule 1.1, in the opinion's words;".
2. [C7, C22] applied (part 5): "E1 (ABA Formal Opinion 512, a frozen-sheet item; marked verified on a live link only) connects ...".
3. [C22] applied (part 5): "The sourcing editor added one narrower court ruling ... (R1, an editor-assigned id) ... memorandum of 17 Feb 2026, ECF No. 27; bench ruling 10 Feb 2026; marked verified on a live link only)". Note: this puts "sourcing editor" in the body, as the fix list requires.
4. [C21] applied in part ONLY: "(our reading of the branch)" added. The optional Heppner conditional-dicta sentence ("might arguably be said to have functioned ...") NOT added: the note calls it optional and it widens the argument; v1 scope kept. Open choice for Michael.
5. [C24, C25] applied (part 5): the "not established" sentence about other rulings is replaced by the Warner (R2) and Morgan (R3) sentence; "Arizona/Utah reforms: not established on the evidence sheet." kept. Warner and Morgan are named in the body, so R2 and R3 have Citations rows.
6. [C26] applied (part 6): "beyond Heppner (R1) and the work-product rulings noted above (R2, R3), addressing". Changes the falsifier's baseline; flagged below.
7. [C12] applied: comma outside the closing quote after "0.4%".
8. [C14, C30, C31, C32] applied: "305 reporting offices and firms"; commas outside the quotes in part 7; "[T]raining diverges... Which forms better judgment is not established." (source ends that sentence with a period, inside the marks).
9. [C35, C36] applied with two deviations: (i) receipt hash. Brief rule 4 says to use the receipt's `receipt_sha256` field (754493...aed); the fix list says the file sha256 (231d7d...c89). Memo gives the field value as "receipt sha256" and the file sha256 in parentheses, so both appear. (ii) The fix's clause "the sourcing editor compared each against its text (see sourcing-v4-note.md)" NOT applied, because brief rule 4 says to delete editor-pass sentences and any "see sourcing-note.md". I also added "(checked_at 2026-12-10T22:51:27Z)" to the resolver steps line, as rule 4 asks for the checked_at.
10. [C2-C10] applied: Citations rows from section (c), 7 rows. Marks equal receipt-v4.json (all "verified"). One deviation: row 5 in the note carries a docket-page URL (courtlistener.com/docket/...) that is not in refs-v4.json; the gate failed on it (attempt 1), so I dropped that parenthetical ("court-stamped scan" kept).
11. [C27] E2 row kept (v1 scope), labelled "listed, not cited in the body". Open choice.
Not applied: C11 optional "(World B; World C only narrowly)" precision (optional; v1 scope).

## (b) Structure moves
Only headings renamed: Work, checking, loss -> (1); Causal chain -> (2); Where the map is wrong -> (3); Juniors -> (4); Rules bearing on this branch -> (5); Signpost and falsifier -> (6); What changes from my earlier memos -> (7). No text moved. The run-in "Signpost:" label in (6) kept unchanged.

## (c) Methods changes
Removed: "Sourcing and claim audit by a Claude Sonnet editor, 10 Dec 2026, on Michael's instruction; persona argument unchanged; see sourcing-note.md." and "the editor read each and compared (see sourcing-note.md)". Replaced the receipt/resolver text per fix 9 (see a.9). Gate sentence now names gate-v4-base.txt (later steps may rename). Kept: ARS protocol line, resolver steps, assumptions, gaps, not-established-style gaps line, post-hoc disclosure, "Isolation was not enforced by tooling", "Deviations: none." The sentence that the skill's agents, hooks and tools were unavailable is in neither v1 nor the original; not added.

## (d) Persona-specific decisions
None apply to humanists.

## (e) Restored vs v3 (present in v4-base, cut in v3)
- Header: "Packet items carry evidence IDs; anything absent from the packet is marked "not established."" and "No likelihood, probability or ranking language is used."
- (1) "The work stays with supervised lawyers; checking is unchanged; monetary loss stays with the parties — firm, malpractice cover, or client." and "and no indemnity restores confidentiality" and "that mark means a reachable copy, not that the opinion addresses privilege".
- (2) "and vendors pivot to private-deployment products" and the whole "The card's distinction applies: ... now with money attached." sentence.
- (3) "3b's loss bypasses both payers" kept as in v1 and ", so the map cannot place it".
- (4) full "Training diverges: juniors at firms funding private deployments learn assisted practice under confidentiality; elsewhere they learn waiver-prone use or no use."
- (5) "the opinion also addresses confidentiality ..." wording, "the court held that ...", "Through the resolver route" is NOT restored (fix 2 replaced it).
- (7) "My pass 1 and pass 2 memos" with the "tooling capability splits along firm resources" quote, "the duty stays with licensed lawyers,", "Stated plainly,", the supplement's capability-split and training-divergence wording.
- Methods: "Assumptions: ..." sentence, "Round: ...", "frozen evidence sheet as supplied (E1–E8), ROB-DT-P001 framework attribution only", "no packet source on vendor-processing case law or local-model risk allocation", "not cited by name in the body, and given no links".
- Citations: the full link set (E1, E2, E4, E5, R1) plus R2, R3 new.
- v3's editor-pass Deviations text is NOT restored (decision 6).

## (f) Checker (tokcheck, v1 vs v4-base)
LOST url: akingump.com Heppner link, replaced by the courtlistener PDF (fix 10). LOST quote "training diverges... Which forms better judgment is not established": now "[T]raining diverges...", fix 8. LOST numbers 107, 165, 18, 2473, 429, 45, 5279, 580, 73, 9, 90: digits of the old receipt hash c107f7bb... and of "HTTP 429" (the 429 clause now reads "rate-limit or budget errors"), both replaced per fix 9. "not established" label count 7 -> 6: the two Heppner-adjacent "not established" sentences about other rulings collapsed into fix 5, which names R2 and R3 instead (and keeps one for Arizona/Utah). Heading and Citations diffs expected. All other labels equal.

## (g) Gate
gate-v4-base.txt: passed true, exit 0. Attempt 1 exit 2 (docket URL not in receipt), kept as gate-v4-base-attempt-1.txt.

## (h) Michael must decide
1. The "not established" sentence about other rulings is corrected (Warner, Morgan named); keep that, or soften without naming them. Signpost baseline widened (fix 6).
2. Heppner conditional dicta sentence (fix 4): not included.
3. E2 row: listed but not cited in the body; keep or cut.
4. Optional World C precision (C11): not added.
5. Receipt hash: field value vs file sha256 (both given).
6. Body now says "The sourcing editor added ..." (fix 3), while Methods carries no editor sentence; confirm that is wanted.
7. Human claim disposition for every claim remains open.

## Coordinator addendum (10 Dec 2026)
- **Receipt hash.** Methods cites only the receipt's own `receipt_sha256` field (7544…), as the original memos do. The parenthetical with the file sha256 and the attempt-1 file was removed. Both files stay in the folder. The gate was rerun.
- **Provenance.** The body provenance clause "The sourcing editor added…" is kept. It tells the reader that the Heppner material did not come from the persona. This is the same choice as in the other personas, and it is listed for Michael.
