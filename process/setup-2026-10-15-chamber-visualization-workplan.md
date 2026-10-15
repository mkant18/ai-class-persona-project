# setup-2026-10-15-chamber-visualization-workplan — visual chamber web app

Date and timezone: 2026-10-15, America/New_York.
Kind: setup / design plan.
Status: frozen plan; filing tracked separately.
Notion parent: https://app.notion.com/p/3f9550ccf4a7813a8e4dc51ccc582f48
Repository and base commit: local main at 3c1e4c53898a1ac8ffe1d1e2a6690794f6a74f58; origin/main matched after fetch.
Request and scope: Michael requested a workplan for a professional, easy-to-follow, highly visual web app showing chamber interactions, clerk research, arguments, factions, and agreements. No implementation or first substantive case requested.
Changes and rationale: created a versioned plan and navigation entries. The plan proposes artifact-backed views and phase-aware disclosure so a visual summary does not erase source detail or reveal sealed material.
Decisions by Michael versus proposals: Michael's nine-persona roster, chamber-panel-equals-jury rule, and sole authorship are existing decisions. All app features, sequencing, and audience choices below are proposals.

## Exact inputs and artifacts

Exact user request: “Can you create a workplan for a web-app to help visualize the interactions of the various chambers, including the clerks research, the arguments, the factions and agreements, etc. I want it to be very visual, while also being very easy to follow and professional, and not losing any information or clarity.”

Input metadata: repository-backed workflow and runtime at base commit above; working-tree docs/chambers.md, docs/project-brief.md, and docs/legal-research-method.md contained unpublished changes supplied during this task. Their publication was not assumed. Live GitBook reader was inaccessible to the web tool at drafting time.

Artifact: writing/chamber-visualization-workplan-v0.1.md, v0.1, SHA-256 525543db7c5d1118ed1d7300bcc5f169a4c645b30d72cc38beef66acaf65ec00. Exact content:

~~~markdown
# Chamber visualization web app — workplan v0.1

Date: 2026-10-15, America/New_York. Status: proposed plan; no app or substantive chamber case has been launched. Michael owns research synthesis and conclusions.

## Product outcome

Let Michael understand **what each chamber considered, how positions changed, where the panel agreed, and why the final result did or did not follow**. The interface should make a complex case legible at a glance, then expose every original artifact and its provenance without summarizing it away. The chamber panel is the jury. The current approved roster has nine composites; any addition needs Michael's adoption and an odd voting total.

## Core experience

Start at a **case map** with one sentence for the public question, current protocol phase, roster, answer candidates, evidence status, and unresolved items. A horizontal phase rail shows independent preparation → chamber memoranda → three public argument rounds → sealed ballots → tally → winning and separate briefs. Each phase opens a full artifact list and a precise “who could see what” note. Before a phase is released, the interface shows only its existence and permitted status. It never leaks private clerk work, current-round submissions, or sealed ballots.

The main canvas has four coordinated views:

1. **Chamber lanes:** one lane per justice, with separate clerk research, independent initial thought, memorandum, research requests, and later arguments. Connections show which clerk finding or public evidence a justice cited, challenged, or left unanswered. The lane expands to exact text, version, source locator, and Methods. Private and public material carry explicit visibility labels.
2. **Argument map:** answer candidates and major claims form a readable network. Edges mean *supports*, *objects to*, *concedes*, *qualifies*, or *changes position*. Select a claim to see its strongest objection, response, cited sources, evidence gaps, and the round where the link arose. Every edge must be traceable to exact passage IDs; the app never invents a relationship from similarity alone.
3. **Alignment view:** an issue-by-justice matrix shows expressed positions and changes by round. Groupings are labeled “shared position on this issue,” not permanent factions. Agreement in operative answer, rationale, evidence weighting, scope, qualifications, remedy, and reservations remain distinct. An unknown or unstated position is blank, never inferred as agreement or disagreement.
4. **Decision view:** frozen candidate wording, ballot attempts and abstention decisions, strict-majority denominator, tally, author-selection calculation, winning brief, and every separate concurrence/dissent/mixed/abstention brief. Show the exact extent of agreement in the result and reasoning. Deadlock receives its own clear outcome state.

A persistent **evidence drawer** provides source ID, citation, locator, jurisdiction, date, actual read scope, legal authority status, support/counterevidence, and current human verification/disposition. It distinguishes observed conditions, causal pathways, speculation, and recommendations. Votes and panel alignments are never presented as truth, representativeness, or future probabilities. For legal profession scenarios, a later view compares 2030 and 2035 across work performed, verification, responsibility, cost, regulation, and institutional inertia, with access to justice, lawyer formation, and courts as consequence tests.

## Visual and interaction rules

Use restrained editorial typography, a neutral base, and a small semantic color set: evidence, objection, concession, agreement, unresolved. Color always has a text/icon equivalent. Keep the case question, phase, and selected issue visible while navigating. Offer a compact overview and a full-text reading mode; never force users to decode a graph to find source material. Hover previews help orientation, but click and keyboard focus open stable detail panels. Provide search, filters by justice/round/claim/source, a “show only changes” option, breadcrumbs, and a reset view. Dense diagrams need zoom, pan, visible legend, keyboard alternatives, and a table/list equivalent. Export a case snapshot with IDs and source links.

## Data and trust model

Build a **read-only projection of the existing versioned case archive and broker export**. Use immutable IDs for events, artifacts, candidates, claims, passages, ballots, and briefs; preserve original text and versions. Store relationship annotations separately with author, passage evidence, and review status. Derived counts or alignments disclose their rule and input version. Never overwrite a prior submission when a revision arrives. Separate public, chamber-private, sealed, and coordinator-only records in the data layer before rendering, rather than relying on hidden UI elements. Keep credentials and worker capabilities outside the visualization service.

The app is a viewer and review tool, not a second chamber broker or an automated judge. No live secure participant interface is in scope until an isolated runner passes the existing capability-denial checks. Development uses synthetic fixtures and clearly labeled historical/archive data; no first-case question is invented. Writer drafts, identity-blind jury dossiers, retain/revise/reject recommendations, and the chamber's operative-answer vote are separate record types and views once those roles and exposures are resolved.

## Delivery sequence

**1. Content model and prototype.** Inventory the existing case template, broker export, source/claim templates, and representative long passages. Produce a clickable desktop and narrow-screen prototype of the case map, one chamber lane, and a text fallback. Validate that Michael can answer: “What happened?”, “Why did this justice change?”, and “Where is the exact source?” without instruction.

**2. Read-only MVP.** Import a synthetic full-case fixture through a documented, versioned adapter. Deliver case map, phase rail, chamber lanes, artifact reader, search, visibility labels, and source drawer. Check that every visible summary links to its underlying artifact and that withheld material never reaches unauthorized clients.

**3. Argument and alignment.** Add passage-backed relationship annotations, answer-candidate map, issue matrix, changes by round, objections/concessions, and explicit unknown states. Review a sample of annotations against exact passages. Keep a list/table view equal in information to the graph.

**4. Decision and research views.** Add sealed-ballot release logic, tally and author calculation, separate briefs, agreement dimensions, claim verification/disposition, and the conditional 2030/2035 scenario comparison. Preserve failed attempts and deadlock. Show pending human review prominently.

**5. Hardening and release.** Test role access, phase barriers, import failures, missing artifacts, long text, keyboard and screen-reader use, small screens, print/export, and performance on the largest expected case. Compare displayed counts and links with the exact archive. Connect to a live case only after secure runner and release permissions are verified independently.

## Acceptance criteria

From the overview, Michael can reach any original clerk note, argument, source locator, ballot rationale after release, or brief in at most three deliberate actions. Every diagram has a readable non-graph equivalent. All visible links to relationships have cited passage IDs or are marked as proposed annotations. Result agreement never implies reasoning agreement. A missing artifact or pending verification is visible. An unauthorized viewer cannot fetch sealed or chamber-private content. Exported snapshots preserve case/version IDs and exact-source links. No visual summary silently becomes Michael's conclusion.

## Decisions before implementation

Confirm intended audience and archive-release policy (Michael-only review, a private broader panel, or eventual public publication); this controls permissions and redaction. Confirm whether Michael wants retrospective viewing only or a coordinator dashboard during a run. Choose a representative synthetic case for prototype validation. These choices do not block this workplan.

Basis: published `docs/chamber-runtime.md` at commit `3c1e4c5`; current local `docs/chambers.md`, `docs/project-brief.md`, and `docs/legal-research-method.md` include unpublished working changes. Live GitBook freshness was unavailable in this session when this plan was drafted.

~~~

Artifact: writing/SUMMARY.md, SHA-256 495cf61d63bd665102b52c70c35f0e539f3144e089975607e5a88696407c4b01. Exact content:

~~~markdown
# Table of contents

* [Plans, drafts and revisions](README.md)
* [Chamber visualization web app workplan](chamber-visualization-workplan-v0.1.md)

~~~

Artifact: process/SUMMARY.md, SHA-256 0a2c377dc0a3edba5c4b349b1effbe9b3aed3e5776160a0363ea7fdaca4457ca. Exact content:

~~~markdown
# Table of contents

* [Process records](README.md)
* [Chamber visualization web app workplan](setup-2026-10-15-chamber-visualization-workplan.md)
* [MAIN_Chamber infrastructure, verification and roster adoption](chamber00.md)
  * [Publication and filing receipt](chamber00-receipt.md)
  * [Runtime invocation and blockers](https://github.com/mkant18/ai-class-persona-project/blob/main/docs/chamber-runtime.md)
  * [Michael's exact roster adoption](https://github.com/mkant18/ai-class-persona-project/blob/main/personas/roster-adoption-2026-10-15.md)
  * [Roster proposal](chamber00/roster-proposal-v0.1.md)
  * [Final integration and current checks](chamber00/integration-final-v0.1.md)
  * [Adversarial evidence and limits](chamber00/adversarial-scope-v0.1.md)
  * [Exact archive index](chamber00/archive-index-v0.1.md)
  * [Exact archive part 1](chamber00/archive-part1-v0.1.md)
  * [Exact archive part 2](chamber00/archive-part2-v0.1.md)
  * [Exact archive part 3](chamber00/archive-part3-v0.1.md)
  * [Exact archive part 4](chamber00/archive-part4-v0.1.md)
  * [Exact archive part 5](chamber00/archive-part5-v0.1.md)
  * [Exact archive part 6](chamber00/archive-part6-v0.1.md)
  * [Exact archive part 7](chamber00/archive-part7-v0.1.md)
  * [Exact archive part 8](chamber00/archive-part8-v0.1.md)
  * [Exact archive part 9](chamber00/archive-part9-v0.1.md)
  * [Exact archive part 10](chamber00/archive-part10-v0.1.md)
* [Merge all project work into main and verify GitBook](revision-2026-10-15-main-gitbook-sync.md)
  * [Publication and verification receipt](revision-2026-10-15-main-gitbook-sync-receipt.md)
  * [Exact publication archive part 1](revision-2026-10-15-main-gitbook-sync/archive-part1-v0.1.md)
  * [Exact publication archive part 2](revision-2026-10-15-main-gitbook-sync/archive-part2-v0.1.md)
  * [Exact publication archive part 3](revision-2026-10-15-main-gitbook-sync/archive-part3-v0.1.md)
  * [Exact publication archive part 4](revision-2026-10-15-main-gitbook-sync/archive-part4-v0.1.md)
  * [Exact publication archive part 5](revision-2026-10-15-main-gitbook-sync/archive-part5-v0.1.md)
  * [Exact publication archive part 6](revision-2026-10-15-main-gitbook-sync/archive-part6-v0.1.md)
  * [Final publication navigation](revision-2026-10-15-main-gitbook-sync/publication-navigation-v0.2.md)
* [Michael confirmed sole authorship](revision-2026-10-15-sole-authorship.md)
* [GitBook readability and persona navigation](revision-2026-10-14-gitbook-readability.md)
  * [Exact before/after archive](revision-2026-10-14-gitbook-readability/artifacts-v0.1.md)
  * [Publication and filing receipt](revision-2026-10-14-gitbook-readability-receipt.md)
* [Secure execution implementation handoff](setup-2026-10-14-secure-execution-handoff.md)
* [Chamber series setup and broker verification](setup-2026-10-14-chamber-series.md)
  * [Exact setup artifacts](setup-2026-10-14-chamber-series/artifacts-v0.1.md)
  * [Independent filing receipt](setup-2026-10-14-chamber-series-receipt.md)
* [GitBook primary metadata and recurring freshness](revision-2026-10-14-gitbook-primary.md)
* [Repository adoption](setup-2026-10-14-repository-adoption.md)
* [Persona intake revision](revision-2026-10-14-persona-intake.md)
* [Default Notion and GitBook filing](revision-2026-10-14-dual-process-filing.md)
* [Roberts / Dragonfly AI narratives source intake](source-intake-2026-10-14-roberts-dragonfly-ai.md)
* [Nine proposed composite personas](revision-2026-10-14-nine-composite-personas/README.md)
  * [Review roster](revision-2026-10-14-nine-composite-personas/roster-v0.1.md)
  * [Work and geopolitics exact archive](revision-2026-10-14-nine-composite-personas/archive-work_power-v0.1.md)
  * [Institutions and truth exact archive](revision-2026-10-14-nine-composite-personas/archive-institutions_truth-v0.1.md)
  * [Environment, safety and human agency exact archive](revision-2026-10-14-nine-composite-personas/archive-planet_human_safety-v0.1.md)
  * [Intake, audit and review plan exact archive](revision-2026-10-14-nine-composite-personas/archive-common-v0.1.md)
  * [Confirmed filing receipt](revision-2026-10-14-nine-composite-personas/revision-2026-10-14-nine-composite-personas-receipt.md)
  * [Whitespace check clarification](revision-2026-10-14-nine-composite-personas/revision-2026-10-14-nine-composite-personas-whitespace-receipt.md)
* [Four candidate overlooked lenses](revision-2026-10-14-missed-lenses/README.md)
  * [Candidate review overview](revision-2026-10-14-missed-lenses/overview-v0.1.md)
  * [Exact prompt and research archive](revision-2026-10-14-missed-lenses/archive-v0.1.md)
  * [Filing receipt and Michael's later feedback](revision-2026-10-14-missed-lenses/revision-2026-10-14-missed-lenses-receipt.md)
* [Twelve further lens alternatives and diagnostic prompt](revision-2026-10-14-more-missed-lenses/README.md)
  * [Candidate overview](revision-2026-10-14-more-missed-lenses/overview-v0.1.md)
  * [Exact research and new-session prompts](revision-2026-10-14-more-missed-lenses/archive-v0.1.md)
* [Deep persona and group library](revision-2026-10-14-persona-library.md)
* [GitBook persona-library YAML mapping](revision-2026-10-14-gitbook-persona-mapping.md)

* [Round03 — independent missing-lenses diagnostic](round03.md)
  * [Candidate map and Michael interview questions](round03/candidate-map-v0.1.md)
  * [Exact inputs, outputs and verification](round03/README.md)
  * [Verified Notion and repository publication receipt](round03-receipt.md)
* [Tool-agnostic execution work plan](revision-2026-10-14-tool-agnostic.md)

* [Historical Notion import access limitation](setup-2026-10-14-notion-import-access-blocked.md)

~~~

This process record is frozen separately from the filing receipt to avoid recursive archival.

## Verification

Checks performed: origin fetch; HEAD equals origin/main before editing; source workflow and local pending requirements read; plan reviewed against chamber phase, visibility, ballot, and legal research rules.
Inherited evidence versus current checks: previous broker tests are not app verification; no app exists.
Runtime restrictions configured versus observed: no persona or clerk launched; no secure runner claim.
Limitations: plan is not a usability test, implementation estimate, or authorization to expose private/sealed artifacts. Current working-tree metadata remains unpublished by this task.

## Filing recovery

Notion write/read-back: pending at record freeze.
GitBook repository publication: pending at record freeze.
Live GitBook verification: pending; reader access through web tool failed.
Pending items: create and read back matching Notion child; publish only this task's files through origin/main; verify remote commit and rendered GitBook if available.

## GitBook filing

GitBook record path: process/setup-2026-10-15-chamber-visualization-workplan.md
Notion sync: pending
GitBook repository publication: pending
Publication commit and remote branch: pending
Navigation entry: process/SUMMARY.md
Live GitBook verification: pending
Destination-specific failures and recovery action: web reader inaccessible at drafting time; retry after publication.