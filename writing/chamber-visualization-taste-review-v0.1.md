# Taste review — chamber visualization build plan v0.1

Date: 2026-10-15, America/New_York. Scope: design evaluation of the proposed app, not a rendered UI review or implementation approval. Reviewed `writing/chamber-visualization-workplan-v0.1.md` against the user-invoked `gpt-taste` skill and the chamber protocol. Resulting changes appear in `writing/chamber-visualization-workplan-v0.2.md` on `codex/chamber-visualization`.

## Design judgment

The plan has a sound information architecture: case overview, chamber lanes, argument map, issue alignment, decision, and source drawer. Its strongest feature is the requirement that every visual relationship return to exact evidence. Its main design risk is **visual overload**, not lack of spectacle. Nine justices, at least nine clerks, three public rounds, research supplements, candidates, ballots, and briefs can overwhelm a single canvas. Build around one selected question, phase, and issue at a time; let the user expand from overview to detail while preserving the complete archive.

## Taste principles to use

1. **Wide, legible hierarchy.** Give the case question and current phase a strong two-line orientation. Keep document text at a comfortable reading width and avoid narrow, tall headings. Use typography, alignment, and whitespace to separate procedure, argument, evidence, and decision.
2. **Intentional density.** Limit the overview to a few meaningful regions. Each region should answer a concrete question and link to full records. A grid is useful only if it improves comparison; filling every cell is not a product goal.
3. **Professional contrast and restraint.** Use a neutral canvas with semantic color, consistent labels, and high-contrast controls. Color must never carry the only meaning. Source-derived diagrams are more credible than decorative photography.
4. **Motion with a job.** Animate lane expansion, passage-to-claim tracing, and round-to-round position changes. Transitions should be brief, interruptible, keyboard-safe, and suppressed when reduced motion is requested.
5. **Real-content validation.** Design with a full nine-justice synthetic case, long notes, missing evidence, disagreement, a concession, and a narrow result or deadlock. A polished empty dashboard would hide the hardest layout problems.

## Taste prescriptions to reject for this app

Taste's AIDA landing-page sequence, cinematic hero, oversized calls to action, stock images, random component selection, compulsory gapless bento grid, continuous marquee, pinned scroll, and scrubbed text reveals serve a promotional page. They would slow evidence reading, distort the importance of records, and make the phase and source trail harder to follow here. Treat font choices as a readability decision rather than an arbitrary stack. GSAP can be evaluated only for a specific interaction that native CSS cannot express clearly; it is not a prerequisite.

## Build gates

Prototype first: can Michael explain what happened, why a position changed, where a claim came from, and what remains unverified without coaching? Test both overview and exact-text paths. Compare the same case at desktop and narrow widths. Check nine-lane density, long titles, missing material, keyboard access, reduced motion, and a list/table equivalent for each graph before choosing visual polish.

Ship the read-only case map and artifact reader before the argument network. Add graph links only after each has a passage ID and review status. Show “shared position on this issue” instead of permanent factions. Separate agreement on answer from agreement on rationale, scope, evidence, and remedy. Preserve sealed and private material in server-side access rules; CSS hiding does not protect it. Keep synthetic data explicitly labeled until an authorized secure run exists.

Branch rule: this review and subsequent visualization changes stay on `codex/chamber-visualization`. No GitBook filing or live GitBook verification is a gate for this work. Merge into `main` only when Michael chooses to combine the visualization work with the project.
