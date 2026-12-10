# Independent Synthesis Note — Batch 3 (`power-critics`, `safety-community`, `truth-defenders`)

- **Date:** 2026-12-10
- **Reviewer:** Batch 3 independent review, `pi/openrouter/qwen/qwen4-35b-a3b`
- **Scope:** read-only assessment of `synthesis/cross-persona-synthesis-qwen4-35b-a3b.md` from Batch 3's three cards, plus the prose edits written to `edited/<persona>/memo.md` (Pass 2 baselines untouched).

## How the synthesis looked from Batch 3's perspective

The synthesis treated our three cards as the map's sharpest critics, and fairly so. Power Critics and Truth Defenders were the only two personas to argue 3b, and the synthesis correctly recorded that 3c was skipped by exactly the cards whose objection runs to power and evidence integrity rather than ownership; their 3b chains — infrastructure split (Power Critics) and evidentiary caste (Truth Defenders) — were quoted accurately and given structural weight as the "missing third axis" case. Safety Community's materiality-rationing and insurer-as-underwriter-regulator chains survived synthesis intact, including its refusal to accept insurer standards on legitimacy grounds while conceding their direction. The synthesis also preserved our discipline: E1 unverified everywhere, Power Critics' reclassification of the duty as a card assumption, the "$5M Testudo claim is the company's own claim" qualifier, and the inertia rival's "not established" status.

Two weaknesses are worth Michael's attention. First, the synthesis's own metadata inherited a Batch 3 flag: Power Critics' Pass 2 "What changed" item 4 misdescribed the receipt (the OpenAlex id *is* present; the arXiv id is absent) — the synthesis quotes memo self-reports uncritically in places. Second, the synthesis notes Truth Defenders skipped 1a "with no reason stated beyond the label"; a skip without a stated reason is weaker evidence than a skip with one, and should not be counted as deliberated coverage.

## What this review fixed

1. **Prose rewrite.** All three edited memos convert `(1)/(2)/→` notation into cohesive argumentative prose while keeping every required element: two argued branches per shock plus skipped-branch reasons, causal chains with named actors and incentives, map challenges, junior effects, 2030 signposts with falsifiers, per-branch objection/answer pairs, one stress question, Citations and Methods.
2. **Metadata corrections.** Power Critics' OpenAlex/arXiv misdescription is corrected; Safety Community's false claim about Pass 1's DOI placement is corrected, R4's link/title-only scope is stated wherever the E1 anchor is used, and the E3 mark is now receipt-bound (R6, unverified) instead of a packet convention.
3. **Data residency / infrastructure / access framing.** The 1a access-erosion, 2b large-vs-small verification split, and 3b infrastructure-split/evidentiary-caste arguments are stated explicitly as infrastructure-and-access claims rather than left implicit in notation.
4. **Expanded verified citations.** Each memo's Citations table now mirrors its edited `receipt.json` exactly (Power Critics 16 links, Safety Community 16, Truth Defenders 13), with N-references marked link-verified-only and never cited for content. Truth Defenders gained the recommended "designed, not endorsed" header line and a card-grounded 1a skip reason.
5. **Gates.** All three `check-memo` runs returned `passed: true` (five checks each, `gate.json` beside each memo). SOP Rule 3 held: no voting, ranking, or likelihood estimates.
