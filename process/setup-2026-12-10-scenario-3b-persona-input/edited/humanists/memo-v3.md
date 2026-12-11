# Humanists perspective — further input, branch 3b: a privilege ruling (card v0.1, ARS quick-mode evidence)

Design note: the commitments below are the card's designed positions, not real-person endorsements. Assume the ruling happens; I do not say whether it will. The professional duty stays with licensed lawyers.

## (1) Map placement

Monetary loss stays with the parties, but 3b adds a loss the map has no axis for: the protection itself. Waiver falls on clients and matters. E1 (ABA Formal Opinion 512, 29 July 2024) ties AI use to existing duties, including competence and independent review ("without an appropriate degree of independent verification or review of its output"). Verified means a reachable copy.

## (2) Causal chain

Ruling → firms choose between waiver and infrastructure → large firms fund private or local deployments (whether firm capital or client fees bear the transition cost is not established) → small firms and solos cannot → they either use third-party AI with waived privilege or forgo assistance → tooling capability splits along firm resources.

## (3) Where the map is wrong

The map routes third parties only through warranties and insurance (World B); 3b's loss bypasses both payers. The private-model split is a capability-and-access axis, not a checking-cost or loss-allocation one.

## (4) Juniors

Training diverges. E4: total offer volume for summer 2026 2L programs (2025 recruiting cycle) was "essentially flat, increasing by just 0.4%," and average 2L summer associates per office was eight in 2025, down from nine in 2024. E5: law-firm lateral hiring up 16.4% in 2025 across 305 reporting offices (our inference: laterals already practice law, so they add no entrants by themselves). Neither source mentions an AI cause (both verified: reachable). Which track better forms judgment is not established.

## (5) Professional-responsibility and privilege rules via the resolver route

E1 (verified) addresses confidentiality under Model Rule 1.6 but not privilege waiver or work product (it uses "privileged" only in an e-discovery example). I found one narrower ruling, United States v. Heppner (S.D.N.Y., 17 Feb 2026; R1; verified): a represented defendant's own exchanges with a public AI platform, which counsel had not directed, were protected by neither attorney-client privilege nor work product. It does not reach lawyer-directed vendor processing, which this branch assumes. Other privilege or work-product rules on third-party AI processing, other vendor-processing case law, and Arizona/Utah reforms: not established on the evidence sheet.

## (6) Signpost by 2030, and what would show us wrong

By 2030, a reported privilege or work-product decision, beyond Heppner (R1), addressing lawyer-directed use of third-party AI vendors, or bar guidance on confidentiality in AI use. I am wrong if courts treat vendor processing as ordinary agency disclosure without waiver and the tooling tiers do not split.

## (7) Difference from our earlier memos

My pass 1 and 2 memos skipped 3b ("Skipped: **3b** (privilege ruling)"); only my supplement addressed it. It said the new loss is "the protection itself. Waiver falls on clients and matters," and that for juniors "training diverges... Which forms better judgment is not established." I add, as our inference, not a sourced finding, that the sharpest humanist risk is duplicated conditions of practice: juniors at firms that cannot fund private deployments lose protected tooling and the assisted-review reps that form judgment, so retained judgment becomes a function of employer wealth. This extends the supplement into a training-equivalence claim; part (4) still leaves which track better forms judgment not established.

## Citations

| Source (evidence ID) | Link | Verdict |
|---|---|---|
| ABA Formal Opinion 512 (E1) | https://www.lawnext.com/wp-content/uploads/2024/07/aba-formal-opinion-512.pdf | verified |
| Dahl et al., 'Large Legal Fictions' (E2) | https://doi.org/10.1093/jla/laae003 | verified |
| NALP recruiting release, 26 Jan 2026 (E4) | https://www.nalp.org/uploads/PressReleases/NALP2026PerspectivesLawStudentRec_1.26.26.pdf | verified |
| NALP lateral hiring research, May 2026 (E5) | https://www.nalp.org/0526research | verified |
| United States v. Heppner (R1) | https://www.akingump.com/a/web/ssTGsd5NHbtZ1onzXQMTye/1_25-cr-503-27-memorandum.pdf | verified |

## Methods

Followed the ARS deep-research protocol (quick mode) at 140a4d6 via ars_portable; receipt sha256 c107f7bb0a5a580b18b90a9d165a2f7a2ed73ea6e1b45f5279bdfed2473d0cd9 (receipt-v1.json). `python3 -m scripts.ars_portable verify` ran on refs-v1.json; resolvers answered: arxiv, crossref, openalex. E2 verified via crossref and openalex; E1, E4, E5 and R1 had no resolver match and are marked verified on a live link only (HTTP 200): reachable, not that the source says what the memo says; the editor read each (sourcing-note.md). Card humanists-C v0.1 (proposed, not adopted). Gaps: card influences (Chiang, Turkle, Lee/Sarkar, Bastani, Brynjolfsson/Li/Raymond) are designed commitments: not read or checked in this round, not cited, no links. Disclosure: post-hoc round, written after the original run at the coordinator's request; I saw no other output. Isolation was not enforced by tooling. Deviations: original run, see round README; editor passes (Michael's instruction, 10 Dec 2026): sourcing audit, structure/trim (Claude Sonnet editors); polish candidates (Claude Haiku editors; quiron, humanizer, unslop skills); merge (Claude Opus editor); persona argument unchanged.
