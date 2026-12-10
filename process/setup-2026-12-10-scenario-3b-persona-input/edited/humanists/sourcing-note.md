# Sourcing note: humanists, branch 3b (editor: Claude Sonnet, 10 Dec 2026)

Original memo, receipt, gate and refs untouched. New files: refs-v1.json, receipt-v1.json (sha256 in Methods: c107f7bb...0d9), memo-v1.md, gate-v1.txt (exit 0), this note. Marks below are copied from receipt-v1.json. In that receipt "verified" means a live link answered 200 or a resolver indexed it; the "evidence" column is what I read and compared.

## Claim table

| claim (quote from original) | action | evidence (exact quote from source, or "not established") | link | mark |
|---|---|---|---|---|
| "E1 shows professional guidance tying AI use to existing duties, including competence and independent review; it is unverified in this round's receipt." | supported; added date, quote, and note that mark means reachable | Opinion header: "Formal Opinion 512 ... July 29, 2024". Text: relying on GAI output "without an appropriate degree of independent verification or review of its output—could violate the duty to provide competent representation as required by Model Rule 1.1." Also: "they cannot replace the judgment and experience necessary for lawyers to competently advise clients". | https://www.lawnext.com/wp-content/uploads/2024/07/aba-formal-opinion-512.pdf (LawSites-hosted copy; ABA's own PDF not used) | verified |
| (implicit) E1 bears on privilege waiver | clarified: opinion does not discuss it | Full text searched: "privilege" occurs once, in the introduction: "...to categorize vast quantities of documents as responsive or non-responsive and to segregate privileged documents." No waiver or work-product discussion. It does address confidentiality (Model Rule 1.6, self-learning tools, informed consent). | same | verified |
| "E4 shows 2025 offers nearly unchanged in total and average 2L office size flat-to-down" | softened to the source's figures | "Overall, total offer volume for summer 2026 2L programs was essentially flat, increasing by just 0.4% as compared to the prior recruiting cycle." And: "the average number of 2L summer associates per individual office was eight in 2025, down from nine in 2024, and 10 in 2022 and 2023." Release is dated 26 Jan 2026. The original's "2025 offers" blurred two things: the 2025 recruiting cycle (offers for summer 2026) and the summer 2025 class size. "Flat-to-down" is replaced by the actual nine-to-eight. | https://www.nalp.org/uploads/PressReleases/NALP2026PerspectivesLawStudentRec_1.26.26.pdf | verified |
| "neither shows an AI cause" (E4) | supported | Release text searched for "AI" / "artificial": no mention. | same | verified |
| "E5 laterals move existing lawyers, not new ones" | softened to "our inference" | The NALP page does not say this; it comes from the shared sheet. Not established by the source. | https://www.nalp.org/0526research | verified |
| "neither shows an AI cause" (E5) | supported | Page text searched: no AI mention. | same | verified |
| Added to memo: E5 "up 16.4% in 2025 across 305 reporting offices" | supported | "total hiring volume increased 16.4% from 2024 in these 305 offices/firms"; headline "overall hiring up 16%". Page: "NALP Bulletin+ May 2026". | same | verified |
| Shared sheet E5 line: "lateral hiring rose about 16% ... mostly larger firms" (not in this memo, but the sheet is wrong) | not repeated; source followed | "Smaller firms of 250 or fewer lawyers saw the largest gains in lateral hiring in 2025, with hiring up nearly 44% overall." "...firms of more than 1,000 lawyers, which saw the smallest increase (+10.6%)." Also "Although lateral hiring was up across firms of all sizes". Respondent mix: 10% of offices were firms of 250 or fewer, 56% were firms of more than 1,000. So "concentrated in larger firms" is contradicted. | same | verified |
| "Privilege or work-product rules addressing third-party AI processing: not established." | softened/qualified; one narrower ruling added | Heppner memorandum: "whether, when a user communicates with a publicly available AI platform in connection with a pending criminal investigation, are the AI user's communications protected by attorney-client privilege or the work product doctrine? ... the answer is no." Counsel "did not direct [Heppner] to run Claude searches." Conclusion: "Because Heppner's use of Claude fails to satisfy either of these rules, the AI Documents do not merit the protections Heppner has claimed." Court says it "appears to answer a question of first impression nationwide." Narrower than the assumed ruling: a client's own, non-lawyer-directed use of a public tool; not lawyer-directed vendor processing. | https://www.akingump.com/a/web/ssTGsd5NHbtZ1onzXQMTye/1_25-cr-503-27-memorandum.pdf (law-firm-hosted copy of the filed memorandum, Doc. 27, 17 Feb 2026) | verified |
| "Vendor-processing case law and Arizona/Utah reforms: not established on the evidence sheet." | softened to "Other vendor-processing case law..." (Heppner now counted) | Arizona/Utah: not established (not searched; outside the persona's cited claims). | n/a | n/a |
| Signpost: "a reported privilege or work-product decision addressing third-party AI vendors" | edited so it is not trivially met | Heppner already exists in a narrow form, so the signpost now reads "a further reported ... decision, beyond Heppner, addressing lawyer-directed use of third-party AI vendors". Michael to confirm (see below). | R1 above | verified |
| "Dahl, Magesh, Suzgun & Ho (E2)" in Citations | unchanged | Not used in the body; kept in the table. DOI indexed by crossref and openalex. | https://doi.org/10.1093/jla/laae003 | verified |
| "card influences (Chiang, Turkle, Lee/Sarkar, Bastani, Brynjolfsson/Li/Raymond) ... with no packet links" | softened/relabelled | The body never names any of them. The only mentions are in Methods. I added no readings and no links. Methods now says they are card influences, not read or checked in this round, not cited by name in the body. | none | n/a |
| "retained judgment becomes a function of employer wealth" / "assisted-review reps that form judgment" (part 7) | marked "our inference" | Not sourced. It also sits in tension with the Juniors section ("Which track better forms judgment is not established"); part 7 now says so. | none | n/a |
| Chain statements ("large firms fund private or local deployments", "vendors pivot to private-deployment products", "waiver falls on clients and matters") | unchanged | Persona's own argument under the assume-the-ruling framing, not outside claims. Memo already marks cost-bearer "not established". | n/a | n/a |
| "The map routes third parties only through warranties and insurance (World B)" | unchanged, checked | Packet map, World B: "AI vendors give warranties and indemnities that actually pay, and AI-specific insurance policies cover defined tasks." Matches. | packet.json | n/a |

## Part (7) check

Original: "My supplement treated 3b mainly as a market-split story with the loss on clients and matters. I add here: ... juniors at firms that cannot fund private deployments lose both protected tooling and the assisted-review reps that form judgment ... Stated plainly, this extends the supplement's capability-split point into a training-equivalence claim."

What the earlier memos say:
- Pass 1 (`pass1/round1/humanists.md`) and pass 2 (`pass2-portable/humanists/memo.md`): both state "Chosen: **3a** and **3c**. Skipped: **3b** (privilege ruling)." So "my earlier memos" (plural) overstated: only the supplement covers 3b.
- Supplement, 3b (1): "a new loss appears that the map has no axis for: the protection itself. Waiver falls on clients and matters; confidentiality is not restored by any indemnity."
- Supplement 3b (2): "tooling capability splits along firm resources, and with it the quality of confidential judgment clients receive ... Privilege is trust made institutional; a waiver ruling reorganises work around trust rather than convenience."
- Supplement 3b (4): "Training diverges: juniors at firms that fund private deployments learn assisted practice under confidentiality; elsewhere they learn either waiver-prone use or no use at all. Which forms better judgment is not established."

Findings: "mainly a market-split story" is a characterisation the text does not support (it has a trust framing and a training point). The "I add here" is not wholly new: the supplement already said juniors diverge, so the true addition is the stronger claim that retained judgment becomes a function of employer wealth. Fixed: part (7) now says pass 1 and 2 skipped 3b, quotes the supplement, labels the addition "our inference", and states it is a stronger claim than the supplement's, which the Juniors section still treats as not established.

## What I could not check

- ABA's own PDF (americanbar.org): not used; read the LawSites-hosted copy of the full opinion. I did not diff it against the ABA original.
- NALP lateral page: read in full via a fetch tool (plain fetch gets HTTP 403). Tables 1-5 and charts beyond Table 1 not read.
- E4 is a press-release PDF summarising a members-only report; the full report was not read.
- Arizona/Utah reforms; Chiang, Turkle, Lee/Sarkar, Bastani, Brynjolfsson/Li/Raymond: not checked, on purpose.
- Heppner: read the Akin Gump-hosted copy of the memorandum; the CourtListener docket returned 403. I did not read commentary beyond search snippets, and I did not look for any later appeal or follow-on ruling.
- Semantic Scholar rate-limited (429); OpenAlex budget exhausted for most refs, so E1/E4/E5/R1 are "verified" on live-link status only.

## For Michael to decide

1. The Heppner sentence is now in "Rules bearing on this branch", and the signpost was reworded to say "beyond Heppner". If you prefer the original signpost, say so; as written it is already met in a narrow form.
2. The shared evidence sheet's E5 line ("mostly larger firms") is wrong. Other personas may repeat it.
3. NALP's E5 page also reports 3L hiring: offices recruiting 3Ls "grew from 14% in 2024 to 22% in 2025", which NALP ties partly to rescinded federal Honors Program offers. It bears on the Juniors section but I did not add it (outside what the memo relies on).
4. "duplicated conditions of practice" in part (7) is odd wording (perhaps "differing"); left untouched as prose, not sourcing.
5. The memo still has no part numbers; not restructured, per the instruction.
