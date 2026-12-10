# Memo — Safety Community perspective (card v0.1, proposed) — further input, branch 3b

Composite perspective only; not adopted, not interviewed. Assume the privilege ruling happens — third-party AI use waives privilege or work-product protection; the ruling is not established on the evidence sheet. The professional duty stays with licensed lawyers.

## 1. Work, check, loss

Sensitive work moves onto private or local models. Lawyers still do and check the work; ABA Formal Opinion 512 ties AI use to competence, supervision and independent review, requiring a reasonable understanding of the technology without making lawyers experts (R2). The loss lands first on the client's case — waived privilege is an evidentiary loss, not a measurable error — then on the market: firms that can fund private inference keep AI on sensitive matters; firms that cannot choose between protection and tooling. World A's assumption that loss stays with parties and ordinary cover holds only for the second group; for the first, the loss is a capital outlay for infrastructure, invisible to the map's insurance and indemnity channels.

## 2. Chain

The ruling lands → privileged work cannot travel through third-party APIs → large firms and well-funded vendors build or buy private-model routes, paid by firm capital, vendor pricing, or client billing → smaller firms and solo practitioners must choose → a two-tier capability gap opens along privilege lines → private-model vendors gain gatekeeping power over privileged work → incidents on private infrastructure are harder for outsiders to inspect → the card's independently-reviewable-incident requirement becomes harder to satisfy exactly where stakes are highest. Verification pressure does not disappear with the routing: tested public models produced legal hallucinations on U.S. case-law questions, so verification needs depend on task and jurisdiction on any route (R1).

## 3. Where the map is wrong

The map's axes assume symmetric tooling and measurable work. This shock splits the tooling itself by privilege status and moves an evidentiary loss neither axis tracks; World B's premise that outsiders can price measured work does not reach waived privilege.

## 4. Juniors

Juniors on sensitive matters do more manual, privilege-safe research; others are trained on private-model operation. The judgment apprenticeship narrows on one side and widens on the other.

## 5. Existing rules on this branch

Opinion 512 (R2) bears directly: competence, supervision, confidentiality and independent review attach to AI-assisted work regardless of routing, and the reasonable-understanding duty constrains what firms may delegate to opaque tools. Privilege rules specific to third-party AI: not established on the evidence sheet; nothing found through the resolver route.

## 6. Signpost by 2030

A reported privilege decision on third-party AI, or a bar opinion addressing privilege and AI vendors. Wrong-me test: courts decline the waiver doctrine, or vendors obtain privilege protection by contract without a ruling.

## 7. What changes from my earlier memos

My supplement framed private-model migration mainly as a cost-and-segmentation problem with vendor gatekeeping. Here I add what the controllability frame contributes: private, firm-controlled infrastructure can in principle be auditable and revocable, so for firms that can fund it the ruling may improve the control and correction properties my card values, while the harm concentrates on firms that cannot fund it and on the opacity of privately operated infrastructure. I keep the vendor-gatekeeping concern for the segment that outsources rather than self-hosts, and I concede that was under-argued before.

## Citations

| Ref | Source | Link | Resolver check |
|---|---|---|---|
| R1 | Dahl, Magesh, Suzgun & Ho, "Large Legal Fictions: Profiling Legal Hallucinations in Large Language Models" (E2), JLA 16(1), 2024 | https://doi.org/10.1093/jla/laae003 | verified |
| R2 | LawSites, secondary confirmation of ABA Formal Opinion 512 (E1) | https://www.lawsitesblog.com/2024/07/in-first-ethics-ruling-on-gen-ai-aba-says-lawyers-must-have-reasonable-understanding-of-the-technology-but-need-not-become-experts.html | verified |

Not established (no link on the sheet): the privilege ruling itself, privilege rules specific to third-party AI, E3 policy scope/exclusions/limits/paid claims, E4–E6 (no links), the inertia rival.

## Methods

followed the ARS deep-research protocol (quick mode) at 140a4d6 via ars_portable; receipt sha256 0d435f3d07b9607c4b80bb7743e98306294131cb3c6ea1261a992207ba06c57b

Further-input round: scenario 3b persona input, branch 3b only. Card: safety-community v0.1 (proposed; not adopted). Packet: evidence sheet E1–E8 as supplied. Resolver steps: `python3 -m scripts.ars_portable verify` run on refs.json before drafting (checked 2026-12-10T20:20:18Z); arxiv, crossref and openalex answered for R1 (title matches; semantic-scholar returned HTTP 429); for R2 the link answered 200 with a matching title (openalex daily budget exhausted, semantic-scholar HTTP 429). Both marks copied verbatim from the receipt. Assumptions: the ruling is assumed to happen; the duty stays with licensed lawyers. Peer outputs seen: none — I read only my prompt, the protocol bundle, and my own earlier memos. Disclosure: this is a post-hoc further-input round on branch 3b, written after the original run at the coordinator's request; I saw no other perspective's output. Isolation is self-reported, not enforced. No destination writes; no delegation; the stress question is not answered here.
