# Humanists perspective — further input, branch 3b: a privilege ruling (card v0.1, ARS quick-mode evidence)

Design note: the commitments below are the card's designed positions, not real-person endorsements. Packet items carry evidence IDs; anything absent from the packet is marked "not established." Assume the ruling happens; I do not say whether it will. The professional duty stays with licensed lawyers. No likelihood, probability or ranking language is used.

## Work, checking, loss

The work stays with supervised lawyers; checking is unchanged; monetary loss stays with the parties — firm, malpractice cover, or client. But 3b introduces a loss the map has no axis for: the protection itself. Waiver falls on clients and matters, and no indemnity restores confidentiality. E1 (ABA Formal Opinion 512, 29 July 2024) shows professional guidance tying AI use to existing duties, including competence and independent review: lawyers should not rely on AI output "without an appropriate degree of independent verification or review of its output"; it is marked verified in this round's receipt, and that mark means a reachable copy, not that the opinion addresses privilege.

## Causal chain

Ruling → firms choose between waiver and infrastructure → large firms fund private or local deployments (whether firm capital or client fees bear the transition cost is not established) → small firms and solos cannot → they either use third-party AI with waived privilege or forgo assistance → tooling capability splits along firm resources, and vendors pivot to private-deployment products. The card's distinction applies: assistance that keeps confidential work inside trusted relationships preserves the relational and cognitive work in which judgment forms; substitution that forces waiver or abandonment prices confidentiality out for small clients first — the access objection the card concedes, now with money attached.

## Where the map is wrong

The map routes third parties only through warranties and insurance (World B). 3b's loss bypasses both payers. The private-model split is a capability-and-access axis, not a checking-cost or loss-allocation axis, so the map cannot place it.

## Juniors

Training diverges: juniors at firms funding private deployments learn assisted practice under confidentiality; elsewhere they learn waiver-prone use or no use. E4 shows that total offer volume for summer 2026 2L programs, from the 2025 recruiting cycle, was "essentially flat, increasing by just 0.4%," and that the average number of 2L summer associates per office was eight in 2025, down from nine in 2024; E5 reports law-firm lateral hiring up 16.4% in 2025 across 305 reporting offices (our inference: lateral hires are lawyers already in practice, so they do not by themselves add entrants); neither source mentions an AI cause (both marked verified in this round's receipt, meaning reachable). Which track better forms judgment is not established.

## Rules bearing on this branch

Through the resolver route I found E1 (ABA Formal Opinion 512; verified) connecting generative-AI use to competence and independent review; the opinion also addresses confidentiality under Model Rule 1.6, but it does not discuss privilege waiver or work product (it uses "privileged" only in an e-discovery example). I also found one narrower court ruling, United States v. Heppner (S.D.N.Y., 17 Feb 2026; R1; verified): the court held that a represented defendant's own exchanges with a public AI platform, which counsel had not directed, were protected by neither attorney-client privilege nor work product. It is not a ruling on lawyer-directed vendor processing, which is the situation this branch assumes. Other privilege or work-product rules addressing third-party AI processing: not established. Other vendor-processing case law and Arizona/Utah reforms: not established on the evidence sheet.

## Signpost and falsifier

Signpost: by 2030, a further reported privilege or work-product decision, beyond Heppner (R1), addressing lawyer-directed use of third-party AI vendors, or bar guidance on confidentiality in AI use. I am wrong if courts treat vendor processing as ordinary agency disclosure without waiver and the tooling tiers do not split.

## What changes from my earlier memos

My pass 1 and pass 2 memos skipped 3b ("Skipped: **3b** (privilege ruling)"); my supplement is the only earlier memo on it. The supplement said the new loss is "the protection itself. Waiver falls on clients and matters," that "tooling capability splits along firm resources," and that for juniors "training diverges... Which forms better judgment is not established." I add here, as our inference rather than a sourced finding: because the duty stays with licensed lawyers, the sharpest humanist risk is duplicated conditions of practice — juniors at firms that cannot fund private deployments lose both protected tooling and the assisted-review reps that form judgment, so retained judgment becomes a function of employer wealth. Stated plainly, this extends the supplement's capability-split and training-divergence points into a training-equivalence claim; the Juniors section above still treats which track better forms judgment as not established.

## Citations

| Source (evidence ID) | Link | Verdict |
|---|---|---|
| ABA Formal Opinion 512 (E1) | https://www.lawnext.com/wp-content/uploads/2024/07/aba-formal-opinion-512.pdf | verified |
| Dahl, Magesh, Suzgun & Ho, 'Large Legal Fictions' (E2) | https://doi.org/10.1093/jla/laae003 | verified |
| NALP recruiting release, 26 Jan 2026 (E4) | https://www.nalp.org/uploads/PressReleases/NALP2026PerspectivesLawStudentRec_1.26.26.pdf | verified |
| NALP lateral hiring research, May 2026 (E5) | https://www.nalp.org/0526research | verified |
| United States v. Heppner, S.D.N.Y., 17 Feb 2026 (R1) | https://www.akingump.com/a/web/ssTGsd5NHbtZ1onzXQMTye/1_25-cr-503-27-memorandum.pdf | verified |

## Methods

Followed the ARS deep-research protocol (quick mode) at 140a4d6 via ars_portable; receipt sha256 c107f7bb0a5a580b18b90a9d165a2f7a2ed73ea6e1b45f5279bdfed2473d0cd9 (receipt-v1.json). Resolver steps: `python3 -m scripts.ars_portable verify` ran on refs-v1.json before any argument; resolvers answered: arxiv, crossref, openalex (semantic-scholar rate-limited, HTTP 429). E2 verified via crossref and openalex; E1, E4, E5 and R1 had no resolver match and are marked verified on a live link only (HTTP 200), which means reachable, not that the source says what the memo says; the editor read each and compared (see sourcing-note.md). The check-memo gate result is saved in gate-v1.txt in this folder. Round: scenario-3b-persona-input, further-input round; card humanists-C v0.1 (proposed, not adopted); frozen evidence sheet as supplied (E1–E8), ROB-DT-P001 framework attribution only. Assumptions: the ruling happens; duty stays with licensed lawyers; the map's worlds are analytic, not predictive. Gaps: no packet source on vendor-processing case law or local-model risk allocation; card influences (Chiang, Turkle, Lee/Sarkar, Bastani, Brynjolfsson/Li/Raymond) are designed commitments of the card: not read or checked in this round, not cited by name in the body, and given no links. Disclosure: this is a post-hoc further-input round on branch 3b, written after the original run at the coordinator's request; I saw no other perspective's output. Isolation was not enforced by tooling. Deviations: none. Sourcing and claim audit by a Claude Sonnet editor, 10 Dec 2026, on Michael's instruction; persona argument unchanged; see sourcing-note.md.
