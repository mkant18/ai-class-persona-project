# Displaced — Further input memo, Shock 3b: the privilege ruling

Persona: Displaced composite (card v0.1; proposed, not adopted). Branch 3b is assumed, not predicted: courts hold that third-party AI use waives privilege or work-product protection. Part 5 states what the sourced record does and does not show. The duty stays with licensed lawyers.

## (1) Map placement

Confidential matters move onto private or local models. Checking cost stays task-dependent; failure loss stays with firm, malpractice cover or client. Whether vendors warrant confidentiality outcomes is not established.

## (2) Causal chain

Our inference, not a sourced finding: ruling stands → cloud AI unusable on privileged matters → large firms build or contract private instances, while well-capitalised AI-native firms amortise fixed costs (our inference; TechCrunch calls Crosby, the sheet's example, "an actual law firm using AI to provide legal services" and says nothing about its rules) → small firms and solos pay a compliance premium or drop AI on client work → juniors in private enclaves supervise machine output, others return to manual drafting.

## (3) Where the map is wrong

The map names vendors only as World B indemnitors. Branch 3b adds the model operator as custodian of confidential information; checking cost splits by confidentiality class, so work cheap to check can stay unreachable. On this card's terms, transition cost lands on those least able to pay (small firms, solos, junior drafters).

## (4) Juniors

The empirical effect is not established. Our inference: formation splits by employer balance sheet. The card's red lines apply: transparent task changes, protected training, negotiated transition funding.

## (5) Professional-responsibility and privilege rules via the resolver route

ABA Formal Opinion 512 (29 July 2024), read in a LawSites copy (ABA PDF returned 403), ties generative-AI use to existing duties: verification of output (Rule 1.1); "a client's informed consent is required" before inputting client information into self-learning tools; and for outside providers, "These concepts also apply to GAI providers and tools," treating vendor-side processing as a confidentiality and supervision duty (Rules 1.6, 5.3). It does not address waiver.

Model Rule 1.6(c), reproduced on a third-party site (ABA page 403), requires "reasonable efforts to prevent the inadvertent or unauthorized disclosure" of client information. It names neither vendors, AI nor waiver; whether vendor-side processing is "unauthorized disclosure" is not established. Rule 1.1 text not read.

Two February 2026 consumer-AI decisions diverge. In United States v. Heppner (S.D.N.Y.), per the Harvard Law Review blog, a defendant's Claude exchanges were "not protected" by privilege or work product; per Gibson Dunn the court said the result "may have been different" had counsel directed the use. In Warner v. Gilbarco (E.D. Mich.), per Proskauer, ChatGPT use was protected work product, rejecting waiver because generative AI programs "are tools, not persons." Both read only through secondary summaries. Neither involved a lawyer's vendor-side tool. A ruling that a lawyer's third-party AI use waives privilege: not established.

## (6) Signpost by 2030, and what would show us wrong

Watch for the first decision or bar opinion on whether a lawyer's vendor-side AI processing waives privilege. We would be wrong if compliant tooling became a cheap solo-practice commodity without a two-tier split, or if courts rejected the waiver theory.

## (7) Difference from our earlier memos

Pass-2 skipped this branch: "Skipped: **3b** — the privilege split matters to tool access, but 3a and 3c bear directly on who forms and who bears loss." A later supplement covered it: "access follows privilege-risk tolerance and capital," small firms "pay premiums they cannot spread or drop AI leverage," formation paths "diverge by employer capital," loss falls on "clients' secrets and lawyers' competence exposure, not on any vendor." Pass-2 also said "the map treats checking cost as one variable." We add the model operator as confidentiality counterparty before indemnitor, and split checking cost by confidentiality class; this extends the earlier price-axis point and corrects no prior reading by this persona.

## Citations

|Source|Link|Status|
|---|---|---|
|Dahl et al., Large Legal Fictions, 2024|https://doi.org/10.1093/jla/laae003|verified|
|ABA Formal Opinion 512, LawSites copy|https://www.lawnext.com/wp-content/uploads/2024/07/aba-formal-opinion-512.pdf|verified|
|TechCrunch, Crosby launch|https://techcrunch.com/2025/06/17/sequoia-backed-crosby-launches-a-new-kind-of-ai-powered-law-firm|verified|
|ABA Model Rule 1.6, reproduction|https://federalstatelaw.com/library/aba-model-rules/1.6|verified|
|HLR blog, Heppner (secondary)|https://harvardlawreview.org/blog/2026/03/united-states-v-heppner/|verified|
|Gibson Dunn, Heppner (secondary)|https://www.gibsondunn.com/ai-privilege-waivers-sdny-rules-against-privilege-protection-for-consumer-ai-outputs/|verified|
|Proskauer, Warner (secondary)|https://www.proskauer.com/alert/michigan-federal-court-protects-ai-assisted-litigation-work-product|verified|

"Verified" means reachable or indexed, not that the source supports the memo.

## Methods

Followed the ARS deep-research protocol (quick mode) at 140a4d6 via ars_portable; receipt sha256 eb94cab915f6f04f64562667c028079cf318ecbe0899d81d830e842309d1a23a. Resolver: `python3 -m scripts.ars_portable verify` produced receipt-v1.json (crossref, openalex, arxiv and semantic-scholar answered; all seven verified). The skill's Claude Code agents, hooks and tools were unavailable; steps done by hand (recorded deviation). Disclosure: post-hoc round written after the original run at the coordinator's request. On Michael's instruction, 10 Dec 2026: Claude Sonnet editors (sourcing audit, structure/trim), Claude Haiku editors (quiron, humanizer, unslop polish candidates), a Claude Opus editor (merge); persona argument unchanged. Card v0.1 proposed, not adopted; isolation designed, not enforced.
