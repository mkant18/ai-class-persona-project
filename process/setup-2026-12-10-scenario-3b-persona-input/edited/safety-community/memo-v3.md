# Memo — Safety Community perspective (card v0.1, proposed) — further input, branch 3b

Composite perspective only; not adopted, not interviewed. Assume the privilege ruling happens (third-party AI use waives privilege or work-product protection); that broad ruling is not established on the sheet (a narrower one, R4, is in 5). The professional duty stays with licensed lawyers. Untagged statements are our inference.

## (1) Map placement

Sensitive work moves onto private models. Lawyers still do and check the work (Opinion 512, R3; R2 is secondary). The loss lands first on the client's case, then on firms: those that can fund private inference keep AI on sensitive matters; others choose protection or tooling.

## (2) Causal chain

The ruling lands → privileged work cannot travel through third-party APIs → large firms build or buy private routes → smaller firms must choose → a two-tier capability gap opens along privilege lines → private-model vendors gain gatekeeping power over privileged work → incidents on private infrastructure are harder for outsiders to inspect → the card's independently-reviewable-incident requirement becomes harder to satisfy. (Every link: our inference; no source read tests it.) R1's abstract (58% to 88% hallucination, public models) does not address private deployments; extending it is our inference.

## (3) Where the map is wrong

The map assumes symmetric tooling and measurable work. This shock splits tooling by privilege status and adds an evidentiary loss neither axis tracks.

## (4) Juniors

Juniors on sensitive matters do more manual, privilege-safe research; others train on private models.

## (5) Professional-responsibility and privilege rules via the resolver route

Opinion 512 (R3): lawyers "may not abdicate their responsibilities". Our inference: these duties attach whichever route a firm uses and limit what firms may delegate to tools they cannot inspect. The opinion does not say the second part. It does not discuss privilege waiver.

A narrower ruling exists: United States v. Heppner (R4), on a criminal defendant's own use of a public AI platform. Neither privilege nor work product applied, in part because Anthropic "reserves the right to disclose such data to a host of 'third parties'" (p. 6). It said counsel-directed use might differ (p. 7). It did not address lawyers' use of vendor or privately hosted models. Our reading, not the holding: who can disclose may matter to confidentiality. Privilege rules for lawyers' use of third-party AI: not established.

## (6) Signpost by 2030, and what would show us wrong

A further decision beyond Heppner (R4) applying waiver to a lawyer's own use of third-party AI, or a bar opinion on privilege and AI vendors. Wrong-me test: courts decline waiver, or vendors obtain protection by contract.

## (7) Difference from our earlier memos

Pass 1: "Skipped: 3b (privilege ruling) — that is a market-segmentation and data-control question"; pass 2: "less central to the card's correction-pathway concern." My supplement argued 3b with the chain "private-model vendors gain gatekeeping power over privileged work → incidents on private infrastructure are harder for outsiders to inspect", so it already raised vendor gatekeeping and opacity. It did not separate firms that self-host from firms that buy. I add, as our inference conditional on the ruling: firm-controlled private infrastructure can in principle be auditable and revocable (no source read supports this), so for firms that can fund it the ruling may improve the control properties my card values.

## Citations

| Ref | Source | Link | Resolver check |
|---|---|---|---|
| R1 | Dahl et al. 2024 | https://doi.org/10.1093/jla/laae003 | verified |
| R2 | LawSites (E1) | https://www.lawsitesblog.com/2024/07/in-first-ethics-ruling-on-gen-ai-aba-says-lawyers-must-have-reasonable-understanding-of-the-technology-but-need-not-become-experts.html | verified |
| R3 | ABA Op. 512 (E1); ABA original not read | https://www.lawnext.com/wp-content/uploads/2024/07/aba-formal-opinion-512.pdf | verified |
| R4 | Heppner, ECF 27 (added) | https://storage.courtlistener.com/recap/gov.uscourts.nysd.652138/gov.uscourts.nysd.652138.27.0.pdf | verified |
| R5 | Crosby blog (E3) | https://crosby.ai/blog/ai-agent-insurance | verified |
| R6 | NALP release | https://www.nalp.org/uploads/PressReleases/NALP2026PerspectivesLawStudentRec_1.26.26.pdf | verified |
| R7 | NALP Bulletin+ (E5) | https://www.nalp.org/0526research | verified |
| R8 | Thomson Reuters LFFI | https://www.thomsonreuters.com/en/institute/reports/lffi-q3-2026-expense-pressure | verified |

R5–R8: background only. Not established: E3's policy terms. Found no source on auditability of private stacks. E5 correction: the sheet says "mostly larger firms"; R7 says firms of 250 or fewer grew most.

## Methods

Followed the ARS deep-research protocol at 140a4d6 via ars_portable; receipt sha256 414d4c5e0f38b9ca305d4df90a43b6b9edefa820351b29da394eec494095ec35. Resolver: `python3 -m scripts.ars_portable verify` on refs-v1.json; R1 matched on four resolvers; R2–R8 are "verified" as the link answered 200, not a resolver match. Edits on Michael's instruction, 10 Dec 2026, persona argument unchanged: sourcing audit and structure/trim by Claude Sonnet editor passes; polish candidates by Claude Haiku editors (quiron, humanizer, unslop skills); merge by a Claude Opus editor. Sourcing pass read R1 (abstract only), R3, R4 (scanned pages; quotes need checking). Card: a designed composite, not endorsed positions. Post-hoc round, written after the original run at the coordinator's request.
