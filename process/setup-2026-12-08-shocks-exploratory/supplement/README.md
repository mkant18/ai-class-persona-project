# Coverage supplement round (frozen 10 Dec 2026)

**Purpose.** Complete the persona × branch matrix for the shock-opinion document deliverable. Each of the nine personas argues, in a fresh session on `pi/openrouter/qwen4-35b-a3b` via `ars_portable` (the pass-2 route-B deviation class), the branch(es) it originally skipped in the blind run. Authorized by Michael on 10 Dec with the tagging safeguards; decision record: `process/decision-2026-12-10-shock-document-deliverable.md`.

**Status: EXPLORATORY.** This does not change the pre-freeze exploratory status of the run or the packet; it adds post-hoc persona text for a deliverable, disclosed as such.

**Frozen inputs** (hashes in `manifest.json`): the pass-1 frozen prompt context (card, packet contract, map, shocks, evidence sheet) plus a new supplement instruction block, one prompt per persona in `prompts/`. Base commit `b5fbca1`; `origin/main` == HEAD at freeze.

**Allowed inputs per persona:** its card and packet (inside the frozen prompt), its own pass-2 memo, the protocol bundle (`pass2-portable/ars-quick-protocol.txt`). **Forbidden:** `edited/`, `synthesis/`, `review/` batch notes, any other persona's memo.

**Protocol per persona:** refs JSON → `python3 -m scripts.ars_portable verify` → receipt → memo with receipt-bound verified/unverified marks and a post-hoc supplement disclosure in Methods → `check-memo` gate. At most one fix attempt (marks/sections only); failed attempts kept. No self-revision loop (unlike pass 2) — disclosed in the deliverable's methodology section.

**Owed branches per persona:**

| Persona | Owed | Original skip reason (for document tagging) |
|---|---|---|
| Builders | 1a, 3b | 1a: cost shock "bears least on the card's access question"; 3b: "a privilege ruling is not established on the evidence sheet" |
| Displaced | 1b, 3b | 1b: gates matter less than price/volume effects on training and checking; 3b: "the privilege split matters to tool access, but 3a and 3c bear directly on who forms and who bears loss" |
| Disruptors | 1a, 3a | 1a: entry-price shock, mechanism runs through gates and checking; 3a: "it builds a checker class, which this card treats as a gate to challenge, not an opening" |
| Environmental Critics | 1b, 3b | 1b: 1a/1c bear harder on physical burdens; 3b: data locality cared about but 3a/3c more direct |
| Geopolitical Hawks | 1b, 3b | 1b: Jev size/accuracy figures not in E7; 3b: "a branch built on an unestablished ruling is weak" |
| Humanists | 1a, 3b | **no reason stated in pass 2 for either** (reasons in the run record are reviewer-supplied) |
| Power Critics | 1c, 3c | 1c: "adversarial volume bears less on the card than price and trust-gate control"; 3c: rule-change question bears less on control/contestability; Arizona/Utah not established |
| Safety Community | 1a, 3b | 1a: control concerns bear on trust and funding of checking, not price level; 3b: market-segmentation question, less central to correction pathway |
| Truth Defenders | 1a, 3c | **1a: no reason stated in pass 2** (reviewer-supplied later); 3c: E8 establishes only the June 2025 launch under current rules |

**Document tagging rule:** every supplement branch in the deliverable carries `[COVERAGE SUPPLEMENT — post-hoc run; originally skipped in the blind run: "<reason above, with the reviewer-supplied caveat where applicable>"]`.

**Output per persona:** `supplement/<persona>/refs.json`, `receipt.json`, `memo.md`, `gate.json` (failed attempts preserved). Coordinator commits and pushes after each gate passes; the sub-agents do not commit.

## Dispatch log (10 Dec 2026)

- Freshness gate at freeze: `origin/main` == HEAD (`b5fbca1`), 0 behind.
- Nine consultations dispatched 10 Dec to `pi/openrouter/qwen/qwen4-35b-a3b` sub-agents (coordinator thread `ffc6c07f`), one per persona, each instructed to follow `prompts/<persona>.txt` + the pass-2 route-B protocol (refs → `ars_portable verify` → memo → `check-memo`), write only inside its own `supplement/<persona>/` folder, and not commit.
- Outputs to be verified by the coordinator as they land (gates replayed read-only), then committed per persona.
- Next after all nine gate: Phase 1b unification consultations (`writing/deliverable/unified-beliefs/`), then Phase 2 drafting per plan v0.5.

## Results (10 Dec 2026)

All nine consultations completed; every gate passed and was replayed read-only by the coordinator before commit. Banned-word spot-checks clean in all nine (the only grep hits are the memos' own compliance notes).

| Persona | Owed | Gate | Attempt history | Notes |
|---|---|---|---|---|
| Geopolitical Hawks | 1b, 3b | passed | first attempt | E1 unverified (403); 3b argued as explicit hypothetical |
| Displaced | 1b, 3b | passed | first attempt | S2 unavailable (429), noted in Methods |
| Truth Defenders | 1a, 3c | passed | attempt 2 (citation-mark line split only; attempt 1 preserved) | — |
| Humanists | 1a, 3b | passed | first attempt | thinnest citation base of the round (E2 only); persona's original skips had no stated reason |
| Power Critics | 1c, 3c | passed | first attempt | — |
| Disruptors | 1a, 3a | passed | first attempt | 927 wc words vs ~900 cap after one trim; 3a now has all nine perspectives |
| Builders | 1a, 3b | passed | first attempt | ~955 prose words vs ~900 cap (Methods disclosure residual) |
| Environmental Critics | 1b, 3b | passed | first attempt | adds resolver-verified outside-sheet source L1 (Power Hungry Processing, doi 10.1145/3630106.3658542); 1,048 wc words vs cap |
| Safety Community | 1a, 3b | passed | first attempt | both refs verified; S2 = LawSites secondary link for ABA 512 |

Defects/disclosure list for the deliverable: Humanists citation thinness; Builders and Disruptors length residuals; Environmental Critics' outside-sheet L1 (resolver-verified before use); E1/ABA unverified in every memo (403/no resolver match); E3/E4–E6 unverified or link-less throughout.

**Matrix status: complete.** Every persona × branch cell now has persona text (blind run or tagged supplement). Next: Phase 1b unification consultations (`writing/deliverable/unified-beliefs/`).
