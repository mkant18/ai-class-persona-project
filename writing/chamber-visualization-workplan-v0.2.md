# Chamber visualization web app — workplan v0.2

Date: 2026-10-15, America/New_York. Status: proposed branch plan, revised after Taste review; no app or substantive chamber case has been launched. Michael owns research synthesis and conclusions.

## Product outcome

Let Michael understand **what each chamber considered, how positions changed, where the panel agreed, and why the final result did or did not follow**. The interface should make a complex case legible at a glance, then expose every original artifact and its provenance without summarizing it away. The chamber panel is the jury. The current approved roster has nine composites; any addition needs Michael's adoption and an odd voting total.

## Core experience

Start at a **case map** with the public question, current protocol phase, roster, answer candidates, evidence status, and unresolved items. The question and phase should read as a clear two-line orientation, not a decorative hero. A horizontal phase rail shows independent preparation → chamber memoranda → three public argument rounds → sealed ballots → tally → winning and separate briefs. Each phase opens a full artifact list and a precise “who could see what” note. Before a phase is released, the interface shows only its existence and permitted status. It never leaks private clerk work, current-round submissions, or sealed ballots.

The main canvas has four coordinated views:

1. **Chamber lanes:** one lane per justice, with separate clerk research, independent initial thought, memorandum, research requests, and later arguments. Connections show which clerk finding or public evidence a justice cited, challenged, or left unanswered. The lane expands to exact text, version, source locator, and Methods. Private and public material carry explicit visibility labels.
2. **Argument map:** answer candidates and major claims form a readable network. Edges mean *supports*, *objects to*, *concedes*, *qualifies*, or *changes position*. Select a claim to see its strongest objection, response, cited sources, evidence gaps, and the round where the link arose. Every edge must be traceable to exact passage IDs; the app never invents a relationship from similarity alone.
3. **Alignment view:** an issue-by-justice matrix shows expressed positions and changes by round. Groupings are labeled “shared position on this issue,” not permanent factions. Agreement in operative answer, rationale, evidence weighting, scope, qualifications, remedy, and reservations remain distinct. An unknown or unstated position is blank, never inferred as agreement or disagreement.
4. **Decision view:** frozen candidate wording, ballot attempts and abstention decisions, strict-majority denominator, tally, author-selection calculation, winning brief, and every separate concurrence/dissent/mixed/abstention brief. Show the exact extent of agreement in the result and reasoning. Deadlock receives its own clear outcome state.

A persistent **evidence drawer** provides source ID, citation, locator, jurisdiction, date, actual read scope, legal authority status, support/counterevidence, and current human verification/disposition. It distinguishes observed conditions, causal pathways, speculation, and recommendations. Votes and panel alignments are never presented as truth, representativeness, or future probabilities. For legal profession scenarios, a later view compares 2030 and 2035 across work performed, verification, responsibility, cost, regulation, and institutional inertia, with access to justice, lawyer formation, and courts as consequence tests.

## Visual and interaction rules

Use restrained editorial typography, a neutral base, and a small semantic color set: evidence, objection, concession, agreement, unresolved. Color always has a text/icon equivalent. Use type size, weight, alignment, and whitespace to distinguish question, answer, claim, evidence, and procedural metadata. Long passages need comfortable reading width; headings need enough width to avoid awkward wraps. Keep the case question, phase, and selected issue visible while navigating. Offer a compact overview and a full-text reading mode; never force users to decode a graph to find source material. Hover previews help orientation, but click and keyboard focus open stable detail panels. Provide search, filters by justice/round/claim/source, a “show only changes” option, breadcrumbs, and a reset view. Dense diagrams need zoom, pan, visible legend, keyboard alternatives, and a table/list equivalent. Export a case snapshot with IDs and source links.

Give the overview at most four purposeful summary regions; fill each with real case content rather than decorative cards. Use the phase rail and selected artifact as the main compositional spine. Motion should explain a change of state: expand a lane, trace a cited link, reveal a round after its barrier, or compare positions across rounds. Keep motion brief and interruptible, preserve focus and scroll position, and provide reduced-motion behavior. Do not use pinned scrolling, horizontal carousels, automatic marquees, or large ambient effects in evidence-reading views. Source-derived diagrams and typography carry the visual identity; stock imagery would add noise and imply evidence the case does not contain.

## Data and trust model

Build a **read-only projection of the existing versioned case archive and broker export**. Use immutable IDs for events, artifacts, candidates, claims, passages, ballots, and briefs; preserve original text and versions. Store relationship annotations separately with author, passage evidence, and review status. Derived counts or alignments disclose their rule and input version. Never overwrite a prior submission when a revision arrives. Separate public, chamber-private, sealed, and coordinator-only records in the data layer before rendering, rather than relying on hidden UI elements. Keep credentials and worker capabilities outside the visualization service.

The app is a viewer and review tool, not a second chamber broker or an automated judge. No live secure participant interface is in scope until an isolated runner passes the existing capability-denial checks. Development uses synthetic fixtures and clearly labeled historical/archive data; no first-case question is invented. Writer drafts, identity-blind jury dossiers, retain/revise/reject recommendations, and the chamber's operative-answer vote are separate record types and views once those roles and exposures are resolved.

## Delivery sequence

**1. Content model and prototype.** Inventory the existing case template, broker export, source/claim templates, and representative long passages. Build one realistic synthetic case with nine lanes, conflicting positions, missing evidence, long clerk notes, and a deadlock or narrow majority. Produce a clickable desktop and narrow-screen prototype of the case map, one chamber lane, and a text fallback. Validate that Michael can answer: “What happened?”, “Why did this justice change?”, and “Where is the exact source?” without instruction. Compare the dense and simple states before settling the layout.

**2. Read-only MVP.** Import a synthetic full-case fixture through a documented, versioned adapter. Deliver case map, phase rail, chamber lanes, artifact reader, search, visibility labels, and source drawer. Check that every visible summary links to its underlying artifact and that withheld material never reaches unauthorized clients.

**3. Argument and alignment.** Add passage-backed relationship annotations, answer-candidate map, issue matrix, changes by round, objections/concessions, and explicit unknown states. Review a sample of annotations against exact passages. Keep a list/table view equal in information to the graph.

**4. Decision and research views.** Add sealed-ballot release logic, tally and author calculation, separate briefs, agreement dimensions, claim verification/disposition, and the conditional 2030/2035 scenario comparison. Preserve failed attempts and deadlock. Show pending human review prominently.

**5. Hardening and release.** Test role access, phase barriers, import failures, missing artifacts, long text, keyboard and screen-reader use, reduced motion, small screens, print/export, and performance on the largest expected case. Compare displayed counts and links with the exact archive. Connect to a live case only after secure runner and release permissions are verified independently.

## Acceptance criteria

From the overview, Michael can reach any original clerk note, argument, source locator, ballot rationale after release, or brief in at most three deliberate actions. Every diagram has a readable non-graph equivalent. All visible links to relationships have cited passage IDs or are marked as proposed annotations. Result agreement never implies reasoning agreement. A missing artifact or pending verification is visible. An unauthorized viewer cannot fetch sealed or chamber-private content. At nine lanes, long text and conflicting arguments remain readable without horizontal page overflow. Animation never blocks reading, focus, or navigation. Exported snapshots preserve case/version IDs and exact-source links. No visual summary silently becomes Michael's conclusion.

## Decisions before implementation

Confirm intended audience and archive-release policy (Michael-only review, a private broader panel, or eventual public publication); this controls permissions and redaction. Confirm whether Michael wants retrospective viewing only or a coordinator dashboard during a run. Choose a representative synthetic case for prototype validation. These choices do not block this workplan.

Branch: `codex/chamber-visualization`. This workplan and future visualization work remain on that branch until Michael chooses to merge. No GitBook publication or live GitBook check is required for this branch work. Basis: project workflow, chamber protocol, research brief, and legal research method in repository commit `574437f`. The v0.1 plan remains historical in branch history.
