# Fidelity note v4: power-critics, memo-v4-base to memo-v4 (Brief D v4, editor-in-chief merge, 10 Dec 2026)

Inputs read: memo-v4-base.md (base), build-v4-note.md (including the coordinator addendum), polish-v4/{quiron,humanizer,unslop}.md and their notes, sourcing-v4-note.md, receipt-v4.json, refs-v4.json, memo-v1.md, the original `power-critics/memo.md` (fidelity only), and for the quotation spot-check the persona's own earlier memos (`process/setup-2026-12-08-shocks-exploratory/pass1/round1/power-critics.md`, `.../pass2-portable/power-critics/memo.md`) plus the extracted source text under SCRATCH/src/. All three candidates were present and well formed. No length limit applied. Written: memo-v4.md, gate-v4.txt, this note. Nothing committed.

Net result: memo-v4 is the base with two punctuation edits (em dashes to commas in parts (1) and (3)). Everything else is byte-identical to the base, including Methods, the Citations table, the part (6) signpost and the part (7) power-center sentence.

## (a) Per-candidate decisions

### quiron (1 change): 0 accepted
| Change | Decision | Reason |
|---|---|---|
| Part (6): "a safe-harbor rule preserving privilege" to "that keeps privilege" | rejected | Signpost wording was set by the coordinator and is kept. "preserving privilege" is the ordinary legal phrase and is in the original memo; not a tell (the v3 merge rejected the same change). |

### humanizer (3 changes): 2 accepted
| Change | Decision | Reason |
|---|---|---|
| Part (1): "lawyer review — now on privilege-safe infrastructure" to "lawyer review, now on ..." | accepted | Em-dash tell (flagged independently by humanizer and unslop). Same words, same claim, no hedge or scope touched. |
| Part (3): "The map's axes — cost of checking, location of loss — have no ..." to "The map's axes, cost of checking and location of loss, have no ..." | accepted | Same tell. The appositive still names the same two axes; "and" only makes the two-item list explicit. No claim moves. |
| Part (6): "public AI platform) — or a safe-harbor rule" to "platform), or a safe-harbor rule" | rejected | The signpost wording was set by the coordinator (build-v4-note addendum) and is kept as is. Recorded for Michael in (f). |

### unslop (6 changes): 0 accepted beyond the two already taken from humanizer
| Change | Decision | Reason |
|---|---|---|
| Part (1) em dash to comma | accepted (same edit as humanizer) | As above. |
| Part (3) em dashes to commas | accepted (same edit as humanizer) | As above. |
| Part (6) em dash to comma | rejected | As above (coordinator signpost wording). |
| Part (2): "access logs, retention and subpoena exposure would be shaped at least in part by negotiated contract rather than by a settled rule (not established)" to "negotiated contract rather than a settled rule would shape access logs, retention and subpoena exposure at least in part (not established)" | rejected | Checked for drift as instructed. The actor and the "not established" label survive, but the scope hedge "at least in part" moves from beside its agent ("in part by negotiated contract") to the end of the clause, where it can be read as limiting which of the three items are shaped rather than how far the contract shapes them. The passive is also doing work: after "custodian of privileged data:" the step is about the data, so the original subject order is deliberate. No real tell removed. |
| Part (5): "That verification needs depend on task and jurisdiction is our inference from this variation, not the paper's finding." to "Our inference from this variation, not the paper's finding, is that verification needs depend on task and jurisdiction." | rejected | No tell removed (a clausal subject is not an AI pattern). The sentence is fix-list text (F3) and its "our inference" / "not the paper's finding" attribution is protected; the base wording stays. |
| Part (7): "The hosting contract is a power center: custodianship ..." to "... power center. Custodianship ..." | rejected | Protected: Michael's decision 3 restores this sentence and it stays as is. |

## (b) My own cold-read changes
None. I read the base cold for clear tells and found none outside protected text. Left as found: the H1 em dash (heading, protected); "Wrong-us evidence" (a section label); the long part (5) paragraph (all sourced, fix-list text); the lowercase "followed" opening the Methods paragraph (Methods is protected and left exactly as in the base).

## (c) Checker outputs

### `tokcheck.py memo-v4-base.md memo-v4.md`
```
ok   urls
ok   quoted strings
ok   numbers
ok   ids
ok   headings
ok   Citations table identical
ok   label 'not established': base 4 cand 4
ok   label 'our inference': base 3 cand 3
ok   label 'designed commitment': base 2 cand 2
ok   label 'not read or checked': base 0 cand 0
ok   label 'assume': base 2 cand 2
ok   label 'professional duty stays with licensed lawyers': base 1 cand 1
ok   label 'post-hoc': base 1 cand 1
HARD CHECKS PASS
```

### `tokcheck.py memo-v1.md memo-v4.md` (HARD CHECKS FAIL (5); every LOST item is fix-list or build-note driven)
| LOST item | Covered by |
|---|---|
| URL `https://techcrunch.com/2025/06/17/...-law-firm` (no trailing slash) | F8 (row now carries the receipt URL with trailing slash); build-v4-note (f) |
| URL `https://www.abajournal.com/web/article/take-heed-before-using-ai-according-to-new-opinion` | F8 / ledger C28 (ABA Journal row cut); build-v4-note (f) |
| URL `https://www.americanbar.org/.../aba-formal-opinion-512.pdf` | F8 / ledger C27 (replaced by the LawNext copy row); build-v4-note (f) |
| Quoted string "Take heed before using artificial intelligence, new ABA ethics opinion says" | F8 / C28 (ABA Journal row title); build-v4-note (f) |
| Numbers 0048, 089, 19, 34, 59, 691, 77, 78, 902, 92 (and part of 56) | Fragments of the old receipt hash `bc77e2a3...0048f19c8`: F10 / C33 |
| Numbers 20, 43, 56 | Old `checked_at 2026-12-10T20:43:56Z`: F10 / C33 |
| Number 29 | ABA Journal date "29 July 2024": F8 / C28 |
| Citations table DIFF | F8 (whole table replaced; E3 and Heppner rows added, marks from receipt-v4.json) |
| LESS label "not established" 5 to 4 | F4 / C16: v1 part (5) "Privilege rulings on third-party AI use: nothing found through the resolver route; not established." was replaced because Heppner exists; build-v4-note (f) |

ids, headings and all other labels: ok. "our inference" rose 2 to 3 (F3). None of these differences comes from this merge: the base-to-v4 check above is clean.

## (d) Claims whose wording moved (before / after)
- Part (1). Before: "so checking stays lawyer review — now on privilege-safe infrastructure rather than vendor endpoints." After: "so checking stays lawyer review, now on privilege-safe infrastructure rather than vendor endpoints." Punctuation only; claim, hedge and scope unchanged.
- Part (3). Before: "The map's axes — cost of checking, location of loss — have no infrastructure-access axis". After: "The map's axes, cost of checking and location of loss, have no infrastructure-access axis". Same two axes named; the list is now joined with "and". No hedge or scope change.
No other claim moved.

## (e) Gate, banned words, quotation spot-checks
- Gate (`gate-v4.txt`): passed true, **exit 0**; receipt_intact, pinned_skill (ARS 140a4d60ec04), resolver_calls (arxiv, crossref, openalex, semantic-scholar), required_sections, citations_match_receipt (6 links, no problems).
- Banned-word grep `probab|likel|odds|\bvot|\brank|percent chance` on memo-v4.md: no hits.
- Punctuation inside quotation marks (coordinator note): `grep -E '[,.;:]"'` finds no comma, period, semicolon or colon directly before a closing mark. Nothing moved.
- Quotation spot-checks (8 checked):
  1. ABA 512, "must have a reasonable understanding of the capabilities and limitations of the specific GAI technology that the lawyer might use": matches SCRATCH/src/aba512/lawnext.txt across a page break (p. 2 to p. 3). Source ends "might use." with a period; the memo closes the quotation without it and puts its comma outside. Correct.
  2. ABA 512, "without an appropriate degree of independent verification or review of its output": matches lawnext.txt across a footnote and page break (p. 3 to p. 4); source continues "—could violate the duty to provide competent representation as required by Model Rule 1.1." No punctuation inside the memo's marks. Correct. (Observation only: the memo's paraphrase outside the marks, "a lawyer's reliance on a tool's output", shortens the source's "reliance on, or submission of, a GAI tool's output"; base text, not changed.)
  3. Crosby, "Building safer lawyer agents": matches SCRATCH/src/crosby/post.txt (displayed title).
  4. Citations E1 link text, "Formal Opinion 512, Generative Artificial Intelligence Tools": the words match lawnext.txt, but the source heading reads "Formal Opinion 512 / July 29, 2024 / Generative Artificial Intelligence Tools"; the joining comma inside the marks is a citation convention, not source text. It is identical to the receipt and refs-v4 title and sits in a protected Citations row, so it was not changed; see (f).
  5. to 8. Part (7) earlier-memo quotations: "large firms build or buy private deployments; small firms rent or exit" (pass 1 line 85, pass 2 line 91); "may concentrate AI use in large firms and in-house departments, leaving a tier that cannot afford private models at all" (pass 1 line 87, pass 2 line 93); "whoever hosts the model becomes custodian of privileged data" (pass 1 line 85, pass 2 line 91); "concentrate standard-setting in a private actor with no appeal route for affected non-clients" (line 47 in both); "affected people who are not clients have no contract at all" (pass 1 line 95, pass 2 line 103). All exact; in each case the source's following punctuation (arrow, period) is outside the memo's marks or dropped. Correct.

## (f) For Michael to decide
1. **Decision 3 tension (not changed, as instructed).** The restored part (7) sentence "The hosting contract is a power center: custodianship of privileged data under negotiated, non-public terms is a domination the map never counts, whatever world the loss lands in." stands as a plain assertion. The disclaimer "Describing the hosting contract as a power center and a domination is our framing." stays cut and was not re-added. The tension: elsewhere in this memo every evaluative or inferential step carries an "our inference" / "not established" / "designed commitment" label, and this sentence carries none; the build note also records that the earlier memos used "power center" only for an advisory gate and "domination" only in other phrases (ledger C25). The original memo did have the sentence (with "the new power center"). Your call whether the bare assertion stands.
2. **Signpost (part (6)).** The coordinator's wording is kept unchanged. Your choice among it, the builder's "appellate" wording and v1's unchanged signpost is still open (build-v4-note addendum). Separately, humanizer and unslop both wanted the em dash before "or a safe-harbor rule" turned into a comma (v3 used a comma there); I left it because the wording is the coordinator's.
3. **E1 link text.** The quoted title "Formal Opinion 512, Generative Artificial Intelligence Tools" has a joining comma not in the source heading (the date sits between). It matches the receipt title and the Citations row is protected, so it is unchanged. If strict quotation punctuation should apply to link text too, the comma would come out or the number would move outside the marks; that would also mean editing the receipt or refs title to keep the gate's match.
4. **Methods** is exactly as in the base, including its lowercase opening "followed" and the receipt's own `receipt_sha256` value (6f83d7f2...86578, identical to the `receipt_sha256` field).
5. Every retained factual or legal claim still needs your disposition (retain / revise / reject) before manuscript use.
