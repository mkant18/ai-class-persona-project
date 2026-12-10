# Unified Beliefs — Safety Community (working synthesis)

**Status:** Working synthesis artifact for the author. NOT a verbatim persona quote, not a speaker statement, not a finding. Composite is designed, not endorsed; not adopted, not interviewed; card v0.1 proposed. Michael owns selection and conclusions.

**Persona:** Safety Community — Controllability and Course-Correction Advocate (`persona-safety-community-v0.1`). Commitments carried throughout: demonstrable control before capability; evidence-sensitive safeguards over theatrical doom; no safety rules that entrench incumbents; severe loss-of-control as a conditional reason for advance safeguards, never an established figure.

**Generations used (four):**
- **P1** — blind pass (`pass1/round1/safety-community.md`, local route). Argued 1b, 1c, 2a, 2b, 3a, 3c; skipped 1a and 3b with stated reasons.
- **P2** — self-revision (`pass2-portable/safety-community/memo.md`, OpenRouter route B). Same branches; added objection-and-answer pairs to all six argued branches; citations rebuilt on the ars_portable receipt; marked E3 (Crosby $5M Testudo coverage) unverified (packet convention).
- **SUPP** — coverage supplement for 1a+3b (`supplement/safety-community/memo.md`, OpenRouter route B). Post-hoc, at coordinator request; argues the two originally skipped branches.
- **EDITED** — prose rewrite / Batch 3 independent review (`edited/safety-community/memo.md`, 2026-12-10). Same elements in cohesive prose; corrects one Pass 2 metadata claim; makes R4's link/title-only scope explicit; E3's unverified mark bound to receipt row R6; adds link-checked secondary references N1–N10.

**Model/route note:** all four ran Qwen 4 35B A3B — P1 local; P2, SUPP and EDITED via OpenRouter route B (EDITED the named pi/openrouter/qwen/qwen4-35b-a3b reviewer).

**Packet frame held everywhere:** duty stays with licensed lawyers except the single stress question; the map has two axes (checking cost; loss staying with the parties vs moving to third parties, World A/B/C). Each shock is assumed to happen; no estimates offered.

---

## 1a — Tokens get severely dearer **[COVERAGE SUPPLEMENT]**

Originally skipped by P1 (restated in P2, EDITED): the card's control concerns bear on what "trusted" means and who funds checking, not price level. Only SUPP argues it.

**Position.** At sharply higher token prices, supervised lawyers ration AI use to tasks whose value per call exceeds the price; high-value work keeps AI under full supervision; routine work returns to people or goes undone. Checking cost tracks verification need, not token price: tested public models produced legal hallucinations on U.S. case-law questions, so verification depends on task and jurisdiction (E2/S1/R1, verified). Loss stays with the parties — firm, malpractice cover, or client — the World A direction.

**Chain.** Prices rise → firms triage matters by value per call → large firms keep frontier models with supervision budgets, small firms and individuals priced out first → they move to cheaper local/open models with weaker evaluation records → supervision thins exactly where evaluation is weakest → errors propagate in unchecked low-value documents → loss lands on parties who cannot price it; no vendor indemnity covers that segment. Checking does not become dearer than doing; checking budgets shrink while verification need stays.

**Map challenge.** The map treats checking cost as world-level constant; a price shock can cut review budgets without making checking cheaper, so World A's signpost — review time per matter falling — could record rationing, not efficiency.

**Juniors.** Work returning to people restores junior ladder tasks — drafting, research, first-pass review — at firms keeping AI only for high-value work; priced-out small firms may use juniors as the cheap checking layer.

**2030 signpost / falsifier.** Vendor publishes tiered frontier/local pricing with documented evaluation differences, or a bar body issues guidance on local-model use. Wrong-me test: prices rise while supervision and review investment per matter also rise, and no evaluation gap opens between frontier and local models.

*Provenance: [SUPP] only — absent from P1/P2/EDITED; argued post-hoc. No cross-generation conflict.*

## 1b — Tiny specialist models become trusted

**Position (consistent P1→P2→EDITED).** Supervised lawyers delegate bounded judgment tasks to narrow decision models — Jev, per R3/E7 (verified as a link check; size and accuracy figures not in that source). Output checked by a confidence gate plus lawyer sampling. Loss allocation undetermined: World B assumes outsiders can price measured work, but the measuring instrument itself is unmeasured.

**Chain.** Vendors ship narrow models → firms need an operational meaning of "trusted" → candidates diverge: audited accuracy (vendor cost, insurer benefit), insurer acceptance (underwriting standard), court acceptance (record requirement), habit (adoption without verification) → absent an audit standard the gate becomes a rubber stamp → a frontier-model error passes a gate never tested for that failure mode → signing lawyer retains the duty (fixed); vendor warranty coverage is not established.

**Map challenge.** Cheapness can be inherited from a gate whose error profile is unknown — checking cost is displaced, not removed.

**Objection/answer (added P2).** Pre-use audit demands entrench incumbents, which the card rejects. Answer: the card rejects entrenchment, not verification — a public per-task audit standard constrains every vendor equally; it targets audits used as a purchase barrier.

**Juniors.** Gate-audit work could become an apprenticeship in judging the judge, or remove juniors from the underlying task entirely.

**2030 signpost / falsifier.** An insurer publishes underwriting criteria requiring model audits for legal gates. Wrong-me test: adoption outruns any audit regime and "trusted" settles on habit or court acceptance alone.

*Provenance: [P1/P2/EDITED]. Stable since P1; P2 added the objection pair; EDITED prose rewrite only.*

## 1c — Generation nearly free, checking costly

**Position (consistent P1→P2→EDITED).** Both sides produce filings, demand letters and discovery in machine-made volume; lawyers check the other side's work, with senior review for high-stakes documents. Loss stays with the parties; checking and rework absorb much of the saving (World C direction).

**Chain.** Generation cost collapses → volume explodes → checking becomes the bottleneck → firms ration review by materiality → low-stakes documents sampled or unchecked → errors propagate unseen → courts and agencies adopt automated triage → the triage tool becomes an undesigned control point; its error handling becomes new procedure.

**Map challenge.** The map assumes symmetric tooling; 1c is asymmetric — cheap checking against cheap volume shifts the burden onto whichever side can least afford review.

**Objection/answer (added P2).** Volume shocks settle — discovery once exploded and stabilized. Answer: the control question precedes the volume question; published, reviewable triage rules cost nothing while error handling is unknown. EDITED adds N6 (court-filing AI errors in the press), verified as a link only — evidence the failure mode is discussed, not a finding.

**Juniors.** Adversarial checking is the old apprenticeship in new clothing; automated triage could remove juniors from the checking loop.

**2030 signpost / falsifier.** A court or agency announces automated document triage with published error-handling rules. Wrong-me test: triage stays internal and invisible, or courts reject machine triage.

*Provenance: [P1/P2/EDITED]. Stable since P1; P2 added the objection pair; EDITED added N6 (link-only).*

## 2a — Shared vendor failure reprices risk

**Position (consistent P1→P2→EDITED).** Many firms run the same few vendor models; insurers write verification standards into pricing. Loss lands first on firms (deductibles, malpractice), then contested between vendor indemnity and insurer exclusions.

**Chain.** Silent vendor update or shared flaw → the same error across many matters at once → firms cannot independently detect model changes → insurers reprice or exclude AI losses → the insurer becomes de facto regulator (sub-question 2): enforceable through price, set by underwriting incentives, not public rulemaking → vendors face pressure to supply change logs and evaluation access → firms with audit rights fare better.

**Map challenge.** World A predicts ordinary-risk treatment; correlated failure can flip insurers to exclusion or standard-setting — the map underweights common-mode failure as a loss-allocation event.

**Objection/answer (added P2).** Insurer standards are opaque and profit-driven, possibly a worse regulator than a bar rule. Answer: conceded in direction, refused in conclusion — a bar rule has published reasoning and appeal; an underwriting standard may have none; the independently-reviewable-incidents requirement therefore applies to insurers too. EDITED cites trade commentary on insurer audit/access/cyber exposure (N5) and underwriters becoming AI's regulators (N3), link-check only — direction of discussion, not findings.

**Juniors.** Demand arises for people who can audit vendor output across matters — or firms cut junior review budgets first, since review is the cheapest line to cut.

**2030 signpost / falsifier.** A major malpractice insurer publishes AI verification standards as a pricing condition. Wrong-me test: AI losses stay pooled as ordinary risk with no AI-specific standard.

*Provenance: [P1/P2/EDITED]. Stable since P1; P2 added the objection pair; EDITED added N3/N5 (link-only).*

## 2b — Clients bypass the billable hour

**Position (consistent P1→P2→EDITED).** In-house teams draft and research with AI; outside counsel sells a sign-off. The signing lawyer checks work they did not produce, with tools and data the client controls. Loss stays with the client: the sign-off fee is small; failure cost stays inside the matter.

**Chain.** Corporate departments refuse hourly billing for AI-assisted work → buy fixed-fee sign-off → counsel's margin depends on signing speed → incentive to thin verification grows → sign-off risks rubber-stamping (sub-question 3) → duty still attaches, but access to provenance thins → accountability diffuses between client (who runs the pipeline) and lawyer (who signs).

**Map challenge.** A third case the two-axis map misses: loss and checking information both stay with the client. For large clients this breaks the inertia rival (the rival itself is not established; no source on the sheet); for smaller clients with no in-house team it confirms it.

**Objection/answer (added P2).** Sign-off is real work; "rubber-stamping" presumes the conclusion. Answer: conditional — if the sign-offer cannot see provenance, thinning is the incentive, not a character flaw; a provenance requirement works whether or not a good-faith signer exists.

**Juniors.** The sign-off market needs few juniors; in-house AI operations or client-side verification staffing becomes the training ground.

**2030 signpost / falsifier.** A large client announces a fixed-fee-only panel for AI-assisted work. Wrong-me test: hourly billing survives because clients demand provenance transparency a sign-off cannot supply.

*Provenance: [P1/P2/EDITED]. Stable since P1; P2 added the objection pair; EDITED prose rewrite only.*

## 3a — Certified verification (a Rule 11 for AI)

**Position (consistent P1→P2→EDITED).** Lawyers still do the work; a certification industry emerges — certified checkers as a possible new third party (sub-question 1). Purchased-service certification leaves loss with the parties plus the certifier's E&O; court regulation with capital or insurance requirements externalizes part of it; otherwise the certifier bears reputation, not money.

**Chain.** Courts adopt a certification requirement → firms buy certification → certifiers gain gatekeeping power → two failure modes: a new unchecked authority (who checks the checker), or a liability-shield ritual substituting for independent judgment → the certifier's incentive is volume and renewal, not deep review → the lawyer's fixed duty is crowded out by the certificate.

**Map challenge.** World B assumes third parties pay; a certifier may pay nothing financial.

**Objection/answer (added P2).** Certification is a compliance tax entrenching big firms, which the card's red line rejects. Answer: the card supports capability evaluations, not ritual credentials — the question is whether certification tests the work or charges for the paper; rules should publish test criteria and audit the auditors.

**Juniors.** A certification curriculum could train juniors to certify rather than to judge; or the certified-checker role absorbs junior review work.

**2030 signpost / falsifier.** A state rule or bar amendment names a verification duty for AI-assisted filings. Wrong-me test: certification emerges as private market habit without rule change — then the "certified checker" is just a vendor.

*Provenance: [P1/P2/EDITED]. Stable since P1; P2 added the objection pair; EDITED rewrote prose.*

## 3b — A privilege ruling **[COVERAGE SUPPLEMENT]**

Originally skipped by P1 (restated in P2, EDITED) as a market-segmentation and data-control question, less central to the correction-pathway concern. Only SUPP argues it, conditionally: a privilege ruling on third-party AI is **not established** on the evidence sheet.

**Position.** Sensitive work moves onto private or local models. Lawyers still do and check the work; duty unchanged. Loss lands first on the client's case — waived privilege is an evidentiary loss, not a measurable error — then on the market: firms able to fund private inference keep AI on sensitive matters; those that cannot choose between protection and tooling.

**Chain.** A court holds third-party AI use waives privilege → capitalized firms build or buy private-model routes → smaller firms choose between protection and tooling → a two-tier capability gap opens along privilege lines → private-model vendors gain gatekeeping power over privileged work → incidents on private infrastructure are harder to inspect → the independently-reviewable-incident requirement becomes hardest to satisfy exactly where stakes are highest.

**Map challenge.** The map's axes assume symmetric tooling and measurable work; this shock splits tooling by privilege status and moves an evidentiary loss neither axis tracks — World B's premise that outsiders can price measured work does not reach waived privilege.

**Juniors.** Juniors on sensitive matters do more manual, privilege-safe research, or train on private-model operation; the judgment apprenticeship narrows on one side, widens on the other.

**2030 signpost / falsifier.** A reported privilege decision on third-party AI, or a bar opinion addressing privilege and AI vendors. Wrong-me test: courts decline the waiver doctrine, or vendors obtain privilege protection by contract without a ruling.

*Provenance: [SUPP] only. Movement: absent from P1/P2/EDITED; argued post-hoc with disclosure. No cross-generation conflict.*

## 3c — AI-native firms allowed

**Position (consistent P1→P2→EDITED).** AI-native firms exist today — Crosby, per R2/E8, operating with lawyers under current rules — and the shock is a further rule change: a Model Rule 5.4 amendment or state sandbox. Arizona and Utah precedents: **not established** on the sheet. Checking is internal evaluation plus insured agents. The $5 million Testudo coverage claim (E3/R6) is the company's own claim, **unverified**; scope, exclusions, limits and paid claims **not established**. Trade coverage of the same arrangement (N1, N2) is **verified as a link only**, not confirmation of the figure. Loss location is decided by rule design: firm capital, warranty, insurer, or client.

**Chain.** Rule change permits new ownership → the AI-native tier scales → the traditional tier faces premium repositioning (human judgment as product) or margin compression → a sandbox with insurance or capital requirements externalizes part of the loss (a World-B-like payer); a bare ownership change does not → client protection depends on enforceability against a thinly capitalized AI entity.

**Map challenge.** The map treats loss location as exogenous; 3c shows rule-makers choose it.

**Objection/answer (added P2).** Capital/insurance requirements are what regulated industries always carry; singling out AI-native firms prejudices a new entrant. Answer: agreed on symmetry, disagreed on omission — the card requires demonstrable loss allocation before autonomy scales, for any structure; if AI-native firms pass the same tests, they should.

**Juniors.** AI-native firms hire fewer juniors for ladder work; evaluator or audit roles may appear; a premium traditional tier could recreate a judgment apprenticeship for those who can afford it.

**2030 signpost / falsifier.** A state adopts a Model Rule 5.4 change or an AI-native sandbox. Wrong-me test: the tier grows under current rules with no rule change.

*Provenance: [P1/P2/EDITED]. Evidence-status movement only on E3: P1 called it the company's own claim; P2 labelled it unverified as packet convention; EDITED bound the mark to receipt row R6 and added N1/N2 (link-only). Substance unchanged since P1.*

## Stress question (asked once) — if the duty did not stay with licensed lawyers

Consistent across P1, P2, EDITED. Every safeguard presumes a duty-bearer who can be disciplined, supervise and halt. Remove that bearer and correction pathways must live in architecture — permission scoping, revocation, logged evaluation — and in payer contracts, because no professional remains answerable after the fact. Demonstrable control before capability becomes the sole organizing principle; no fallback to professional judgment; loss allocation purely contractual and insurance-driven. ABA Formal Opinion 512 anchors the duty to competence, supervision and independent review; EDITED tightens sourcing: R4 (LawSites) is verified as link/title only — content beyond the title not read — and the official ABA page (R5) is unverified, so the anchor must not be reported as sourced to a verified opinion text. If it moves, it must be rebuilt at system level.

---

## Cross-generation movements and residual tensions

No substantive branch position ever diverged: impacts, chains, signposts and falsifiers are identical across generations for every argued branch. Movements are evidentiary/framing-level: P1's ad hoc curl narratives → P2's receipt-bound citation statuses plus objection-and-answer pairs on all six argued branches → EDITED's N-references (link-check only), explicit R4 scope, E3's mark bound to receipt row R6, and one metadata correction (Pass 2 wrongly claimed Pass 1 cited the JLA DOI in body text; it did not). SUPP's 1a and 3b existed in no earlier generation; both were written post-run at the coordinator's request and disclosed as such. No generation reversed a skip.

**Residual tensions:** (1) isolation descriptions differ by generation (P1 curl checks, WebSearch ungranted; P2 ars_portable without check-memo; SUPP verify-before-drafting; EDITED receipt re-read, noting peer outputs seen beyond baselines for the review) — process descriptions, not belief conflicts; isolation is self-reported everywhere, never harness-enforced. (2) E3's mark reads "unverified" (P2 convention) vs "unverified in the receipt" (EDITED, governing) — same conclusion, different bases.

*Not established across all generations unless noted: E3 policy scope/exclusions/limits/paid claims; Arizona and Utah reforms; privilege rulings on third-party AI (3b's premise); the inertia rival; Jev size and accuracy figures; E4–E6 carry no locators in places; E5 carries no EDITED receipt row; N11 resolver did not confirm.*
