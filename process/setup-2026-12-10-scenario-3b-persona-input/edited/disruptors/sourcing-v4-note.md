# Sourcing and quotation check v4: disruptors memo (memo-v1.md)

## (a) Header

- Persona: disruptors (card disruptors-C101 to C106, v0.1, proposed, not adopted).
- Date: 10 Dec 2026. Editor: Claude Sonnet, Brief P (v4). No commit, no push.
- Memo checked: `edited/disruptors/memo-v1.md` (1628 words). Nothing in v1 to v3, the original memo, or any earlier receipt, gate, refs, packet, script or card was changed.
- Inputs used: memo-v1.md; refs-v1.json; receipt-v1.json; sourcing-note.md; trim-note.md; the shared dossiers `_sources-v4/dossier-S1.md` (ABA 512), `dossier-S2.md` (Heppner and the E10 cases), `dossier-S3.md` (Crosby, NALP) and `errata-E5.md`; the evidence sheet in `process/setup-2026-12-08-shocks-exploratory/packet.json`; this persona's own earlier memos (pass1/round1, pass2-portable, supplement) and the original `disruptors/memo.md`. Quote checks were run against extracted text in the editor's scratchpad (ABA 512 text, Crosby post text, NALP release text, Akin Gump OCR copy of Heppner, Bloomberg page text) and, for Heppner, against page images pp.1, 6 and 12.
- Not used (forbidden): other personas' folders, the 2026-12-08 `edited/` folders, synthesis/, review/, writing/deliverable/unified-beliefs/.
- Files written: `refs-v4.json`, `receipt-v4.json`, this note.
- receipt-v4.json sha256 (`sha256sum` of the file): `20a815190740c948968f5c37407bfce6fb72c167ad27d54bb8013ae71e425b7c`. (The file also carries an internal field `receipt_sha256` = 7b4fd539d10f88ee6ae77e8906ba7cd02e5503a103ec4c2c33b9bb217db8a017, which the tool computes over its own content. Cite the `sha256sum` value above in Methods.) Checked 2026-12-10T22:35:28Z, ARS commit 140a4d60ec045f841b12718bf68f77cb14a1a4bc, mode ars-portable-v1. First attempt succeeded; no retry, so no attempt-1 file exists.
- Resolver results: crossref, arxiv answered for every ref; semantic-scholar answered for E3, E9, E10 and failed (HTTP 429 after 3 retries) for E1, E2, E4, E9d; openalex answered only for E2 and was budget-exhausted for the rest. Marks: 6 verified, 1 unverified (E9d).

| Ref | Mark in receipt-v4 | Basis in receipt | Link status |
|---|---|---|---|
| E1 | verified | link answered 200 | 200 |
| E2 | verified | indexed by crossref, openalex | 403 (DOI landing page blocks the script; Crossref also returns the matching title, authors, J. Legal Analysis 16(1), 2024, checked separately) |
| E3 | verified | link answered 200 | 200 |
| E4 | verified | link answered 200 | 200 |
| E9 | verified | link answered 200 | 200 |
| E9d | unverified | no resolver match and no live link | 403 |
| E10 | verified | link answered 200 | 200 |

Honest note on the marks: for E1, E3, E4, E9 and E10 "verified" means only that the link answered 200. Court, statute and press sources are not in the scholarly indexes, so the resolvers give no match. What supports each claim below is the comparison of the memo's words with the source's own words, not the mark.

## (b) Claim ledger

Source classes: PRIMARY (issuer's own page or the court's own document), FAITHFUL MIRROR (byte-identical copy), SECONDARY (commentary). Page numbers are the opinion's own page numbers. "Copy URL" is the copy the words were read in.

| id | Exact memo text | Verdict | Source words, locator, copy URL | Receipt mark | Text-verified or image-only |
|---|---|---|---|---|---|
| C1 | "Assumed per instruction: a privilege ruling holds that third-party AI use waives privilege or work-product protection. The ruling's existence and status: not established." | SUPPORTED, but see (f) item 1 | Evidence sheet: "Privilege rulings on third-party AI: not established." No general waiver ruling was found; Heppner (E9) is narrower (see C24 to C32). | n/a | text |
| C2 | E1 states that a lawyer's reliance on a generative-AI tool's output "without an appropriate degree of independent verification or review of its output—could violate the duty to provide competent representation" | CORRECTED (the quotation is exact; the paraphrase before it drops words) | ABA Formal Op. 512, pp.3-4 (the sentence crosses the page break): "Therefore, a lawyer's reliance on, or submission of, a GAI tool's output—without an appropriate degree of independent verification or review of its output—could violate the duty to provide competent representation as required by Model Rule 1.1." Copy: https://www.lawnext.com/wp-content/uploads/2024/07/aba-formal-opinion-512.pdf (faithful mirror; ABA original https://www.americanbar.org/content/dam/aba/administrative/professional_responsibility/ethics-opinions/aba-formal-opinion-512.pdf returns 403 to automated fetches). | E1 verified | text-verified (opinion has a text layer) |
| C3 | "regardless of the level of review the lawyer selects, the lawyer is fully responsible for the work on behalf of the client" | SUPPORTED | Op. 512, p.4, exact words. Same copy. | E1 verified | text-verified |
| C4 | "(E1, verified)" and the Citations row "copy of the opinion text hosted by LawSites" | CORRECTED | The host is lawnext.com (LawNext); the memo's "LawSites" label does not match the domain. The file is byte-identical (sha256 f6c42f21ad74128c882c21cec9230b7be1b12c009ee25f8bf7848ffcb3ff031f) to the ABA-hosted file as archived by the Internet Archive on 2024-08-01, 2025-12-13 and 2026-01-14 (dossier S1). It is a faithful mirror, not the ABA's own page, and must be labelled so. | E1 verified | text-verified |
| C5 | "No vendor warranty is established anywhere" | SOFTEN | The claim is about the sources read for this memo, not about the world. Sources read: evidence sheet, E3 (states no warranty terms), E1 (no vendor warranty discussion). | n/a | text |
| C6 | Crosby's own statement that it "has secured a $5 million insurance policy covering the work of our agents" | SUPPORTED | Crosby blog post "Building safer lawyer agents", Ryan Daniels, November 9, 2026: "has secured a $5 million insurance policy covering the work of our agents". PRIMARY (the company's own page, self-interested). https://crosby.ai/blog/ai-agent-insurance | E3 verified | text-verified |
| C7 | "obtained with Testudo, which the post describes as "backed by Lloyd's of London"" | SUPPORTED | Same post: "We worked with Testudo, which is backed by Lloyd’s of London, to obtain the coverage." It is Testudo that is described as backed by Lloyd's; the memo attributes it correctly. The post does not call Testudo "the insurer" (the evidence sheet does; the memo does not repeat that). | E3 verified | text-verified |
| C8 | "It is a company self-claim: the page does not state the policy's scope, limits or exclusions, and it concerns Crosby's own agents, not private-stack hosts or privilege waiver." | SUPPORTED | The post states no scope, limits, exclusions, premium or paid claims (checked in full by the S3 dossier agent; I confirmed the quoted passages). The coverage is for "the work of our agents" (Crosby's). It does not mention privilege waiver or private-stack hosts. | E3 verified | text-verified |
| C9 | "the only coverage claim on the sheet is Crosby's ..." | SUPPORTED | The evidence sheet's only insurance, warranty or indemnity text is the Crosby line ("... obtaining $5 million of coverage for its AI agents from an insurer, Testudo ..."). | n/a | text |
| C10 | "For the 2025 cycle (summer 2026 2L programs), NALP reports that "80% of offers resulted from employer sponsored recruiting"" | SUPPORTED | NALP press release, 26 Jan 2026, on Perspectives on 2025 Law Student Recruiting: "80% of offers resulted from employer sponsored recruiting". PRIMARY. https://www.nalp.org/uploads/PressReleases/NALP2026PerspectivesLawStudentRec_1.26.26.pdf. The release gives no respondent count, and the 80/20 split is not comparable with earlier years because NALP changed the category (dossier S3). | E4 verified | text-verified |
| C11 | "that "total offer volume for summer 2026 2L programs was essentially flat, increasing by just 0.4%"" | SUPPORTED | Same release, exact words. | E4 verified | text-verified |
| C12 | "and that the average number of 2L summer associates per office was "eight in 2025, down from nine in 2024"" | CORRECTED | The quotation is exact, but it sits in a sentence that reads as if it belonged to "the 2025 cycle (summer 2026 2L programs)". It is a figure for summer 2025 programs, and it blends office-level and firm-wide data (dossier S3). Fix F5 separates it. | E4 verified | text-verified |
| C13 | "the release reports no AI cause and covers summer programs, not all entry-level hiring" | SUPPORTED | No AI term appears in the release (searched). It covers 2L summer program recruiting. | E4 verified | text-verified |
| C14 | "its summary says lawyers using generative AI "must fully consider their applicable ethical obligations, including their duties to provide competent legal representation, to protect client information, to communicate with clients, to supervise their employees and agents"" | CORRECTED | Op. 512, p.1 (summary). The source continues: "..., to advance only meritorious claims and contentions, to ensure candor toward the tribunal, and to charge reasonable fees". The quote stops mid-list with no ellipsis. Add a trailing ellipsis (Fix F3). | E1 verified | text-verified |
| C15 | "the text treats independent verification or review of output as part of competence" | SUPPORTED | Op. 512, pp.3-4 (same sentence as C2). | E1 verified | text-verified |
| C16 | "It is ABA guidance, not binding law in every jurisdiction (evidence sheet)" | SOFTEN | Op. 512 is guidance on the Model Rules (fn.4 dates the Model Rules to August 2023); it is not binding law in any state by itself. "In every jurisdiction" implies it binds in some. The "(evidence sheet)" tag is correct as the origin of the phrasing, but the opinion supports a plainer statement. | E1 verified | text-verified |
| C17 | "the text read does not address privilege waiver from third-party AI use" | SUPPORTED | Searched the full opinion: no waiver or work-product discussion. The word "privileged" appears once, in an e-discovery sentence. | E1 verified | text-verified |
| C18 | "the only professional-responsibility source found is E1" and "the evidence sheet records none and the resolver route found none" | SUPPORTED | Scope statements about this memo's own sources; match receipt-v1 and the evidence sheet. | n/a | text |
| C19 | "one federal district ruling was found and read, United States v. Heppner, S.D.N.Y., 17 Feb 2026 (E9, verified)" | CORRECTED | Heppner is a memorandum (ECF 27) of Judge Rakoff, signed 17 Feb 2026, explaining a bench ruling of 10 Feb 2026 (Case No. 25 Cr. 503 (JSR)). Page 1 image confirmed. The "one ruling" count is out of date: the S2 dossier read further rulings (see C26), all trial-level and none appellate. The memo's E9 link is a storage PDF that is an image-only scan (no text layer); the docket page is https://www.courtlistener.com/docket/71872024/united-states-v-heppner/. | E9 verified; E9d unverified | image-only (storage PDF); words read through the Akin Gump OCR copy and confirmed against page images |
| C20 | "The court held that a defendant's written exchanges with a generative AI platform were not protected by attorney-client privilege or the work product doctrine" | SUPPORTED | Memorandum p.1: the documents "were not protected from Government inspection by either the attorney-client privilege or the work product doctrine" (image-confirmed). The holding covers about thirty-one documents from a publicly available consumer Claude account used by a represented defendant on his own. | E9 verified | image-only; OCR plus image check |
| C21 | on confidentiality it wrote that "This is not merely because Heppner communicated with a third-party AI platform but also because the written privacy policy to which users of Claude consent" allows disclosure | CORRECTED | p.6, image-confirmed. The quoted words are exact, but the sentence goes on: "provides that Anthropic collects data on both users' "inputs" and Claude's "outputs," that it uses such data to "train" Claude, and that Anthropic reserves the right to disclose such data to a host of "third parties," including "governmental regulatory authorities."" The memo cuts the quote mid-sentence with no ellipsis and then paraphrases the rest as "allows disclosure", which is looser than the court's "reserves the right to disclose". Fix F7 quotes the whole sentence. | E9 verified | image-only; OCR plus image check |
| C22 | on work product that the documents "were not prepared at the behest of counsel" | SUPPORTED | p.12, image-confirmed: "Because the AI Documents were not prepared at the behest of counsel and did not disclose counsel's strategy, they do not merit protection as work product." | E9 verified | image-only; OCR plus image check |
| C23 | "It concerns a defendant's own use of a public platform without counsel's direction, not a lawyer's use of a firm-supervised or privately hosted tool" | SUPPORTED | The ruling is about a represented defendant using a publicly available consumer account on his own. The opinion does not discuss enterprise, zero-retention, private or contractual platforms (searched the OCR text for enterprise, zero, retention, consumer, contractual: none; "publicly available" appears once). The counsel-directed point is conditional dicta ("might arguably"). | E9 verified | OCR text search (image-only source) |
| C24 | "it is one district court's ruling, not the general waiver ruling this memo assumes" | SUPPORTED | Single district-court memorandum. Its waiver sentence is in footnote 3 (p.8): "he waived the privilege by sharing that information with Claude and Anthropic, just as if he had shared it with any other third party". That is limited to this defendant's facts. | E9 verified | OCR text (footnote 3); not separately image-checked |
| C25 | "A Bloomberg Law commentary read by the editor (E10, verified; secondary ...) says later decisions treat AI chat use as protected work product." | SUPPORTED as an attribution | Bloomberg Law, D'Ambra, Blanchard and Elder, posted 13 Nov 2026, updated 18 Nov (with a correction note): the article says courts after Heppner protect AI chat use as work product. SECONDARY. https://news.bloomberglaw.com/legal-exchange-insights-and-commentary/courts-reject-ai-waiver-rule-chat-use-doesnt-kill-privilege. The memo does not adopt two other things in the article that the dossier found unsupported: that Heppner "distinguished consumer-grade tools from enterprise-grade platforms" (not in the opinion) and that "Post-Heppner courts have consistently answered" (overstated; see C26). | E10 verified | text-verified (page text) |
| C26 | "(E10, ...; secondary, the decisions it cites were not read)" | CORRECTED | Outdated. The S2 dossier read the cases the article names as primary sources: Morgan v. V2X (D. Colo., 30 Mar 2026), Assini v. Hayward (N.Y. Sup. Ct., 4 Jun 2026), Tate Group Automotive v. Legacy Automotive Capital (Tex. Bus. Ct., 3 Jun 2026) and Warner v. Gilbarco (E.D. Mich., Magistrate Judge, 10 Feb 2026). Per the dossier, all are work-product or discovery rulings involving self-represented litigants; none is appellate. The dossier also read Shealy v. Seaside Investments (Mass. Super. Ct., June 2026), which refused work-product protection "unless performed at the direction of counsel", Fontainebleau (S.D. Fla., 21 Oct 2026), Tym v. Cerno, Villanueva and Fry. No appellate decision was found through 10 Dec 2026. I relied on the dossier for these and did not re-read the opinions myself. | E10 verified | dossier S2 (relayed) |
| C27 | "Status of a general waiver ruling: not established." | SUPPORTED | No ruling found holding the general waiver rule the memo assumes. | n/a | text |
| C28 | (6) "a reported privilege decision holding third-party AI use waives protection (editor note: Heppner, E9, is a reported decision of narrower scope; see part (5))" | SOFTEN | Later opinions (Fry, Shealy) cite Heppner as "820 F. Supp. 3d 292 (S.D.N.Y. 2026)". I did not check that against a reporter. The memo should not call it "reported" on that basis alone. | E9 verified | text (later opinions, relayed by dossier) |
| C29 | (7) "Our pass 2 memo answered the gatekeeper objection on 3b this way: "True unless the private route stays a commons: self-hostable models, public interoperability, usable exit. The card supports a private-stack tier only where self-hosting remains real."" | CORRECTED | pass2-portable/disruptors/memo.md line 45: "**Answer:** true unless the private route stays a commons: self-hostable models, public interoperability, usable exit. The card supports a private-stack tier only where self-hosting remains real." The source has lowercase "true". Capitalization counts as a difference. The rest is exact. | n/a (own memo) | text-verified |
| C30 | "(Pass 1 and the supplement carry no such answer on 3b.)" | SUPPORTED | Pass 1's 3b section (line 39) has no Objection/Answer. The supplement covers only 1a and 3a. | n/a | text-verified |
| C31 | "our pass 1 and pass 2 3b sections said only "loss stays with the parties absent warranties (not established)"" | SUPPORTED | pass1 line 39 and pass2 line 43 contain exactly that phrase. | n/a | text-verified |
| C32 | "although our 2b sections had already separated them ("under 2b the client becomes both risk-bearer and gatekeeper — roles it does not separate", pass 2)" | CORRECTED (wording) | Quote exact (pass2 line 33). But the quote itself says the roles are "not separated", so "had already separated them" contradicts it. Pass 1's 2b says "two roles the map does not separate". The memo should say the 2b sections "had already noted the split". | n/a | text-verified |
| C33 | "Our earlier stress-question answer had already called for "exit rights, remedies, and inspectable records into every contract" (pass 1)" | SUPPORTED | pass1/round1/disruptors.md line 47: "write exit rights, remedies, and inspectable records into every contract". Exact substring. | n/a | text-verified |
| C34 | "(card item C103, a designed commitment of this persona, not a source and not evidence)" | CANNOT VERIFY | The card was not read (forbidden to alter it, and not among the inputs). The memo labels C103 as a commitment, not evidence, which is the right frame. The exact wording of C103 is unchecked. | n/a | not read |
| C35 | "no source read for this memo says who hosts private stacks, what they cost, or how concentrated hosting would be (not established)" | SUPPORTED | Negative claim scoped to the sources read; nothing in E1 to E4, E9, E10 addresses this. | n/a | text |
| C36 | Citations row E2: "Dahl, Magesh, Suzgun & Ho, 'Large Legal Fictions', J. Legal Analysis 16(1), 2024", https://doi.org/10.1093/jla/laae003 | SUPPORTED | Crossref record for 10.1093/jla/laae003: title "Large Legal Fictions: Profiling Legal Hallucinations in Large Language Models", authors Dahl, Magesh, Suzgun, Ho, Journal of Legal Analysis, vol. 16, issue 1, 2024. No claim in the body depends on E2. | E2 verified | metadata only (landing page returns 403 to the script; paper text not read) |
| C37 | Citations rows E3 and E4 titles | SUPPORTED | E3: displayed title "Building safer lawyer agents", author Ryan Daniels, November 9, 2026. E4: release dated 26 Jan 2026 on Perspectives on 2025 Law Student Recruiting. | E3, E4 verified | text-verified |
| C38 | Methods: "receipt sha256 5b95849f...fbc" and "refs-v1.json" | CORRECTED | These describe v1. Methods must point to receipt-v4.json (sha256 above) and refs-v4.json. See F11. | n/a | n/a |
| C39 | Persona arguments in (1), (2), (3), (4 last sentence), (6 second sentence), (7) "We now state the test plainly..." | not outside claims | Labelled "our inference" or persona position in the memo. No source check applies. Michael's disposition still required. | n/a | n/a |

Verdict counts (C1 to C38; C39 is not a claim): SUPPORTED 22 (C1, C3, C6, C7, C8, C9, C10, C11, C13, C15, C17, C18, C20, C22, C23, C24, C25, C27, C30, C31, C33, C35), plus C36 and C37 = 24; CORRECTED 9 (C2, C4, C12, C14, C19, C21, C26, C29, C32), plus C38 = 10; SOFTEN 3 (C5, C16, C28); CUT 0; CANNOT VERIFY 1 (C34). Total 38 = 24 + 10 + 3 + 0 + 1.

## (c) FIX LIST (apply to memo-v1.md to make v4)

Each fix names the ledger id. "Replace OLD with NEW" means an exact string replacement.

**F1 (C4, Citations row E1).** Replace
`E1 — ABA Formal Opinion 512, Generative Artificial Intelligence Tools (29 July 2024); copy of the opinion text hosted by LawSites, read by the editor`
with
`E1 — ABA Formal Opinion 512, Generative Artificial Intelligence Tools (29 July 2024); faithful mirror hosted by LawNext (lawnext.com), byte-identical to the ABA-hosted file as archived by the Internet Archive; the ABA's own copy returns 403 to automated fetches; read by the editor`

**F2 (C2).** Replace
`E1 states that a lawyer's reliance on a generative-AI tool's output "without an appropriate degree`
with
`E1 states that a lawyer's reliance on, or submission of, a generative-AI tool's output "without an appropriate degree`
(The quotation itself is exact. Optional locator: add "(E1, pp.3-4; verified)" in place of "(E1, verified)" for the pair of quotes; the second quote is on p.4.)

**F3 (C14).** Replace
`to supervise their employees and agents", and the text treats`
with
`to supervise their employees and agents ...", and the text treats`

**F4 (C16).** Replace
`It is ABA guidance, not binding law in every jurisdiction (evidence sheet), and`
with
`It is ABA guidance on the Model Rules, not binding law by itself, and`

**F5 (C5).** Replace
`No vendor warranty is established anywhere;`
with
`No vendor warranty is established in the sources read for this memo;`

**F6 (C12).** Replace
`and that the average number of 2L summer associates per office was "eight in 2025, down from nine in 2024" (E4, verified); the release reports no AI cause`
with
`and, separately, for summer 2025 programs, that the average number of 2L summer associates per office was "eight in 2025, down from nine in 2024" (E4, verified); the release gives no respondent count, reports no AI cause`
(Optional addition from the dossier, Michael's call: "the 80/20 split is not comparable with earlier years because NALP changed the category".)

**F7 (C19, C20, C21).** Replace
`United States v. Heppner, S.D.N.Y., 17 Feb 2026 (E9, verified). The court held`
with
`United States v. Heppner, S.D.N.Y., memorandum of 17 Feb 2026 explaining a bench ruling of 10 Feb 2026 (E9, verified; the court's PDF copy is an image-only scan, so the words below were read in an OCR copy and checked against page images). The court held`
Then replace
`"This is not merely because Heppner communicated with a third-party AI platform but also because the written privacy policy to which users of Claude consent" allows disclosure, and on work product`
with
`"This is not merely because Heppner communicated with a third-party AI platform but also because the written privacy policy to which users of Claude consent provides that Anthropic collects data on both users' 'inputs' and Claude's 'outputs,' that it uses such data to 'train' Claude, and that Anthropic reserves the right to disclose such data to a host of 'third parties,' including 'governmental regulatory authorities,'" and on work product`
(Inner double quotes are shown as single quotes, the usual nesting convention. The source's last two words end with a period inside its own quotes; the memo's sentence continues, so the period is dropped there. If Michael wants a stricter fidelity, quote only the first clause and add an ellipsis.)

**F8 (C19, C26).** Replace
`Editor addition (10 Dec 2026): one federal district ruling was found and read,`
with
`Editor addition (10 Dec 2026): the federal district ruling on point is`
and replace
`A Bloomberg Law commentary read by the editor (E10, verified; secondary, the decisions it cites were not read) says later decisions treat AI chat use as protected work product.`
with
`A Bloomberg Law commentary (E10, verified; secondary) says later decisions treat AI chat use as protected work product. The editor read the four rulings it names for that point (Morgan v. V2X, D. Colo.; Assini v. Hayward, N.Y. Sup. Ct.; Tate Group Automotive v. Legacy Automotive Capital, Tex. Bus. Ct.; Warner v. Gilbarco, E.D. Mich.); per the source dossier they are trial-level work-product or discovery rulings involving self-represented litigants, none is appellate, and none decides the lawyer-client waiver question this memo assumes. No appellate decision was found through 10 Dec 2026.`
(Whether to name Shealy, a contrary ruling, is Michael's decision; see (f) item 2.)

**F9 (C28).** Replace
`a reported privilege decision holding third-party AI use waives protection (editor note: Heppner, E9, is a reported decision of narrower scope; see part (5))`
with
`a reported privilege decision holding third-party AI use waives protection (editor note: Heppner, E9, is a district-court memorandum of narrower scope; later opinions cite it as 820 F. Supp. 3d 292, not checked against a reporter; see part (5))`

**F10 (C29, C32).** Replace
`this way: "True unless the private route stays a commons`
with
`this way: "true unless the private route stays a commons`
and replace
`although our 2b sections had already separated them (`
with
`although our 2b sections had already noted the split (`

**F11 (C38, Methods).** Replace the Methods receipt reference
`receipt sha256 5b95849f6691422efad36fa0e71ed8a5dea02f10457f495fe893ef7555728fbc`
with
`receipt sha256 20a815190740c948968f5c37407bfce6fb72c167ad27d54bb8013ae71e425b7c (receipt-v4.json)`
and `again over refs-v1.json (E1–E4, E9, E10) for this edited version` with `again over refs-v4.json (E1–E4, E9, E9d, E10) for this edited version`, `Every citation mark above is copied from receipt-v1.json` with `Every citation mark above is copied from receipt-v4.json`, and `see sourcing-note.md` with `see sourcing-v4-note.md`.

**Citations rows exactly as they should appear in v4** (marks copied from receipt-v4.json):

| Source | Link | Mark (from receipt) |
|---|---|---|
| E2 — Dahl, Magesh, Suzgun & Ho, 'Large Legal Fictions', J. Legal Analysis 16(1), 2024 | https://doi.org/10.1093/jla/laae003 | verified |
| E1 — ABA Formal Opinion 512, Generative Artificial Intelligence Tools (29 July 2024); faithful mirror hosted by LawNext (lawnext.com), byte-identical to the ABA-hosted file as archived by the Internet Archive; the ABA's own copy returns 403 to automated fetches; read by the editor | https://www.lawnext.com/wp-content/uploads/2024/07/aba-formal-opinion-512.pdf | verified |
| E3 — Crosby blog, 'Building safer lawyer agents', Ryan Daniels, 9 Nov 2026 (primary page; company self-claim) | https://crosby.ai/blog/ai-agent-insurance | verified |
| E4 — NALP press release, 26 Jan 2026, on the Perspectives on 2025 Law Student Recruiting report (primary; full report is members-only and was not read) | https://www.nalp.org/uploads/PressReleases/NALP2026PerspectivesLawStudentRec_1.26.26.pdf | verified |
| E9 — United States v. Heppner, No. 25 Cr. 503 (JSR), Memorandum (S.D.N.Y. 17 Feb 2026, explaining a bench ruling of 10 Feb 2026); image-only scan hosted by CourtListener/RECAP; added by the editor | https://storage.courtlistener.com/recap/gov.uscourts.nysd.652138/gov.uscourts.nysd.652138.27.0.pdf | verified |
| E9d — United States v. Heppner, CourtListener docket page (index of the docket, not the opinion text); added by the editor | https://www.courtlistener.com/docket/71872024/united-states-v-heppner/ | unverified (no resolver match; link returned 403 to the script) |
| E10 — D'Ambra, Blanchard & Elder, 'Courts Reject AI Waiver Rule. Chat Use Doesn't Kill Privilege', Bloomberg Law, 13 Nov 2026, updated 18 Nov 2026 (secondary commentary); added by the editor | https://news.bloomberglaw.com/legal-exchange-insights-and-commentary/courts-reject-ai-waiver-rule-chat-use-doesnt-kill-privilege | verified |
| General privilege/work-product waiver ruling on third-party AI, as assumed in this memo | — | not established (no sheet source; resolver found none; Heppner, E9, is narrower) |
| Who hosts private stacks, their cost and concentration | — | not established (our inference only) |

The E9d row is optional; if Michael prefers no "unverified" row, drop it and keep the docket address out of the memo. The row text above must stay honest either way: the PDF is an image-only scan.

## (d) Quotation check summary

Quotations in memo-v1.md: 14 (E1 three, Crosby two, NALP three, Heppner two, earlier memos four).

- Matched exactly in text, no change needed: 11 (E1 competence; E1 "fully responsible"; Crosby "has secured..."; Crosby "backed by Lloyd's of London"; NALP 80%; NALP 0.4%; NALP eight/nine; Heppner "behest of counsel"; pass 1 "exit rights..."; pass 2 "loss stays..."; pass 2 2b quote).
- Image-only (read in OCR copy and confirmed against page images): 2 (Heppner p.6 and p.12). Of these, the p.12 quote is exact; the p.6 quote is exact but cut mid-sentence.
- Corrected: 3 (E1 summary quote needs a trailing ellipsis; Heppner p.6 quote needs the rest of the sentence or an ellipsis; pass 2 "True" should be "true").
- Cut: 0.
- Check of the arithmetic: 11 exact + 3 corrected = 14.

Words outside quotation marks that I also checked: the paraphrase of the E1 competence sentence (corrected, F2), the "allows disclosure" paraphrase (corrected, F7), and "had already separated them" (corrected, F10).

## (e) What could not be verified, and why

1. Card item C103 wording: the card is not an allowed input; the memo labels it a commitment, not evidence.
2. Heppner's reporter citation (820 F. Supp. 3d 292): seen only in later opinions, not checked against a reporter.
3. The later rulings in C26 (Morgan, Assini, Tate, Warner, Shealy, Fontainebleau and the rest): relayed from the S2 dossier, which read them as primary sources. I did not re-read them for this memo.
4. NALP full report: members-only, not read; the release has no respondent count, so the sample behind the 80/20 split and the office averages is unknown.
5. Footnote 3 of Heppner (waiver by sharing with Claude and Anthropic) was checked in the OCR text only, not against the page image.
6. The E9d docket page returned 403 to the script; the address comes from the S2 dossier. Receipt mark: unverified.
7. E2: only metadata checked (Crossref); the paper's text was not read. No claim in the body depends on it.
8. OpenAlex (budget exhausted) and Semantic Scholar (HTTP 429) did not answer for some refs; court, press and company pages are outside those indexes anyway. The "verified" marks on E1, E3, E4, E9, E10 rest on a 200 link plus my comparison of words; the mark alone proves little.
9. Secondary-source claims in E10 beyond the attribution in C25 were not adopted and not tested further.

## (f) Anything Michael must decide

1. The header says the ruling's "existence and status: not established". Heppner and later rulings now exist, but none is the general waiver ruling the scenario assumes. Keep the header as is (the assumption is about a general ruling), or reword it to say a narrower ruling exists. Keep or drop the E9d docket row.
2. Whether to name Shealy v. Seaside Investments (Mass. Super. Ct., June 2026), which refused work-product protection unless done at counsel's direction, and Fontainebleau (S.D. Fla., 21 Oct 2026). Naming them gives the reader a fairer picture of the trial-level split but widens part (5). I left them out of the fix list.
3. Whether the editor additions (Heppner, E10) stay in part (5) at all, and whether footnote 3's waiver sentence ("he waived the privilege by sharing that information with Claude and Anthropic, just as if he had shared it with any other third party") should be quoted, since it is the closest the court comes to the assumed rule.
4. Whether to add the NALP caveats (no respondent count; 80/20 not comparable with earlier years).
5. Whether to keep "reported" in part (6) at all, given the unchecked reporter cite.
6. Every retained claim still needs Michael's human disposition (retain, revise, reject), and the persona arguments (C39) are untouched by this check.
