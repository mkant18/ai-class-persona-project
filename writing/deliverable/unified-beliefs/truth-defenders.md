# Truth Defenders — Unified Beliefs (Working Synthesis Artifact)

**Persona:** `persona-truth-defenders-v0.1` — the Evidence Commons and Due Process Advocate composite. Designed positions of a lens, not endorsed views; the persona is not adopted or interviewed. Card cutoff: 2026-10-14.

**Generations used (four):** **P1** — blind pass (`pass1-truth-defenders-100turns/round1/truth-defenders.md`), run against a 100-turn limit, a **disclosed deviation**. **P2** — self-revision (`pass2-portable-truth-defenders/truth-defenders/memo.md`), relying on the coordinator-supplied ars_portable receipt rather than fresh resolver runs. **SUPP** — coverage supplement (`supplement/truth-defenders/memo.md`), post-hoc, at the coordinator's request, covering branches the perspective originally skipped (1a, 3c); its post-hoc status is disclosed in the memo itself. **edited** — Batch 3 independent-review prose rewrite (`edited/truth-defenders/memo.md`, 2026-12-10), with link-checked references N1–N9.

**Model/route note:** Qwen 4 35B A3B throughout; P1 local; P2 and SUPP via OpenRouter route B; edited as `pi/openrouter/qwen/qwen4-35b-a3b`, Batch 3 reviewer.

**Shared recorded deviation (all generations):** the frozen ARS claim packet (P001/P002/A001–A003) was not supplied; the evidence sheet E1–E8 was used instead. Recorded in P1, unchanged since.

**Status:** a working synthesis for Michael, in the persona's voice — never a verbatim persona quote. No likelihood, probability or ranking language; no counting or comparison across personas. Divergences are shown with provenance.

## Standing commitments (identical in all four generations)

This lens defends the ability to establish and contest facts where fabrication is cheap and denial plausible. Traceable provenance, corroboration and challenge routes support warranted judgment without a single truth authority (C103); expression, privacy and due-process limits constrain evidence infrastructure (C101–C102); blanket synthetic-media bans and detector-only verdicts are rejected — origin is one signal among many, never a verdict (C105).

The stress question (asked once, per the packet) received the same answer in P1, P2 and edited: if duty no longer stayed with licensed lawyers, checking and contesting would become the load-bearing institutions themselves; whoever operates the evidence infrastructure becomes the de facto arbiter of fact; the failure mode is a truth bureaucracy — certification without contestation; infrastructure must preserve challenge routes. The supplement did not revisit it.

---

## Branch 1a — Tokens get severely dearer

**Unified position.** When frontier prices rise sharply, the scarce resource becomes affordable checking. Well-funded firms keep AI-assisted drafting and pay for tooling; smaller actors substitute cheaper local models, whose supervising lawyers still owe the E1 duty of independent review (**unverified**). Loss stays with the parties — firm, ordinary cover, or client — because a price shock moves no liability to a new third party. Chain: vendors raise frontier prices → high-volume, thin-margin AI uses stop paying → routine drafting returns to people while scale-seeking firms shift to self-hosted models → local-model error risk lands on the supervising lawyer and firm, with no vendor warranty behind it → firms that can afford frontier access also afford verification tooling; small firms and individual clients cannot → the ability to establish and contest facts concentrates in the well-resourced. Dearness also raises the cost of the evidence infrastructure itself. Verification demand does not fall with token prices: tested models produced legal hallucinations on U.S. case-law questions, so the need to verify depends on task and jurisdiction regardless of price (E2, **verified**, https://doi.org/10.1093/jla/laae003). Cheap fabrication and plausible denial weaken evidentiary trust (C103); a dearer evidence environment widens that gap.

**Signpost by 2030:** a bar body or major vendor publishes accuracy-testing standards for cheaper local models used in legal work. **Falsifier:** substitution runs with no published test record and loss settles quietly on small clients.

**Juniors:** E4 reports 2026 offer totals nearly unchanged with no AI cause shown (**unverified**); any AI-driven hiring effect is **not established**. If cheap AI drafting retreats, juniors may train more in primary verification — marked in the supplement as *inference, not sourced*.

**Provenance:** [SUPP]. **Moves:** the original passes *skipped* 1a — the P2 baseline gave **no stated reason beyond the label**; any reason in later records is **reviewer-supplied** (edited's card-grounded rationale — this card's mechanisms bear on what can be established and challenged after the price has moved — is marked as supplied by the review, a fit judgment, not a claim that price shocks are unimportant). The supplement then argued the branch on its merits.

## Branch 1b — Tiny specialist models become trusted

**Unified position.** Narrow decision models — Jev (TypesafeAI, September 2026, per the sheet outline; E7, **verified** as a link check, with size and accuracy figures not in that source) — act as confidence gates; lawyers supervise and sign; loss stays with lawyer and firm unless a vendor warrants. Crosby reports $5M coverage from Testudo (E3, **unverified** — the company's own claim; scope, exclusions, limits and paid claims **not established**). Chain: task accuracy becomes measurable → insurers and vendors price specific tasks → "trusted" fragments into audited accuracy, insurer acceptance, court acceptance, or mere habit → a cheap gate passes a frontier-model error → responsibility fragments: the gate vendor says it only scored, the lawyer says the gate was trusted, the insurer says an exclusion applies → with no independent test record nobody can establish what happened. An evidence-infrastructure failure precedes a liability failure. The map errs by assuming measurable tasks make checking cheap: a gate's confidence score is not verification — it is one signal, and treating it as a verdict creates false confidence (the card's own concession). Added in P2: vendor-scored confidence as a gate is habit-trust; when the gate passes an error no party can reconstruct what happened, and loss lands on the parties with no recourse. An uncontestable signal is worse than a slower contestable one.

**Signpost by 2030:** an insurer or court publishes task-level accuracy audit standards for decision models. **Falsifier:** gates are accepted by habit alone, with no published test record.

**Juniors:** fewer first-pass review tasks; risk that juniors inherit gate calibration without ever doing primary verification.

**Provenance:** [P1/P2/edited]. **Moves:** E7 went from **unverified** in P1 (no resolver hit) to **verified** in P2/SUPP/edited on the receipt (link answered 200) — a correction, not a drift. P2 added the objection-and-answer and replaced P1's "Wrong if:" with an explicit "Falsifier:"; edited tightened E7's wording, marks unchanged.

## Branch 1c — Generation nearly free, checking stays costly

**Unified position.** Both sides machine-generate filings, demand letters and discovery; checking stays the scarce human task; loss stays with the parties, owned by the supervising lawyer (duty anchor E1, ABA Formal Opinion 512, **unverified** in the receipt). Chain: vendors price generation near zero → volume explodes on both sides → courts and agencies face asymmetric machine-made output → triage capacity gates which facts enter the record → denial is also cheap, so record trust decays even without believers (the card's core mechanism) → provenance and corroboration infrastructure becomes the contested commons. The map errs by treating checking cost as technical: the binding constraint is contestability — who can afford to challenge the other side's machine-made work. Small clients with no in-house team cannot fund counter-checks, and loss shifts to them quietly. Added in P2: unchecked volume multiplies unverified claims; speed without contestation moves error downstream to the parties who bear the loss. Edited adds N6 (AI errors persisting in court filings) and N8/N9 (testing of detection tools) as **verified-as-links-only**, cited solely as evidence that the failure modes are publicly discussed — content not read.

**Signpost by 2030:** a court or agency adopts automated triage with published verification standards or provenance labeling. **Falsifier:** triage runs detector-only verdicts with no challenge route.

**Juniors:** first-pass research automates; juniors learn checking rather than producing, thinning the fact-finding apprenticeship. Recruiting data (E4, **unverified**; about four in five offers via employer-sponsored recruiting — restated from P1/P2's "~80%" — with 2026 totals nearly unchanged) shows no AI cause — **not established**.

**Provenance:** [P1/P2/edited]. **Moves:** E4 wording restated in edited (same unverified figure); P2 added the objection-and-answer; edited added link-only citations and framed the data-residency/access point as a claim in its own right.

## Branch 2a — Shared vendor failure reprices risk

**Unified position.** Many firms run the same few vendor models; one silent update or shared flaw produces correlated errors across many matters at once; checking happens inside firms; loss lands on the parties first, then moves toward insurers via exclusions. Chain: correlated failure surfaces → firms cannot tell from their own records which outputs were affected, because vendor updates are not logged in contestable form → insurers respond with AI exclusions or price verification standards → the insurer becomes the de facto regulator → standards set by an underwriter's loss experience, not public reason, track correlated claims rather than evidence quality, with no party able to contest them. The map errs by treating insurer regulation as neutral: an uncontestable standard is worse than a bar rule, because a bar rule at least has an appeal route. Held since P2: the card does not reject insurer standards — competence at pricing correlated loss is not competence at defining contestable evidence; insurer standards are accepted only with a challenge route, appealable by a losing party.

**Signpost by 2030:** published AI exclusions in malpractice policies, or a vendor-changelog standard. **Falsifier:** an independent non-insurer body sets verification standards that firms actually follow.

**Juniors:** demand rises for auditors of vendor behavior; risk that juniors become exclusion-launderers, certifying around risk they cannot inspect.

**Provenance:** [P1/P2/edited]. **Moves:** substance stable; P2 added the insurer-regulator objection-and-answer; edited rewrote prose only.

## Branch 2b — Clients bypass the billable hour

**Unified position.** Corporate departments run AI-assisted work in-house and buy only a lawyer's sign-off; loss lands on the client, and on the lawyer wherever the E1 (**unverified**) duty of independent review is engaged. Chain: clients refuse hourly billing for AI work → outside counsel sells checking and judgment, not production → sign-off without access to the underlying verification becomes attestation → attestation nobody can audit is rubber-stamping → the inertia rival (billable hours defending the bottleneck) has no source on this sheet — **not established** → small clients with no in-house team can neither verify nor afford verification, so loss lands on the least-resourced party, the card's marginalized-witness concern. The map errs by framing the shift as financial; from this card it is epistemic — when the signer never sees the evidence, the record loses contestability even though the money moved cleanly. Added in P2: placement may be efficient, but an unauditable sign-off degrades the record for everyone — opponents, courts, future matters; loss allocation and record contestability are separate questions, and the card keeps both.


**Signpost by 2030:** large clients announce fixed-fee-only panels that require an audit trail of verification. **Falsifier:** panels buy sign-off with no evidence access and no reported failure.

**Juniors:** sign-off becomes the entry product; training in producing and verifying evidence compresses.

**Provenance:** [P1/P2/edited]. **Moves:** substance stable; P2 added the objection-and-answer separating allocation from contestability; edited rewrote prose. All three hold the inertia rival **not established**.

## Branch 3a — Courts require certified verification

**Unified position.** A certification industry forms around AI-assisted filings; the certifier is a new third party. Where certification carries a real warranty, part of the loss moves to it — the World B pattern; otherwise loss stays with the parties. Chain: courts need a cheap reliability signal → certifiers compete on throughput, not depth → certified output acquires the aura of signed authenticity → courts defer to certificates rather than facts → false confidence settles into technically certified content (the card's central objection) → the certifier becomes an unreviewed gatekeeper; the due-process questions are whether the losing party can contest the certification itself and whether certification forces disclosure that surveils speakers. The map errs by asking only whether certification moves loss: certification can suppress valid speech — satire, contextual interpretation (C105) — and perform unequally on those already disbelieved. Added in P2: certification with real, affordable appeal and independent testing is acceptable; one that shifts cost to the losing party or forces disclosure of its own reasoning reproduces 3b's surveillance problem inside 3a. Certification as verdict is rejected.

**Signpost by 2030:** a rule amendment naming a verification duty. **Falsifier:** certification is itself contestable in court and certifiers face independent testing.

**Juniors:** certification becomes a credential market; juniors may certify rather than verify, mistaking the stamp for the work.

**Provenance:** [P1/P2/edited]. **Moves:** substance stable; P2 added the affordability condition and the 3a↔3b linkage; edited rewrote prose.

## Branch 3b — A privilege ruling on third-party AI

**Unified position.** Status first, in every generation: **no privilege ruling on third-party AI is established on this sheet**; the branch is argued as the instructed hypothetical. Chain: waiver risk → firms push prompts and outputs onto private or local models they control → the verification record becomes privately held → opponents and courts cannot inspect what was used or why → contestability drops for everyone but the well-resourced → the market splits into private-model firms (who can prove their evidence chain) and everyone else (who cannot) — sub-question 2's split, read as an evidentiary split, not a vendor choice. The map errs by framing the split commercially; privilege protects candid fact-building, so waiving it for AI use makes the verification record discoverable, and the cure (private models) doubles as surveillance of how work is done. Sharpened in P2 and edited: the feared harm is an evidentiary caste system — the record becomes less contestable even if no one's model changes; the harm is epistemic, not commercial. Edited frames this as a data-residency and access claim in its own right and adds N1 (AI conversations becoming discoverable evidence), N2 (client-side AI use), N3 (privilege and confidentiality in enterprise LLM deployment) as **verified-as-links-only** — the discussion's existence is cited, not its content.

**Signpost by 2030:** a reported privilege decision on third-party AI. **Falsifier:** the decision preserves contestability — e.g., a verification log disclosable while model internals are not.

**Juniors:** pressure to work inside vetted private stacks; training in open, contestable verification thins.

**Provenance:** [P1/P2/edited]. **Moves:** P1 flagged the ruling not established, as instructed hypothetical; P2 added the objection-and-answer naming the evidentiary-caste fear; edited added the link-only N-references and explicit data-residency framing. No generation treated the ruling as real or pending.

## Branch 3c — AI-native firms are allowed (coverage supplement)

**Coverage-supplement notice:** 3c was skipped in both original passes and argued only via the post-hoc supplement, written at the coordinator's request. P1 skipped it because the Arizona/Utah precedents were not established on this sheet; P2's skip note adds that E8, **verified** (link check only), establishes only the June 2025 Crosby launch under current rules, not any rule change.

**Unified position.** Any further rule change — non-lawyer ownership or a state sandbox — is **not established** on this sheet, as are the Arizona and Utah precedents. If it happens: capital-backed firms do the work; checking happens inside the firm or by bought warranty; Crosby's own claim of $5M Testudo coverage (E3, **unverified**, company's own claim) shows vendors attempting to move loss to a payer — scope, exclusions, limits and paid claims **not established**. Chain: a rule change admits an AI-native tier → investors fund firms bundling generation and checking → warranties, if they pay, place part of the loss with insurers and vendors (the World B pattern) → but their verification records are trade secrets, so opponents and courts cannot inspect how facts were established → the losing party cannot contest the process, only the outcome → an evidentiary caste system forms between firms that can prove their chain and those that cannot. The map errs by asking only who pays: technically signed or certified output can buy false confidence (the card's central objection), and proprietary verification removes the appeal route that makes judgment contestable.

**Signpost by 2030:** a state adopts the ownership or sandbox change. **Falsifier (as worded in the supplement):** adoption pairs the tier with published contestability — audit trails and appeal routes; the supplement adds it is "confirmed if verification stays proprietary."

**Juniors:** E4 shows no AI cause in recruiting (**unverified**); effects of an AI-native tier on junior hiring are **not established**.

**Provenance:** [SUPP] for the branch itself; [P1/P2/edited] for the skip notes and E8 scoping. **Moves:** the branch exists in this record solely because of the supplement; nothing in the original passes contradicts it.

---

## Unreconciled conflicts and residual tensions

1. **E7/E8 verification status.** P1 reported both **unverified** from its own resolver attempts (no hits); P2, SUPP and edited report both **verified** from the ars_portable receipt (links answering 200). The materials explain the difference (resolver/index lookups versus live link answers) and the later receipts are adopted here, but the check types are not equivalent: a link answering 200 verifies reachability, not content. Kept visible, not silently harmonized.
2. **The 1a skip reason.** P2 gave none; edited supplied one, marked reviewer-supplied; the supplement then argued the branch. Both facts are kept: the skip was unreasoned at the time; the later rationale is review-originated.
3. **E4 wording** ("~80%" vs "about four in five offers") is the same **unverified** figure, no AI cause **not established** — wording movement, not conflict.
4. No substantive conflict was found: causal chains, signposts, falsifiers and junior effects agree across generations wherever they overlap; the stress question is identical in P1, P2 and edited.

*Merges only the four listed generations and the shared packet/evidence sheet; every verified/unverified/"not established" mark is copied from them.*
