<!-- Mechanical word diff, original memo.md -> memo-v3.md, generated 10 Dec 2026 by 'git diff --no-index --word-diff=plain'. [-removed-] {+added+}. Not the SOP section 5 flagged-edit format (no per-edit reason); reasons are in fidelity-note.md, trim-note.md, sourcing-note.md. -->
@@ -1,56 +1,47 @@
# Builders perspective — branch 3b further input (v0.1 card, composite; not adopted)

We assume the ruling has happened: a court holds that sharing work product with a third-party AI system waives privilege or work-product protection. We do not say whether it will. The duty stays with licensed lawyers. {+Untagged statements below are our inference from that assumption.+}

## (1) [-Who works, who checks, where the loss lands-]{+Map placement+}

Supervised lawyers do the work; checking stays lawyer-led. [-What changes is where the work can be done: sensitive-]{+Sensitive+} matters move onto private or local [-model deployments that preserve confidentiality.-]{+models.+} The loss still lands [-with the parties to-]{+on+} the [-legal work — the firm, its cover,-]{+firm+} or [-the client. The ruling moves no loss onto a new third-party payer; it moves the-]{+client; only compliance+} cost [-of compliance, which falls-]{+moves,+} unevenly.

## (2) [-The causal-]{+Causal+} chain

The court holds third-party AI use waives protection → clients treat [-vendor-hosted-]{+hosted+} systems as unusable for privileged matters →[-legal-technology-] vendors sell private[-or on-premise-] tiers at a [-premium, charging for assured confidentiality rather than capability-]{+premium+} → large firms buy[-them-] → small [-firms, sole practitioners-]{+firms+} and[-small-] clients[-cannot afford per-firm deployments, so they-] forgo AI[-assistance-] or use hosted tools carrying waiver risk → privilege protection becomes a tiered good. [-Who pays: firms pay for their own deployments; individuals and small clients depend on-]{+Without funded+} shared infrastructure [-— bar-funded,-]{+(bar-funded,+} university-hosted, or public-interest private [-inference. Affordable delivery and complementary institutions convert capability into usable services [builders-C103]; without funded shared infrastructure,-]{+inference),+} the ruling reproduces the access barrier through infrastructure instead of rules [builders-C105].

## (3) Where the map is wrong

Neither axis captures this shock. [-The map assumes checking tooling is available where the work is;-]{+On our inference,+} a privilege ruling makes "cheap checking" legally unusable [-exactly where the stakes are highest,-]{+on privileged material,+} because [-a reviewer-]{+reviewers+} cannot touch [-privileged material-]{+it+} on[-measured-] networked systems. [-Checking cost becomes endogenous to privilege doctrine;-]{+On our reading of Worlds A and B,+} both[-cheap-checking worlds-] assume reviewers can see the data. [-The error risk stays real: E2 shows-]{+E2:+} tested models [-produced legal hallucinations-]{+hallucinated+} on [-U.S. case-law questions, and-]{+specific, verifiable questions about random federal court cases;+} 2026 private-model performance is not in source.

## (4) Juniors

{+Inference; nothing on the sheet covers it.+} Training on privileged matters becomes siloed by firm infrastructure.[-Juniors at equipped firms learn to supervise AI on the confidential work that matters; juniors elsewhere build supervision skills on older tooling or none — concentrating the skill they need to stand professionally in firms with capital. Inference; nothing on the sheet covers it.-] E4 [-(average eight-]{+(eight+} 2L summer associates {+per office+} in [-2025 versus-]{+2025,+} nine in 2024) and E5 [-(laterals-]{+(lateral hiring+} up about [-16%, concentrated in larger firms)-]{+16% at the 305 offices and firms reporting both 2024 and 2025; largest gains, nearly 44%, at firms of 250 or fewer lawyers, smallest, 10.6%, at firms of more than 1,000)+} show no AI cause [-and no-]{+or+} future [-hiring.-]{+hiring: neither discusses AI.+}

## (5) [-Rules bearing on this branch-]{+Professional-responsibility and privilege rules via the resolver route+}

E1, ABA Formal Opinion 512, ties [-generative-AI-]{+AI+} use to [-existing duties including competence and-]{+competence, which can require "an appropriate degree of+} independent [-review, so-]{+verification or review of its output", and to client confidentiality. It is ABA ethics guidance, binding force across jurisdictions not established, and does not discuss privilege waiver; our inference is that+} it [-governs AI use-]{+bears+} on privileged [-matters; the receipt marks it unverified, and it says nothing about third-party waiver.-]{+matters.+} Privilege rulings on third-party AI: not [-established.-]{+established on the sheet. The editor found a related ruling, X1, *United States v. Heppner* (S.D.N.Y., 17 Feb 2026). A defendant's exchanges with a public AI platform, not at counsel's direction, were protected by neither privilege nor work-product doctrine. The court: "[h]ad counsel directed Heppner to use Claude, Claude might arguably be said to have functioned in a manner akin to a highly trained professional who may act as a lawyer's agent within the protection of the attorney-client privilege." It is a trial-court ruling on a client's own consumer use, not a lawyer's use of a vendor system, so not the ruling assumed here.+} Arizona and Utah regulatory reforms: not established.[-Nothing found through the resolver route locates a privilege rule on this point.-]

## (6) Signpost {+by 2030,+} and [-falsifier-]{+what would show us wrong+}

[-Signpost by 2030: a-]{+A further+} reported privilege [-decision-]{+decision, beyond *Heppner* [X1],+} applying waiver to {+a lawyer's use of a+} third-party [-AI,-]{+AI system;+} a state-bar ethics [-opinion on the point,-]{+opinion;+} or vendor price sheets showing a private-tier premium. I am wrong if courts expressly reject the waiver theory and vendor confidentiality commitments preserve protection on[-ordinary-] hosted [-systems, so no premium tier emerges and access expands on existing infrastructure.-]{+systems.+}

## (7) Difference from {+our+} earlier memos

{+Pass 1 and 2 each record "Skipped: 3b".+} The supplement argued [-neither-]{+"neither+} axis captures this [-shock-]{+shock"+} and [-that-]{+"funded+} shared private infrastructure is the access [-answer. Two sharpenings. First, the ruling converts-]{+answer"; it also said "Cheap+} checking [-from a technical property into a legal one:-]{+becomes legally unusable exactly where+} the[-same tools are cheap on unprivileged-] work {+matters"+} and [-unusable on privileged work, so-]{+"privilege protection becomes a tiered good". New here:+} the checking axis splits by matter [-type inside every world. Second, we go further on who pays: earlier memos treated funded private-]{+type; funders of shared+} infrastructure [-as one option; we now treat it as the load-bearing commitment — without bar or public funding, the ruling transfers-]{+are named; if none fund it,+} protection {+transfers+} from small clients and firms to those who can buy confidentiality.

## Citations

| Source | Link | Status |
|---|---|---|
| E1 — ABA Formal Opinion [-512, Generative Artificial Intelligence Tools (2024)-]{+512 (third-party host)+} | [-none-]{+https://www.lawnext.com/wp-content/uploads/2024/07/aba-formal-opinion-512.pdf+} | [-unverified-]{+verified+} |
| E2 —[-Dahl, Magesh, Suzgun & Ho,-] *Large Legal [-Fictions*, J. Legal Analysis 16(1), 2024-]{+Fictions*+} | https://doi.org/10.1093/jla/laae003 | verified |
| E4 — NALP[-2025 law-student-] recruiting[-press-] release[-(26 Jan 2026)-] | [-none-]{+https://www.nalp.org/uploads/PressReleases/NALP2026PerspectivesLawStudentRec_1.26.26.pdf+} | [-unverified-]{+verified+} |
| E5 — NALP lateral hiring[-research (May 2026)-] | [-none-]{+https://www.nalp.org/0526research | verified |+}
{+| X1 — *United States v. Heppner*, added by the editor+} | [-unverified-]{+https://storage.courtlistener.com/recap/gov.uscourts.nysd.652138/gov.uscourts.nysd.652138.27.0.pdf | verified+} |

[-Basis per receipt:-]E2 indexed by [-arxiv, crossref, openalex; semantic-scholar unavailable (HTTP 429) for E2; openalex budget exhausted for-]{+four resolvers;+} E1, E4, [-E5; E1, E4, E5-]{+E5, X1+} no resolver [-match and no live link. Privilege rulings on third-party AI: not established.-]{+match, link answered 200: "verified" means reachable only.+}

## Methods

[-followed the-]ARS deep-research protocol (quick mode) at 140a4d6 via ars_portable; receipt sha256 [-19a7a04b0afea008e0a6f8e4ef70f780ddd214511c03ee376eb45fce2463821d-]

[-**Resolver steps:** `ars_portable verify` on the four sources; crossref and arxiv answered on every ref; semantic-scholar answered for E1 and E5 (no match), HTTP 429 for E2 and E4; openalex answered for E2 only. Status words copied verbatim from the receipt.-]

[-**Assumptions:** the 3b ruling happens; the duty stays with licensed lawyers; no likelihood estimated; no rankings.-]

[-**Tools used:** reads of the permitted prompt, protocol bundle and my own earlier memos (pass1 round1, pass2-portable, supplement); `ars_portable verify` and `check-memo` as instructed. No browsing, delegation, peer messages or destination writes.-]{+ef60be08a35074a31f771a55e4e705c0e200de270826c96f8279b99718b82895.+} The {+coordinator's mandatory resolver instruction overrode the+} card's "no tools" clause [-was overridden by the coordinator's mandatory resolver-verification instruction; recorded as a deviation.-]

[-**Disclosure:** this is a post-hoc further-input-]{+(recorded deviation). Post-hoc+} round[-on branch 3b, written after the original run-] at the coordinator's request;[-I saw-] no other perspective's [-output.-]

[-**Gaps:** 2026 private- and local-model performance is not in source; E1's binding force across jurisdictions is not in source; E4 and E5 show no causal AI effect.-]{+output seen. Claude Sonnet editors (sourcing audit, structure/trim), Claude Haiku editors (quiron, humanizer, unslop polish candidates), Claude Opus editor (merge), on Michael's instruction, 10 Dec 2026; persona argument unchanged.+}
