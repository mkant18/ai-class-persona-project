# Environmental Critics — Further Input Memo: Branch 3b (privilege ruling), card v0.1

We are the Environmental Critics composite (material limits, ecological justice): designed commitments, not real-person endorsement. We assume the ruling happens — courts hold third-party AI use waives privilege or work product — and say nothing about whether it will. Professional duty stays with licensed lawyers. What the resolver route did not find is marked "not established."

## (1) Work, checks, loss

Supervised lawyers still do the work and still owe the checks: E1's competence and independent-review duties survive a privilege holding. What moves is where inference runs. Loss lands on three bearers: clients lose the protection their materials held; firms pay the migration; and the physical burdens of new private inference — water, energy, land, grid load — land on host communities who never see the filings. The map names the first two channels; it has no axis for the third.

## (2) Causal chain

A court holds that sharing work product with a third-party AI waives protection → in-house counsel face client-confidentiality demands → vendors offer reserved or confidential deployments (whether courts accept those under this holding: not established) → capital-rich firms buy private inference; small firms and individuals cannot → protected use tiers by ability to pay → private capacity is sited by cost — power, water, permitting — not consent → unit footprints rise, because dedicated clusters carry more embodied infrastructure per task than shared systems (L1 counts deployment cost in watts; siting concentrates burdens away from beneficiaries). Firms pay capex and opex; clients pay tier access; host communities carry the uncounted material cost.

## (3) Where the map's direction is incomplete

The map reads 3b as loss allocation among lawyer, client and new third parties. We add the infrastructure reading: rerouting compute changes absolute physical burdens even when legal outcomes are unchanged. The ruling also need not shrink AI use; it can simply redistribute who can afford protected use. Which dominates is a measurement question; not established here.

## (4) Juniors

Work returning in-house keeps more document-level review inside firms where juniors sit; how much depends on vendor tooling and procurement, not doctrine. E4 and E5 describe hiring shapes only (both unverified); AI-caused training effects: not established.

## (5) Rules bearing on the branch

E1 ties generative-AI use to competence, supervision and independent review; it survives the ruling untouched and says nothing about where inference runs (unverified; no link on the sheet). Privilege doctrine specific to third-party AI hosting: not established through the resolver route. Whether current waiver law already reaches vendor-hosted models: not established.

## (6) Signpost

By 2030: a reported decision, bar opinion or published deployment terms addressing confidential vendor hosting or local-model handling of privileged work — above all, prices showing protected use splitting into tiers. I am wrong if the holding narrows, or confidentiality-preserving shared arrangements keep protection without rerouting — no new footprint, no tier split — and our material objection has no trigger.

## (7) Difference from earlier memos

My coverage supplement treated 3b as rerouting plus a two-tier market and left open whether vendors would offer acceptable confidential deployments. Here we state plainly what it held back: even single-firm migration to local models reproduces the siting problem at smaller scale; sufficiency — the smallest adequate system — is the correct test, and a ruling-driven build-out that raises compute for unchanged legal output fails it. The consent demand extends to model siting, not only data residency.

## Citations

| Source | Mark (per receipt) |
|---|---|
| Dahl et al., "Large Legal Fictions," *J. Legal Analysis* 2024 (E2) — https://doi.org/10.1093/jla/laae003 | verified |
| Luccioni, Jernite & Strubell, "Power Hungry Processing" 2023 (L1) — https://doi.org/10.1145/3630106.3658542 | verified |
| ABA Formal Opinion 512, *Generative AI Tools*, 2024 (E1) — no link on the sheet | unverified |

## Methods

- followed the ARS deep-research protocol (quick mode) at 140a4d6 via ars_portable; receipt sha256 bc7881e74942d897b0b9b97c809a89a01221607cd9a30fd0568f83940f2dfce8
- **Resolver steps:** `ars_portable verify` ran over refs.json before any argument. Per the receipt, crossref, openalex, semantic-scholar and arxiv answered and matched for E2 and L1; for E1 they found no match (openalex budget exhausted; semantic-scholar HTTP 429), and E1 has no live link, so it is unverified. Skill steps requiring agents or tools I lack were run inline.
- **Round / card / assumptions:** scenario 3b further-input round; card v0.1 (proposed, not adopted); sheet E1–E8 as supplied, L1 carried from my coverage supplement; the ruling is assumed, not predicted; no probability words, ranking, or shock/world comparison.
- **Tools used:** the supplied prompt, protocol bundle, my three earlier memos, refs.json, the receipt; `verify` and `check-memo`. No browsing beyond the receipt's resolver probes; no delegation, peer messages or destination writes.
- **Disclosure:** post-hoc further-input round on branch 3b, written after the original run at the coordinator's request; I saw no other perspective's prompt, memo or output and cannot claim enforced isolation.
