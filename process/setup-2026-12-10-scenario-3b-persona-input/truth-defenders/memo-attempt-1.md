# Truth Defenders — Scenario 3b Memo (round: scenario-3b-truth-defenders)

Assume the ruling happens: courts hold that using a third-party AI waives privilege or work-product protection. Its status is not established; this is the instructed hypothetical. Professional duty stays with licensed lawyers.

## 1. Work, checking, loss

Supervised lawyers and their teams still do and check the work. What moves is where the work runs: sensitive prompts and outputs shift off vendor APIs onto private or locally hosted models the firm or client controls, because anything touching a third party risks disclosure. Checking stays with the supervising lawyer, who still owes competence and independent review (E1, unverified). Loss stays with the parties — firm, ordinary cover, client; no third party takes a share. The new cost is deployment and custody infrastructure, absorbed by firms and passed to clients.

## 2. Causal chain

Waiver risk → general counsel and risk committees order AI off third-party APIs → firms buy or host local models; on-premises vendors sell compliance, not accuracy claims → the verification record (prompts, checks, sign-offs) sits inside the firm, invisible to opponents and courts → contestability drops for everyone but the well-resourced → the market splits into private-model firms that can prove their evidence chain and everyone else who cannot. Incentives: lawyers preserve privilege; firms shift infrastructure cost to clients; local vendors market safety rather than correctness. Who pays: firms first, then clients; small firms and individual clients pay per matter with no scale.

## 3. Where the map errs

The map frames the split (sub-question 2) commercially. This card reads it evidentially: privilege protects candid fact-building; waiving it for AI use makes the verification record discoverable, so the cure — private models — doubles as surveillance of how work is done. The map also implies moving to private models keeps verification workable; tested models produced legal hallucinations on U.S. case-law questions, so the need to verify depends on task and jurisdiction regardless of hosting (E2, verified, https://doi.org/10.1093/jla/laae003).

## 4. Juniors

Juniors face pressure to work inside vetted private stacks and learn custody rules more than open, contestable verification; training in establishing facts thins. The sheet's recruiting data show no AI cause — not established (E4, unverified).

## 5. Existing rules bearing on the branch

ABA Formal Opinion 512 ties generative-AI use to competence, confidentiality and independent-review duties — the responsibility frame that makes third-party disclosure a privilege question (E1, unverified). FRCP 26(b)(3) frames the work-product protection a waiver ruling would undercut (FRCP26, verified, https://www.law.cornell.edu/rules/frcp/rule_26). Privilege rulings on third-party AI: not established on the sheet; the resolver found no further indexed source, and a Model Rule 1.6 lookup returned no usable record.

## 6. Signpost and falsifier

One signpost by 2030: a reported privilege decision on third-party AI. What shows me wrong: a decision that preserves contestability — verification logs disclosable while model internals stay protected — splitting record from tool so the evidentiary split never hardens.

## 7. Difference from earlier memos

My earlier memos read the split as an evidentiary caste system. This memo adds: the remedy itself performs unequally. Private-model infrastructure is affordable only to the resourced, so even a privilege-preserving move accelerates the split the card fears; protection must reach smaller firms, not only guard large firms' records.

## Citations

Status marks copied from receipt.json (sha256 276ae463ec69fbd23a8a43ea9125890efa8659c4dd5b44155c8f2947fd1268bc):

| # | Source | Link | Status |
|---|---|---|---|
| E1 | ABA Formal Opinion 512, Generative AI Tools (29 July 2024) | none in sheet | unverified |
| E2 | Dahl, Magesh, Suzgun & Ho, "Large Legal Fictions," J. Legal Analysis 16(1) 2024 | https://doi.org/10.1093/jla/laae003 | verified |
| E4 | NALP press release on 2025 law-student recruiting (26 Jan 2026) | none in sheet | unverified |
| FRCP26 | Federal Rules of Civil Procedure Rule 26 (Cornell LII) | https://www.law.cornell.edu/rules/frcp/rule_26 | verified |

Not established (no receipt rows, no URLs): privilege rulings on third-party AI; the ruling's exact content; the ABA Model Rule 1.6 lookup (link returned 403, not cited).

## Methods

- Followed the ARS deep-research protocol (quick mode) at 140a4d6 via ars_portable; receipt sha256 276ae463ec69fbd23a8a43ea9125890efa8659c4dd5b44155c8f2947fd1268bc
- Resolver steps: ran `python3 -m scripts.ars_portable verify` on refs.json before drafting; resolvers answered: arxiv, crossref, openalex, semantic-scholar. E2 verified by indexing; FRCP26 by a live link answering 200; E1 and E4 unverified. Marks copied exactly from the receipt.
- Assumptions: the ruling happens (status not established); duty stays with licensed lawyers; the branch text is the coordinator's, not a source.
- Gaps: no sourced material on privilege rulings for third-party AI; Model Rule 1.6 unresolved; the ruling's content unknown.
- Disclosure: this is a post-hoc further-input round on branch 3b, written after the original run at the coordinator's request. I saw no other perspective's output; isolation is observed, not enforced. Card: Truth Defenders v0.1 (cutoff 2026-10-14). The separate ARS claim packet (P001/P002/A001–A003) was not supplied; the evidence sheet was used instead (deviation recorded, unchanged from earlier passes). Tools: reads of the frozen prompt, protocol bundle and my three earlier memos; ars_portable verify/check-memo; no browsing, no delegation, no writes outside my folder.
