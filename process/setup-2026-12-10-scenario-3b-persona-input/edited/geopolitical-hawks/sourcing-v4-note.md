# Sourcing note v4 — Geopolitical Hawks (editor's claim ledger and fix list)

Persona: geopolitical-hawks. Date: 2026-12-10. Editor: Claude Sonnet. Role: editor only; the persona's argument, voice and positions are untouched. Memo under check: `memo-v1.md` (original, unmodified). No v1-v3 file was edited. Nothing committed or pushed. Every retained claim still needs Michael's human disposition.

## (a) Header

- Inputs read: `memo-v1.md`; `refs-v1.json`, `receipt-v1.json`, `sourcing-note.md`, `trim-note.md` (v1 audit); `manifest.json` and the persona's own three earlier memos (2026-12-08 run, own folder only); `packet.json` evidence sheet, map, duty statement; dossiers S1, S2, S3 and `errata-E5.md`; local source copies (ABA 512 text, NALP texts, Heppner page images and OCR text).
- Files written: `refs-v4.json`, `receipt-v4.json`, this note.
- Receipt: `receipt-v4.json`, checked 2026-12-10T22:42:01Z. File sha256 `694a4c46c58437e12bfb0fced03f846d8dabf4cc5e00af16184b5ec5726a9bac`. Internal `receipt_sha256` (the value v1's Methods cited) `f9ab955a6ad9b4a6eb3b01f8246b1223ccf28c099c49bf226487a43ee2ca627a`. `refs-v4.json` sha256 `9c748492edaf0e49f327d29896578dd1ac38663a0861bb52d8988204baccfbb1`.
- Resolvers answered: arxiv, crossref, openalex, semantic-scholar. 6 of 6 refs "verified", no unverified mark. E2 indexed on crossref, openalex, semantic-scholar (link itself 403 to bots). E1, E4, E8, H1 verified on link HTTP 200 (OpenAlex budget exhausted and Semantic Scholar 429 for E1, H1). E5 link 200 plus Semantic Scholar. "Verified" here means reachable or indexed only; the compare-to-source work is in the ledger below.
- No optional docket-page link was added, so no unverified mark is introduced.

## (b) Claim ledger

Source classes: PRIMARY = the issuing body's own text; FAITHFUL MIRROR = another host with identical bytes; SECONDARY = anything else. Text-checked = grep of exact words against extracted text. Image-checked = page image viewed.

| id | Memo text (v1) | Verdict | Source words, locator, copy | Mark | Basis |
|---|---|---|---|---|---|
| C1 | Part 1: "Our inference, with no outside source: large firms and in-house teams can fund private stacks, small firms and solos cannot." | Supported as labelled inference | None sought; label is correct | n/a | n/a |
| C2 | Part 1: "The ruling does not shift loss to new third parties ... but it shifts capacity: who can lawfully hold privileged work on a machine at all." | Softened: unlabelled inference gets a label | None; persona inference | n/a | n/a |
| C3 | Part 2 chain, "foreign-controlled providers (not established)", "sovereignty-critical (not established ...)" | Supported as labelled; no source exists | Already marked "not established" | n/a | n/a |
| C4 | Part 3: "The map's two axes — check cost, loss location"; "World A assumes checking gets cheap" | Supported | packet `duty_statement`/`map`; World A text "checking ... has become cheap" | n/a | text |
| C5 | Part 4: average 2L summer associates per office eight in 2025, down from nine in 2024 (E4) | Supported | NALP release 26 Jan 2026: "per individual office was eight in 2025, down from nine in 2024" (also 10 in 2022 and 2023) | verified | text |
| C6 | Part 4: "essentially flat, increasing by just 0.4%" (E4) | Supported | Same release; source continues "as compared to the prior recruiting cycle." | verified | text |
| C7 | Part 4: lateral hiring rose 16.4% in 2025 among the 305 reporting offices (E5) | Supported (wording refined) | NALP Bulletin+ May 2026: "total hiring volume increased 16.4% from 2024 in these 305 offices/firms" | verified | text |
| C8 | Part 4: "Our inference: lateral hires move already-practicing lawyers ... NALP's page does not draw that conclusion." | Supported as labelled | NALP has no such statement, no AI text | verified | text |
| C9 | Part 5: Opinion 512 competence quote | Supported, exact | ABA 512 pp. 3-4 (spans page break and a footnote): "a lawyer's reliance on, or submission of, a GAI tool's output—without an appropriate degree of independent verification or review of its output—could violate the duty to provide competent representation as required by Model Rule 1.1" | verified (E1) | text |
| C10 | Part 5 and Citations: "read in a LawSites-hosted copy of the PDF" | Corrected: wrong host label | URL host is lawnext.com. PDF is a FAITHFUL MIRROR: sha256 `f6c42f21ad74128c882c21cec9230b7be1b12c009ee25f8bf7848ffcb3ff031f`, byte-identical to the ABA-hosted file as captured by the Internet Archive (2024-08-01, 2025-12-13, 2026-01-14). ABA's own URL returns 403 to bots, so it is not linked | verified | bytes compared |
| C11 | Part 5: "because many self-learning GAI tools may disclose client information" | Corrected: paraphrase loose | p. 7: "because many of today's self-learning GAI tools are designed so that their output could lead directly or indirectly to the disclosure of information relating to the representation of a client" | verified | text |
| C12 | Part 5: "a client's informed consent is required prior to inputting information relating to the representation into such a GAI tool." | Supported, exact | p. 7 | verified | text |
| C13 | Part 5: opinion "does not discuss privilege waiver ... its only use of 'privileged' is about segregating privileged documents in e-discovery" | Supported | One "privileg" hit, p. 1: "segregate privileged documents". No hit for waive, waiver, work product, attorney-client | verified | text, whole opinion |
| C14 | Part 5: "Our inference: ... would persist whatever a court does." | Softened: overstated | fn. 34 (p. 7): "This conclusion is based on the risks and capabilities of GAI tools as of the publication of this opinion. As the technology develops, the risks may change in ways that would alter our conclusion." The opinion is ethics guidance, not binding law | verified | text |
| C15 | Part 5: "No. 25 Cr. 503 (S.D.N.Y. filed 17 Feb 2026)" | Corrected: ambiguous | Memorandum is ECF No. 27, dated 17 Feb 2026; it explains a bench ruling of 10 Feb 2026 | verified (H1) | image p. 1 |
| C16 | Part 5: "Judge Rakoff held ... not protected by attorney-client privilege or work product" | Corrected: add scope | p. 2: about thirty-one documents from a "publicly available" AI platform, in a pending criminal investigation, "the answer is no"; district-court memorandum on a government motion; defendant acted "of his own volition"; "did not do so at the suggestion or direction of counsel". Dossier S2: it does not address enterprise, zero-retention or contractually confidential platforms; states no categorical rule | verified | image pp. 1, 2, 6, 7 plus OCR |
| C17 | Part 5: "(H1; I read pages 1, 6, 7 and 9 of the memorandum)" | Corrected: disclosure inaccurate | The PDF is a scan with no text layer. H1 is an editor-added source, not on the evidence sheet. Quotations were checked against page images (pp. 1, 2, 6, 7, viewed by this editor) and against OCR text from a law-firm copy; the dossier cross-checked OCR to images for pp. 2-10 and 12 (p. 11 OCR only) | verified | image + OCR |
| C18 | Part 5: "...a lawyer's agent." | Corrected: quotation truncated, period inside quotes | p. 7: "Had counsel directed Heppner to use Claude, Claude might arguably be said to have functioned in a manner akin to a highly trained professional who may act as a lawyer's agent within the protection of the attorney-client privilege." Hedged dicta | verified | image p. 7 |
| C19 | Part 5: court "relied on 'the written privacy policy...'" and provider "reserves the right to disclose such data to a host of 'third parties.'" | Corrected: omits "not merely ... but also"; terminal punctuation | p. 6: "This is not merely because Heppner communicated with a third-party AI platform but also because the written privacy policy to which users of Claude consent provides that Anthropic collects ... and that Anthropic reserves the right to disclose such data to a host of 'third parties,' including 'governmental regulatory authorities.'" Source has a comma after "third parties" | verified | image p. 6 |
| C20 | Part 5: "reasoning that turns on a provider's terms" | Softened: "turns on" overstates | Court said "not merely ... but also" (p. 6); the terms are one of two reasons | verified | image p. 6 |
| C21 | Part 5: "Heppner does not hold the broad rule we assume." | Supported | Dossier S2 and pp. 2, 6, 7: no rule that all third-party AI use waives privilege | verified | image + OCR |
| C22 | Part 7: supplement quote "The ruling itself — that using a third-party AI waives privilege or work product — is not established on the evidence sheet; treat it as a hypothetical shock." | Supported, exact | Supplement `memo.md` line 19 (2026-12-08 run, supplement folder) | n/a | text |
| C23 | Part 7: supplement quote "capacity policy — privilege protection becomes an industrial-policy question." | Corrected: period inside quote | Supplement `memo.md` line 25; source continues "... question, and the winner-takes-all race would be ..." | n/a | text |
| C24 | Part 7: "two statements in our pass-2 memo" | Corrected: add locator and label | Pass-2 `memo.md` line 29 (section 2a): "**Objection:** state standards could ossify into protective regulatory moats — the card's own strongest objection. **Answer:** the card favors reciprocal safeguards only where compliance is inspectable; ..." Both quotes exact. The second is the memo's own stated Objection, about state-set standards after correlated vendor failure | n/a | text |
| C25 | Part 7: "Our earlier memos did not apply that condition to private legal stacks." | Corrected: imprecise | Pass-2 line 13 (1a): "fallbacks must stay inspectable" (local or open-weight fallback models). Inspectability was applied to fallbacks, not to private stacks holding privileged work | n/a | text |

Not factual claims (no fix): the "protectionist compute nationalism" rejection and the inspectability condition are the persona's new position (no earlier memo contains "national champions", "nationalism", "protectionist"); Part 6 signpost and falsifier; "Here we assume it, as instructed"; the header "proposed, not adopted" (supported by supplement line 3).

Sheet note: the evidence sheet's E5 text "mostly larger firms" is wrong per `errata-E5.md` (firms of 250 or fewer lawyers up nearly 44%; firms over 1,000 up 10.6%). The memo does not repeat it; no fix.

## (c) FIX LIST for the builder

Replace EXACT OLD TEXT with EXACT NEW TEXT, in `memo-v1.md` wording. Do not widen the argument. "Restore" items follow Michael's no-cap decision.

1. (C2) Part 1. Old: `The ruling does not shift loss to new third parties — firm, cover and client still bear it — but it shifts capacity: who can lawfully hold privileged work on a machine at all.` New: `Our inference: the ruling does not shift loss to new third parties — firm, cover and client still bear it — but it shifts capacity: who can lawfully hold privileged work on a machine at all.`
2. (C7) Part 4. Old: `among the 305 reporting offices (E5)` New: `among the 305 reporting offices/firms (E5)`
3. (C10) Part 5. Old: `read in a LawSites-hosted copy of the PDF` New: `read in a copy hosted by LawNext, byte-identical to the ABA-hosted file as archived by the Internet Archive`
4. (C11) Part 5. Old: `because many self-learning GAI tools may disclose client information,` New: `because many of today's self-learning GAI tools "are designed so that their output could lead directly or indirectly to the disclosure of information relating to the representation of a client,"` (then the existing informed-consent quote follows, joined with "this opinion says").
5. (C14) Part 5. Old: `Our inference: as conduct guidance it is separate from evidence-law privilege and would persist whatever a court does.` New: `Our inference: as conduct guidance it addresses a different question from evidence-law privilege, so a court's privilege ruling would not by itself displace it; the opinion itself ties its consent conclusion to tool risks "as of the publication of this opinion" (fn. 34) and says those risks "may change in ways that would alter our conclusion."`
6. (C15, C16) Part 5. Old: `in United States v. Heppner, No. 25 Cr. 503 (S.D.N.Y. filed 17 Feb 2026), Judge Rakoff held that a defendant's written exchanges with a generative-AI platform (Claude), which he used of his own volition rather than at counsel's direction, were not protected by attorney-client privilege or work product (H1; I read pages 1, 6, 7 and 9 of the memorandum).` New: `in United States v. Heppner, No. 25 Cr. 503 (JSR) (S.D.N.Y.), a Memorandum filed 17 Feb 2026 explaining a bench ruling of 10 Feb 2026, Judge Rakoff held, on the government's motion in a criminal case, that about thirty-one documents a defendant generated with a "publicly available" generative-AI platform (Claude), which he used of his own volition rather than at counsel's direction, were not protected by attorney-client privilege or work product (H1). The memorandum does not address enterprise, zero-retention or contractually confidential AI platforms. H1 is a scanned PDF with no text layer; the editor checked these quotations against page images (pp. 1, 2, 6, 7) and OCR text from a law-firm copy.`
7. (C18) Part 5. Old: `The court added that had counsel directed the use, "Claude might arguably be said to have functioned in a manner akin to a highly trained professional who may act as a lawyer's agent."` New: `The court added, as a hedged aside, that "Had counsel directed Heppner to use Claude, Claude might arguably be said to have functioned in a manner akin to a highly trained professional who may act as a lawyer's agent within the protection of the attorney-client privilege."`
8. (C19) Part 5. Old: `On confidentiality, the court relied on "the written privacy policy to which users of Claude consent," under which the provider "reserves the right to disclose such data to a host of 'third parties.'"` New: `On confidentiality, the court said the communications were not confidential "not merely because Heppner communicated with a third-party AI platform but also because the written privacy policy to which users of Claude consent provides that ... Anthropic reserves the right to disclose such data to a host of 'third parties,' including 'governmental regulatory authorities.'"`
9. (C20) Part 5. Old: `reasoning that turns on a provider's terms bears on the first link` New: `reasoning that rests in part on a provider's terms bears on the first link`
10. (C23) Part 7. Old: `"capacity policy — privilege protection becomes an industrial-policy question."` New: `"capacity policy — privilege protection becomes an industrial-policy question,"` followed by the existing following words, or end the quotation after "question" with the period outside the marks.
11. (C24) Part 7. Old: `This carries to the legal stack two statements in our pass-2 memo:` New: `This carries to the legal stack two statements in our pass-2 memo (section 2a, the second being the memo's own stated Objection about state-set standards after a shared vendor failure):`
12. (C25) Part 7. Old: `Our earlier memos did not apply that condition to private legal stacks.` New: `Pass 2 asked that local fallback models stay inspectable (shock 1a); it did not ask that of private stacks built to hold privileged work.`
13. Methods. Replace the receipt hash with `f9ab955a6ad9b4a6eb3b01f8246b1223ccf28c099c49bf226487a43ee2ca627a` (internal `receipt_sha256`, as v1 did); the verify timestamp with `2026-12-10T22:42:01Z`; and the reading-limits sentence with: E1, E4, E5 checked in text; H1 checked against page images (pp. 1, 2, 6, 7) plus OCR from a law-firm copy. Keep "Claude Sonnet editor, 10 Dec 2026".

Citations table rows for v4 (marks copied from `receipt-v4.json`):

| Source | Link | Status (per resolver receipt) |
|---|---|---|
| ABA Formal Opinion 512 (E1), PDF copy hosted by LawNext (byte-identical to the ABA-hosted file as archived by the Internet Archive) | https://www.lawnext.com/wp-content/uploads/2024/07/aba-formal-opinion-512.pdf | verified |
| NALP recruiting release, 26 Jan 2026 (E4) | https://www.nalp.org/uploads/PressReleases/NALP2026PerspectivesLawStudentRec_1.26.26.pdf | verified |
| NALP Bulletin+, lateral hiring in 2025, May 2026 (E5) | https://www.nalp.org/0526research | verified |
| United States v. Heppner, No. 25 Cr. 503 (JSR), Memorandum, ECF No. 27 (S.D.N.Y. 17 Feb 2026), scanned PDF as hosted by CourtListener (RECAP) (H1) | https://storage.courtlistener.com/recap/gov.uscourts.nysd.652138/gov.uscourts.nysd.652138.27.0.pdf | verified |
| Dahl et al., "Large Legal Fictions" (2024) (E2) — optional, see (f) | https://doi.org/10.1093/jla/laae003 | verified |
| TechCrunch, Crosby launch, 17 Jun 2025 (E8) — optional, see (f) | https://techcrunch.com/2025/06/17/sequoia-backed-crosby-launches-a-new-kind-of-ai-powered-law-firm | verified |

## (d) Quotation check

Ten quotations checked against source text, all match in words: E4 "essentially flat ... 0.4%"; ABA competence quote (pp. 3-4); ABA informed-consent quote (p. 7); Heppner "lawyer's agent" quote; Heppner "written privacy policy" phrase; Heppner "reserves the right ... third parties" phrase; supplement line 19; supplement line 25; the two pass-2 statements (line 29). Three need a fix for truncation or terminal punctuation (Heppner agent, Heppner privacy and third-parties, supplement line 25). Image-only reads: Heppner only (scan, no text layer); labelled in fix 6. Every omission in new quotations is marked with an ellipsis.

## (e) What could not be verified

- Heppner pp. 3-5 and 8-12 were not re-viewed by this editor; p. 11 is OCR only in the dossier.
- The hearing transcript (ECF 30) is PACER-restricted.
- ABA's own site returns 403 to bots; the primary text rests on byte-identical Internet Archive captures.
- NALP's full Perspectives report is members-only; the memo relies only on the public release.
- "LawSites" as a host name is not established anywhere in the sources.
- Nothing is sourced for the memo's inferences on foreign-controlled providers, state sovereignty, vendor behaviour or private-stack costs; they stay labelled "not established" or "our inference".

## (f) Decisions for Michael

1. Keep or drop the E2 and E8 Citations rows. The memo body relies on neither; both are "verified" in the receipt. A source with no claim is padding.
2. Whether to say that post-Heppner trial-court rulings diverge (dossier S2: for example Warner and Morgan on work product, versus Shealy and Fontainebleau; no appellate decision through 10 Dec 2026). No memo claim requires it, so it was not added.
3. Whether Heppner (H1, editor-added, not on the evidence sheet) stays in the memo.
4. The evidence sheet's E5 "mostly larger firms" is contradicted by NALP's text; the memo does not repeat it.
5. A CourtListener docket-page link (`https://www.courtlistener.com/docket/71872024/united-states-v-heppner/`, HTTP 200 when checked) was deliberately not added, so the receipt has no unverified mark.
6. All retained claims await Michael's disposition; none is a finding.
