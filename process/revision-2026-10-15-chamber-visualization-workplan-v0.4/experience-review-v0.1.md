Proposed direction: **a bounded investigative evidence trail, backed by a complete phase ledger**. Almost game-like quality comes from following prepared clues, opening exact records, comparing a justice’s earlier/later words, and resolving review items. Michael never assembles the board. No score, timer, simulated puzzle, autoplay, hidden discovery, or freeform canvas requirement.

Read AGENTS.md and all four requested writing files. No files changed, app built, chamber personas run, or external destinations accessed. These are planning recommendations, not adoption or tested interface findings.

### Comparison and recommended first prototype

| Direction | Strength | Cost/risk | Proposed role |
|---|---|---|---|
| Phase ledger | Complete records, long-text reading, direct links, straightforward keyboard/phone layout | Weak simultaneous explanation of changing positions | Foundation, permanent “All records” path, fallback |
| Matrix with reader | Nine-justice comparison by issue, phase and agreement dimension | Dense cells can flatten qualifications; narrow screens need stacked rows | Focused comparison mode |
| Investigative board | Prepared passage trails make objections, gaps and earlier/later changes inspectable | Extra visual/review complexity; spaghetti and inferred causation risk | First prototype, bounded to one selected issue |

Build the first prototype around the existing synthetic J5 case, using one selected issue and one released phase at a time. Display a fixed evidence-trail layout, using ordinary document elements and optional connector decoration. No graph engine, drag library, procedural physics, zoom/pan canvas, or GSAP dependency is justified for this prototype.

The board presents at most six visible evidence roles: candidate wording, objection/qualification, exact passage, source trail, evidence gap, and earlier/later comparison. It need not fabricate content to fill these roles. Overflow receives an explicit “View all N authorized items” link into the complete list; six visible items is a display bound, never a processing/retrieval cap. Select an item to inspect its original text, annotation status and provenance. Connection labels remain explicit text: “cites,” “proposed objection,” “qualification,” or “earlier/later.” A shared vote never creates a shared-rationale edge.

### Complete review path

1. Michael triggers a phase through its broker control. The viewer reflects running, completed, processing, partial or failed status. No automatic next-phase trigger.
2. Completion prepares the authorized index, passage pins, source trails, candidate links, alignments, comparisons, gaps and replay items. Completion notices do not steal focus or replace a reader Michael is using.
3. Michael opens “Review prepared results.” A stable sequence groups phase records by issue and record order; interpretive priority or confidence cannot silently reorder it.
4. Each step provides “Previous,” “Next,” “Open exact passage,” “Open source,” “All records,” and “Review annotation.” A visible “Step X of N” describes navigation, not evidence quality or agreement.
5. “Review annotation” exposes deterministic extraction separately from the proposed relationship. Michael confirms, corrects or rejects the annotation with a reason. Correction creates a versioned review event; source words remain unchanged. Cancel leaves everything intact.
6. Earlier/later comparison shows J5’s actual initial text, round-3 passage and final rationale, with version labels. “Changed after this passage” is temporal unless J5 explicitly states causation; proposed causal interpretation remains labeled.
7. Michael can leave and return through a stable record URL/replay bookmark. Skipping an item leaves it pending. Reviewed, skipped and rejected counts describe review work only.

A full text/keyboard path follows the same sequence: phase list → issue selector → ordered prepared items → exact record → review controls. Native links/buttons, ordinary Tab order and visible headings suffice; no custom spatial keyboard scheme is necessary. Enter/Space activates appropriate controls; Back returns to prior item and position; Escape closes any overlay and returns focus to its opener. On a phone, the same trail becomes a vertical list and the reader a full-width page. Desktop side-by-side comparison becomes labeled earlier/later sections, retaining exact anchors.

### Proposed visual and motion values

Use an Operate/Read surface: compact question/current-phase orientation, persistent selected issue, stable replay controls, and document reader. One neutral canvas, one quiet structural surface and a small semantic vocabulary; proposed/verified/rejected/missing states always have words and distinguishable marks. Do not assign nine permanent justice colors or arrange voters into enduring factions.

Starting type proposal: system sans, `1rem` body with `1.6` line-height, reader measure `65–75ch`, roughly `1.25rem` section titles and `1.5rem` case title. Metadata remains readable and scales with browser settings. Monospace may distinguish IDs, but long IDs wrap and full values remain available. Use a small spacing scale and simple dividers; avoid card-inside-card chrome. These are candidate values for later validation, not frozen tokens or a chosen design system.

Keep source reading, focus navigation, phase switching, replay stepping, filtering and keyboard activation instant. Optional occasional pointer-opened evidence drawer: `200ms`, `cubic-bezier(0.32, 0.72, 0, 1)`, transform/opacity only, reversible without input lockout. Reduced motion uses static state changes. Do not animate vote positions, evidence lines, text, list order or tall documents. Static highlighting and exact before/after labels provide the explanation. No required motion library.

### Synthetic fixture and prototype checks

Preserve the existing clearly labeled fixture: nine fictional justices and clerks; three public argument rounds; 18 clerk notes of 1,500–3,000 words; 27 cited passages; conflicting objections; missing cost study labeled `not in source`; J5 changes B→A while retaining a cost reservation; A wins 5–4. Among A’s five votes, two share rationale, two favor narrower scope and J5 rejects cost reasoning. Fixture content is neither a first chamber assignment nor a substantive project finding.

Prototype tasks:

- Explain the 5–4 outcome without claiming five shared reasons.
- Find J5’s initial position, changed position and remaining reservation.
- Open each exact cited passage within three deliberate actions from the relevant overview.
- Identify the missing study and whether a displayed link is extracted, proposed, reviewed or rejected.
- Correct one proposed relationship without changing its source; return to the prior version.
- Complete the same tasks through the text path, keyboard and narrow-screen layout without pinning, arranging or linking anything.
- Encounter a partial-processing state without mistaking missing results for an exhaustive account.

Reverse the board recommendation if Michael needs coaching to explain the outcome, mistakes proposed edges for established reasoning, cannot locate exact sources within the action budget, or board density causes horizontal page overflow. Promote matrix-plus-reader when simultaneous issue comparison dominates his actual task; otherwise retain ledger-plus-reader. If the board adds no comprehension value over the ledger, delete its visual layer.

### Skill-use ledger

“Consulted” below means SKILL.md and relevant sections inspected for planning. No skill implementation, accessibility verification, motion review verdict or browser test is claimed.

| Skill and exact path | Concrete influence | Rejected/deferred prescriptions |
|---|---|---|
| `C:/Users/micha/.codex/skills/gpt-taste/SKILL.md` | Wide question orientation; purposeful overview density; readable controls | AIDA, RNG, hero, stock imagery, bento packing, GSAP, marquee and scroll choreography conflict with evidence review |
| `C:/Users/micha/.codex/skills/impeccable/SKILL.md` | Operate/Read mode; task comprehension outranks novelty | No build, image generation, persistence workflow or mandatory confirmation gate; precise user brief already defines scope |
| `C:/Users/micha/.codex/skills/impeccable/reference/shape.md` | Explicit outcome, states/ranges, boundaries and unresolved choices | Discovery interview and implementation stop points cannot replace requested complete workplan |
| `C:/Users/micha/.codex/skills/impeccable/reference/operate.md` | One family, rem scale, 65–75ch prose, structural responsiveness, complete states | No orchestrated load sequences; no novelty controls |
| `C:/Users/micha/.codex/skills/high-end-visual-design/SKILL.md` | Explicit mobile collapse, consistent layers, bounded compositor-friendly motion | Luxury font assumptions, double-bezel cards, giant whitespace, glass navigation and mandatory animation |
| `C:/Users/micha/.codex/skills/design-taste-frontend/SKILL.md` | Brief-first judgment, meaningful containers, explicit loading/error/mobile states | Skill explicitly excludes dashboards/tables/multistep product UI; no stack, library, branding or promotional defaults imported |
| `C:/Users/micha/.codex/skills/emil-design-eng/SKILL.md` | Frequency/purpose gate; instant keyboard actions; short optional drawer; interruptibility | Decorative springs, moving graph data, blur polish and mandatory animation |
| `C:/Users/micha/.codex/skills/apple-design/SKILL.md` | Agency, immediate feedback, stable spatial return, system type and text scaling | Glass, gestures, springs, sound and haptics add no demonstrated value |
| `C:/Users/micha/.codex/skills/prototype/SKILL.md` | Compare genuinely different interaction models with the same realistic fixture | No picker build, production integration, or implicit promotion; user requested workplan only |
| `C:/Users/micha/.codex/skills/minimalist-ui/SKILL.md` | Restrained semantic color, flat document structure, comfortable leading | Font bans, fixed pastel choices, compulsory bento, massive spacing, scroll reveals and decorative imagery |
| `C:/Users/micha/.codex/skills/animation-vocabulary/SKILL.md` | Precise distinction among replay, transition, highlight and continuity | Replay is indexed manual navigation, not a demand for animated scenes |
| `C:/Users/micha/.codex/skills/animate/SKILL.md` | Cheapest-tool ladder; purpose/frequency gate; no library for simple state changes | Construction workflow deferred; static reduced-motion path takes precedence over prescribed fades |
| `C:/Users/micha/.codex/skills/review-animations/SKILL.md` | Future check for input blocking, duration, purpose, focus and repeated-use friction | No approval verdict without implemented motion; no stagger requirement for evidence lists |
| `C:/Users/micha/.codex/skills/find-animation-opportunities/SKILL.md` | Reject decorative graph motion and high-frequency animations; one optional drawer seam | No fabricated current-app findings or `file:line` evidence |
| `C:/Users/micha/.codex/skills/improve-animations/SKILL.md` | Future motion review should extend shared tokens, prioritize deletion and specify concrete verification | Actual code audit and implementation-plan workflow deferred because no app exists |

Impeccable’s context launcher was not executed by this read-only reviewer; coordinator was notified to handle it centrally. Long skills were consulted selectively by relevant sections, not represented as fully executed workflows. Michael still owns audience/release policy, retrospective versus live dashboard scope, annotation-review policy and final visual direction.

### Methods and filing handoff

Tool-using planning reviewer, not a chamber persona. Read source documents and local skill instructions; no runtime checks or app verification performed. Above report preserves the exact prior returned report; its original “No files changed” describes that reporting point. This record was subsequently saved at coordinator request as the reviewer's sole owned file. Other agents share the codebase; no others' edits reverted. Coordinator receives this exact output for process archival and any required Notion mirror. GitBook filing and live verification are excluded by the user's explicit instruction. No proposal is adopted by this filing.
