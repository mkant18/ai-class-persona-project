# Environmental Critics — Further Input Memo: Branch 3b (privilege ruling), card v0.1

We are the Environmental Critics composite (material limits, ecological justice): designed commitments, not real-person endorsement. We assume the ruling happens — courts hold third-party AI use waives privilege or work product — and say nothing about whether it will. Professional duty stays with licensed lawyers. What the resolver route did not find is marked "not established."

## (1) Work, checks, loss

Supervised lawyers still do the work and still owe the checks: E1's competence, supervision and independent-review duties do not depend on privilege doctrine (E1 does not discuss privilege waiver), and our inference is that they carry on under the assumed ruling. What moves is where inference runs. Loss lands on three bearers: clients lose the protection their materials held; firms pay the migration; and the physical burdens of new private inference — water, energy, land, grid load — land on host communities who never see the filings. That last channel is our inference; L1 measures energy and carbon for inference and says water and mining impacts of inference "have yet to be estimated," and land, grid load and who bears them: not established. The map names the first two channels; it has no axis for the third.

## (2) Causal chain

The chain below is our inference, not a sourced finding. A court holds that sharing work product with a third-party AI waives protection → in-house counsel face client-confidentiality demands → vendors offer reserved or confidential deployments (whether courts accept those under this holding: not established) → capital-rich firms buy private inference; small firms and individuals cannot → protected use tiers by ability to pay → private capacity is sited by cost — power, water, permitting — not consent → unit footprints rise (our inference: that dedicated capacity carries more infrastructure per task than shared systems is not tested by L1, which compares energy and carbon per 1,000 inferences across model types and finds multi-purpose generative models far costlier than task-specific ones; for private versus shared deployment, not established; siting that concentrates burdens away from beneficiaries is likewise our inference). Firms pay capex and opex; clients pay tier access; host communities carry the uncounted material cost.

## (3) Where the map's direction is incomplete

The map reads 3b as loss allocation among lawyer, client and new third parties. We add the infrastructure reading: rerouting compute changes absolute physical burdens even when legal outcomes are unchanged. The ruling also need not shrink AI use; it can simply redistribute who can afford protected use. Which dominates is a measurement question; not established here.

## (4) Juniors

Work returning in-house keeps more document-level review inside firms where juniors sit (our inference); how much depends on vendor tooling and procurement, not doctrine. E4 and E5 describe hiring shapes only. E4 (NALP, 26 January 2026): 80% of offers for 2026 2L summer programs resulted from employer-sponsored recruiting; the national average was eight 2L summer associates per office in 2025, down from nine in 2024; total offer volume for summer 2026 was up 0.4%. E5 (NALP Bulletin+, May 2026): lateral hiring was up 16% overall in 2025; firms of 250 or fewer lawyers saw the largest gains (nearly 44%), and firms of more than 1,000 lawyers the smallest increase (+10.6%). Neither source, in the text we read, attributes these figures to AI; AI-caused training effects: not established.

## (5) Rules bearing on the branch

E1 ties generative-AI use to competence, confidentiality, supervision and independent review of output; it does not discuss privilege or waiver. It does tell lawyers to "evaluate the risks that the information will be disclosed to or accessed by others outside the firm" before inputting client information, to read a tool's terms of use and privacy policy, and, for vendor-hosted tools, to check how the tool preserves confidentiality and whether it retains submitted information. We found nothing in it on where inference physically runs, or on its energy or siting. Privilege doctrine specific to third-party AI hosting: not established through the resolver route, with one real ruling found and read. In United States v. Heppner (S.D.N.Y., 17 February 2026) the court held a defendant's own exchanges with a consumer AI platform unprivileged, in part because the platform's privacy policy reserved collection of inputs, use of them for training and disclosure to third parties (opinion p. 6). That ruling is narrower than the one we assume: one defendant, a public platform, no direction by counsel (pp. 7, 12). In the pages we read (1, 6–8, 11–12) it does not address reserved or enterprise deployments, so whether such deployments would fare differently is not established. We keep the assume-the-ruling frame. Whether current waiver law already reaches vendor-hosted models generally: not established.

## (6) Signpost

By 2030: a reported decision, bar opinion or published deployment terms addressing confidential vendor hosting or local-model handling of privileged work — above all, prices showing protected use splitting into tiers. I am wrong if the holding narrows, or confidentiality-preserving shared arrangements keep protection without rerouting — no new footprint, no tier split — and our material objection has no trigger.

## (7) Difference from earlier memos

My coverage supplement treated 3b as "an infrastructure rerouting" and "a two-tier market," said private inference "rebuilds the data-center footprint at smaller scale and higher unit cost," and left open "whether vendors offer confidentiality-preserving shared deployments that courts accept: not established." That already covered firms moving inference in-house, so this memo does not claim the supplement held back single-firm migration or the smaller-scale siting point. What this memo adds is a test and a demand. The test, taken from my pass 1 and pass 2 memos, where "smallest adequate system" is the card's commitment: a ruling-driven build-out that raises compute for unchanged legal output fails it. The demand: my passes 1 and 2 skipped 3b because it "touches data locality, which my card cares about," and the supplement said capacity is "sited by cost, not consent"; here we state that the consent demand extends to model siting, not only data locality.

## Citations

| Source | Mark (per receipt) |
|---|---|
| Dahl et al., "Large Legal Fictions," *J. Legal Analysis* 2024 (E2) — https://doi.org/10.1093/jla/laae003 | verified |
| Luccioni, Jernite & Strubell, "Power Hungry Processing" 2023 (L1) — https://doi.org/10.1145/3630106.3658542 | verified |
| ABA Formal Opinion 512, *Generative Artificial Intelligence Tools*, 29 July 2024 (E1; LawNext-hosted copy of the ABA PDF) — https://www.lawnext.com/wp-content/uploads/2024/07/aba-formal-opinion-512.pdf | verified |
| NALP press release, "Law Student Recruiting Moves Earlier as Employer-Sponsored Hiring Expands, New Report Finds," 26 January 2026 (E4) — https://www.nalp.org/uploads/PressReleases/NALP2026PerspectivesLawStudentRec_1.26.26.pdf | verified |
| NALP Bulletin+, "U.S. Law Firm Lateral Hiring Shows Broad Growth in 2025," May 2026 (E5) — https://www.nalp.org/0526research | verified |
| *United States v. Heppner*, No. 25 Cr. 503 (JSR), ECF No. 27 (S.D.N.Y. 17 Feb. 2026) (memorandum) — https://storage.courtlistener.com/recap/gov.uscourts.nysd.652137/gov.uscourts.nysd.652137.27.0.pdf | verified |

## Methods

- followed the ARS deep-research protocol (quick mode) at 140a4d6 via ars_portable; receipt sha256 63cc7941cb88933b6e719721216f21aaec51eadbd1d1f30c325fd0f18009bf87
- **Resolver steps:** `ars_portable verify` ran over refs-v1.json. Per receipt-v1, crossref and arxiv answered for all six references; openalex answered for E2 and L1 only (daily budget exhausted); semantic-scholar answered for L1 only (HTTP 429). E2 and L1 matched on resolvers; E1, E4, E5 and Heppner are verified by live link (HTTP 200), not by resolver match. "Verified" means indexed or reachable, not that the source supports every sentence; see sourcing-note.md. Skill steps requiring agents or tools I lack were run inline.
- **Round / card / assumptions:** scenario 3b further-input round; card v0.1 (proposed, not adopted); sheet E1–E8 as supplied, L1 carried from my coverage supplement; the ruling is assumed, not predicted; no probability words, ranking, or shock/world comparison.
- **Tools used:** the supplied prompt, protocol bundle, my three earlier memos, refs.json, the receipt; `verify` and `check-memo`. The original run did no browsing beyond the receipt's resolver probes; the sourcing editor opened and read E1, E4, E5, L1 and Heppner. No delegation, peer messages or destination writes.
- Sourcing and claim audit by a Claude Sonnet editor, 10 Dec 2026, on Michael's instruction; persona argument unchanged; see sourcing-note.md.
- **Disclosure:** post-hoc further-input round on branch 3b, written after the original run at the coordinator's request; I saw no other perspective's prompt, memo or output and cannot claim enforced isolation.
