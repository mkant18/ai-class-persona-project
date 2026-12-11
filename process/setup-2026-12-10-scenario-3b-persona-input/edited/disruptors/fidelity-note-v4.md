# Fidelity note v4: disruptors memo-v4.md (editor-in-chief, 10 Dec 2026, Brief D v4)

Base: memo-v4-base.md. Output: memo-v4.md. No length limit applied. `wc -w`: base 1824, v4 1819 (record only). All accepted changes are punctuation/connective edits that replace unquoted em dashes; no word of claim, hedge, label, source, number, quotation, heading, Citations row or Methods text changed. Methods is byte-identical to the base (checked with `diff`).

Candidate provenance: quiron.md is attempt 2 (attempt 1 failed upstream and wrote nothing, per the coordinator). humanizer-note.md was saved as SKILL-note.md and renamed by the coordinator; content unchanged. All three candidates existed and were well-formed.

## (a) Per-candidate decisions

Word diffs: `git diff --no-index --word-diff=plain memo-v4-base.md polish-v4/<c>.md`.

### quiron (2 changes; 0 accepted)
1. Part (1) "still do and check the work" -> "still do the work and check it": REJECT. Not an AI tell; the original persona wording (also in $D/disruptors/memo.md) is plain English. Rhythm preference only.
2. Part (5) "Through the resolver route the only professional-responsibility source found is E1" -> "The only professional-responsibility source found is E1": REJECT. Dropping the qualifier widens the scope of a sourcing statement (found by what search); the heading does not reliably carry scope into the sentence. Protected scope.

### humanizer (4 changes; 2 accepted as written, 1 accepted in the unslop form, 1 accepted)
1. Part (1) "parties to the matter — firm, malpractice cover, or client" -> colon: ACCEPT. Em-dash tell; colon introduces the same list; meaning unchanged. (Same as unslop 1.)
2. Part (3) "two axes — checking cost and loss location" -> colon: ACCEPT. Same reason. (Same as unslop 2.)
3. Part (3) "A World-A-looking practice — cheap task-specific checks, loss on the parties — can sit" -> "practice with cheap task-specific checks and loss on the parties can sit": MODIFY, taking unslop's comma-bracketed version (below). Without commas the phrase reads as restrictive and runs on; the commas keep it as the defining aside it was.
4. Part (6) "commons — public interoperability, portable calibration records, real exit — so entry costs fall" -> "commons (public interoperability, portable calibration records, real exit), so entry costs fall": ACCEPT. Removes paired dashes; the parenthesis keeps the list as an aside to "commons" and the main clause ("so entry costs fall") intact. Preferred over unslop 5.
- Its refusal of the part (6) "(5)) — or a statute" dash: noted; unslop changed it (see below).

### unslop (5 changes; 3 accepted, 2 superseded/rejected)
1. Part (1) colon: ACCEPT (same as humanizer 1).
2. Part (3) colon: ACCEPT (same as humanizer 2).
3. Part (3) "A World-A-looking practice, with cheap task-specific checks and loss on the parties, can sit": ACCEPT. Removes paired dashes; "with" plus commas keeps the aside non-restrictive. See (d).
4. Part (6) "see part (5)) — or a statute" -> "see part (5)), or a statute": ACCEPT. The comma after the closing parenthesis reads as continuing the signpost list ("a reported decision ..., or a statute"); the editor-note parenthetical itself is untouched. Meaning unchanged.
5. Part (6) "commons: public interoperability, portable calibration records, real exit, so entry costs fall": REJECT in favour of humanizer 4. A colon list followed by ", so" blurs where the list ends and makes "real exit, so entry costs fall" read as one item.
- Unslop's refusals (quotes, title, Citations, "chokepoint", "entirely"): agreed.

## (b) My own cold-read changes

None. Cold read of the base found no further clear tells in unprotected prose. Remaining em dashes (11) are all in the title, inside quotations (E1 "output—could violate"; pass-2 quote "gatekeeper — roles"), or in Citations rows: all protected. Considered and left: "We now state the test plainly" (persona voice, not a tell); "Editor addition (10 Dec 2026)" and "read by the editor" in part (5) and Citations (body/Citations text, not Methods; already flagged by build-v4-note (h)5 for Michael).

## (c) Checker outputs

Run 1: `python3 -I SCRATCH/tokcheck.py memo-v4-base.md memo-v4.md`

```
ok urls / quoted strings / numbers / ids / headings / Citations table identical
ok labels: not established 9/9, our inference 5/5, designed commitment 1/1, not read or checked 0/0, assume 4/4, professional duty stays with licensed lawyers 1/1, post-hoc 1/1
HARD CHECKS PASS
```

Run 2: `python3 -I SCRATCH/tokcheck.py memo-v1.md memo-v4.md` -> "HARD CHECKS FAIL (4)"; output identical to the v1-vs-v4-base run in build-v4-note (f). Every LOST/DIFF item is covered:
- LOST quote "This is not merely ... users of Claude consent": sourcing-v4-note fix list F7 (C19-C21); quotation now continues inside the marks, words unchanged.
- LOST quote "True unless the private route ...": F10 (C29) ("true" lower-case).
- LOST quote "must fully consider ... agents": F3 (C14) (trailing " ..." inside the quote).
- LOST numbers 0; 10457; 36; 495; 6691422; 71; 7555728; 893; 95849: fragments of the old receipt hash; F11 (C38, Methods) and build-v4-note (c) (receipt_sha256 field of receipt-v4.json).
- DIFF headings: build-v4-note (b) (run-in labels converted to `## (n)` headings).
- DIFF Citations table (E1, E3, E4, E9, E10 rows): F1 (C4) for E1; build-v4-note (a) "Citations table: rows exactly from the note" for the others.
- Label 'assume' 3 -> 4 (gained, not lost): build-v4-note (f).
No unexplained loss. My edits introduce nothing into run 2 (run 1 is clean).

## (d) Claims whose meaning or hedge strength moved even slightly

No claim, hedge or label moved. Closest cases, quoted for audit:
- Part (3) before: "A World-A-looking practice — cheap task-specific checks, loss on the parties — can sit entirely on a monopolist's stack." After: "A World-A-looking practice, with cheap task-specific checks and loss on the parties, can sit entirely on a monopolist's stack." The aside still defines what "World-A-looking" means; "with ... and" joins the two features the dashes listed. No change in strength.
- Part (6) before: "self-hostable commons — public interoperability, portable calibration records, real exit — so entry costs fall". After: "self-hostable commons (public interoperability, portable calibration records, real exit), so entry costs fall". Same list, same attachment. (The original persona memo and v1 used dashes here; build-v4-note (e) quotes it in parentheses only as a restoration label.)
- Part (6) before: "see part (5)) — or a statute that does the opposite". After: "see part (5)), or a statute that does the opposite". The alternative signpost is unchanged.

## (e) Gate, banned words, quotation spot-checks

Gate: `python3 -m scripts.ars_portable check-memo --memo .../memo-v4.md --receipt .../receipt-v4.json` -> passed (receipt_intact, pinned_skill ARS 140a4d60ec04, resolver_calls arxiv/crossref/openalex/semantic-scholar, required_sections, citations_match_receipt: 6 links, no problems). **exit 0**. See gate-v4.txt.

Banned-word grep `probab|likel|odds|\bvot|\brank|percent chance`: no hits (grep exit 1).

Quotation spot-checks (whitespace and curly-quote normalized; sources under SCRATCH/src/):
1. E1 "regardless of the level of review the lawyer selects, the lawyer is fully responsible for the work on behalf of the client": found in aba512/lawnext.txt. OK.
2. E1 "must fully consider their applicable ethical obligations, ... to supervise their employees and agents": found in aba512/lawnext.txt. OK.
3. E1 "without an appropriate degree of independent verification or review of its output—could violate the duty to provide competent representation": found in aba512/lawnext.txt, split across a page break by footnote 8 and the "Formal Opinion 512 4" running head ("a GAI tool's output—without [fn 8 / page 4] an appropriate degree ..."). Words match. OK.
4. E3 "has secured a $5 million insurance policy covering the work of our agents" and "backed by Lloyd's of London": found in crosby/post.txt. OK.
5. E4 "80% of offers resulted from employer sponsored recruiting", "total offer volume for summer 2026 2L programs was essentially flat, increasing by just 0.4%", "eight in 2025, down from nine in 2024": found in nalp-recruiting/pr.txt. OK.
6. E9 "were not prepared at the behest of counsel" and the long "This is not merely because ... 'governmental regulatory authorities,'" quote: found in heppner/akin.txt (OCR text of Document 27, filed 02/17/26; cl652138.txt is the empty extraction of the image-only scan). Words match; inner double quotes are rendered as single quotes per F7. Observation only: the source ends that sentence "authorities." and the memo closes the quotation with "authorities,'" (comma for sentence flow). This is base text from F7, protected, not changed by me; see (f).

## (f) For Michael to decide

1. Heppner quote end punctuation: source "authorities." vs memo "authorities,'" (F7 wording). Strict quotation practice would put the comma outside the marks or end the quote at "authorities". Not changed (protected).
2. Carried from build-v4-note (h), unchanged here: Shealy/Fontainebleau naming in part (5); Methods hash convention (kept as the receipt's own `receipt_sha256` field, as in the original memos, per your instruction); E9d row; optional F2 locators, NALP 80/20 caveat, Heppner fn 3; "Editor addition"/"read by the editor" wording in part (5) and Citations.
3. Part (4) "because entrants are the ones buying access" kept, per your decision.

## Coordinator addendum (10 Dec 2026)
The Heppner privacy-policy quotation in part (5) ended with a comma inside the quotation marks ("...'governmental regulatory authorities,'"). The source ends that phrase with a period. The coordinator closed the quotation after the source words and moved the comma outside: `'governmental regulatory authorities'", and on work product`. The quoted words are unchanged. The gate was rerun (`gate-v4.txt`).
