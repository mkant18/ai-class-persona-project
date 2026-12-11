# Build note v4: displaced (builder: Claude Sonnet editor, 10 Dec 2026)

Files written: `memo-v4-base.md`, `gate-v4-base.txt`, this note. Built from `memo-v1.md` by a scripted, exact-match replacement (each OLD string occurred once). `wc -w` of memo-v4-base.md: 1950 (record only; no length target).

## (a) Fix list (sourcing-v4-note.md section c) and coordinator addendum
1. Fix 1 (C1, LawSites to LawNext): applied.
2. Fix 2 (C4, outsourcing quote, "recalls that earlier opinions", period outside quote): applied.
3. Fix 3 (C33, task-dependent quote from ABA 512 p. 4): applied.
4. Fix 4 (C31, "$5.8 million seed round led by Sequoia"): applied, combined with fix 14 and the displaced rule (see d).
5. Fix 5 (C8, Rule 1.6(c) read on the Internet Archive capture): applied.
6. Fix 6 (C18, "a party's own use of a publicly available AI platform"): applied.
7. Fix 7 (C11-C17, Heppner paragraph): applied verbatim, including the nested quotation. I did not split it.
8. Fix 8 (C19-C23, Warner): applied verbatim, including the last sentence ("The holding is about work product; ...").
9. Fix 9 (C24, both opinions read in primary text): applied.
10. Fix 10 (C43, delete "with the formation split priced by firm balance sheet"): applied.
11. Fix 11 (Methods): applied with the addendum. Receipt hash is the `receipt_sha256` field of receipt-v4.json, d79bf3b5410cbbc501670dbbd71e6b0ac41eadd7f4cfd5d9c0b65e65dbea7d28 (not the agent's 2ad19b08...). Resolver sentence: "arxiv, crossref and openalex answered; all eight sources are marked verified". "refs-v1.json/receipt-v1.json" became "refs-v4.json/receipt-v4.json". The "see sourcing-note.md" in the Methods tail went with the deleted editor sentence (see c); the one under the Citations table is now "see sourcing-v4-note.md".
12. Fix 12 (C34, delete Dahl row): NOT applied. The note says Michael may keep it, and the addendum says "The Dahl row's mark is verified", so v1's scope is kept: the Dahl row stays, mark verified (receipt-v4.json `dahl-large-legal-fictions`: verified). Open choice, see (h).
13. Fix 13 (Citations block): applied with the addendum Heppner row (ECF 27 PDF, "verified"), plus the Dahl row first as in v1 (six rows). The "Marks copied from..." line was replaced as written, except that its last sentence ('"unverified" marks the Heppner docket link ...') was left out: nothing is unverified in the new receipt and the docket link is gone. HLR, Gibson Dunn and Proskauer rows removed as the fix list says.
14. Fix 14 (dangling clause in part 2): applied by the displaced rule; see (d).
- Not applied, by note: none ambiguous.

## (b) Structure moves
Headings only: "1. Work, checking, loss" to "(1) Map placement"; "5. Rules bearing on the branch" to "(5) Professional-responsibility and privilege rules via the resolver route"; "6. Signpost by 2030" to "(6) Signpost by 2030, and what would show us wrong"; "7. Difference from earlier memos" to "(7) Difference from our earlier memos"; parts 2, 3, 4 renumbered with parentheses. Body text under each heading is v1's, changed only by the fixes. Title line and header paragraph unchanged ("The duty stays with licensed lawyers." is v1's wording; I did not rewrite it to "The professional duty stays ..."; the gate does not flag it).

## (c) Methods changes
Removed sentence (quoted from v1): "Sourcing and claim audit by a Claude Sonnet editor, 10 Dec 2026, on Michael's instruction; persona argument unchanged; see sourcing-note.md."
Kept: ARS protocol line with hash, resolver line, hand-done-steps sentence, "Assumptions", "Gaps" (with "sheet items E3-E7 unused"), "Peer outputs seen: none", post-hoc disclosure, "Card v0.1 proposed, not adopted; isolation designed, not enforced". Changed: "seven sources listed in refs-v1.json ... receipt-v1.json (crossref, openalex, arxiv and semantic-scholar answered; all seven verified)" to the v4 wording; "Sources were read ... through web fetches ..." to "... in their primary texts where available (see sourcing-v4-note.md)"; "court opinions read only through secondary summaries" to "Heppner read from an OCR copy of a scanned opinion". No sentence about editors, models, OpenRouter, polish or deslop added.

## (d) Persona-specific decisions
Part (2) now reads: "well-capitalised AI-native firms amortise fixed costs across matters (our inference; the one example on the sheet, Crosby, which TechCrunch reports raised a "$5.8 million seed round led by Sequoia" (whether that is well-capitalised is also our inference), is described by TechCrunch, see Citations, as "an actual law firm using AI to provide legal services" that "has hired lawyers who use its internally developed AI software"; that page says nothing about which rules it operates under) → small firms ..." "amortise" is the main verb, which also completes the verbless clause flagged in fix 14. The TechCrunch/Crosby wording is inside the parenthesis, as corrected by fix 4. The v1 phrase "our inference that capital lets them amortise fixed costs across matters" became "amortise fixed costs across matters (our inference; ...)", same label and same claim.

## (e) RESTORED vs v3 (present in v4-base, cut in v2/v3; all are v1 text)
1. "Supervised lawyers still do the work and sign off; the ruling changes where models may run, not who owes the duty."
2. "because, under the premise, sending them to a third party is what triggers waiver"
3. "Who pays: firms first, clients through rates last, workers twice over — slower formation, weaker bargaining power."
4. Part 2 steps: "in-house counsel and insurers demand demonstrable confidentiality controls"; "firms absorb the margin squeeze or pass costs through in rates, so small clients without in-house teams pay most per unit"; "matters shift toward firms that can evidence confidential handling"; "has hired lawyers who use its internally developed AI software".
5. Part 3: "unnamed third party"; "because touching it waives protection"; "while capitalized buyers of compliance capture the gain".
6. Part 4: "the entry rung is rebuilt differently in each tier"; "before savings are captured at workers' expense".
7. Part 5: full ABA 512 competence quote and informed-consent quote; the outsourcing quote (as corrected); the 1.6(c) full sentence; "The opinion treats vendor-side processing as a confidentiality and supervision duty (Rules 1.6, 5.3)."; the "privileged" / "segregate privileged documents" sentence; "The text names neither vendors nor AI nor privilege waiver."; Heppner date, privacy-policy and counsel-direction reasoning; Warner "magistrate judge", "pro se plaintiff" and the "to an adversary" quote (now in its corrected form). Not restored because fix 7 deletes it as wrong: "The ruling turned on whether privilege attached at all, not on waiver of an existing privilege."
8. Part 6: "and whether any bar-sanctioned secure gateway or shared private-model arrangement reaches small firms."
9. Part 7: "(the supplement does not use that framing)"; "Our pass-2 memo" wording. Not restored because fix 10 deletes it: "with the formation split priced by firm balance sheet".
10. Methods: "Assumptions: ...", "Gaps: ... sheet items E3-E7 unused", "Peer outputs seen: none", "continuity only from my own earlier displaced memos", "Sources were read ..." sentence (updated).
11. Citations: "Resolver status" header and "(sheet E1/E2/E8)" tags; Dahl row.
Quoted-string checks: all of the above grep as present in v4-base and absent from v3.

## (f) Checker output (tokcheck, v1 vs v4-base) and explanations
- LOST urls: federalstatelaw.com (fix 5, fix 13), harvardlawreview.org (fix 7, 13), gibsondunn.com (fix 7, 13), proskauer.com (fix 8, 13). All removed by the fix list.
- LOST quoted strings: "not protected" (HLR wording; replaced by the opinion's words, fix 7); "ChatGPT (and other generative AI programs) are tools, not persons" (now extended with ", even if they may have administrators somewhere in the background", fix 8); "to an adversary or in a way likely to get in an adversary's hand" (now inside the longer quotation beginning "the work-product waiver has to be ...", with the comma outside, fix 8); the outsourcing quote (now begins "recognize that when outsourcing ..." and has no comma inside, fix 2).
- LOST numbers: 028079, 04, 0899, 20, 23, 318, 64562667, 81, 830, 842309, 915 (digit runs of the old receipt hash, fix 11); 20 and 23 also from the Gibson Dunn (20 Feb) and HLR (23 March) row labels removed in fix 13.
- Headings and Citations differences: expected (standard headings; fix 13 rows).
- Labels: "not established" 5 vs 5; "our inference" 3 vs 4 (one added by fix 4 and the part 2 recast); no label lost. "HARD CHECKS FAIL (5)" are the five categories above (urls, quoted strings, numbers, headings, citations table), each explained by a fix-list item. Nothing was lost without a fix-list reason.

## (g) Gate
`gate-v4-base.txt`: passed true, 6 links, no problems, exit 0. No failed attempt, so no gate-v4-base-attempt-1.txt.

## (h) For Michael to decide (choices left open; memo not widened)
1. Dahl row: kept (v1 scope, mark verified); no body claim cites Dahl. The sourcing note recommends cutting it.
2. Gibson Dunn, HLR and Proskauer rows: removed per fix 13. The memo still names Gibson Dunn in the sentence '"may have been different" is Gibson Dunn's paraphrase' without a Citations row. Restore the Gibson Dunn row (receipt-v4.json has it as verified) or leave as is.
3. Whether to keep the Warner closing sentence (court also repeats that voluntary disclosure to a third party can waive attorney-client privilege); kept.
4. Whether to say more about Heppner footnote 3 (alternative waiver statement); the memo quotes it once, nothing added.
5. Whether to cite the Internet Archive capture of Op. 512 alongside LawNext; not added.
6. Heppner nested quotation: kept as the fix list wrote it; may be split into two quotations in a polish step if word-for-word.
7. C45 ("The map names vendors only as World B indemnitors") could not be checked against the map; passes to Michael.
8. Every retained claim still needs Michael's own disposition.

## Coordinator addendum (10 Dec 2026)
Part (5) names Gibson Dunn ("may have been different" is Gibson Dunn's paraphrase, not the court's wording). Fix 13 had dropped its Citations row, so the memo named a source it did not cite. The coordinator added one row after the Heppner row, built from the verified `gibsondunn-heppner` entry in receipt-v4.json, and reran the gate (`gate-v4-base.txt`). The Dahl row stays, as the builder decided; whether to keep it is listed for Michael.
