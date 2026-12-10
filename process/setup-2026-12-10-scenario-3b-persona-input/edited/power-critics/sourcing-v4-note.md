# Sourcing note v4: power-critics, branch 3b (claim audit of memo-v1)

## (a) Header

- Persona: power-critics (composite v0.1; not adopted). Date: 2026-12-10. Editor: Claude Sonnet. Dispositions are Michael's; this note is evidence only.
- Inputs used: `memo-v1.md`, `refs-v1.json`, `receipt-v1.json`, `sourcing-note.md`, `trim-note.md`, `memo.md` (original), `manifest.json`, `DECISIONS-2026-12-10.md`, dossiers S1, S2, S3, `errata-E5.md`, the 2026-12-08 packet (evidence sheet, map, shocks), the three earlier power-critics memos (pass 1, pass 2, supplement), and downloaded source text under the session scratchpad `src/`.
- Files written: `refs-v4.json`, `receipt-v4.json`, this note.
- Receipt: `receipt-v4.json`, file `sha256sum` = `2598e4574484d68a8c23724bd39497eb1c6b1744c4c5d575f4e0093d946bcf7b`. The receipt's own internal field `receipt_sha256` (the value `check-memo` and a Methods line cite) = `6f83d7f21ee68bead55e9cea1292b018447d24716a3513764ea8d08b31e86578`. checked_at 2026-12-10T22:50:27Z, ARS commit 140a4d60ec04. First attempt succeeded (no rate limit); no `receipt-v4-attempt-1.json` exists.
- Resolvers answered: arxiv, crossref, openalex, semantic-scholar. 6 of 6 refs "verified". Link status: E1 200, E2 403 (verified by resolvers, doi), E4 200, E8 200, E3 200, HEPPNER 200. Only E2 is indexed by the resolvers; the other five are "verified" because the link answered 200, which is not verification of any claim.
- Gate test: a scratch memo holding the Citations rows in (c) passed `check-memo` (6 links, no problems). The full v4 memo still needs its own gate run.

## (b) Claim ledger (memo-v1)

Verdicts: SUPPORTED, CORRECTED, SOFTENED, CUT, OWN (labelled own inference or designed commitment, no source needed), CANNOT VERIFY. "Text" = quote grepped in extracted text; "image" = read only from a page image (none here).

| id | memo text (exact) | verdict | source words (exact; locator; copy) | receipt mark | text / image |
|---|---|---|---|---|---|
| C1 | "Packet evidence: E1, E2, E4, E8; receipt checked 2026-12-10." | SUPPORTED (E3 and Heppner join the list if the fixes are taken, F7, F9) | n/a | n/a | n/a |
| C2 | "We assume the privilege ruling happens and say nothing about whether it will. The professional duty stays with licensed lawyers." | OWN (frame) | n/a | n/a | n/a |
| C3 | Part (1) "Sensitive work moves onto private or local models; ... World B does not widen." and "Our inference, not sourced: a vendor cannot underwrite work it may not see, so no third-party payer grows; the market splits on infrastructure access instead." | OWN (labelled inference) | none sought | n/a | n/a |
| C4 | Part (2) chain, "This chain is our inference under the assumed ruling; no step in it is sourced or established." incl. "(not established)" on subpoena exposure | OWN (labelled) | n/a | n/a | n/a |
| C5 | Part (2) "whether public-sector users face a distinct exposure ... is not established: we read no source on it, and C105 is a designed commitment of this composite card" | OWN; the C105 label rests on the memo's own Methods line (card text C101-C106 was outside my allowed inputs) | n/a | n/a | n/a |
| C6 | Part (3) "The map's axes — cost of checking, location of loss — have no infrastructure-access axis" | SUPPORTED against the packet map (two axes; worlds A/B/C) | packet.json `map` | n/a | n/a |
| C7 | Part (4) "E4 (NALP press release, 26 January 2026; verified in the receipt) shows offers for summer 2026 were nearly unchanged in total" | SUPPORTED | "Overall, total offer volume for summer 2026 2L programs was essentially flat, increasing by just 0.4% as compared to the prior recruiting cycle." Release p.1-2; date line "January 26, 2026"; native text layer; https://www.nalp.org/uploads/PressReleases/NALP2026PerspectivesLawStudentRec_1.26.26.pdf | verified | text |
| C8 | "the average office had eight 2L summer associates in 2025 versus nine in 2024" | SUPPORTED | "Nationally, the average number of 2L summer associates per individual office was eight in 2025, down from nine in 2024, and 10 in 2022 and 2023." same release | verified | text |
| C9 | "the release shows no AI cause, and AI causation is not established" | SUPPORTED | grep: "AI", "artificial", "generative" not found in the release | verified | text |
| C10 | Part (5) "ABA Formal Opinion 512 (E1) ties generative-AI use to the existing duties of competence and independent review" | SUPPORTED | Opinion applies the Model Rules; the opening summary lists competence, protecting client information, communication, supervision, meritorious claims, candor and reasonable fees. Copy: https://www.lawnext.com/wp-content/uploads/2024/07/aba-formal-opinion-512.pdf (byte-identical, sha256 f6c42f21...031f, to the ABA PDF as archived 2024-08-01, 2025-12-13, 2026-01-14) | v1: ABA URL unverified (403); LawNext copy verified in v4 | text |
| C11 | "the receipt marks the ABA link unverified because the ABA site refused automated requests (HTTP 403), so we read the opinion only through the ABA Journal's report of it (E1-secondary, verified)" | CORRECTED: the primary text is available through the byte-identical LawNext copy and archive captures, so "only through the ABA Journal" is no longer true. Fix F2 | dossier-S1 byte comparison | n/a | n/a |
| C12 | "which says lawyers should have a reasonable understanding of the technology's capabilities and limitations and independently verify what it returns" (ABA Journal) | CORRECTED to the opinion's own words (F2); ABA Journal row dropped | "lawyers must have a reasonable understanding of the capabilities and limitations of the specific GAI technology that the lawyer might use." (opinion lines 82/111, text spans a page break and footnote 3) and "a lawyer's reliance on, or submission of, a GAI tool's output—without an appropriate degree of independent verification or review of its output—could violate the duty to provide competent representation as required by Model Rule 1.1." (lines 136/170) | verified (LawNext) | text |
| C13 | "The sheet says it does not show binding state law in every jurisdiction, so we treat it as ethics guidance, not settled rule." | SUPPORTED, sharpened: footnote 4 says the Model Rules are used "as amended by the ABA House of Delegates through August 2023"; the opinion is guidance, not binding in any state | opinion fn 4 | n/a | text |
| C14 | "E2 (verified) shows tested public models produced legal hallucinations on U.S. case-law questions" | SOFTENED: federal case law only; four 2023-era models queried closed-book | "LLMs hallucinate between 58% (ChatGPT 4) and 88% (Llama 2) of the time." (journal Section 1; abstract: "at least 58%"); doi https://doi.org/10.1093/jla/laae003, text read through an Internet Archive capture of the OUP page | verified (4 resolvers; link 403) | text |
| C15 | "verification needs depend on task and jurisdiction" | SOFTENED: the paper documents variation by task, court level, circuit, prominence and year ("performance tends to be worst in the circuits in the geographic center of the country"); the "verification needs" step is the sheet's inference, not the paper's finding. Paper does not test legal research products, state law or corporate legal work | Dahl et al. | verified | text |
| C16 | "Privilege rulings on third-party AI use: nothing found through the resolver route; not established." | CORRECTED: a reasoned district-court ruling exists (Heppner). The statement may stay true about the resolver route but misleads as written. Fix F4 | Heppner ECF No. 27 (see C17) | HEPPNER verified (link 200) | text for pp.2-10, 12 (eye-checked against images by the dossier author); OCR only, page image not viewed, for pp.1 and 11 |
| C17 | (new, not in v1) Heppner holding and limits | SUPPORTED as paraphrase (F4). Page 2 states the question: "whether, when a user communicates with a publicly available AI platform in connection with a pending criminal investigation, are the AI user's communications protected by attorney-client privilege or the work product doctrine?" Page 1: motion granted from the bench; the exchanges "were not protected from Government inspection by either the attorney-client privilege or the work product doctrine" (page 1 text is OCR only, image not viewed; the memo should paraphrase, not quote it). About 31 documents from the defendant's consumer Claude account, made on his own initiative after he knew he was a target. Counsel-directed use is conditional dicta only. No discussion of enterprise, zero-retention or contractual platforms. Case number 25-cr-503-JSR (document header) | https://storage.courtlistener.com/recap/gov.uscourts.nysd.652138/gov.uscourts.nysd.652138.27.0.pdf (scanned image; machine text is an Akin Gump OCR copy) | verified (link 200) | OCR / image mix as stated |
| C18 | Part (6) "Signpost: a reported privilege decision on third-party AI use — or a safe-harbor rule preserving privilege without requiring private infrastructure." | SOFTENED, Michael decides: a district-court ruling is already reported (Heppner), so the signpost as worded is already met at trial level. See F5 and (f) | n/a | n/a | n/a |
| C19 | Part (6) C105/C106 "designed commitments of this composite card, not evidence" | OWN (labelled) | n/a | n/a | n/a |
| C20 | Part (7) "large firms build or buy private deployments; small firms rent or exit" | SUPPORTED, exact | pass 1 line 85; pass 2 line 91 (`process/setup-2026-12-08-shocks-exploratory/pass1/round1/power-critics.md`; `.../pass2-portable/power-critics/memo.md`) | n/a | text |
| C21 | "may concentrate AI use in large firms and in-house departments, leaving a tier that cannot afford private models at all" | SUPPORTED, exact | pass 1 line 87; pass 2 line 93 | n/a | text |
| C22 | "whoever hosts the model becomes custodian of privileged data" under negotiated access terms | SUPPORTED, exact | pass 1 line 85; pass 2 line 91 ("under negotiated access terms" in pass 2; "with access terms set by negotiation" in pass 1) | n/a | text |
| C23 | "the earlier 3b sections did not say this" (loss axis records capability denial as no loss) | SUPPORTED | grep of pass 1 and pass 2 3b sections: not present. The supplement memo has no 3b section, so "pass 1 and pass 2" is right | n/a | text |
| C24 | "the earlier memos made the non-client point only in their stress-question section ("affected people who are not clients have no contract at all"), not in 3b" | CORRECTED: "only" is wrong. The quote is exact (pass 1 line 95, pass 2 line 103), but the section 2a text (line 47 in both) also says "concentrate standard-setting in a private actor with no appeal route for affected non-clients". Not in 3b is correct. Fix F6 | as stated | n/a | text |
| C25 | Original v0 wording: "the hosting contract is the new power center ... custodianship of privileged data under negotiated, non-public terms is a domination the map never counts, whatever world the loss lands in" (to be restored) | SOFTENED: "new" overstates, since custodianship and "corporate gatekeeping (vendors hold secrets)" were already in 3b of both earlier memos. "Power center" appears in the earlier memos only at pass 2 line 35 ("so no power center forms", about an advisory gate); "domination" only as "non-domination question" (2a, line 47, both passes) and "not domination" (pass 2 line 67). Applied to hosting, the labels are new. Fix F7 | n/a | n/a | text |
| C26 | "Describing the hosting contract as a power center and a domination is our framing." | CUT in v4 per Michael. Tension: with the wording restored, the disclaimer is the only marker that the label is the memo's own framing. Reported, not resolved. See (f) | n/a | n/a | n/a |
| C27 | Citations E1 row (ABA URL, unverified) | CORRECTED: replace with the LawNext mirror row, marked verified; do not link the ABA URL (it would only add an unverified mark). F8 | receipt-v4 | verified | n/a |
| C28 | Citations E1-secondary row (ABA Journal) | CUT as a link (nothing now relies on it). Re-addable; (f) | v1 receipt | verified in v1 | n/a |
| C29 | Citations E2 row | SUPPORTED. Title matches Crossref: "Large Legal Fictions: Profiling Legal Hallucinations in Large Language Models" | receipt-v4 | verified | n/a |
| C30 | Citations E4 row "NALP press release on 2025 law-student recruiting (26 January 2026)" | SUPPORTED; release title is "Law Student Recruiting Moves Earlier as Employer-Sponsored Hiring Expands, New Report Finds" | receipt-v4 | verified | text |
| C31 | Citations E8 row (to be restored): TechCrunch, 17 June 2025 | SUPPORTED as a source record; the memo makes no claim from it. The sheet's "under current rules" is not in the article. Supported facts: "$5.8 million seed round led by Sequoia" (page text, byline Julie Bort, "June 17, 2025"); the firm "has hired lawyers who use its internally developed AI software"; "human overseers". grep: rules/regulation/ethics not found | receipt-v4 | verified | text |
| C32 | E3 line (to be restored): "E3 is not relied on here; it has no URL in the evidence sheet." | CORRECTED: the post has a URL. Displayed title "Building safer lawyer agents" (HTML title: "AI Agent Insurance: Why Crosby Insured Its Legal Agents \| Crosby \| The AI-Powered Law Firm"); byline "Ryan Daniels·November 9, 2026". Post text: "Crosby has secured a $5 million insurance policy covering the work of our agents." and "we removed lawyer oversight from any task that doesn't legally require their involvement — what we call 'paralegal tasks.' This is about 20% of the work our lawyers used to do." The sheet's "tasks it says do not need lawyers" misdescribes the second (the post says tasks that do not legally require lawyer involvement). It names Testudo, "backed by Lloyd's of London", as the broker/partner it worked with, not as the insurer; it gives no scope, limits, exclusions or claims. Press quotes (e.g. NYT) are not in the blog text; the NYT piece was not read | https://crosby.ai/blog/ai-agent-insurance | verified (link 200) | text |
| C33 | Methods: receipt sha256 `bc77e2a3...19c8`, resolver time `2026-12-10T20:43:56Z`, editor sentence, see sourcing-note.md | CORRECTED mechanically: change to the v4 values (F10). Per Michael's decision 6, keep only what the gate and format need | receipt-v4 | n/a | n/a |

Tally: 33 ledger rows. SUPPORTED 15 (C1, C6-C10, C13, C17, C20-C23, C29-C31), CORRECTED 7 (C11, C12, C16, C24, C27, C32, C33), SOFTENED 4 (C14, C15, C18, C25), CUT 2 (C26, C28), OWN 5 (C2-C5, C19), CANNOT VERIFY 0 as a memo claim (the limits in (e) are scope limits). The fix list is the authority.

## (c) FIX LIST for the builder

Apply to memo-v1 text. "EXACT OLD" must occur once.

**F1 (C1, C31, C32, C17: header evidence list).** Replace EXACT OLD `Packet evidence: E1, E2, E4, E8; receipt checked 2026-12-10.` with EXACT NEW `Packet evidence: E1, E2, E3, E4, E8; one court ruling outside the packet (Heppner); receipt checked 2026-12-10.` (Only if F4 and F9 are taken. If Michael declines F4, leave unchanged.)

**F2 (C10-C13).** Replace EXACT OLD:

`ABA Formal Opinion 512 (E1) ties generative-AI use to the existing duties of competence and independent review; the receipt marks the ABA link unverified because the ABA site refused automated requests (HTTP 403), so we read the opinion only through the ABA Journal's report of it (E1-secondary, verified), which says lawyers should have a reasonable understanding of the technology's capabilities and limitations and independently verify what it returns. The sheet says it does not show binding state law in every jurisdiction, so we treat it as ethics guidance, not settled rule.`

with EXACT NEW:

`ABA Formal Opinion 512 (E1) applies the Model Rules' existing duties, including competence, to generative-AI use. We read its text through a LawNext-hosted copy that is byte-identical to the ABA's PDF as archived by the Internet Archive; the ABA's own address refused automated requests (HTTP 403). The opinion says lawyers "must have a reasonable understanding of the capabilities and limitations of the specific GAI technology that the lawyer might use", and that a lawyer's reliance on a tool's output "without an appropriate degree of independent verification or review of its output" could violate the duty of competent representation under Model Rule 1.1. It is ethics guidance, not binding law in any state, and its text does not discuss privilege waiver or work product.`

(Quotation notes: first quotation starts after "lawyers"; second begins mid-sentence at "without"; each matches exactly apart from the omitted footnote digit "15" and page break.)

**F3 (C14, C15).** Replace EXACT OLD:

`E2 (verified) shows tested public models produced legal hallucinations on U.S. case-law questions; verification needs depend on task and jurisdiction.`

with EXACT NEW:

`E2 (verified) shows that four 2023-era public models, queried closed-book about U.S. federal case law, produced legal hallucinations; the paper reports rates from 58% (ChatGPT 4) to 88% (Llama 2) and finds results vary by task, court level and circuit. That verification needs depend on task and jurisdiction is our inference from this variation, not the paper's finding. The paper does not test legal research products, state law or corporate legal work.`

**F4 (C16, C17).** Replace EXACT OLD:

`Privilege rulings on third-party AI use: nothing found through the resolver route; not established.`

with EXACT NEW:

`Privilege rulings on third-party AI use: the resolver route found none, but a direct read of one court record shows a reasoned district-court ruling. In United States v. Heppner (S.D.N.Y., Memorandum, ECF No. 27, 17 February 2026), the court held that a defendant's written exchanges with a publicly available AI platform, made in connection with a pending criminal investigation, were not protected by attorney-client privilege or the work-product doctrine. The record is a consumer account used on the defendant's own initiative; it does not address enterprise or contractual platforms, and its remarks on counsel-directed use are conditional. The shared source dossier found no appellate decision through 10 December 2026, which does not show that none exists. Our assumption of a ruling here is not a forecast and is not tied to this case.`

(If Michael wants the Heppner text trimmed, the sentences after the first are separable.)

**F5 (C18; Michael decides).** Replace EXACT OLD `Signpost: a reported privilege decision on third-party AI use — or a safe-harbor rule` with EXACT NEW `Signpost: a reported appellate privilege decision on third-party AI use (a district-court ruling, Heppner, already exists) — or a safe-harbor rule`. If Michael rejects F4, make no change.

**F6 (C24).** Replace EXACT OLD:

`the earlier memos made the non-client point only in their stress-question section ("affected people who are not clients have no contract at all"), not in 3b.`

with EXACT NEW:

`the earlier memos made the non-client point in their section 2a ("concentrate standard-setting in a private actor with no appeal route for affected non-clients") and in their stress-question section ("affected people who are not clients have no contract at all"), not in 3b.`

**F7 (C25, C26; restores Michael's decision 3).** Insert after `Third, it says hosting terms leave affected non-clients no appeal route; ... not in 3b.` (end of the F6 sentence) the following EXACT NEW text, and make no other change to part (7): ` The hosting contract is a power center: custodianship of privileged data under negotiated, non-public terms is a domination the map never counts, whatever world the loss lands in.` Delete EXACT TEXT ` Describing the hosting contract as a power center and a domination is our framing.` (stays cut). The word "new" before "power center" in the original is not restored, because the earlier memos already placed custodianship and corporate gatekeeping in 3b (C25).

**F8 (C27-C32: Citations table and line below).** Replace the whole table and the line below it with these exact rows (mark copied from `receipt-v4.json`):

| Link | Status (per receipt-v4.json) |
|---|---|
| E1, ABA Formal Opinion 512, "Formal Opinion 512, Generative Artificial Intelligence Tools" (copy hosted by LawNext; byte-identical to the ABA-hosted PDF as archived by the Internet Archive; the ABA's own URL answered HTTP 403): https://www.lawnext.com/wp-content/uploads/2024/07/aba-formal-opinion-512.pdf | verified |
| E2, Dahl, Magesh, Suzgun & Ho, *Large Legal Fictions*, J. Legal Analysis 16(1) (2024): https://doi.org/10.1093/jla/laae003 | verified |
| E4, NALP press release (26 January 2026): https://www.nalp.org/uploads/PressReleases/NALP2026PerspectivesLawStudentRec_1.26.26.pdf | verified |
| E8, TechCrunch (17 June 2025): https://techcrunch.com/2025/06/17/sequoia-backed-crosby-launches-a-new-kind-of-ai-powered-law-firm/ | verified |
| E3, Crosby blog post "Building safer lawyer agents" (9 November 2026): https://crosby.ai/blog/ai-agent-insurance | verified |
| United States v. Heppner, Memorandum (ECF No. 27), S.D.N.Y., 17 February 2026 (scanned court PDF): https://storage.courtlistener.com/recap/gov.uscourts.nysd.652138/gov.uscourts.nysd.652138.27.0.pdf | verified |

Replace EXACT OLD `E3 is not relied on here; it has no URL in the evidence sheet. E8 is listed as packet evidence; this memo makes no factual claim from it.` with EXACT NEW `E3 and E8 are listed as packet evidence; this memo makes no factual claim from either. The evidence sheet's line that E8 describes lawyer-supervised AI work "under current rules" is not in the TechCrunch article, and the sheet's E3 line misdescribes the Crosby post, which says lawyer oversight was removed from tasks that do not legally require a lawyer.`

(Link text must not contain the words "verified" or "unverified" outside the mark column; the rows above pass.) The ABA Journal row is removed (C28). Drop F8's E3/E8 sentence if Michael prefers a bare line.

**F9 (C17).** No further text; the Heppner row in F8 supports F4.

**F10 (C33; Methods).** Replace the receipt hash `bc77e2a3b1a1d5ec902e34c4bc78bb089f691f92d59ef12e3b7ae5c0048f19c8` with `6f83d7f21ee68bead55e9cea1292b018447d24716a3513764ea8d08b31e86578` and `checked_at 2026-12-10T20:43:56Z` with `checked_at 2026-12-10T22:50:27Z`. Delete the "Sourcing and claim audit by a Claude Sonnet editor ... see sourcing-note.md." sentence only if Michael's decision 6 calls for it; otherwise change it to name sourcing-v4-note.md.

## (d) Quotation check summary

- Quotations in memo-v1: 4 (three earlier-memo fragments, one stress-question fragment). Matched exactly in text: 4 (pass 1 and pass 2). Image-only: 0. Corrected: 0. Cut: 0.
- Added by the fixes: 4 (two ABA fragments in F2, two earlier-memo fragments in F6; one of F6's is a repeat of an existing quote). Matched exactly in text: 4. The two ABA quotes span a page break with a footnote in between; the wording matches after dropping the footnote digits. Image-only: 0.
- Heppner: paraphrase only in F4; no quotation is used, so the OCR-only page 1 limit does not apply.

## (e) What could not be verified

- That no appellate privilege decision on third-party AI exists: the dossier searched through 10 December 2026 and found none; absence is not shown.
- Whether Heppner's reasoning extends to enterprise, zero-retention or contractual platforms: the opinion does not say. The memo's hosting-contract chain stays our inference.
- Other trial-level rulings in dossier-S2 (Warner, Morgan, Tate, Shealy and others) were not re-read for this note. I do not cite them; the F4 text avoids saying they agree or differ.
- Heppner pages 1 and 11 exist only as OCR text (images not viewed here); the CourtListener PDF is a scan with no text layer.
- The NYT article and press quotes about the Crosby post were not read; E3 details are the blog text only.
- ABA opinion page images were not viewed; the statements rest on the extracted text.
- Card text C101-C106 was outside my inputs; the "designed commitment" labels rest on the memo's own wording.
- The Dahl journal text was read through an Internet Archive capture of OUP (the DOI and OUP pages return 403 to automated requests).
- The Methods line about the Claude agents and hooks being unavailable is a process statement, not a sourced claim.

## (f) What Michael must decide

1. **Heppner in part (5) (F4, F1, F5).** v1 says no privilege ruling was found. A district-court ruling exists, so that line is wrong as it stands. Choose: keep F4 as written, trim it, or reword to "none found through the resolver route" with the Heppner source dropped (not recommended, because the sentence would then be misleading). Whether the F5 signpost change is wanted is the same decision; the assume-the-ruling frame is unchanged either way.
2. **Restored "power center" / "domination" wording against the cut disclaimer (F7).** The restored wording applies labels the earlier memos never applied to hosting, and the disclaimer sentence that marks it as our framing stays cut as decided. The memo now states the label as a plain assertion. Options: leave as decided, or keep the cut and add "in our terms" before "power center".
3. **"New" in the original wording.** I omitted "new" because custodianship was already in the earlier 3b sections. Say if you want it restored.
4. **ABA copy and name.** Your decision text says "LawSites copy"; the host is lawnext.com (LawNext). The archive hashes match the LawNext file, which I call a byte-identical copy. The ABA Journal row is dropped; re-add it if you want a secondary pointer.
5. **E3 and E8 lines.** Restored with corrected descriptions; choose whether the correction sentence under the table stays or is shortened to the bare original line.
6. **Disposition.** Every retained claim above (including each paraphrase of Heppner and Dahl) still needs your retain / revise / reject disposition.
