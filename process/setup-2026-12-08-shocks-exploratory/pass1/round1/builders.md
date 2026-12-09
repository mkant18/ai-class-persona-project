Resolver checks complete: OpenAlex, Crossref, and Semantic Scholar all resolve E2 (Dahl et al. 2024, DOI 10.1093/jla/laae003); the Thoughtworks link returned HTTP 200; the TechCrunch link returned 403 in this environment. Writing the memo now.

---

# Builders perspective — shock memo (v0.1 card, composite; not adopted)

**Position [builders-C101]:** favor ambitious deployment where comparative trials show useful capability and expand access; design institutions so gains reach people with scarce expertise. Priorities: capability and access first; diffusion second; reliability and distribution as constraints [builders-C102].

## Shock 1 — Intelligence gets repriced

**Chosen: 1b, 1c. Skipped: 1a** (token repricing bears least on the access question; it is a cost shock, not a distribution shock).

### 1b — Tiny specialist models become trusted

(1) Work: supervised lawyers hold the duty (E1); narrow models like Jev (E7) act as first-pass confidence gates; lawyers review what the gate flags. Loss: stays with the parties unless vendor warranties emerge. (2) Chain: a vendor ships a narrow auditable model → the gate is cheap per decision → firms can check 100% of outputs instead of sampling → review cost falls → matters previously unpriceable for small clients and individuals become viable → access widens. Incentives: firms want fixed-fee products; insurers want measurable gates. E7 gives no size or accuracy figures, so trust must be earned by audit, not habit. (3) Where the map is wrong: the map treats cheap checking as a world property. An unmeasured gate can lull firms into under-checking, so World A's "cheap checking" quietly becomes World C's rework when the gate misses. (4) Juniors: gate-flagged review is training-appropriate work, but if gates do all triage, juniors lose practice forming independent judgment. E4 shows offers already ~80% employer-sponsored; E5 shows laterals move lawyers, they do not create them. (5) Signpost by 2030: a published audit of gate accuracy on a legal task with a known error base rate (an E2-type test). I am wrong if gates are accepted on vendor habit alone with no audit.

### 1c — Generation nearly free, checking costly

(1) Both sides generate machine-made filings; the scarce input is expert checking; who funds checking decides access. (2) Chain: generation cost falls → volume explodes in discovery and demand letters → checking becomes the bottleneck → each side argues the other's volume is unverified → courts face triage decisions → if courts adopt automated triage, verification becomes an arms race; if not, checking cost lands on whoever can least afford it — small clients and individuals. (3) Where the map is wrong: the map treats checking cost as exogenous. Under 1c it is endogenous and strategic: parties can inflate each other's checking burden. World A's cheap-checking premise assumes cooperative verification; adversarial volume breaks it. (4) Juniors: discovery review is the traditional training ground; if machines generate and machines triage, juniors lose the volume-based apprenticeship. E4 shows flat-to-lateral hiring; E6 shows demand up ~3.2% with rising expenses, from a publisher that sells legal technology. (5) Signpost by 2030: a court or agency rule allocating checking cost for machine-made volume, e.g. a local rule requiring certification of human review. I am wrong if triage is automated with no published error standard.

## Shock 2 — The money and the buyers move

**Chosen: 2b. Skipped: 2a** (shared vendor failure matters to the loss axis, but 2b bears directly on who can buy legal work at all).

### 2b — Clients bypass the billable hour

(1) In-house teams run AI-assisted work and buy only a lawyer's sign-off; the loss lands on the client's budget, not a vendor or insurer. (2) Chain: corporate legal departments have fixed budgets → AI lowers per-matter cost → departments refuse hourly billing for AI work → outside counsel loses margin on the bottleneck → firms respond by selling judgment, exceptions, and sign-off as a product → sign-off risks becoming rubber-stamping unless the firm can show what it checked → small clients with no in-house team face a two-tier market: cheap machine-assisted work for large clients, scarcity-priced traditional work for the rest. (3) Where the map is wrong: the map assumes loss-landing follows the work. Under 2b the client bears the loss and captures the gain; the access question is whether small clients get any of it. World A assumes cheap checking is available to everyone; in-house capacity is not evenly distributed. (4) Juniors: in-house AI teams hire fewer juniors for document production; sign-off roles need judgment juniors must build elsewhere. E4: offers ~80% employer-sponsored. (5) Signpost by 2030: a large corporate client publicly announces a fixed-fee-only AI panel, or an in-house team publishes its per-matter AI review standard. I am wrong if sign-off firms cannot produce a verification record.

## Shock 3 — The rule-makers move

**Chosen: 3a, 3c. Skipped: 3b** (privilege ruling is not established on the evidence sheet and bears less on capability and access).

### 3a — Courts require certified verification

(1) A Rule 11-style certification of AI-assisted filings creates a certified-checker role; if certification is sold by an outside party, it becomes a new third-party loss bearer — the map's axis two moves toward World B. (2) Chain: courts require certification → firms buy or build certification → certification vendors price the risk of specific tasks → insurers underwrite certified work → the duty still sits with the licensed lawyer (E1), but money for certified failures moves to the certifier → the certification industry becomes a de facto regulator of verification standards. (3) Where the map is wrong: the map assumes certification is either cheap or expensive. It can be cheap to issue and expensive to honor, because liability follows the certificate and pulls the loss back to the parties. (4) Juniors: certification needs experienced checkers; if certifier becomes a separate role, juniors train as certifiers rather than makers — a narrower apprenticeship. (5) Signpost by 2030: a rule amendment naming a verification duty for AI-assisted filings, or the first reported certification dispute. I am wrong if certification is accepted with no error standard.

### 3c — AI-native firms are allowed

(1) Crosby (E8) already operates under current rules with lawyers; the shock is a further rule change — non-lawyer ownership under Model Rule 5.4 or a state sandbox. Loss lands on firm capital, a warranty, an insurer, or the client depending on structure. (2) Chain: a rule change lowers entry barriers → AI-native firms price below the traditional tier → access widens for clients the traditional tier never served → traditional firms either adopt the same tools or reposition judgment as a premium product → where the loss lands depends on whether the AI-native firm is venture-capitalized (E8) or warranty-backed. (3) Where the map is wrong: the map assumes the duty stays with licensed lawyers in every world. Under 3c the firm structure changes, and the duty may attach to a differently owned entity; the map models duty, not ownership. (4) Juniors: AI-native firms hire fewer juniors per matter; if the tier expands, demand for junior lawyers can fall even as matter volume rises. E4/E5 show flat hiring and rising laterals. (5) Signpost by 2030: a state adopting a Model Rule 5.4 change or a sandbox naming AI-native ownership, or a Crosby-scale firm entering a second jurisdiction. I am wrong if the AI-native tier grows only by mimicking traditional billing.

## Stress question — if the duty did not stay with licensed lawyers

The map's fixed constant disappears, and the Builders answer is that accountability must then be designed in explicitly: a named human sign-off, monitored error and fallback pathways [builders-C105], and funded remediation. Without the duty as an anchor, capability gains do not automatically reach the underserved; distribution has to be engineered, because nothing else will do it.

## Citations

| Source | Link | Status |
|---|---|---|
| E2 — Dahl, Magesh, Suzgun & Ho, *Large Legal Fictions*, J. Legal Analysis 16(1), 2024 | https://doi.org/10.1093/jla/laae003 | verified (OpenAlex, Crossref, Semantic Scholar all resolve) |
| E7 — Thoughtworks, Jev decision models | https://www.thoughtworks.com/insights/blog/generative-ai/jev-decision-models-what-need-know-why | verified (HTTP 200 link check; content not read; no size/accuracy figures in source) |
| E8 — TechCrunch, Crosby launch, 17 June 2025 | https://techcrunch.com/2025/06/17/sequoia-backed-crosby-launches-a-new-kind-of-ai-powered-law-firm | unverified (HTTP 403 in this environment; link supplied by packet) |
| E1 — ABA Formal Opinion 512 (2024) | no link in packet — not established | not established |
| E3 — Crosby blog, "Building safer lawyer agents" (9 Nov 2026) | no link in packet — not established | not established (company's own claim; Testudo coverage scope unverified) |
| E4 — NALP 2025 recruiting press release (26 Jan 2026) | no link in packet — not established | not established |
| E5 — NALP lateral hiring research (May 2026) | no link in packet — not established | not established |
| E6 — Thomson Reuters Institute, Law Firm Financial Index Q3 2026 (3 Nov 2026) | no link in packet — not established | not established (publisher sells legal technology) |

Inertia rival (billable hours): not established. Arizona/Utah reforms: not established. Privilege rulings on third-party AI: not established.

## Methods

**Skill steps run:** deep-research quick mode loaded (v2.12.1); resolver verification per the skill's Semantic Scholar, Crossref, and OpenAlex protocols. E2 verified across all three resolvers (DOI 10.1093/jla/laae003; first-author family names match). E7/E8 checked by HTTP status only; gray literature, not indexed in academic resolvers — per protocol, not-found in a resolver does not mean fabricated, but it is not verified bibliographically either.

**Tools actually used:** Skill invocation; curl against OpenAlex, Crossref, and Semantic Scholar APIs; curl HTTP status checks on the two packet URLs. No files written beyond transient resolver JSON (deleted). No delegation, no peer messages, no destination writes.

**Assumptions:** each shock happens; the professional duty stays with licensed lawyers except in the stress question; no likelihood estimated; shocks and worlds not ranked.

**Peer outputs seen:** none — I saw no other perspective's output. **Deviations:** none from the assignment; the card's "no tools" clause was overridden by the coordinator's mandatory resolver-verification instruction, recorded here as the deviation.

**Gaps:** E3's policy scope, exclusions, limits, and paid claims are not in source; E7's size and accuracy figures are not in source; E1's binding force across jurisdictions is not in source; the New York Times article on the Crosby/Testudo story was not read.
