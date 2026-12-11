# Displaced — Further input memo, Shock 3b: the privilege ruling

Persona: Displaced composite (card v0.1; proposed, not adopted). Branch 3b is taken as premise: courts hold that third-party AI use waives privilege or work-product protection. Such rulings are unverified; the ruling is assumed here, not predicted. The duty stays with licensed lawyers.

## 1. Work, checking, loss

Supervised lawyers still do the work and sign off; the ruling changes where models may run, not who owes the duty. Confidential matters move onto private or locally hosted models, because sending them to a third party is what triggers waiver. Checking cost stays task-dependent, and failure loss stays with the parties — firm, ordinary malpractice cover, or client. Nothing here moves loss to vendor indemnities; whether vendors warrant confidentiality outcomes is not established.

## 2. Causal chain

Ruling stands → cloud AI unusable on privileged matters without waiver risk → in-house counsel and insurers demand demonstrable confidentiality controls → large firms contract private model instances or build local infrastructure, while well-capitalised AI-native firms, launched under current rules (TechCrunch, Citations), amortise fixed costs across matters → small firms and solos face per-matter prices they cannot spread: pay a compliance premium or drop AI on client work → firms absorb the margin squeeze or pass costs through in rates, so small clients without in-house teams pay most per unit → matters shift toward firms that can evidence confidential handling → juniors inside private enclaves increasingly supervise machine output, juniors outside return to manual drafting. Who pays: firms first, clients through rates last, workers twice over — slower formation, weaker bargaining power.

## 3. Where the map is wrong

The map names vendors only as World B indemnitors. Branch 3b adds an unnamed third party: the model operator as custodian of confidential information. Checking cost stops being one variable — it splits by confidentiality class, so work that is cheap to check can remain unreachable because touching it waives protection. On this card's terms, the decisive fact: transition cost lands on those least able to pay — small firms, solos, junior drafters — while capitalized buyers of compliance capture the gain.

## 4. Juniors

The empirical effect is not established. Our inference: formation splits by employer balance sheet rather than matter type, and the entry rung is rebuilt differently in each tier. The card's red lines apply: transparent task changes, protected training, negotiated transition funding before savings are captured at workers' expense.

## 5. Rules bearing on the branch

ABA Formal Opinion 512 ties generative-AI use to existing duties, including competence and independent review of AI output (unverified, Citations); whether it addresses third-party processing or waiver is not in source. Court decisions on waiver for third-party AI: not established on the evidence sheet. Model Rule text on vendor-side processing: not established here.

## 6. Signpost by 2030

Watch for the first reported decision or bar ethics opinion on whether vendor-side AI processing waives privilege, and whether any bar-sanctioned secure gateway or shared private-model arrangement reaches small firms. We would be wrong if compliant tooling became a cheap solo-practice commodity without a two-tier split, or if courts rejected the waiver theory and the migration never began.

## 7. Difference from earlier memos

Our pass-2 memo skipped this branch as mainly tool access and treated vendor warranties as candidate loss-bearers. Here we add: 3b makes the model operator a confidentiality counterparty before an indemnitor, and prices the split of formation-grade work by firm balance sheet — correcting the earlier single-variable reading of checking cost.

## Citations

| Source | Link | Resolver status |
|---|---|---|
| Dahl et al., 'Large Legal Fictions', Journal of Legal Analysis 16(1), 2024 (sheet E2; cited for tested verification need only, no figures) | https://doi.org/10.1093/jla/laae003 | verified |
| ABA, Formal Opinion 512 coverage (sheet E1) | https://www.americanbar.org/groups/business_law/resources/business-law-today/2024/07/aba-issues-first-formal-opinion-guiding-lawyers-use-ai/ | unverified |
| TechCrunch, Crosby launch, 17 June 2025 (sheet E8) | https://techcrunch.com/2025/06/17/sequoia-backed-crosby-launches-a-new-kind-of-ai-powered-law-firm | verified |

Marks copied from the receipt.

## Methods

followed the ARS deep-research protocol (quick mode) at 140a4d6 via ars_portable; receipt sha256 7b691db026ff77fc79dc02603a25b291daac4dfeb92534408ba167af15371415

Resolver steps: three intended sources listed in refs.json, then `python3 -m scripts.ars_portable verify` produced receipt.json (crossref, openalex, arxiv answered; semantic-scholar and part of openalex rate-limited, recorded in the receipt). No browsing beyond the resolver route. Assumptions: the ruling occurs as premise; duty stays with licensed lawyers. Gaps: privilege rulings, vendor-processing rule text and vendor confidentiality warranties are not established; sheet items E3–E7 unused. The pinned skill's Claude Code agents and hooks are unavailable here; I performed the equivalent quick-mode scoping, source grading and citation-gate steps myself. Peer outputs seen: none. Disclosure: post-hoc further-input round on branch 3b written after the original run at the coordinator's request; continuity only from my own earlier displaced memos. Card v0.1 proposed, not adopted; isolation designed, not enforced.
