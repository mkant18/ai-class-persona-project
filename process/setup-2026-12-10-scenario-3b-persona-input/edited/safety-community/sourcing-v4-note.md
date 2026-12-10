# Sourcing note v4 — safety-community, branch 3b (memo-v1.md)

## (a) Header

- Persona: safety-community (composite, not adopted). Editor role only; the persona's argument is untouched and nothing is shortened.
- Date: 2026-12-10 (editor session, Claude Sonnet).
- Text checked: `edited/safety-community/memo-v1.md` (not modified).
- Inputs used: memo-v1.md, refs-v1.json, receipt-v1.json, sourcing-note.md, trim-note.md (treated as claims, not truth); dossiers S1, S2, S3 and errata-E5 (`edited/_sources-v4/`); source copies in the scratchpad `src/` (`aba512/lawnext.txt`, `heppner/akin.txt` plus page images `heppner/img/p-01..p-12.png`, `dahl/oup_ia.txt`, `dahl/arxiv_abs.txt`, `es.json`); the persona's own three earlier memos (pass 1 `process/setup-2026-12-08-shocks-exploratory/pass1/round1/safety-community.md`, pass 2 `.../pass2-portable/safety-community/memo.md`, supplement `.../supplement/safety-community/memo.md`); the LawSites page, fetched live 2026-12-10. No other persona's output was read.
- Receipt: `receipt-v4.json`, sha256 `5ea428323ad6b98e2b3082a36076088e6b4ff7219655139b7e24d8fc47c1169b`, checked_at 2026-12-10T23:00:23Z. This is the second run. The first run is kept unchanged as `receipt-v4-attempt-1.json`, sha256 `7b1ed1da2361f700ec1652de5ff31d4db79583dd7a5c00aa5a7204602490404f`, checked_at 2026-12-10T22:57:41Z. I retried once after about 65 seconds because OpenAlex (budget exhausted for the day) and Semantic Scholar (HTTP 429) refused several refs on the first run.
- Resolver results (receipt-v4.json): all 8 refs marked "verified". R1 is indexed (crossref, openalex, arxiv matched; Semantic Scholar 429 on this run; it matched on the first run). R2-R8 are "verified" only because the link answered HTTP 200; no resolver matched them (crossref and arxiv answered with no match; openalex answered "daily budget exhausted" for all but R1; Semantic Scholar answered for R2, R6 and 429 for the rest on this run). R1's link answered 403 (publisher), the mark rests on the indexes. These marks mean "reachable or indexed", never "the source says what the memo says".
- refs-v4.json differs from refs-v1.json only in titles: exact source titles; R2, R3, R4 carry bracketed class labels (secondary / faithful mirror / scan read via OCR); R5-R8 lost their date suffixes. R4 uses the ECF No. 27 PDF URL as instructed.

Source classes used below: PRIMARY (the issuer's own text), FAITHFUL MIRROR (a copy shown byte-identical or text-identical to the primary), SECONDARY (someone's account).

## (b) Claim ledger

Verdicts: SUPPORTED / CORRECTED / SOFTEN / CUT / CANNOT VERIFY. "Text" = quote or fact checked against extracted text; "image" = checked against a page image.

| id | memo text (exact) | verdict | source words (locator; copy) | receipt mark | text-verified or image-only |
|---|---|---|---|---|---|
| C1 | "(one narrower, related ruling was found and read: R4, see 5)" (header) and "A further reported privilege decision, beyond Heppner (R4)" (Part 6) | SOFTEN | Dossier S2 section 2.6 lists at least nine other 2026 trial-level decisions on AI chats (Warner v. Gilbarco, E.D. Mich., Magistrate Judge Patti, 10 Feb 2026, ECF 94, work product only, pro se plaintiff; Morgan, Tym, Tate, Assini, Shealy, Villanueva, Fry, Fontainebleau). Several decline automatic waiver (Warner, Morgan, Tate, Villanueva); Shealy and Fontainebleau go the other way. No appellate ruling was found. Warner primary: https://storage.courtlistener.com/recap/gov.uscourts.mied.379552/gov.uscourts.mied.379552.94.0.pdf | n/a (no row) | dossier only; I did not re-read Warner. See F1, F2, decision D1 |
| C2 | "ABA Formal Opinion 512 ties AI use to competence, supervision and independent verification or review of output" | SUPPORTED | Op. 512, "independent verification or review of its output" (line 170, p. 4, Part II.A, also lines 176, 184); duties list in the summary names competence and supervision. Copy: LawNext PDF (faithful mirror) | R3 verified (link 200) | text |
| C3 | "need not become GAI experts" | SUPPORTED | "lawyers need not become GAI experts" (line 81, p. 2, Part II.A). LawNext PDF | R3 | text |
| C4 | "must have a reasonable understanding of the capabilities and limitations of the specific GAI technology" | SUPPORTED | "lawyers must have a reasonable understanding of the capabilities and limitations of the specific GAI technology that the lawyer might use" (p. 2-3; the sentence is split by a page break and footnote). LawNext PDF | R3 | text |
| C5 | "(R3; R2 is a secondary account)" | SUPPORTED | R2 is Bob Ambrogi's LawSites post dated July 30, 2024. Fetched 2026-12-10: HTTP 200, final URL is on lawnext.com (the LawSites URL redirects), page title ends "\| LawSites"; it quotes "lawyers need not become GAI experts" and "reasonable understanding" and links to the same LawNext PDF as R3. SECONDARY. | R2 verified (link 200 only) | text |
| C6 | "waived privilege is an evidentiary loss, not a measurable error"; "firms that can fund private inference keep AI on sensitive matters"; "World A's assumption ..." (Part 1) | SUPPORTED as labelled inference | The header says untagged statements are "our inference from the assumed ruling". No source claim is made. | n/a | n/a |
| C7 | R1 abstract quote: "between 58% of the time with ChatGPT 4 and 88% with Llama 2, when these models are asked specific, verifiable questions about random federal court cases" | CORRECTED | These words are in the arXiv v2 abstract (arXiv 2401.01301, `dahl/arxiv_abs.txt`), not in the abstract of the journal article that R1 (DOI 10.1093/jla/laae003) points to; the journal abstract says "LLMs hallucinate at least 58% of the time". The journal's section 1 says: "when asked a direct, verifiable question about a randomly selected federal court case, LLMs hallucinate between 58% (ChatGPT 4) and 88% (Llama 2) of the time" (`dahl/oup_ia.txt`, journal HTML copy). Three versions exist: arXiv v1 (69%-88%), arXiv v2 (58%-88%), journal. See F3 | R1 verified (crossref, openalex, arxiv, semantic-scholar on run 1) | text |
| C8 | "across jurisdictions, courts, time periods, and cases" | SUPPORTED | Journal abstract: "documenting trends across jurisdictions, courts, time periods, and cases"; arXiv v2 abstract: "documenting LLMs' varying performance across jurisdictions, courts, time periods, and cases". | R1 | text |
| C9 | "R1's abstract does not address privately hosted deployments" | SUPPORTED | Journal abstract: "public-facing LLMs", "ChatGPT 4 and other public models". The only "private/hosted" hits in the study concern firms' internal tools in general discussion, not tested deployments. Wording "abstract" should become "study" only if the builder wants the broader claim; the narrower claim as written is correct. | R1 | text |
| C10 | "Every link in this chain is our inference; no source we read tests it." | SUPPORTED | Op. 512, R1 and R4 do not test the chain. | n/a | n/a |
| C11 | "Its opening summary says lawyers "must fully consider their applicable ethical obligations, including their duties to provide competent legal representation, to protect client information, to communicate with clients, to supervise their employees and agents"" | SUPPORTED with fix | Op. 512 opening summary, p. 1 (lines 8-12 of the text). The source list continues ", to advance only meritorious claims and contentions, ..." so the quote stops mid-list without an ellipsis. See F4 | R3 | text |
| C12 | "it adds that "lawyers may not abdicate their responsibilities by relying solely on a GAI tool to perform tasks that call for the exercise of professional judgment"" | CORRECTED (locator) | Op. 512 Part II.A, p. 4 (line 189), not the opening summary. Wording matches exactly. See F4 | R3 | text |
| C13 | "also apply to GAI providers and tools" | SUPPORTED | "These concepts also apply to GAI providers and tools." (line 570, p. 11; the concepts are those of earlier outsourcing opinions, as the memo says). | R3 | text |
| C14 | "Our inference: these duties attach whichever route a firm uses, and the reasonable-understanding duty limits what firms may delegate to tools they cannot inspect; the opinion does not say the second part." | SUPPORTED as labelled inference | Optional support for the first part: Op. 512 (line 314) says self-learning tools raise disclosure risk "even if the tool is used exclusively by lawyers at the same firm". The v1 sourcing note's statement that Op. 512 "does not discuss routing, private models or self-hosting" is therefore too strong; the memo itself does not repeat it. See decision D2 | R3 | text |
| C15 | "The opinion does not discuss privilege waiver: its only reference to privilege is that e-discovery review can "segregate privileged documents"." | SUPPORTED | Whole-text search for "privileg": one hit, line 20 (p. 1-2): "...as responsive or non-responsive and to segregate privileged documents." | R3 | text |
| C16 | "ABA Formal Opinion 512 (29 July 2024)" (Citations R3) | SUPPORTED | Header of the opinion: "Formal Opinion 512 July 29, 2024", "Generative Artificial Intelligence Tools". | R3 | text |
| C17 | "PDF copy hosted by LawNext (E1; the americanbar.org original was not read)" | CORRECTED (link text) | The LawNext PDF is byte-identical to the ABA-hosted file as archived by the Internet Archive (captures 2024-08-01, 2025-12-13, 2026-01-14; sha256 f6c42f21ad74128c882c21cec9230b7be1b12c009ee25f8bf7848ffcb3ff031f, dossier S1 section 1). It is a FAITHFUL MIRROR. The americanbar.org URL returns 403 to automated fetches. See F10 | R3 | text |
| C18 | "United States v. Heppner (R4), a criminal defendant's own use, "of his own volition", of a public AI platform (Claude)" | SUPPORTED | p. 7: "because Heppner communicated with Claude of his own volition". Claude is called a "third-party AI platform" (p. 6). | R4 verified (link 200) | OCR text and image (p. 7) |
| C19 | "The court held those exchanges were protected by neither attorney-client privilege nor work product" | SUPPORTED | Memorandum p. 1-2 and Part III (work product, from p. 8). Heppner is a district-judge memorandum; the privilege holdings are (1) Claude is not an attorney, (2) the exchanges were not confidential, (3) no purpose of obtaining legal advice from Claude (p. 6-8). | R4 | OCR text; pp. 6-8 also image |
| C20 | "in part because the platform's privacy policy "provides that Anthropic collects data on both users' 'inputs' and Claude's 'outputs,' that it uses such data to 'train' Claude, and that Anthropic reserves the right to disclose such data to a host of 'third parties'" (p. 6)" | SUPPORTED | p. 6: "the written privacy policy to which users of Claude consent provides that Anthropic collects data on both users' "inputs" and Claude's "outputs," that it uses such data to "train" Claude, and that Anthropic reserves the right to disclose such data to a host of "third parties," including "governmental regulatory authorities."" The memo's quote stops before ", including ...". The inner quoted words are the court's quotation of the policy (Anthropic Privacy Policy as of 19 Feb 2025); I did not check them against the policy itself. | R4 | OCR text and image (p. 6) |
| C21 | "and because the defendant "waived the privilege by sharing that information with Claude and Anthropic, just as if he had shared it with any other third party" (n. 3)" | CORRECTED | Footnote 3, p. 8: "But even if certain information that Heppner input into Claude was privileged, he waived the privilege by sharing that information with Claude and Anthropic, just as if he had shared it with any other third party." It is an "even if" alternative about information that might have been privileged, not one of the three main grounds. Quote matches exactly. See F5 | R4 | OCR text and image (p. 8) |
| C22 | "It also said "Had counsel directed Heppner to use Claude, Claude might arguably be said to have functioned in a manner akin to a highly trained professional who may act as a lawyer's agent" (p. 7)" | SUPPORTED with fix | p. 7: "Had counsel directed Heppner to use Claude, Claude might arguably be said to have functioned in a manner akin to a highly trained professional who may act as a lawyer's agent within the protection of the attorney-client privilege." Hedged dictum; the memo's quote stops before "within the protection ...". The next sentence ("But because Heppner communicated with Claude of his own volition ...") shows the court did not rest on this. See F6 | R4 | OCR text and image (p. 7) |
| C23 | "The court did not address lawyers' use of vendor systems or privately hosted models." | SUPPORTED | Whole-text search of the Heppner OCR text: "private" appears only in "two privately held companies" and "the private company Anthropic"; "enterprise", "self-host", "in-house" do not appear. The case concerns a defendant's own use of the public Claude platform. | R4 | OCR text |
| C24 | "Our reading, not the court's holding: because the reasoning leaned on the platform's disclosure terms, who is able to disclose may matter ..." | SUPPORTED as labelled inference | Labelled "Our reading, not the court's holding". The disclosure-terms reasoning is C20 (p. 6). | R4 | OCR text |
| C25 | "Privilege rules specific to a lawyer's use of third-party AI: not established." | SUPPORTED, with a limit | No appellate ruling and no ruling on a lawyer's own use was found in the dossier search; other trial-level orders exist (C1). "Not established" stays accurate. | n/a | dossier |
| C26 | R4 row: "United States v. Heppner, No. 25 Cr. 503 (JSR) (S.D.N.Y. 17 Feb 2026), Memorandum, ECF No. 27 (added; not on the sheet)" | SUPPORTED | Case caption "Case 1:25-cr-00503-JSR Document 27 Filed 02/17/26", "25 Cr. 503 (JSR)", "MEMORANDUM", Rakoff, U.S.D.J. The PDF is a scan with no text layer; the only text is OCR on the Akin Gump copy, eye-checked against images p. 2-10 and 12 (dossier) and pp. 6-8 again by me. Pages 1 and 11 are OCR only. Oral ruling 10 Feb 2026, memorandum 17 Feb 2026. CourtListener ids 652137/652138 are RECAP storage ids; both PDFs are byte-identical scans. | R4 verified (link 200) | OCR plus page images |
| C27 | R1 row: "Dahl, Magesh, Suzgun & Ho, "Large Legal Fictions: Profiling Legal Hallucinations in Large Language Models" (E2), JLA 16(1), 2024" | SUPPORTED | Resolver matches title and DOI 10.1093/jla/laae003 on crossref, openalex, arxiv. Volume/issue 16(1): not re-checked in this audit (the dossier does not list it); keep as in v1 or drop "16(1)" if the builder wants only what was verified. | R1 verified | resolver |
| C28 | R5: "Crosby, "Building safer lawyer agents", 9 Nov 2026 (E3); company's own account; background only, not relied on in the argument" | SUPPORTED | Dossier S3: displayed title "Building safer lawyer agents" and date "November 9, 2026" confirmed. The post does not call Testudo "the insurer"; it gives no scope, exclusions, limits or claims; it is the company's own claim ("about 20% of the work our lawyers used to do"). The memo says none of this beyond "company's own account", so no correction. The HTML `<title>` differs from the displayed title; refs-v4 uses the displayed title. | R5 verified (link 200) | text |
| C29 | "E3's policy scope, exclusions, limits and paid claims (R5 gives none)" | SUPPORTED | Dossier S3: the post gives no scope, exclusions, limits or claims. | R5 | text |
| C30 | R6: "NALP press release on 2025 law-student recruiting, 26 Jan 2026 (E4); background only" | SUPPORTED | Dossier S3: full title "Law Student Recruiting Moves Earlier as Employer-Sponsored Hiring Expands, New Report Finds", 26 Jan 2026; the E4 figures are confirmed; AI is not mentioned. | R6 verified (link 200) | text |
| C31 | R7: "NALP Bulletin+, "U.S. Law Firm Lateral Hiring Shows Broad Growth in 2025", May 2026 (E5); background only" | SUPPORTED | Dossier S3 / errata-E5: exact title, May 2026. | R7 verified (link 200) | text |
| C32 | R8: "Thomson Reuters Institute, Law Firm Financial Index Q3 2026, 3 Nov 2026 (E6); background only" | SUPPORTED, title fixed | Dossier S3: title "Law Firm Financial Index Q3 2026: Expense pressure dampens law firms' hottest summer", dated November 3, 2026, not gated. The sheet's "weekday-adjusted" qualifier was dropped on the sheet; the memo does not use it. The only "AI" mention is for Q3 2025. | R8 verified (link 200) | text |
| C33 | "the sheet's E5 line says lateral growth was "mostly larger firms"; R7 says firms of 250 or fewer lawyers grew most (nearly 44%) and firms of more than 1,000 least (+10.6%). This memo does not use that line." | SUPPORTED | "mostly larger firms" is in the evidence sheet (`es.json`, E5). errata-E5: NALP says firms of 250 or fewer lawyers grew most (nearly 44%) and firms of more than 1,000 least (+10.6%); overall +16%/16.4% across 305 offices/firms. The sheet line is wrong; the memo already flags it. Optional addition: the 305-office base. | R7 | text |
| C34 | "Not established: the assumed broad privilege ruling itself (R4 is narrower); ... any source on the auditability, revocability or monitoring of private model stacks; the inertia rival." | SUPPORTED | No source read tests these. Wording is a gap statement. | n/a | n/a |
| C35 | Part 7: pass 1 said "Skipped: 3b (privilege ruling) — that is a market-segmentation and data-control question; it bears less directly on the card's correction-pathway concern" | SUPPORTED | `pass1/round1/safety-community.md` line 19: "Skipped: **3b** (privilege ruling) — that is a market-segmentation and data-control question; it bears less directly on the card's correction-pathway concern." (bold markers only differ) | n/a | text |
| C36 | Part 7: pass 2 said "a market-segmentation and data-control question, less central to the card's correction-pathway concern." | SUPPORTED | `pass2-portable/safety-community/memo.md` line 71: "Skipped: **3b** (privilege ruling) — a market-segmentation and data-control question, less central to the card's correction-pathway concern." | n/a | text |
| C37 | Part 7: supplement "argued 3b as segmentation and vendor gatekeeping, with the chain "smaller firms face a choice between protection and tooling → a two-tier capability gap opens along privilege lines → private-model vendors gain gatekeeping power over privileged work → incidents on private infrastructure are harder for outsiders to inspect."" | SUPPORTED with fix | `supplement/safety-community/memo.md` line 23 (Chain). Words match; the quoted chain continues "→ the card's independently-reviewable-incident requirement becomes harder to satisfy exactly where the stakes are highest", and the memo's closing period sits inside the quotation. See F7 | n/a | text |
| C38 | Part 7: "It did not separate firms that self-host private models from firms that buy them." | SUPPORTED | The supplement chain (line 23) says "firms with capital build or buy private-model routes" and treats private-model vendors as gatekeepers, without separating the two groups; no "self-host" or "audit" in that file. | n/a | text |
| C39 | Part 7: "My pass 1 stress answer already named "permission scoping, revocation, logged evaluation" as architecture-level controls, but for the case where the duty-bearer is removed, not for private routes." | SUPPORTED | `pass1/round1/safety-community.md` line 25 (stress question): "...correction pathways must be built into architecture — permission scoping, revocation, logged evaluation — ...", in the case "if the duty did not stay with licensed lawyers". | n/a | text |
| C40 | Part 7: "private, firm-controlled infrastructure can in principle be auditable and revocable (no source read supports this)" | SUPPORTED as labelled inference | Labelled; no source claimed. | n/a | n/a |
| C41 | "L1" / "our inference" label placement | SUPPORTED | There is no "L1" label in memo-v1. "our inference" appears at lines 3, 11 (twice), 23 and 33 and "Our reading, not the court's holding" at line 25; each attaches to a statement the memo says no source supports. Line 11's chain sentence and the R1 "same verification need holds on private routes" sentence are labelled. | n/a | n/a |
| C42 | Every "unverified" mark in v1 | SUPPORTED | There are none: memo-v1.md has no "unverified" text and all eight Citations rows say "verified". The marks for R2-R8 rest on a link answering 200 (see (a)); the memo's Methods paragraph says so. In v4 the builder copies marks from receipt-v4.json (all "verified"). | all verified | n/a |
| C43 | Methods paragraph: "receipt sha256 414d4c5e...ec35"; "R1 matched on crossref, openalex, semantic-scholar and arxiv; R2–R8 carry "verified" because the link answered 200 ..." | SUPPORTED for v1, must be replaced in v4 | Describes receipt-v1 and the original run; v4 has a new receipt (sha256 in (a)). Replace the Methods sentences with v4 values; first-run/second-run note per (a). | n/a | n/a |

## (c) FIX LIST for the builder

Apply to memo-v1.md text to produce v4. Each item is "replace EXACT OLD with EXACT NEW" or "delete". Quotes below use straight double quotes; keep the memo's own typography.

**F1** (C1, header). Replace
`(one narrower, related ruling was found and read: R4, see 5)`
with
`(one narrower, related ruling, R4, is read closely here; see 5)`

**F2** (C1, C25, Part 5, last sentences). Replace
`Privilege rules specific to a lawyer's use of third-party AI: not established.`
with
`Other 2026 trial-level orders on AI chats exist and do not all point the same way; this memo did not read them and cites none, and no appellate ruling was found. Privilege rules specific to a lawyer's use of third-party AI: not established.`
(Option B, see D1: if Michael wants Warner cited, add a row R9 first.)

**F2b** (C1, Part 6). Replace
`A further reported privilege decision, beyond Heppner (R4), applying waiver`
with
`A further reported privilege decision, beyond Heppner (R4) and the other trial-level orders noted in 5, applying waiver`

**F3** (C7, C8, C9, Part 2). Replace
`the study's abstract reports legal hallucinations "between 58% of the time with ChatGPT 4 and 88% with Llama 2, when these models are asked specific, verifiable questions about random federal court cases", with performance varying "across jurisdictions, courts, time periods, and cases" (R1). R1's abstract does not address privately hosted deployments;`
with
`the study reports that "when asked a direct, verifiable question about a randomly selected federal court case, LLMs hallucinate between 58% (ChatGPT 4) and 88% (Llama 2) of the time" (R1, section 1), and its abstract documents "trends across jurisdictions, courts, time periods, and cases". R1 tests public-facing models and does not address privately hosted deployments;`

**F4** (C11, C12, Part 5). Replace
`to supervise their employees and agents"; it adds that "lawyers may not abdicate`
with
`to supervise their employees and agents, ..."; in Part II.A it adds that "lawyers may not abdicate`

**F5** (C21, Part 5). Replace
`and because the defendant "waived the privilege by sharing that information with Claude and Anthropic, just as if he had shared it with any other third party" (n. 3).`
with
`and, as an alternative ground for any information he input that was privileged, because he "waived the privilege by sharing that information with Claude and Anthropic, just as if he had shared it with any other third party" (n. 3, p. 8). The court's main grounds were that Claude is not a lawyer, that the exchanges were not confidential, and that he did not communicate with Claude to obtain legal advice.`

**F6** (C22, Part 5). Replace
`who may act as a lawyer's agent" (p. 7).`
with
`who may act as a lawyer's agent within the protection of the attorney-client privilege" (p. 7); the court called this a hypothetical and did not rest on it.`

**F7** (C37, Part 7). Replace
`incidents on private infrastructure are harder for outsiders to inspect." It did not separate`
with
`incidents on private infrastructure are harder for outsiders to inspect → ...". It did not separate`

**F8** (C20, optional). Replace `third parties'" (p. 6)` with `third parties,' including 'governmental regulatory authorities'" (p. 6)`. Optional because the memo's quotation is a fair partial quote; including it shows the policy reaches government disclosure.

**F9** (C14, optional, only if Michael wants it). After `the opinion does not say the second part.` add
` On confidentiality it says self-learning tools may disclose information "even if the tool is used exclusively by lawyers at the same firm" (R3).`
(Source: Op. 512, line 314 of the extracted text (confidentiality section; page not recorded), text-verified; this supports the first inference part only.)

**F10** (C17, C26, C43). Replace the Citations rows and Methods items as below.

Citations rows exactly as they should appear in v4 (marks copied from receipt-v4.json; all are "verified" there):

| Ref | Source | Link | Resolver check |
|---|---|---|---|
| R1 | Dahl, Magesh, Suzgun & Ho, "Large Legal Fictions: Profiling Legal Hallucinations in Large Language Models" (E2), JLA 16(1), 2024 | https://doi.org/10.1093/jla/laae003 | verified |
| R2 | LawSites (Bob Ambrogi, 30 July 2024), "In First Ethics Ruling on Gen AI, ABA Says Lawyers Must Have Reasonable Understanding of the Technology, But Need Not Become Experts"; secondary account of ABA Formal Opinion 512 (E1); the LawSites URL redirects to lawnext.com | https://www.lawsitesblog.com/2024/07/in-first-ethics-ruling-on-gen-ai-aba-says-lawyers-must-have-reasonable-understanding-of-the-technology-but-need-not-become-experts.html | verified |
| R3 | ABA Standing Committee on Ethics and Professional Responsibility, Formal Opinion 512, "Generative Artificial Intelligence Tools" (29 July 2024); faithful mirror hosted by LawNext, byte-identical to the Internet Archive capture of the ABA-hosted PDF (E1); the americanbar.org page returned 403 to automated fetch | https://www.lawnext.com/wp-content/uploads/2024/07/aba-formal-opinion-512.pdf | verified |
| R4 | United States v. Heppner, No. 25 Cr. 503 (JSR) (S.D.N.Y. 17 Feb 2026), Memorandum, ECF No. 27 (added; not on the sheet); scanned PDF with no text layer, read via OCR text of the Akin Gump copy checked against the page images | https://storage.courtlistener.com/recap/gov.uscourts.nysd.652138/gov.uscourts.nysd.652138.27.0.pdf | verified |
| R5 | Crosby, "Building safer lawyer agents", 9 Nov 2026 (E3); company's own account; background only, not relied on in the argument | https://crosby.ai/blog/ai-agent-insurance | verified |
| R6 | NALP, "Law Student Recruiting Moves Earlier as Employer-Sponsored Hiring Expands, New Report Finds" (press release, 26 Jan 2026) (E4); background only, not relied on in the argument | https://www.nalp.org/uploads/PressReleases/NALP2026PerspectivesLawStudentRec_1.26.26.pdf | verified |
| R7 | NALP Bulletin+, "U.S. Law Firm Lateral Hiring Shows Broad Growth in 2025", May 2026 (E5); background only, not relied on in the argument | https://www.nalp.org/0526research | verified |
| R8 | Thomson Reuters Institute, "Law Firm Financial Index Q3 2026: Expense pressure dampens law firms' hottest summer", 3 Nov 2026 (E6); background only, not relied on in the argument | https://www.thomsonreuters.com/en/institute/reports/lffi-q3-2026-expense-pressure | verified |

Add under the table, as a plain sentence: `"verified" for R2-R8 means the link answered HTTP 200 and nothing more; for R1 it means crossref, openalex and arxiv matched. It does not mean the source says what the memo says; see sourcing-v4-note.md.`

Methods items to replace in v4: the receipt sha256 (new value in (a): `5ea428323ad6b98e2b3082a36076088e6b4ff7219655139b7e24d8fc47c1169b`); the "Resolver steps (editor audit)" sentence (new command `python3 -m scripts.ars_portable verify` on refs-v4.json, checked 2026-12-10T23:00:23Z, second run after a rate-limit retry; first run kept as receipt-v4-attempt-1.json; R2-R8 "verified" because the link answered 200, openalex answered budget-exhausted, Semantic Scholar answered 429 for some); the editor sentence ("the editor read R1 (abstract), R3, R4 and R5-R8") should add: R2 (LawSites page) and the Heppner page images, and that the editor checked every quotation against source text (see (d)).

## (d) Quotation check summary

- Quotations in memo-v1: 17 (Part 1: 2; Part 2: 2; Part 5 Op. 512: 4; Part 5 Heppner: 4; Part 7: 4; Citations note: 1).
- Matched exactly in extracted text: 16 (Op. 512 x6 including the two Part 1 quotes, Heppner x4, Part 7 earlier memos x4, "mostly larger firms" on the sheet, R1 "across jurisdictions, courts, time periods, and cases").
- Heppner quotes (4): matched in the OCR text and also read against page images p. 6, p. 7 and p. 8; no source for them is a native text layer. Anything outside the Akin OCR text plus images was not used.
- Image-only: none. Every quotation has a text match; the Heppner ones are OCR text confirmed by eye.
- Corrected: 1 quotation relocated or replaced (the R1 abstract quote, F3, exact only in the arXiv v2 abstract); 1 locator corrected ("abdicate" is Part II.A, not the opening summary, F4); 1 characterisation corrected (n. 3 is an alternative ground, F5).
- Completed or ellipsis-marked: 3 (opening summary quote F4, p. 7 hedged dictum F6, supplement chain F7); 1 optional (p. 6 policy quote F8).
- Cut: 0.
- Note: the quotation-check false negatives I first hit were my test's typography and page-break handling, not memo errors; both were confirmed by eye in the sources.

## (e) What could not be verified, and why

- The americanbar.org copy of Op. 512: returns 403 to automated fetch. Not needed: the LawNext PDF is byte-identical to the archived ABA file.
- The inner quotations in Heppner p. 6 ("inputs", "outputs", "train", "third parties") against Anthropic's own privacy policy (as of 19 Feb 2025): I did not fetch the policy; the memo attributes them to the court's quotation.
- Heppner pages 1 and 11: OCR text only; no memo quotation comes from those pages.
- Warner v. Gilbarco and the other 2026 orders: dossier S2 only; I did not re-read them. The memo cites none, and F2 says so.
- R1 volume/issue "16(1)": not re-checked here (the resolvers matched title and DOI only).
- Semantic Scholar and OpenAlex: refused R2-R8 (budget exhausted or HTTP 429) in both runs; those marks rest on link status 200 only. R1's link answered 403.
- Whether a more recent bar opinion on privilege and AI vendors exists (the Part 6 signpost): not searched; the memo's "not established" is a statement about what this memo read.

## (f) Anything Michael must decide

- D1. Whether to name and cite Warner v. Gilbarco (E.D. Mich. 10 Feb 2026, ECF No. 94; work product only; pro se plaintiff; declined waiver) as R9, with the CourtListener PDF link above. This would widen the Part 5 evidence, so default is F2 (no citation, an honest "other orders exist, not read here").
- D2. Whether to add the Op. 512 "exclusively by lawyers at the same firm" sentence (F9). It supports the memo's own inference about private routes, but the memo does not need it.
- D3. Whether the R1 quote should move to the journal's own wording (F3, recommended) or the arXiv v2 abstract (then cite arXiv 2401.01301 as an added source; the 58% figure differs between arXiv v1, arXiv v2 and the journal).
- D4. Disposition of each retained claim (retain/revise/reject) remains Michael's; nothing here is a finding.
