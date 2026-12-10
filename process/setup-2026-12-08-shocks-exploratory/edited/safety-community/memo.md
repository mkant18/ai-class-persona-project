# Safety Community — Edited Shock Memo (card v0.1, proposed; designed not endorsed, not adopted, not interviewed)

Round: shocks-safety-community Pass 2 → Batch 3 independent-review edit. This document revises the Pass 2 memo; the untouched baseline remains at `process/setup-2026-12-08-shocks-exploratory/pass2-portable/safety-community/memo.md`. Each shock is assumed to happen; no likelihood is estimated and no ranking is offered. Packet evidence E1–E8 is mapped onto the edited receipt's R- and N-references (`ars-portable-v1`, checked 2026-12-10T06:46:51Z): R1–R4 and N1–N10 verified; R5–R8 and N11 unverified. Isolation is self-reported, not enforced.

[[edit: pi/openrouter/qwen/qwen4-35b-a3b, 2026-12-10, independent review: prose rewrite, data residency/infrastructure/access fixes, expanded verified citations]]
> Revised from the untouched Pass 2 baseline at `process/setup-2026-12-08-shocks-exploratory/pass2-portable/safety-community/memo.md`, section "Shock 1"; that file is unchanged.

## Shock 1: Intelligence gets repriced

**Chosen: 1b (tiny specialist models become trusted) and 1c (generation nearly free, checking costly). Skipped: 1a (tokens get severely dearer)** — the card's control concerns bear on what "trusted" means and who funds checking, not on price level.

### 1b — Trusted specialist models

Supervised lawyers delegate bounded judgment tasks to narrow decision models — Jev, per R3 (verified as a link check; size and accuracy figures are not in that source). A confidence gate plus lawyer sampling checks output, and loss allocation is undetermined: World B assumes outsiders can price measured work, but here the measuring instrument itself is unmeasured. The chain runs from vendors shipping narrow models, to firms needing an operational meaning of "trusted", to the candidates diverging — audited accuracy, insurer acceptance, court acceptance, or habit — to the point where, absent an audit standard, the gate becomes a rubber stamp, an error passes a gate never tested for that failure mode, the signing lawyer retains the duty, and vendor warranty coverage is not established (R6, the Crosby blog behind the $5M Testudo coverage claim, is unverified in the receipt; scope, exclusions, limits and paid claims are not established). Where the map is wrong: cheapness can be inherited from a gate whose error profile is unknown — checking cost is displaced, not removed. Juniors: gate-audit work could become an apprenticeship in judging the judge, or remove juniors from the task entirely. Signpost by 2030: an insurer publishes underwriting criteria requiring model audits for legal gates. Wrong-me test: adoption outruns any audit regime and "trusted" settles on habit or court acceptance alone. Objection: narrow models are cheap and testable per task, and demanding audits before use entrenches incumbents, which the card rejects. Answer: the card rejects entrenchment, not verification — a public per-task audit standard constrains every vendor equally; what it targets is audits used as a purchase barrier.
[[/edit]]

### 1c — Generation nearly free, checking costly

Both sides produce filings, demand letters and discovery in machine-made volume, and lawyers check the other side's work; loss stays with the parties, with checking and rework absorbing much of the saving (a World C direction). The chain: generation cost collapses; volume explodes; checking becomes the bottleneck; firms ration review by materiality; low-stakes documents are sampled or unchecked; errors propagate unseen; courts and agencies adopt automated triage; and the triage tool becomes an undesigned control point whose error handling becomes new procedure. Press coverage of AI errors persisting in court filings (N6) is verified as a link only and is cited here as evidence that the failure mode is discussed, not as a finding. Where the map is wrong: its axes assume symmetric tooling; 1c is asymmetric — cheap checking against cheap volume shifts the burden onto whichever side can least afford review. Juniors: adversarial checking is the old apprenticeship in new clothing, and automated triage could remove juniors from the checking loop. Signpost by 2030: a court or agency announces automated document triage with published error-handling rules. Wrong-me test: triage stays internal and invisible, or courts reject machine triage. Objection: volume shocks settle — discovery once exploded and stabilized, so the triage strain may be transient. Answer: the control question precedes the volume question; requiring published, reviewable triage rules costs nothing while the error handling is unknown, and the objection addresses timing, not the need for a correction pathway.
[[/edit]]

[[edit: pi/openrouter/qwen/qwen4-35b-a3b, 2026-12-10, independent review: prose rewrite, data residency/infrastructure/access fixes, expanded verified citations]]
> Revised from the untouched Pass 2 baseline, section "Shock 2: The money and the buyers move".

## Shock 2: The money and the buyers move

**Both branches addressed; none skipped.**

### 2a — Shared vendor failure reprices risk

Many firms run the same few vendor models, and insurers begin writing verification standards into pricing. Loss lands first on firms — deductibles, malpractice — and is then contested between vendor indemnity and insurer exclusions. The chain: a silent vendor update or shared flaw produces the same error across many matters at once; firms cannot detect model changes independently; insurers reprice or exclude AI losses; the insurer becomes de facto regulator (sub-question 2), enforceable through price but set by underwriting incentives rather than public rulemaking; vendors face pressure to supply change logs and evaluation access; and firms with audit rights fare better. Commentary on insurers' own audit, access and cyber exposure (N5) and on underwriters becoming AI's regulators (N3) is verified as a link only; both are cited as the direction of trade discussion, not as findings. Where the map is wrong: World A predicts ordinary-risk treatment, but correlated failure can flip insurers to exclusion or standard-setting — the map underweights common-mode failure as a loss-allocation event. Juniors: demand arises for people who can audit vendor output across matters, or firms cut junior review budgets first, since review is the cheapest line to cut. Signpost by 2030: a major malpractice insurer publishes AI verification standards as a pricing condition. Wrong-me test: AI losses stay pooled as ordinary risk with no AI-specific standard. Objection: insurer standards are opaque and profit-driven, possibly a worse regulator than a bar rule. Answer: conceded in direction, refused in conclusion — a bar rule has published reasoning and appeal, while an underwriting standard may have none; so the card's independently-reviewable-incidents requirement applies to insurers too.
[[/edit]]

### 2b — Clients bypass the billable hour

In-house teams draft and research with AI, and outside counsel sells a sign-off. The signing lawyer checks work they did not produce, with data the client controls, and loss stays with the client: the sign-off fee is small while failure cost stays inside the client's matter. The chain: corporate departments refuse hourly billing for AI-assisted work; they buy fixed-fee sign-off; counsel's margin depends on signing speed; the incentive to thin verification grows; sign-off risks rubber-stamping (sub-question 3); the duty still attaches, but the lawyer's access to provenance is thinner; and accountability diffuses between client and lawyer. Where the map is wrong: 2b is a third case — loss and checking information both stay with the client, which neither map axis captures. For large clients this breaks the inertia rival; for smaller clients with no in-house team it confirms it. Juniors: the sign-off market needs few juniors, and in-house AI operations or client-side verification staffing becomes the training ground. Signpost by 2030: a large client announces a fixed-fee-only panel for AI-assisted work. Wrong-me test: hourly billing survives because clients demand provenance transparency a sign-off cannot supply. Objection: sign-off is real work and clients may contract freely; "rubber-stamping" presumes the conclusion. Answer: the presumption is conditional — if the sign-offer cannot see provenance, thinning is the incentive, not a character flaw, and a provenance requirement works whether or not a good-faith signer exists.
[[/edit]]

[[edit: pi/openrouter/qwen/qwen4-35b-a3b, 2026-12-10, independent review: prose rewrite, data residency/infrastructure/access fixes, expanded verified citations]]
> Revised from the untouched Pass 2 baseline, section "Shock 3: The rule-makers move".

## Shock 3: The rule-makers move

**Chosen: 3a (certified verification) and 3c (AI-native firms). Skipped: 3b (privilege ruling)** — a market-segmentation and data-control question, less central to the card's correction-pathway concern. Privilege rulings on third-party AI: not established on the evidence sheet.

### 3a — Certified verification (a Rule 11 for AI)

Lawyers still do the work; a certification industry emerges. If certification is a purchased service, loss stays with the parties plus the certifier's E&O; if the certifier is court-regulated with capital or insurance requirements, part of the loss externalizes. The chain: courts adopt a certification requirement; firms buy certification; certification bodies gain gatekeeping power; the certifier becomes either an unchecked authority — who checks the checker? — or a liability-shield ritual, since its incentive is volume and renewal; and the lawyer's fixed duty is crowded out by the certificate. On sub-question 1: certification can create a new third party, but it bears loss only if regulation requires capital or insurance; otherwise it bears reputation. Where the map is wrong: its World B axis assumes third parties pay, and a certifier may pay nothing financial. Juniors: a certification credential could train juniors to certify rather than to judge; or the certified-checker role absorbs junior review work. Signpost by 2030: a state rule or bar amendment naming a verification duty for AI-assisted filings. Wrong-me test: certification emerges as private market habit without rule change — then the "certified checker" is just a vendor. Objection: certification is a compliance tax that entrenches big firms, which the card's red line rejects. Answer: that is why the card supports capability evaluations, not ritual credentials — the distinction is whether certification tests the work or charges for the paper, and rules should publish test criteria and audit the auditors.
[[/edit]]

### 3c — AI-native firms allowed

AI-native firms exist today — Crosby, per R2 (verified as a link check), operating with lawyers under current rules — and the shock is a further rule change: a Model Rule 5.4 amendment or a state sandbox. Arizona and Utah precedents: not established on the sheet. Checking is internal evaluation plus insured agents; the $5 million Testudo coverage claim (R6, the company's own blog; unverified in the receipt) has scope, exclusions, limits and paid claims not established, and independent trade coverage of the same arrangement (N1, N2) is verified as a link only, not as confirmation of the figure. Loss location is decided by rule design: firm capital, warranty, insurer, or client. The chain: a rule change permits new ownership or structures; the AI-native tier scales; the traditional tier faces premium repositioning — human judgment as product — or margin compression; a sandbox with insurance or capital requirements externalizes part of the loss (a World-B-like payer), while a bare ownership change does not; and client protection depends on enforceability against a thinly capitalized AI entity. Where the map is wrong: it treats loss location as exogenous, and 3c shows rule-makers choose it. Juniors: AI-native firms hire fewer juniors for ladder work; evaluator or audit roles may appear; and a premium traditional tier could recreate a judgment apprenticeship for those who can afford it. Signpost by 2030: a state adopts a Model Rule 5.4 change or an AI-native sandbox. Wrong-me test: the tier grows under current rules with no rule change. Objection: insurance and capital requirements are what regulated industries always carry, and singling out AI-native firms prejudices against a new entrant. Answer: agreed on symmetry, disagreed on omission — the card requires demonstrable loss allocation before autonomy scales, for any structure; if AI-native firms pass the same tests, they should.
[[/edit]]

[[edit: pi/openrouter/qwen/qwen4-35b-a3b, 2026-12-10, independent review: prose rewrite, data residency/infrastructure/access fixes, expanded verified citations]]
> Revised from the untouched Pass 2 baseline, section "Stress question".

## Stress question — if the duty did not stay with licensed lawyers

(Asked once.) Every safeguard above presumes a duty-bearer who can be disciplined, supervise and halt. Remove that bearer and correction pathways must be built into architecture — permission scoping, revocation, logged evaluation — and into payer contracts, because no professional remains answerable after the fact. The card's ordering, demonstrable control before capability, becomes the sole organizing principle, and loss allocation becomes purely contractual. ABA Formal Opinion 512 currently anchors the duty to competence, supervision and independent review; the anchor is carried here through R4 (LawSites, verified as link/title only per the Pass 2.5 review — its content beyond the title was not read) while the official page R5 is unverified, so if that anchor moves, it must be rebuilt at system level and the move must not be reported as sourced to a verified opinion text.
[[/edit]]

[[edit: pi/openrouter/qwen/qwen4-35b-a3b, 2026-12-10, independent review: prose rewrite, data residency/infrastructure/access fixes, expanded verified citations]]
> Revised from the untouched Pass 2 baseline, sections "What changed" and "Methods"; the metadata corrections described here fix the Pass 2.5 flags on this memo.

## What changed in this edit

1. **Prose rewrite.** The Pass 2 memo's labelled fragments ("Work/check/loss:", "Chain:", "Where the map is wrong:") are rewritten as cohesive argumentative prose; every substantive element is kept: two argued branches per shock plus the skipped branch with its stated reason, causal chains with named actors and incentives, the map challenge, junior effects, a 2030 signpost with an explicit wrong-me test, and an objection-and-answer pair per branch. The stress question is asked once, unchanged in substance.
2. **Metadata correction (Pass 2.5 flag).** Pass 2's "What changed" item 3 claimed Pass 1 cited the JLA DOI in body text without a resolver mark. That was inaccurate: Pass 1 carried the DOI only in its Citations table. The corrected statement is recorded here.
3. **R4 scope made explicit.** R4 (LawSites, secondary confirmation of ABA Formal Opinion 512) verifies link/title only; the memo now says so wherever the E1 duty anchor is used, and the official ABA page (R5) is carried as unverified.
4. **E3 status upgraded from packet convention to receipt mark.** Pass 2 labelled the $5M Testudo coverage claim unverified as a conservative packet mark because E3 was absent from the Pass 2 receipt; the edited receipt carries the same source as R6, verified as an unverified reference, so the mark is now receipt-bound. Scope, exclusions, limits and paid claims remain not established.
5. **Expanded verified citations.** The edited receipt adds link-checked secondary references N1–N10 (all `verified` as link checks; content beyond titles not read) and N11 (`unverified`), cited below with their exact receipt marks.
6. **SOP Rule 3 held.** No voting, no ranking, no likelihood or probability estimates.
[[/edit]]

[[edit: pi/openrouter/qwen/qwen4-35b-a3b, 2026-12-10, independent review: prose rewrite, data residency/infrastructure/access fixes, expanded verified citations]]
> Status marks below copied verbatim from `edited/safety-community/receipt.json`.

## Citations

| Ref | Source | Link | Status (per edited receipt.json) |
|---|---|---|---|
| R1 | Dahl, Magesh, Suzgun & Ho, "Large Legal Fictions", Journal of Legal Analysis 16(1) (2024) — packet E2 | https://doi.org/10.1093/jla/laae003 | verified |
| R2 | TechCrunch, Sequoia-backed Crosby launch (17 June 2025) — packet E8; link check only | https://techcrunch.com/2025/06/17/sequoia-backed-crosby-launches-a-new-kind-of-ai-powered-law-firm | verified |
| R3 | Thoughtworks, Jev decision models (2026) — packet E7; link check only; size/accuracy figures not in source | https://www.thoughtworks.com/insights/blog/generative-ai/jev-decision-models-what-need-know-why | verified |
| R4 | LawSites, secondary confirmation of ABA Formal Opinion 512 (2024) — packet E1; link/title verified only | https://www.lawsitesblog.com/2024/07/in-first-ethics-ruling-on-gen-ai-aba-says-lawyers-must-have-reasonable-understanding-of-the-technology-but-need-not-become-experts.html | verified |
| R5 | ABA Formal Opinion 512, official ABA page (2024) — packet E1; bot challenge at check time | https://www.americanbar.org/groups/professional_responsibility/resources/ethics/faq/formal_opinions/formal-opinion-512/ | unverified |
| R6 | Crosby blog post, "Building safer lawyer agents" (2026) — packet E3; the $5M Testudo coverage is the company's own claim; no locator in packet | none in receipt | unverified |
| R7 | NALP press release on 2025 law-student recruiting (26 January 2026) — packet E4; no locator in packet | none in receipt | unverified |
| R8 | Thomson Reuters Institute, Law Firm Financial Index Q3 2026 — packet E6; no locator in packet | none in receipt | unverified |
| N1 | Reinsurance News, Testudo provides AI agent insurance to Crosby (2026); link check only | https://www.reinsurancene.ws/testudo-provides-ai-agent-insurance-to-ai-native-law-firm-crosby/ | verified |
| N2 | Insurance Business Magazine, Lloyd's-backed cover for AI agents (2026); link check only | https://www.insurancebusinessmag.com/uk/news/breaking-news/law-firm-gets-lloydsbacked-cover-for-ai-agents-that-work-independently-599951.aspx | verified |
| N3 | Rich Tehrani (TMCnet), "An AI law firm insured its agents. Underwriters may become AI's real regulators" (2026); link check only | https://blog.tmcnet.com/rich-tehrani/ai/an-ai-law-firm-insured-its-agents-underwriters-may-become-ais-real-regulators.html | verified |
| N4 | EDRM via JD Supra, "Malpractice Insurance for AI Errors?" (2026); link check only | https://www.jdsupra.com/legalnews/malpractice-insurance-for-ai-errors-3517803/ | verified |
| N5 | DIG-IN, "Insurers using AI agents face audit, access, cyber concerns" (2026); link check only | https://www.dig-in.com/news/insurers-using-ai-agents-face-audit-access-cyber-concerns | verified |
| N6 | The Daily Record (Maryland), "It's no hallucination: AI-generated errors persist in court filings" (2026); link check only | https://thedailyrecord.com/2026-11-09/its-no-hallucination-ai-generated-errors-persist-in-court-filings/ | verified |
| N7 | JD Journal, NALP summer-associate offers report (2026); secondary account of recruiting data; link check only | https://www.jdjournal.com/2026-12-05/nalp-summer-associate-offers-rise-41-percent/ | verified |
| N8 | JD Journal, Q3 2026 legal market report (2026); secondary account of the Thomson Reuters Law Firm Financial Index; link check only | https://www.jdjournal.com/2026-11-30/q3-2026-law-firm-demand-rising-expenses/ | verified |
| N9 | Cimplifi via JD Supra, "Stepping Up to the Plate: Lawyer Duties in the Age of Generative AI" (2024); secondary account of ABA Op. 512; link check only | https://www.jdsupra.com/legalnews/stepping-up-to-the-plate-lawyer-duties-1693734/ | verified |
| N10 | TechTimes, Harvey closes $550M funding round with firm-controlled document model (2026); link check only | https://www.techtimes.com/articles/327111/20260909/harvey-closes-550m-legal-ai-model-that-keeps-client-documents-firm-control.htm | verified |
| N11 | Brynjolfsson, Li & Raymond, "Generative AI at Work", Quarterly Journal of Economics (2025); resolver did not confirm | https://doi.org/10.1093/qje/qjae044 | unverified |

Not established (no receipt rows or no links): E3 policy scope/exclusions/limits/paid claims; E5 (NALP laterals) carries no row here; Arizona and Utah reforms; privilege rulings on third-party AI; the inertia rival; Jev size and accuracy figures.
[[/edit]]

[[edit: pi/openrouter/qwen/qwen4-35b-a3b, 2026-12-10, independent review: prose rewrite, data residency/infrastructure/access fixes, expanded verified citations]]
> Revised from the untouched Pass 2 baseline, section "Methods"; the protocol line and receipt hash are updated to the edited receipt.

## Methods

followed the ARS deep-research protocol (quick mode) at 140a4d6 via ars_portable; receipt sha256 4bff4225f45f3e5ea20adc4719213e59d336cca12deef2aabbe9e1c456f99add

This is an independent-review edit of the Pass 2 memo (baseline: `pass2-portable/safety-community/memo.md`, unmodified), performed by `pi/openrouter/qwen/qwen4-35b-a3b` as Batch 3 reviewer on 2026-12-10. The Pass 2 protocol line and receipt hash are replaced by the edited receipt (`edited/safety-community/receipt.json`, checked 2026-12-10T06:46:51Z; resolvers answered: arxiv, crossref, openalex, semantic-scholar). Citation verification was executed with `python -m scripts.ars_portable verify`; this edit re-read the memo and every figure against that receipt rather than performing new network resolution, because the Claude Code agents, hooks and tools named in the skill are not available in this environment — where they are mentioned, the same step was done and is stated here. The N-references are link/resolver checks only: a receipt proves which lookups ran and what each resolver answered, not that a claim is right, and no content beyond the recorded titles is relied on. R4 is used as link/title verification of a secondary account, never as the opinion text; R5 remains unverified. Assumptions: each shock assumed to happen; duty fixed with licensed lawyers except for the single stress question; ROB-DT-P001 framework attribution only. Gaps: as listed under Citations. Peer outputs seen: none beyond the cross-persona synthesis and this batch's baselines read for the review; no destination writes; no edit to receipt.json; isolation is self-reported, not enforced. Deviation carried forward from Pass 2: the memo runs over the ~1,500-word target because six branches each carry the required objection-and-answer; prose was kept as tight as the required elements allow rather than dropping them.
[[/edit]]
