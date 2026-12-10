# Memo — Safety Community perspective (card v0.1, proposed) — coverage supplement

Composite perspective only; not adopted, not interviewed. This is a coverage supplement to a completed run, arguing the two branches the perspective originally skipped: 1a and 3b. Each shock is assumed to happen; no likelihood is estimated, no ranking offered. The professional duty stays with licensed lawyers.

## Shock 1: Intelligence gets repriced — branch 1a (tokens get severely dearer)

**Work, check, loss.** At sharply higher token prices, supervised lawyers and in-house teams ration AI use to tasks whose value per call exceeds the price. High-value drafting and research keep AI under full supervision; routine work returns to people or goes undone. Checking cost tracks verification need, not token price: tested public models produced legal hallucinations on U.S. case-law questions, so verification needs depend on task and jurisdiction (S1). Loss stays with the parties — the firm, its malpractice cover, or the client — the World A direction.

**Chain.** Token prices rise → firms triage matters by value per call → large firms keep frontier models with supervision budgets, while small firms and individuals are priced out first → they move to cheaper local or open models whose evaluation records are weaker → supervision thins exactly where evaluation is weakest → errors propagate in low-value documents nobody re-checks → the loss lands on parties who cannot price it, because no vendor indemnity covers that segment. Checking does not become dearer than doing in absolute terms; what changes is that checking budgets shrink while verification need stays.

**Where the map is wrong.** The map treats checking cost as a world-level constant and reads review spend as a signpost. A price shock can cut review budgets without making checking cheaper, so World A's signpost — review time per matter falling — could record rationing rather than efficiency.

**Juniors.** Work returning to people restores junior ladder tasks — drafting, research, first-pass review — at firms that keep AI for high-value work only. Priced-out small firms may use juniors as the cheap checking layer.

**Signpost by 2030.** A major vendor publishes tiered frontier/local pricing with documented evaluation differences, or a bar body issues guidance on local-model use. Wrong-me test: prices rise while supervision and review investment per matter also rise, and no evaluation gap opens between frontier and local models.

## Shock 3: The rule-makers move — branch 3b (a privilege ruling)

A privilege ruling on third-party AI — courts holding that using one waives privilege or work product — is not established on the evidence sheet. The branch is argued as a conditional: if such a ruling happens.

**Work, check, loss.** Sensitive work moves onto private or local models. Lawyers still do and check the work; the duty is unchanged. Loss lands first on the client's case — waived privilege is an evidentiary loss, not a measurable error — then on the market: firms that can fund private inference keep AI on sensitive matters; firms that cannot either give up protection or give up the tooling.

**Chain.** A court holds third-party AI use waives privilege → firms with capital build or buy private-model routes → smaller firms face a choice between protection and tooling → a two-tier capability gap opens along privilege lines → private-model vendors gain gatekeeping power over privileged work → incidents on private infrastructure are harder for outsiders to inspect → the card's independently-reviewable-incident requirement becomes harder to satisfy exactly where the stakes are highest.

**Where the map is wrong.** The map's axes assume symmetric tooling and measurable work. This shock splits the tooling itself by privilege status, and moves an evidentiary loss that neither axis tracks; World B's premise that outsiders can price measured work does not reach waived privilege.

**Juniors.** Juniors on sensitive matters do more manual, privilege-safe research, or are trained on private-model operation. The judgment apprenticeship narrows on one side and widens on the other.

**Signpost by 2030.** A reported privilege decision on third-party AI, or a bar opinion addressing privilege and AI vendors. Wrong-me test: courts decline the waiver doctrine, or vendors obtain privilege protection by contract without a ruling.

## Citations

| Ref | Source | Link | Resolver check |
|---|---|---|---|
| S1 | Dahl, Magesh, Suzgun & Ho, "Large Legal Fictions: Profiling Legal Hallucinations in Large Language Models" (E2) | https://doi.org/10.1093/jla/laae003 | verified |
| S2 | LawSites, secondary confirmation of ABA Formal Opinion 512 (E1) | https://www.lawsitesblog.com/2024/07/in-first-ethics-ruling-on-gen-ai-aba-says-lawyers-must-have-reasonable-understanding-of-the-technology-but-need-not-become-experts.html | verified |

Not established (no link on the sheet): the privilege ruling on third-party AI, which is this branch's premise; E3 policy scope, exclusions, limits and paid claims; E4–E6 carry no links; the inertia rival.

## Methods

followed the ARS deep-research protocol (quick mode) at 140a4d6 via ars_portable; receipt sha256 b502bd3efbeaa034f61804590afb906776c14091ddd72f0b65f165b0f6ef9e40

Round: shocks-safety-community coverage supplement. Card: safety-community v0.1 (proposed; not adopted). Packet: evidence sheet E1–E8 as supplied. Resolver steps: `python3 -m scripts.ars_portable verify` run on refs.json (S1, S2) before any argument was drafted; receipt checked 2026-12-10T07:36:06Z. For S1, crossref, openalex and semantic-scholar answered with title matches; arxiv answered without a match. For S2 the link answered 200 while openalex (daily budget exhausted) and semantic-scholar (HTTP 429) did not answer. Both marks copied verbatim from the receipt. Assumptions: each shock assumed to happen; duty fixed with licensed lawyers; the privilege ruling treated as conditional. Gaps: as listed under Citations. Peer outputs seen: none.

Disclosure: this memo is a post-hoc coverage supplement written after the original run at the coordinator's request, covering branches the perspective originally skipped (1a and 3b), and I saw no other perspective's output. Isolation is self-reported, not enforced. No destination writes; no delegation. The stress question was answered in the original run and is not re-answered here.
