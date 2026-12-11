<!-- Mechanical word diff, original memo.md -> memo-v3.md, generated 10 Dec 2026 by 'git diff --no-index --word-diff=plain'. [-removed-] {+added+}. Not the SOP section 5 flagged-edit format (no per-edit reason); reasons are in fidelity-note.md, trim-note.md, sourcing-note.md. -->
@@ -1,46 +1,52 @@
# Memo — Safety Community perspective (card v0.1, proposed) — further input, branch 3b

Composite perspective only; not adopted, not interviewed. Assume the privilege ruling happens [-— third-party-]{+(third-party+} AI use waives privilege or work-product [-protection; the-]{+protection); that broad+} ruling is not established on the [-evidence sheet.-]{+sheet (a narrower one, R4, is in 5).+} The professional duty stays with licensed lawyers. {+Untagged statements are our inference.+}

## [-1. Work, check, loss-]{+(1) Map placement+}

Sensitive work moves onto private[-or local-] models. Lawyers still do and check the [-work; ABA Formal Opinion 512 ties AI use to competence, supervision and independent review, requiring a reasonable understanding of the technology without making lawyers experts (R2).-]{+work (Opinion 512, R3; R2 is secondary).+} The loss lands first on the client's [-case — waived privilege is an evidentiary loss, not a measurable error —-]{+case,+} then on [-the market: firms-]{+firms: those+} that can fund private inference keep AI on sensitive matters; [-firms that cannot-]{+others+} choose[-between-] protection [-and-]{+or+} tooling.[-World A's assumption that loss stays with parties and ordinary cover holds only for the second group; for the first, the loss is a capital outlay for infrastructure, invisible to the map's insurance and indemnity channels.-]

## [-2. Chain-]{+(2) Causal chain+}

The ruling lands → privileged work cannot travel through third-party APIs → large firms[-and well-funded vendors-] build or buy [-private-model routes, paid by firm capital, vendor pricing, or client billing-]{+private routes+} → smaller firms[-and solo practitioners-] must choose → a two-tier capability gap opens along privilege lines → private-model vendors gain gatekeeping power over privileged work → incidents on private infrastructure are harder for outsiders to inspect → the card's independently-reviewable-incident requirement becomes harder to [-satisfy exactly where stakes are highest. Verification pressure-]{+satisfy. (Every link: our inference; no source read tests it.) R1's abstract (58% to 88% hallucination, public models)+} does not [-disappear with the routing: tested public models produced legal hallucinations on U.S. case-law questions, so verification needs depend on task and jurisdiction on any route (R1).-]{+address private deployments; extending it is our inference.+}

## [-3.-]{+(3)+} Where the map is wrong

The [-map's axes assume-]{+map assumes+} symmetric tooling and measurable work. This shock splits[-the-] tooling[-itself-] by privilege status and [-moves-]{+adds+} an evidentiary loss neither axis [-tracks; World B's premise that outsiders can price measured work does not reach waived privilege.-]{+tracks.+}

## [-4.-]{+(4)+} Juniors

Juniors on sensitive matters do more manual, privilege-safe research; others [-are trained-]{+train+} on [-private-model operation. The judgment apprenticeship narrows on one side and widens on the other.-]{+private models.+}

## [-5. Existing-]{+(5) Professional-responsibility and privilege+} rules [-on this branch-]{+via the resolver route+}

Opinion 512 [-(R2) bears directly: competence, supervision, confidentiality and independent review-]{+(R3): lawyers "may not abdicate their responsibilities". Our inference: these duties+} attach [-to AI-assisted work regardless of routing,-]{+whichever route a firm uses+} and [-the reasonable-understanding duty constrains-]{+limit+} what firms may delegate to [-opaque tools. Privilege rules specific to third-party AI:-]{+tools they cannot inspect. The opinion does+} not [-established on the evidence sheet; nothing found through-]{+say+} the [-resolver route.-]{+second part. It does not discuss privilege waiver.+}

[-## 6. Signpost by 2030-]{+A narrower ruling exists: United States v. Heppner (R4), on a criminal defendant's own use of a public AI platform. Neither privilege nor work product applied, in part because Anthropic "reserves the right to disclose such data to a host of 'third parties'" (p. 6). It said counsel-directed use might differ (p. 7). It did not address lawyers' use of vendor or privately hosted models. Our reading, not the holding: who can disclose may matter to confidentiality. Privilege rules for lawyers' use of third-party AI: not established.+}

[-A reported privilege decision on third-party AI, or a bar opinion addressing privilege and AI vendors. Wrong-me test: courts decline the waiver doctrine, or vendors obtain privilege protection-]{+## (6) Signpost+} by [-contract without a ruling.-]{+2030, and what would show us wrong+}

[-## 7. What changes from my earlier memos-]{+A further decision beyond Heppner (R4) applying waiver to a lawyer's own use of third-party AI, or a bar opinion on privilege and AI vendors. Wrong-me test: courts decline waiver, or vendors obtain protection by contract.+}

{+## (7) Difference from our earlier memos+}

{+Pass 1: "Skipped: 3b (privilege ruling) — that is a market-segmentation and data-control question"; pass 2: "less central to the card's correction-pathway concern."+} My supplement [-framed private-model migration mainly as a cost-and-segmentation problem-]{+argued 3b+} with {+the chain "private-model vendors gain gatekeeping power over privileged work → incidents on private infrastructure are harder for outsiders to inspect", so it already raised+} vendor [-gatekeeping. Here-]{+gatekeeping and opacity. It did not separate firms that self-host from firms that buy.+} I [-add what-]{+add, as our inference conditional on+} the [-controllability frame contributes: private,-]{+ruling:+} firm-controlled {+private+} infrastructure can in principle be auditable and [-revocable,-]{+revocable (no source read supports this),+} so for firms that can fund it the ruling may improve the control[-and correction-] properties my card [-values, while the harm concentrates on firms that cannot fund it and on the opacity of privately operated infrastructure. I keep the vendor-gatekeeping concern for the segment that outsources rather than self-hosts, and I concede that was under-argued before.-]{+values.+}

## Citations

| Ref | Source | Link | Resolver check |
|---|---|---|---|
| R1 | [-Dahl, Magesh, Suzgun & Ho, "Large Legal Fictions: Profiling Legal Hallucinations in Large Language Models" (E2), JLA 16(1),-]{+Dahl et al.+} 2024 | https://doi.org/10.1093/jla/laae003 | verified |
| R2 | [-LawSites, secondary confirmation of ABA Formal Opinion 512-]{+LawSites+} (E1) | https://www.lawsitesblog.com/2024/07/in-first-ethics-ruling-on-gen-ai-aba-says-lawyers-must-have-reasonable-understanding-of-the-technology-but-need-not-become-experts.html | verified |
{+| R3 | ABA Op. 512 (E1); ABA original not read | https://www.lawnext.com/wp-content/uploads/2024/07/aba-formal-opinion-512.pdf | verified |+}
{+| R4 | Heppner, ECF 27 (added) | https://storage.courtlistener.com/recap/gov.uscourts.nysd.652138/gov.uscourts.nysd.652138.27.0.pdf | verified |+}
{+| R5 | Crosby blog (E3) | https://crosby.ai/blog/ai-agent-insurance | verified |+}
{+| R6 | NALP release | https://www.nalp.org/uploads/PressReleases/NALP2026PerspectivesLawStudentRec_1.26.26.pdf | verified |+}
{+| R7 | NALP Bulletin+ (E5) | https://www.nalp.org/0526research | verified |+}
{+| R8 | Thomson Reuters LFFI | https://www.thomsonreuters.com/en/institute/reports/lffi-q3-2026-expense-pressure | verified |+}

{+R5–R8: background only.+} Not [-established (no link on the sheet): the privilege ruling itself, privilege rules specific to third-party AI, E3-]{+established: E3's+} policy [-scope/exclusions/limits/paid claims, E4–E6 (no links),-]{+terms. Found no source on auditability of private stacks. E5 correction:+} the [-inertia rival.-]{+sheet says "mostly larger firms"; R7 says firms of 250 or fewer grew most.+}

## Methods

[-followed-]{+Followed+} the ARS deep-research protocol[-(quick mode)-] at 140a4d6 via ars_portable; receipt sha256 [-0d435f3d07b9607c4b80bb7743e98306294131cb3c6ea1261a992207ba06c57b-]

[-Further-input round: scenario 3b persona input, branch 3b only. Card: safety-community v0.1 (proposed; not adopted). Packet: evidence sheet E1–E8 as supplied. Resolver steps:-]{+414d4c5e0f38b9ca305d4df90a43b6b9edefa820351b29da394eec494095ec35. Resolver:+} `python3 -m scripts.ars_portable verify`[-run-] on [-refs.json before drafting (checked 2026-12-10T20:20:18Z); arxiv, crossref and openalex answered for-]{+refs-v1.json;+} R1 [-(title matches; semantic-scholar returned HTTP 429); for R2-]{+matched on four resolvers; R2–R8 are "verified" as+} the link answered [-200 with-]{+200, not+} a [-matching title (openalex daily budget exhausted, semantic-scholar HTTP 429). Both marks copied verbatim from the receipt. Assumptions: the ruling is assumed to happen; the duty stays with licensed lawyers. Peer outputs seen: none — I read only my prompt, the protocol bundle,-]{+resolver match. Edits on Michael's instruction, 10 Dec 2026, persona argument unchanged: sourcing audit+} and [-my own earlier memos. Disclosure: this is-]{+structure/trim by Claude Sonnet editor passes; polish candidates by Claude Haiku editors (quiron, humanizer, unslop skills); merge by+} a [-post-hoc further-input round on branch 3b,-]{+Claude Opus editor. Sourcing pass read R1 (abstract only), R3, R4 (scanned pages; quotes need checking). Card: a designed composite, not endorsed positions. Post-hoc round,+} written after the original run at the coordinator's [-request; I saw no other perspective's output. Isolation is self-reported, not enforced. No destination writes; no delegation; the stress question is not answered here.-]{+request.+}
