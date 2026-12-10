# Sourcing note v4: environmental-critics, memo-v1 (editor check against primary text, 10 Dec 2026)

## (a) Header

- Persona: environmental-critics. Memo checked: `edited/environmental-critics/memo-v1.md` (not edited; no v1-v3 file, receipt or card was changed). Date: 10 December 2026.
- Inputs used: memo-v1.md, refs-v1.json, receipt-v1.json, sourcing-note.md and trim-note.md (v1 audit, re-checked, not trusted); packet.json of the 2026-12-08 run (map, shock 3b text, evidence sheet); the three earlier memos of this persona listed in manifest.json (pass1/round1, pass2-portable, supplement); dossier-S1, dossier-S2, dossier-S3 and errata-E5 in `_sources-v4/`; extracted source texts under the scratchpad `src/` folder (`aba512/lawnext.txt`, `luccioni/arxiv_latest.txt`, `nalp-recruiting/pr.txt`, `nalp-lateral/0526research-article-body.txt`, `heppner/akin.txt`, page images `heppner/img/p-01.png` and `p-11.png`). No other persona's folder or output was opened.
- Receipt: `receipt-v4.json`, ARS commit 140a4d60ec045f841b12718bf68f77cb14a1a4bc, checked 2026-12-10T22:46:02Z.
  - sha256 of the file (`sha256sum`): `1b374b02929835f83fb87b1919aa9a77ad550868ff13ead369f473f5aefdaf4a`.
  - sha256 recorded inside the receipt (`receipt_sha256`, the figure `verify` prints and the old Methods block quoted): `a0187c5f9e3b9b74ad44af06e06d5392ef0cc111457ebd7c613d52a07872fa48`.
  - First attempt kept as `receipt-v4-attempt-1.json`, sha256 `bd5257a2832e5b48bff5ffd5d95208e41999b72b5a6ed2b856318da9028b58da` (recorded `b877fd04821bdd615306e3b7f2405ffceb4f1b9060f65d1e1faad82a9e52b9dc`). It hit resolver limits (OpenAlex daily budget, Semantic Scholar 429), so I waited 65 seconds and ran once more per the brief. The retry gave the same marks; OpenAlex stayed exhausted (it refills at midnight UTC) and Semantic Scholar answered for different references. The retry is the receipt of record.
- Resolver results, 8 references: 7 `verified`, 1 `unverified`.
  - e2 (Dahl) and l1 (Luccioni DOI) are `verified` by index (Crossref, OpenAlex, arXiv; Semantic Scholar did not answer in the final run). Their DOI links return HTTP 403 to automated fetch.
  - e1 (LawNext copy of ABA 512), e4, e5, heppner_storage and l1_arxiv are `verified` only because the link answered HTTP 200. No resolver matched them.
  - heppner_docket is `unverified` in the receipt: the automated link check returned HTTP 403. The dossier author fetched the same page with HTTP 200 and the real docket listing; I record the receipt's mark as it stands.
- What the marks mean: "verified" says only that a source is indexed or its link answered. It does not say the source supports a sentence. Every verdict in (b) comes from reading the source's own words.

Source classes used below: PRIMARY (the issuing body's own text); FAITHFUL MIRROR (a copy checked as identical to the primary); SECONDARY (preprint or other copy; page numbers are the copy's).

## (b) Claim ledger

"Text" means the verdict rests on extracted text. "Image" marks quoted words read only from a page image; none are image-only here. Heppner text is an OCR layer (Akin Gump copy), page numbers are the court's own "Page N of 12" stamps; the scan at CourtListener has no text layer. Pages 1 and 11 were also checked against page images by me (the dossier author had not viewed them); pages 2 to 10 and 12 were eye-checked by the dossier author.

Copy URLs:
- ABA 512: LawNext copy https://www.lawnext.com/wp-content/uploads/2024/07/aba-formal-opinion-512.pdf (sha256 f6c42f21ad74128c882c21cec9230b7be1b12c009ee25f8bf7848ffcb3ff031f, byte-identical to the ABA-hosted PDF as archived by the Internet Archive on 2024-08-01, 2025-12-13 and 2026-01-14). ABA canonical URL https://www.americanbar.org/content/dam/aba/administrative/professional_responsibility/ethics-opinions/aba-formal-opinion-512.pdf returns 403 to automated fetch; archived capture https://web.archive.org/web/20240801055924id_/https://www.americanbar.org/content/dam/aba/administrative/professional_responsibility/ethics-opinions/aba-formal-opinion-512.pdf.
- L1: SECONDARY arXiv v3 text https://arxiv.org/abs/2311.16863 (the ACM page returns 403; page numbers below are arXiv's).
- E4: PRIMARY https://www.nalp.org/uploads/PressReleases/NALP2026PerspectivesLawStudentRec_1.26.26.pdf (real text layer).
- E5: PRIMARY https://www.nalp.org/0526research (article body read).
- Heppner: PRIMARY scan https://storage.courtlistener.com/recap/gov.uscourts.nysd.652137/gov.uscourts.nysd.652137.27.0.pdf (storage ids 652137 and 652138 serve the same file, sha256 b7bd04c0...f920c); OCR text copy https://www.akingump.com/a/web/ssTGsd5NHbtZ1onzXQMTye/1_25-cr-503-27-memorandum.pdf (FAITHFUL for the passages checked, not native text); real docket https://www.courtlistener.com/docket/71872024/united-states-v-heppner/.
- Earlier memos: `process/setup-2026-12-08-shocks-exploratory/pass1/round1/environmental-critics.md` (pass 1), `.../pass2-portable/environmental-critics/memo.md` (pass 2), `.../supplement/environmental-critics/memo.md` (supplement).

| id | memo text (exact) | verdict | source words (exact), locator, copy | receipt mark | text / image |
|---|---|---|---|---|---|
| C1 | "E1's competence, supervision and independent-review duties do not depend on privilege doctrine (E1 does not discuss privilege waiver)" | supported | "privilege" occurs once in E1, in an e-discovery sentence: "segregate privileged documents" (p. 1). "waive", "work product" and "attorney-client" do not occur. The duties come from Model Rules 1.1, 1.6, 5.1, 5.3 as the opinion cites them. LawNext copy of ABA 512. | e1 verified (link 200) | text |
| C2 | "L1 measures energy and carbon for inference and says water and mining impacts of inference "have yet to be estimated,"" | softened | "in-depth work quantifying the costs of model inference and deployment is limited and their environmental impacts, in terms of energy and carbon as well as water and mining of rare earth minerals, have yet to be estimated." (introduction, arXiv v3). The sentence covers all of energy, carbon, water and mining as unestimated in prior work; L1 itself then measures energy and carbon per 1,000 inferences. | l1 verified (index); l1_arxiv verified (link 200) | text |
| C3 | "land, grid load and who bears them: not established" | supported | Land, grid load and host-community incidence do not appear in L1 (searched). Memo's own "not established" label is correct. | as C2 | text |
| C4 | "The map names the first two channels; it has no axis for the third." | corrected | packet.json map has two axes: check cost, and whether loss stays with the parties or moves to new third parties. It does not name "channels" or the three bearers. | not a source; packet frozen | text |
| C5 | "Loss lands on three bearers: clients lose the protection their materials held; firms pay the migration;" | softened | No source. Only the third bearer is labelled "our inference"; the first two need the label too. | n/a | n/a |
| C6 | "finds multi-purpose generative models far costlier than task-specific ones" | softened | "We find that multi-purpose, generative architectures are orders of magnitude more expensive than task-specific systems" (abstract). Body (section 4.2, p. 8): "the difference is several orders of magnitude - e.g. with the most efficient task-specific models emit 0.3g of CO2eq per 1,000 inferences for extractive question answering on a dataset like SciQ, multi-purpose models emit 10g for the same task." For summarization "the task-specific and multi-purpose models are closer in terms of emissions". So the gap is large on discriminative tasks and smaller for summarization. | as C2 | text |
| C7 | "that dedicated capacity carries more infrastructure per task than shared systems is not tested by L1 ... for private versus shared deployment, not established" | supported | L1 compares model types on A100 GPUs, 88 open and task-specific models, 1,000 inferences per dataset. No private-versus-shared deployment comparison, no siting. | as C2 | text |
| C8 | "The map reads 3b as loss allocation among lawyer, client and new third parties." | corrected | packet.json map: see C4. The map has an axis on whether loss stays with the parties or moves to new third parties; it does not "read 3b". | not a source | text |
| C9 | "The ruling also need not shrink AI use; it can simply redistribute who can afford protected use." | softened | No source; an inference, not labelled where it stands. | n/a | n/a |
| C10 | "80% of offers for 2026 2L summer programs resulted from employer-sponsored recruiting" | supported | "80% of offers resulted from employer sponsored recruiting, compared to just 20% through" (E4 press release, p. 1, line 18 of the text). | e4 verified (link 200) | text |
| C11 | "the national average was eight 2L summer associates per office in 2025, down from nine in 2024" | corrected | "the average number of 2L summer associates per individual office was eight in 2025, down from nine in 2024, and 10 in 2022 and 2023" (E4). It is an average per office among respondents, not a national average. No respondent count is given; the release says "firms provided office-level data to the extent possible ... in some instances, firms were only able to provide firm-wide or multi-office data." | as C10 | text |
| C12 | "total offer volume for summer 2026 was up 0.4%" | supported | "Overall, total offer volume for summer 2026 2L programs was essentially flat, increasing by just 0.4% as compared to the prior recruiting cycle." Memo's number is right; NALP's word is "essentially flat". | as C10 | text |
| C13 | "lateral hiring was up 16% overall in 2025" | supported | "total hiring volume increased 16.4% from 2024 in these 305 offices/firms" (E5 Bulletin+). | e5 verified (link 200) | text |
| C14 | "firms of 250 or fewer lawyers saw the largest gains (nearly 44%)" | supported | "Smaller firms of 250 or fewer lawyers saw the largest gains in lateral hiring in 2025, with hiring up nearly 44% overall." NALP also says the respondent pool "may fluctuate from year-to-year" and 10% of the 305 respondents were this size. | as C13 | text |
| C15 | "firms of more than 1,000 lawyers the smallest increase (+10.6%)" | supported | "firms of more than 1,000 lawyers, which saw the smallest increase (+10.6%) in 2025." Also "lateral hiring was up across firms of all sizes in 2025." | as C13 | text |
| C16 | "Neither source, in the text we read, attributes these figures to AI" | supported | The words AI, artificial and generative do not occur in the E4 press release or in the E5 article body read. The E4 full report is members-only and was not read. The memo's wording "in the text we read" is accurate. | as C10, C13 | text |
| C17 | "Work returning in-house keeps more document-level review inside firms where juniors sit (our inference)" | supported | Labelled inference. No source claim. | n/a | n/a |
| C18 | "E1 ties generative-AI use to competence, confidentiality, supervision and independent review of output; it does not discuss privilege or waiver." | supported | See C1. Duties named in the opinion's own sections on competence, confidentiality, supervision. | e1 | text |
| C19 | "evaluate the risks that the information will be disclosed to or accessed by others outside the firm" | supported (exact quotation) | "evaluate the risks that the information will be disclosed to or accessed by others outside the firm" (E1 p. 6, around lines 302-303 of lawnext.txt). Matched by grep. | e1 | text |
| C20 | "to read a tool's terms of use and privacy policy" | supported | "As a baseline, all lawyers should read and understand the Terms of Use, privacy policy, and related contractual terms and policies of any GAI tool they use" (E1 p. 7). | e1 | text |
| C21 | "and, for vendor-hosted tools, to check how the tool preserves confidentiality and whether it retains submitted information." | corrected | E1 p. 11 says earlier cloud-computing and outsourcing opinions "suggest" lawyers should ensure that the tool "is configured to preserve the confidentiality and security of information" and "determine whether the [GAI tool] retains information submitted by the lawyer before and after the discontinuation of services or asserts proprietary rights to the information". The directive is borrowed from those opinions, not a freestanding rule for vendor-hosted tools. | e1 | text |
| C22 | "We found nothing in it on where inference physically runs, or on its energy or siting." | softened | Servers appear once: GAI tool servers "are subject to their own failures and may be an attractive target of cyber-attacks" (E1). Nothing on physical location, energy or siting. | e1 | text |
| C23 | "with one real ruling found and read" | corrected | Other district-court rulings on AI-tool privilege or work product exist (dossier-S2 section S2.6: Warner v. Gilbarco, E.D. Mich., 10 Feb 2026, work product only, pro se plaintiff, ECF 94, https://storage.courtlistener.com/recap/gov.uscourts.mied.379552/gov.uscourts.mied.379552.94.0.pdf; and others). The memo may only say it found and read one. | n/a (Warner not in refs) | text (dossier) |
| C24 | "In United States v. Heppner (S.D.N.Y., 17 February 2026) the court held" | softened | ECF 27 is a "Memorandum" of 17 Feb 2026 explaining a bench ruling of 10 Feb: the court "granted from the bench the Government's motion for a ruling that certain written exchanges that defendant Bradley Heppner had with a generative artificial intelligence ("AI") platform were not protected from Government inspection by either the attorney-client privilege or the work product doctrine." (p. 1, also checked against the page image). Docket: No. 25 Cr. 503 (JSR), ECF No. 27. | heppner_storage verified (link 200); heppner_docket unverified (403) | text; p. 1 also image |
| C25 | "a consumer AI platform" | corrected | "publicly available AI platform" (p. 2). The word "consumer" does not occur anywhere in the OCR text. | as C24 | text |
| C26 | "unprivileged" | corrected | The holding is that the exchanges were "not protected ... by either the attorney-client privilege or the work product doctrine" (p. 1). Privilege rests on three grounds (Claude is not an attorney; no confidentiality; no legal advice sought) and work product on "not prepared by or at the behest of counsel". Waiver appears only in footnote 3 (p. 8). | as C24 | text; p. 1 image |
| C27 | "the platform's privacy policy reserved collection of inputs, use of them for training and disclosure to third parties (opinion p. 6)" | supported | Anthropic "collects data on both users' "inputs" and Claude's "outputs," that it uses such data to "train" Claude, and that Anthropic reserves the right to disclose such data to a host of "third parties,"" (p. 6). Memo omits outputs; correct to include them. | as C24 | text |
| C28 | "one defendant, a public platform, no direction by counsel (pp. 7, 12)" | supported | p. 7: "Heppner did not do so at the suggestion or direction of counsel." p. 12: "Here, there is no dispute that Heppner acted on his own when he created the AI Documents." "Public" becomes "publicly available" (p. 2). Also p. 7, conditional only: "Had counsel directed Heppner to use Claude, Claude might arguably be said to have functioned in a manner akin to a highly trained professional who may act as a lawyer's agent". | as C24 | text |
| C29 | "In the pages we read (1, 6–8, 11–12) it does not address reserved or enterprise deployments" | supported | Whole opinion (12 pages, OCR text): the words "enterprise", "zero", "retention" and "contractual" do not occur. The page list is now stale: all twelve pages were read as OCR text. | as C24 | text |
| C30 | "Whether current waiver law already reaches vendor-hosted models generally: not established." | supported | Memo's own label. No contrary source found; Heppner decides only the facts before it and no appellate ruling was found. | n/a | n/a |
| C31 | "an infrastructure rerouting" | supported (exact quotation) | Supplement, line 23: "My card reads it as an infrastructure rerouting". | n/a | text |
| C32 | "a two-tier market" | supported (exact quotation) | Supplement, line 21: "a two-tier market: those who can keep privilege, those who cannot". | n/a | text |
| C33 | "rebuilds the data-center footprint at smaller scale and higher unit cost" | supported (exact quotation) | Supplement, line 21: "on-prem and private inference rebuilds the data-center footprint at smaller scale and higher unit cost, concentrated away from beneficiaries." | n/a | text |
| C34 | "whether vendors offer confidentiality-preserving shared deployments that courts accept: not established" | corrected (case only) | Supplement, line 21: "Whether vendors offer confidentiality-preserving shared deployments that courts accept: not established." The memo lowercases the opening W inside quotation marks, which is not an exact match. | n/a | text |
| C35 | "The test, taken from my pass 1 and pass 2 memos, where "smallest adequate system" is the card's commitment" | corrected | The phrase "smallest adequate system" appears in pass 1 (line 11, branch 1b skip; line 87, branch 3c) and in pass 2 (line 7, 1b skip; line 93, 3c). It is not applied to 3b there; the test applied to a ruling-driven build-out is new in this memo. The quoted words are exact. | n/a | text |
| C36 | "my passes 1 and 2 skipped 3b because it "touches data locality, which my card cares about,"" | corrected | Pass 1 line 67 and pass 2 line 71: "Skipped: **3b** (privilege ruling) — it touches data locality, which my card cares about, but 3a and 3c bear on who checks and who bears loss more directly." The stated reason is that 3a and 3c bear more directly on who checks and who bears loss; "touches data locality" is the clause about the card's interest. The quoted words are exact but truncated into a reason the passes did not give. | n/a | text |
| C37 | "sited by cost, not consent" | supported (exact quotation) | Supplement, line 21: "private infrastructure sited by cost, not consent". The memo's "capacity is" wrapper is loose; the supplement says "private infrastructure". | n/a | text |
| C38 | "my passes 1 and 2 skipped 3b" | supported | Pass 1 line 67 and pass 2 line 71 (see C36). | n/a | text |
| C39 | Citations row: "Dahl et al., "Large Legal Fictions," J. Legal Analysis 2024 (E2)" | cannot verify as used | Dahl is cited but no sentence in the body relies on it. ABA 512's footnote on hallucination cites Magesh et al., not Dahl (dossier-S1). The row is indexed (Crossref, OpenAlex), but nothing in the memo rests on it. | e2 verified (index) | n/a |

Tally: 39 claims checked. Supported 22 (C1, C3, C7, C10, C12, C13, C14, C15, C16, C17, C18, C19, C20, C27, C28, C29, C30, C31, C32, C33, C37, C38). Corrected 10 (C4, C8, C11, C21, C23, C25, C26, C34, C35, C36). Softened 6 (C2, C5, C6, C9, C22, C24). Cut 0. Cannot verify 1 (C39, cited but not relied on).

## (c) FIX LIST

Apply each to memo-v1 text to make v4. OLD strings are copied exactly from memo-v1.md; NEW strings follow.

F1 (C2, C3). Replace
`L1 measures energy and carbon for inference and says water and mining impacts of inference "have yet to be estimated," and land, grid load and who bears them: not established.`
with
`L1 measures energy and carbon per 1,000 inferences, and its introduction says that the environmental impacts of model inference and deployment, covering energy and carbon as well as water and mining, "have yet to be estimated"; L1 itself measures energy and carbon only. Land, grid load and who bears them: not established.`

F2 (C5). Replace
`Loss lands on three bearers: clients lose`
with
`Our inference, not a sourced finding: loss lands on three bearers. Clients lose`

F3 (C4). Replace
`The map names the first two channels; it has no axis for the third.`
with
`The frozen map has two axes (check cost; whether loss stays with the parties or moves to new third parties); it has no axis for where inference physically runs, which is where the third channel arises.`

F4 (C6). Replace
`finds multi-purpose generative models far costlier than task-specific ones`
with
`finds multi-purpose generative models costlier than task-specific ones on discriminative tasks (its example: 0.3 g versus 10 g of CO2eq per 1,000 inferences for extractive question answering) and closer for summarization`

F5 (C8). Replace
`The map reads 3b as loss allocation among lawyer, client and new third parties. We add the infrastructure reading: rerouting compute changes absolute physical burdens even when legal outcomes are unchanged.`
with
`The map's second axis asks whether loss stays with the parties or moves to new third parties. We add the infrastructure reading: rerouting compute changes absolute physical burdens even when legal outcomes are unchanged (our inference).`

F6 (C9). Replace
`The ruling also need not shrink AI use;`
with
`Our inference: the ruling also need not shrink AI use;`

F7 (C11, C12). Replace
`the national average was eight 2L summer associates per office in 2025, down from nine in 2024; total offer volume for summer 2026 was up 0.4%.`
with
`among responding offices (the release gives no count and says some firms reported firm-wide or multi-office data), the average number of 2L summer associates per office was eight in 2025, down from nine in 2024 and ten in 2022 and 2023; total offer volume for summer 2026 2L programs was, in NALP's words, "essentially flat, increasing by just 0.4%".`

F8 (C13, C14). Replace
`lateral hiring was up 16% overall in 2025; firms of 250 or fewer lawyers saw the largest gains (nearly 44%)`
with
`lateral hiring was up 16.4% overall in 2025 among 305 reporting offices and firms; firms of 250 or fewer lawyers saw the largest gains (nearly 44%; about 10% of the respondents were this size, and NALP says the respondent pool "may fluctuate from year-to-year")`

F9 (C16). Replace
`Neither source, in the text we read, attributes these figures to AI;`
with
`Neither source, in the text we read (E4's full report is members-only and was not read), attributes these figures to AI;`

F10 (C21). Replace
`and, for vendor-hosted tools, to check how the tool preserves confidentiality and whether it retains submitted information.`
with
`and, citing its earlier cloud-computing and outsourcing opinions, to ensure that the tool is configured to preserve confidentiality and security and to determine whether the tool retains information the lawyer submits.`

F11 (C22). Replace
`We found nothing in it on where inference physically runs, or on its energy or siting.`
with
`We found nothing in it on where inference physically runs, or on energy or siting; its only mention of servers is that they are subject to their own failures and may be an attractive target of cyber-attacks.`

F12 (C23, C24, C25, C26, C27). Replace
`with one real ruling found and read. In United States v. Heppner (S.D.N.Y., 17 February 2026) the court held a defendant's own exchanges with a consumer AI platform unprivileged, in part because the platform's privacy policy reserved collection of inputs, use of them for training and disclosure to third parties (opinion p. 6).`
with
`with one real ruling found and read; other district-court rulings on AI-tool privilege or work product exist and we did not read them. United States v. Heppner, No. 25 Cr. 503 (JSR), ECF No. 27 (S.D.N.Y.) is a memorandum of 17 February 2026 explaining a bench ruling of 10 February. The court ruled that a defendant's own written exchanges with a publicly available AI platform were protected by neither the attorney-client privilege nor the work-product doctrine (opinion p. 1). On the privilege question it relied in part on the platform's privacy policy, which provides that the platform collects users' inputs and outputs, uses them to train its model, and reserves the right to disclose them to third parties (opinion p. 6).`

F13 (C28). Replace
`one defendant, a public platform, no direction by counsel (pp. 7, 12).`
with
`one defendant, a publicly available platform, no direction by counsel (pp. 7, 12). The court says that had counsel directed Heppner to use Claude, Claude "might arguably be said to have functioned in a manner akin to a highly trained professional who may act as a lawyer's agent"; that is conditional and decides nothing.`

F14 (C29). Replace
`In the pages we read (1, 6–8, 11–12) it does not address reserved or enterprise deployments,`
with
`In the opinion's twelve pages (OCR text; pages 1 and 11 also checked against page images) it does not address reserved, enterprise, zero-retention or contractually confidential deployments,`

F15 (C34). Replace
`left open "whether vendors offer confidentiality-preserving shared deployments that courts accept: not established."`
with
`left open "[w]hether vendors offer confidentiality-preserving shared deployments that courts accept: not established."`

F16 (C35). Replace
`The test, taken from my pass 1 and pass 2 memos, where "smallest adequate system" is the card's commitment: a ruling-driven build-out that raises compute for unchanged legal output fails it.`
with
`The test applies the card's commitment to the "smallest adequate system," which my pass 1 and pass 2 memos invoked on other branches (1b and 3c): a ruling-driven build-out that raises compute for unchanged legal output fails it. Applying it to 3b is new here.`

F17 (C36, C37). Replace
`my passes 1 and 2 skipped 3b because it "touches data locality, which my card cares about," and the supplement said capacity is "sited by cost, not consent";`
with
`my passes 1 and 2 skipped 3b, saying it "touches data locality, which my card cares about, but 3a and 3c bear on who checks and who bears loss more directly," and the supplement said private infrastructure is "sited by cost, not consent";`

F18 (C39). Decision for Michael (see (f)). If E2 is dropped, delete the Dahl row in Citations and the e2 entry in refs; if kept, say what it supports or label it background.

F19 Methods block. Replace the first bullet's receipt clause
`receipt sha256 63cc7941cb88933b6e719721216f21aaec51eadbd1d1f30c325fd0f18009bf87`
with
`receipt-v4 sha256 1b374b02929835f83fb87b1919aa9a77ad550868ff13ead369f473f5aefdaf4a (file hash; the receipt's own recorded hash is a0187c5f9e3b9b74ad44af06e06d5392ef0cc111457ebd7c613d52a07872fa48)`
Replace the "Resolver steps" bullet with:
`**Resolver steps:** `ars_portable verify` ran over refs-v4.json (8 references). Crossref and arXiv answered for all; OpenAlex answered for the Dahl and Luccioni DOIs only (daily budget exhausted); Semantic Scholar answered for one reference (HTTP 429 otherwise). Seven references are marked verified: Dahl and Luccioni (DOI) by index, and the ABA 512 LawNext copy, NALP E4, NALP E5, the Heppner storage copy and the Luccioni arXiv preprint by a live link (HTTP 200). The Heppner docket page is marked unverified (the automated check returned HTTP 403). "Verified" means indexed or reachable, not that the source supports a sentence; every claim was checked against the source's own words in sourcing-v4-note.md.`
Replace the "Sourcing and claim audit" bullet with:
`Sourcing and claim audit by a Claude Sonnet editor against primary text and the source dossiers (S1 to S3, errata E5), 10 Dec 2026, on Michael's instruction; persona argument unchanged; see sourcing-v4-note.md.`

Citations rows exactly as they should appear in v4 (marks copied from receipt-v4.json):

| Source | Mark (per receipt) |
|---|---|
| Dahl et al., "Large Legal Fictions," *J. Legal Analysis* 2024 (E2; cited, not relied on in the body unless Michael keeps it) — https://doi.org/10.1093/jla/laae003 | verified |
| Luccioni, Jernite & Strubell, "Power Hungry Processing," 2023 (L1; ACM DOI) — https://doi.org/10.1145/3630106.3658542 | verified |
| Luccioni, Jernite & Strubell, "Power Hungry Processing," arXiv preprint v3 (L1; the text actually read; secondary, page numbers are the preprint's) — https://arxiv.org/abs/2311.16863 | verified |
| ABA Formal Opinion 512, *Generative Artificial Intelligence Tools*, 29 July 2024 (E1; LawNext-hosted copy, byte-identical to the ABA-hosted PDF as archived by the Internet Archive) — https://www.lawnext.com/wp-content/uploads/2024/07/aba-formal-opinion-512.pdf | verified |
| NALP press release, "Law Student Recruiting Moves Earlier as Employer-Sponsored Hiring Expands, New Report Finds," 26 January 2026 (E4) — https://www.nalp.org/uploads/PressReleases/NALP2026PerspectivesLawStudentRec_1.26.26.pdf | verified |
| NALP Bulletin+, "U.S. Law Firm Lateral Hiring Shows Broad Growth in 2025," May 2026 (E5) — https://www.nalp.org/0526research | verified |
| *United States v. Heppner*, No. 25 Cr. 503 (JSR), ECF No. 27 (S.D.N.Y. 17 Feb. 2026) (memorandum) (CourtListener storage copy; scan with no text layer; text read from an OCR copy) — https://storage.courtlistener.com/recap/gov.uscourts.nysd.652137/gov.uscourts.nysd.652137.27.0.pdf | verified |
| *United States v. Heppner*, No. 25 Cr. 503 (JSR) (S.D.N.Y.) (CourtListener docket) — https://www.courtlistener.com/docket/71872024/united-states-v-heppner/ | unverified |

Note on the two Heppner rows: the memo's "storage id 652137" is a RECAP storage id, not a docket id; 652137 and 652138 serve the same ECF 27 file, and the pages /docket/652137/ and /docket/652138/ return a 404 body.

## (d) Quotation check summary

- Quotations taken from outside text in memo-v1: 9 (L1 "have yet to be estimated"; E1 "evaluate the risks that the information will be disclosed to or accessed by others outside the firm"; and seven from my earlier memos in Part 7: "an infrastructure rerouting", "a two-tier market", "rebuilds the data-center footprint at smaller scale and higher unit cost", "whether vendors ... not established", "smallest adequate system", "touches data locality, which my card cares about", "sited by cost, not consent"). The memo's own "not established" labels are self-flags, not quotations.
- Matched exactly by grep against extracted text: 8.
- Image-only: 0.
- Corrected: 1 (case of "whether", F15). Two more quoted strings match exactly but were put to a wrong use (C35, C36); the fixes change the framing, not the quoted words.
- Cut: 0.
- New quotations proposed in the fix list, each matched exactly by grep: "essentially flat, increasing by just 0.4%" (E4, with a line break only), "may fluctuate from year-to-year" (E5), "might arguably be said to have functioned in a manner akin to a highly trained professional who may act as a lawyer's agent" (Heppner p. 7, OCR), "touches data locality, which my card cares about, but 3a and 3c bear on who checks and who bears loss more directly" (pass 1 and pass 2), and "have yet to be estimated" (L1).

## (e) What could not be verified, and why

- Heppner has no native-text copy. All quotations rest on an OCR layer; pages 1 and 11 were checked against images by me, pages 2 to 10 and 12 by the dossier author. The CourtListener copy is a scan with no text layer. The hearing transcript (ECF 30) is PACER-restricted and was not read.
- The ACM version of L1 returns 403; its page numbers and any differences from arXiv v3 are not checked.
- E4's full report is members-only. Only the press release was read, so AI-related content in the full report is not excluded. The E5 chart values were not read; only the article body.
- The ABA-hosted PDF cannot be fetched by script (403). The LawNext copy is byte-identical to the Internet Archive capture of the ABA PDF, so the text is established; a live ABA fetch was not possible.
- No state bar opinions, later ABA amendments or later rulings were searched; the memo makes no claim about them.
- Whether other rulings (Warner and others) support or limit Heppner was read only in the dossier, not in the rulings themselves, by me.
- Resolver limits: OpenAlex budget exhausted and Semantic Scholar rate-limited; a re-run after midnight UTC could change which resolvers answer, not the claim verdicts.

## (f) For Michael to decide

1. Keep or drop the Dahl row (E2). It supports no sentence in the body.
2. Add Warner v. Gilbarco to Citations? F12 only says other rulings exist. Adding Warner would let the memo name one; I did not add it because the brief forbids widening the argument.
3. Use the LawNext copy of ABA 512 (reachable, byte-identical) or the ABA canonical URL (403 to automated fetch) as the link.
4. Whether to correct the frozen evidence sheet's E5 line "mostly larger firms" (the memo already uses the right figures; see errata-E5.md). The sheet was not touched.
5. Whether Heppner belongs on the shared evidence sheet for all personas; this memo's use of it is outside the sheet.
6. The text of Heppner rests on OCR plus image checks, and L1 on an arXiv preprint. Accept both or ask for native copies.
7. Every retained claim still needs your own disposition (retain, revise, reject, with reasons) before manuscript use.
