# Fidelity note v4: humanists (editor-in-chief merge, Brief D v4, 10 Dec 2026)

Inputs: memo-v4-base.md, build-v4-note.md (including the coordinator addendum), polish-v4/{quiron,humanizer,unslop}.md and their notes (all three present, none broken), sourcing-v4-note.md, receipt-v4.json, refs-v4.json, memo-v1.md, ../../humanists/memo.md. Output: memo-v4.md. No length limit; `wc -w` not used as a criterion.

## (a) Per-candidate decisions

Word diffs: `git diff --no-index --word-diff=plain memo-v4-base.md polish-v4/<c>.md`.

**quiron** (3 changes)
1. Part (1) "the parties — firm, malpractice cover, or client" -> "the parties: firm, ...". ACCEPT: the dash introduces a list; a colon carries the same relation; no meaning change.
2. Part (2) "for small clients first — the access objection the card concedes" -> "first: the access objection ...". ACCEPT (this version chosen over the comma variants below): the colon keeps the apposition clear; arrows, step order and the "not established" label in the chain are untouched.
3. Part (7) "duplicated conditions of practice — juniors at firms ..." -> "practice: juniors ...". ACCEPT: the colon introduces the explanation; "our inference" still governs the whole sentence.

**humanizer** (4 changes)
1. Part (1) dash -> colon. ACCEPT (identical to quiron 1).
2. Part (2) dash -> comma ("first, the access objection"). REJECT in favour of quiron 2: the comma reads as a loose list or apposition and makes the reference of "the access objection" less clear.
3. Part (7) dash -> colon. ACCEPT (identical to quiron 3).
4. Part (7) "Stated plainly, this extends ..." -> "This extends ...". REJECT: "Stated plainly," is listed in build-v4-note.md (e) as a v1 wording restored on Michael's "restore cuts" decision; removing it would undo a recorded restoration.

**unslop** (3 changes)
1. Part (1) dash -> colon. ACCEPT (identical to quiron 1).
2. Part (2) dash -> comma. REJECT in favour of quiron 2 (same reason as humanizer 2).
3. Part (7) dash -> colon. ACCEPT (identical to quiron 3).

Refusals recorded by all three candidates (title-heading em dash; Methods "E1–E8"): agreed, both protected and left unchanged.

## (b) Own cold-read changes

1. Header, coordinator note in step 8 (punctuation inside quotation marks must match the source): `marked "not established." Assume` -> `marked "not established". Assume`. The label quoted is "not established" (no period anywhere it is defined or applied in the memo); the period ends the memo's sentence, so it moves outside the marks. The quoted text itself is unchanged. This line is persona wording carried from the original memo.md and memo-v1.md, so it is listed in (f).
2. No other change. Remaining prose read for clear tells: none found that is not protected or a recorded restoration. "Stated plainly," kept (see a, humanizer 4). "preserves" in the card's distinction kept (card claim wording). Part (2) arrows and order identical to the base; every "our inference" / "not established" label stays attached to the step it covers.

Methods: byte-identical to the base (checked with `cmp` on the section from `## Methods` to end of file). Nothing added about editors, models, skills or deslop. The receipt hash cited is the receipt's own `receipt_sha256` field (754493234bc787dbd76c4e6176685ec1bbb6c2c21d749db5df923421e7171aed, confirmed against receipt-v4.json), per the coordinator addendum. The body clause "The sourcing editor added ..." kept as instructed.

Net diff base -> v4 (word diff): `established."` -> `established".`; `parties —` -> `parties:`; `first —` -> `first:`; `practice —` -> `practice:`. Nothing else.

## (c) Checker outputs

`python3 -I SCRATCH/tokcheck.py memo-v4-base.md memo-v4.md`: urls, quoted strings, numbers, ids, headings, Citations table all ok; every label count equal (not established 6/6, our inference 2/2, designed commitment 1/1, not read or checked 1/1, assume 2/2, professional duty stays with licensed lawyers 1/1, post-hoc 1/1). **HARD CHECKS PASS** (exit 0). Run twice with the same result.

`python3 -I SCRATCH/tokcheck.py memo-v1.md memo-v4.md`: HARD CHECKS FAIL (6), all expected and all covered:
- LOST url akingump.com Heppner PDF: replaced by the courtlistener court-stamped PDF; sourcing fix list C2-C10 Citations rows, build note (a) item 10 and (f).
- LOST quote "training diverges... Which forms better judgment is not established": now "[T]raining diverges...", sourcing fix C14/C30-C32, build note (a) item 8 and (f).
- LOST numbers 0, 107, 165, 18, 2473, 429, 45, 5279, 580, 73, 9, 90: digits of the old v1 receipt hash c107f7bb...d0cd9 (the "0" comes from "d0cd9"; the build note's list omits it but its explanation "digits of the old receipt hash" covers it) and "HTTP 429"; sourcing fix C35/C36, build note (a) item 9 and (f).
- DIFF headings: renamed to the seven-part structure; build note (b).
- DIFF Citations table: E1/E2/R1 rows rewritten and R2/R3 added; sourcing fixes C2-C10, C24/C25, C27; build note (a) items 5, 10, 11.
- LESS 'not established' 7 -> 6: the two sentences about other rulings collapsed into the Warner/Morgan sentence; sourcing fix C24/C25, build note (a) item 5 and (f).
None of these is introduced by this merge (base vs v4 is clean).

## (d) Claims whose meaning or hedge strength moved

None. The three dash -> colon swaps change punctuation only; scope, hedges and labels are identical. Before/after for the record:
- (1) "monetary loss stays with the parties — firm, malpractice cover, or client." / "monetary loss stays with the parties: firm, malpractice cover, or client."
- (2) "prices confidentiality out for small clients first — the access objection the card concedes, now with money attached." / "... first: the access objection the card concedes, now with money attached."
- (7) "the sharpest humanist risk is duplicated conditions of practice — juniors at firms that cannot fund private deployments lose ..." / "... practice: juniors at firms ..." (still inside "as our inference rather than a sourced finding").

## (e) Gate, banned words, quotation spot-checks

Gate: `python3 -m scripts.ars_portable check-memo --memo .../humanists/memo-v4.md --receipt .../humanists/receipt-v4.json` -> passed true (receipt_intact, pinned_skill ARS 140a4d60ec04, resolver_calls, required_sections, citations_match_receipt: 7 links, problems none). **exit 0**; saved in gate-v4.txt.

Banned-word grep (`probab|likel|odds|\bvot|\brank|percent chance`): one hit, line 3, "No likelihood, probability or ranking language is used." A disclaimer that the memo uses none; acceptable, kept (persona wording from the original).

Quotation spot-checks (all pass; punctuation inside the marks matches the source in each):
1. "without an appropriate degree of independent verification or review of its output" (part 1): SCRATCH/src/aba512/lawnext.txt line 136 "...a GAI tool's output—without" and line 170 "an appropriate degree of independent verification or review of its output—could violate the duty" (page break between). Exact; source has an em dash after "output", the memo has nothing inside the marks.
2. "essentially flat, increasing by just 0.4%" (part 4): SCRATCH/src/nalp-recruiting/pr.txt "total offer volume for summer 2026 2L programs was essentially flat, increasing by just 0.4% as compared to the prior ...". Exact (whitespace normalised); comma correctly outside.
3. "the protection itself. Waiver falls on clients and matters" (part 7): process/setup-2026-12-08-shocks-exploratory/supplement/humanists/memo.md line 19 "...the protection itself. Waiver falls on clients and matters; confidentiality ...". Exact; the internal period is the source's; the source's semicolon is not carried inside; comma outside.
4. "tooling capability splits along firm resources" (part 7): same supplement, line 21, followed by ", and with it ...". Exact; comma outside.
5. "[T]raining diverges... Which forms better judgment is not established." (part 7): supplement line 25 "Training diverges: juniors ... Which forms better judgment is not established." Source sentence ends with a period, so the period inside the marks is correct.
6. "Skipped: **3b** (privilege ruling)" (part 7): process/setup-2026-12-08-shocks-exploratory/pass2-portable/humanists/memo.md line 47 "Chosen: **3a** and **3c**. Skipped: **3b** (privilege ruling)." Exact; the source's period is not carried inside.
7. "privileged" (part 5): lawnext.txt "...to segregate privileged documents" in the e-discovery passage. Exact.
8. Header "not established": a label, not a source quotation; the period moved outside per (b) 1.

## (f) For Michael to decide

1. Header punctuation move `"not established".` (cold-read change b 1): applied under the coordinator's step-8 rule; it alters persona wording carried from the original memo. Revert if label quotes should keep American punctuation.
2. Methods names "gate-v4-base.txt" as the saved gate result; the final gate for memo-v4.md is gate-v4.txt (exit 0). Methods was left exactly as the base per the brief; the build note said a later step may rename it. Decide whether Methods should point to gate-v4.txt.
3. Open items carried from build-v4-note.md (h): Warner/Morgan naming and the widened signpost baseline; Heppner conditional-dicta sentence not included; E2 row listed but not cited in the body; optional World C precision (C11) not added; the body provenance clause "The sourcing editor added ..." (kept by coordinator decision).
4. Human claim disposition (retain/revise/reject) for every claim remains open.

## Coordinator addendum (10 Dec 2026)
Methods named `gate-v4-base.txt` as the saved gate result. The final memo's gate result is `gate-v4.txt`, so the coordinator corrected the file name in memo-v4.md and reran the gate. The header period move ("not established".) is a punctuation-only change to persona wording and is listed for Michael.
