# Displaced — Coverage Supplement: Branches 1b and 3b

Coverage supplement to the completed shocks run, covering the two branches the original run skipped. Card v0.1, proposed; not adopted; not real people. Each shock is assumed to happen. The duty stays with licensed lawyers. Where the evidence sheet is silent — including privilege rulings — "not established."

## Shock 1, branch 1b: Tiny specialist models become trusted

**Work/check/loss.** A narrow decision model — Jev, launched by TypesafeAI in September 2026 (E7, verified; size and accuracy figures are not in that source) — sits between AI output and the lawyer as a cheap confidence gate. Supervised lawyers remain nominally in charge; a passing gate means the exception queue, not the matter, gets human attention. When the gate waves through an error, the loss lands on the parties: the gate vendor has no published indemnity or insurance obligation (not established), so the licensed lawyer and client hold it, the duty being fixed with them.

**Chain.** Vendors sell gates as review-throughput savings → firms measure gates by matters cleared per reviewer-hour, not judgment exercised → passing gates compress the exception-reading work that trained reviewer judgment → firms cut reviewer headcount while keeping gate thresholds → "trusted" hardens into habit: the work passes, so it is treated as checked → errors surface in court or claims → the lawyer answers, since E1 ties AI use to competence and independent review (E1, unverified); the gate is not a duty-bearer.

**Where the map errs.** The map prices checking; a trusted gate redefines what "checked" means. World B imagines third parties absorbing loss through warranted vendors, but nothing on the sheet shows a decision-model vendor carrying indemnity — the loss axis stays with the parties while the checking axis changes hands.

**What "trusted" must mean.** Dahl et al. found legal hallucinations on U.S. case-law questions, so verification needs depend on task and jurisdiction (E2, verified); a gate's pass cannot be task-blind. Audited accuracy, insurer acceptance, court acceptance and habit are four different things; the only insurer-acceptance evidence on the sheet is a company's own claim of $5m coverage (E3, unverified). Decisions that route, triage or schedule can go to a gate; competence judgments, settlement advice and counseling calls never should — no measured standard exists for them (not established).

**Juniors.** Exception-reading was the rung that built review judgment; the gate deletes it. E4's flat offer counts involve no AI cause (E4, unverified).

**Signpost.** By 2030, an insurer or court conditioning acceptance of decision-gate output on a published audit standard. Wrong if gates stay triage aids with mandatory human review of passes and reviewer headcount holds.

## Shock 3, branch 3b: A privilege ruling

**Work/check/loss.** A court holds that using a third-party AI waives privilege or work product (the sheet records no such ruling — not established). Sensitive work moves to private or local models. Loss stays with the parties, but the ruling is itself a loss: waived material becomes discoverable, and the harm lands on clients' secrets and lawyers' competence exposure, not on any vendor.

**Chain.** The ruling raises the cost of cloud AI on privileged matters → only firms with capital can fund private inference → the vendor market splits into private-model firms and everyone else (the small-firm split is not established) → small firms and solos pay premiums they cannot spread or drop AI leverage → the efficiency gap becomes a privilege gap → matters concentrate in firms that carry the infrastructure, and the worker voice weakens because tool access now follows employer balance sheet, not price.

**Where the map errs.** The map assumes tools spread along a price axis. Under 3b, access follows privilege-risk tolerance and capital: even near-free generation is unavailable wherever it touches privileged work, so price-based stories about who gets AI understate the split.

**Juniors.** Juniors at firms that cannot fund private models do less supervised AI work; formation paths diverge by employer capital, and no source on the sheet measures this (not established). E4 supplies no AI cause (E4, unverified).

**Signpost.** A reported privilege decision, or bar guidance, treating third-party AI use as waiver. Wrong if courts confine waiver to voluntary disclosure and vendor-AI use under safeguards continues without a market split.

## Citations

| Source | Link | Mark |
|---|---|---|
| E7 Thoughtworks, 'Jev decision models' (2026) | https://www.thoughtworks.com/insights/blog/generative-ai/jev-decision-models-what-need-know-why | verified |
| E2 Dahl, Magesh, Suzgun and Ho, 'Large Legal Fictions', J. Legal Analysis 16(1) (2024) | https://doi.org/10.1093/jla/laae003 | verified |
| E1 ABA Formal Opinion 512 (2024) | https://www.americanbar.org/groups/business_law/resources/business-law-today/2024/07/aba-issues-first-formal-opinion-guiding-lawyers-use-ai/ | unverified |
| E3 Crosby blog, 'Building safer lawyer agents' (2026) | no link supplied in the evidence sheet | unverified |
| E4 NALP press release, 2025 law-student recruiting (2026) | no link supplied in the evidence sheet | unverified |

## Methods

followed the ARS deep-research protocol (quick mode) at 140a4d6 via ars_portable; receipt sha256 635c43532d02262727cb936dbc803525ed7f56ea3027301472a343929862d998

Resolver steps: ran `python3 -m scripts.ars_portable verify` on the five-reference list before drafting; crossref and arxiv answered for all five, openalex answered for E2 before its daily budget exhausted, semantic scholar answered none (HTTP 429 after retries). Assumptions: each shock happens; the duty stays with licensed lawyers. Gaps: no privilege ruling on the sheet (not established); Jev size/accuracy figures not in E7; E3 is the company's own claim; E4 shows no AI cause. Disclosure: this memo is a post-hoc coverage supplement, written after the original run at the coordinator's request, covering branches the perspective originally skipped (1b and 3b); I saw no other perspective's output. Tools used: reading the frozen brief, the protocol bundle and this persona's pass-2 memo only; writing files inside the displaced supplement folder. Isolation is reported as designed, not enforced.
