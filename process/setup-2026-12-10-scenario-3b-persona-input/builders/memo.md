# Builders perspective — branch 3b further input (v0.1 card, composite; not adopted)

We assume the ruling has happened: a court holds that sharing work product with a third-party AI system waives privilege or work-product protection. We do not say whether it will. The duty stays with licensed lawyers.

## (1) Who works, who checks, where the loss lands

Supervised lawyers do the work; checking stays lawyer-led. What changes is where the work can be done: sensitive matters move onto private or local model deployments that preserve confidentiality. The loss still lands with the parties to the legal work — the firm, its cover, or the client. The ruling moves no loss onto a new third-party payer; it moves the cost of compliance, which falls unevenly.

## (2) The causal chain

The court holds third-party AI use waives protection → clients treat vendor-hosted systems as unusable for privileged matters → legal-technology vendors sell private or on-premise tiers at a premium, charging for assured confidentiality rather than capability → large firms buy them → small firms, sole practitioners and small clients cannot afford per-firm deployments, so they forgo AI assistance or use hosted tools carrying waiver risk → privilege protection becomes a tiered good. Who pays: firms pay for their own deployments; individuals and small clients depend on shared infrastructure — bar-funded, university-hosted, or public-interest private inference. Affordable delivery and complementary institutions convert capability into usable services [builders-C103]; without funded shared infrastructure, the ruling reproduces the access barrier through infrastructure instead of rules [builders-C105].

## (3) Where the map is wrong

Neither axis captures this shock. The map assumes checking tooling is available where the work is; a privilege ruling makes "cheap checking" legally unusable exactly where the stakes are highest, because a reviewer cannot touch privileged material on measured networked systems. Checking cost becomes endogenous to privilege doctrine; both cheap-checking worlds assume reviewers can see the data. The error risk stays real: E2 shows tested models produced legal hallucinations on U.S. case-law questions, and 2026 private-model performance is not in source.

## (4) Juniors

Training on privileged matters becomes siloed by firm infrastructure. Juniors at equipped firms learn to supervise AI on the confidential work that matters; juniors elsewhere build supervision skills on older tooling or none — concentrating the skill they need to stand professionally in firms with capital. Inference; nothing on the sheet covers it. E4 (average eight 2L summer associates in 2025 versus nine in 2024) and E5 (laterals up about 16%, concentrated in larger firms) show no AI cause and no future hiring.

## (5) Rules bearing on this branch

E1, ABA Formal Opinion 512, ties generative-AI use to existing duties including competence and independent review, so it governs AI use on privileged matters; the receipt marks it unverified, and it says nothing about third-party waiver. Privilege rulings on third-party AI: not established. Arizona and Utah regulatory reforms: not established. Nothing found through the resolver route locates a privilege rule on this point.

## (6) Signpost and falsifier

Signpost by 2030: a reported privilege decision applying waiver to third-party AI, a state-bar ethics opinion on the point, or vendor price sheets showing a private-tier premium. I am wrong if courts expressly reject the waiver theory and vendor confidentiality commitments preserve protection on ordinary hosted systems, so no premium tier emerges and access expands on existing infrastructure.

## (7) Difference from earlier memos

The supplement argued neither axis captures this shock and that shared private infrastructure is the access answer. Two sharpenings. First, the ruling converts checking from a technical property into a legal one: the same tools are cheap on unprivileged work and unusable on privileged work, so the checking axis splits by matter type inside every world. Second, we go further on who pays: earlier memos treated funded private infrastructure as one option; we now treat it as the load-bearing commitment — without bar or public funding, the ruling transfers protection from small clients and firms to those who can buy confidentiality.

## Citations

| Source | Link | Status |
|---|---|---|
| E1 — ABA Formal Opinion 512, Generative Artificial Intelligence Tools (2024) | none | unverified |
| E2 — Dahl, Magesh, Suzgun & Ho, *Large Legal Fictions*, J. Legal Analysis 16(1), 2024 | https://doi.org/10.1093/jla/laae003 | verified |
| E4 — NALP 2025 law-student recruiting press release (26 Jan 2026) | none | unverified |
| E5 — NALP lateral hiring research (May 2026) | none | unverified |

Basis per receipt: E2 indexed by arxiv, crossref, openalex; semantic-scholar unavailable (HTTP 429) for E2; openalex budget exhausted for E1, E4, E5; E1, E4, E5 no resolver match and no live link. Privilege rulings on third-party AI: not established.

## Methods

followed the ARS deep-research protocol (quick mode) at 140a4d6 via ars_portable; receipt sha256 19a7a04b0afea008e0a6f8e4ef70f780ddd214511c03ee376eb45fce2463821d

**Resolver steps:** `ars_portable verify` on the four sources; crossref and arxiv answered on every ref; semantic-scholar answered for E1 and E5 (no match), HTTP 429 for E2 and E4; openalex answered for E2 only. Status words copied verbatim from the receipt.

**Assumptions:** the 3b ruling happens; the duty stays with licensed lawyers; no likelihood estimated; no rankings.

**Tools used:** reads of the permitted prompt, protocol bundle and my own earlier memos (pass1 round1, pass2-portable, supplement); `ars_portable verify` and `check-memo` as instructed. No browsing, delegation, peer messages or destination writes. The card's "no tools" clause was overridden by the coordinator's mandatory resolver-verification instruction; recorded as a deviation.

**Disclosure:** this is a post-hoc further-input round on branch 3b, written after the original run at the coordinator's request; I saw no other perspective's output.

**Gaps:** 2026 private- and local-model performance is not in source; E1's binding force across jurisdictions is not in source; E4 and E5 show no causal AI effect.
