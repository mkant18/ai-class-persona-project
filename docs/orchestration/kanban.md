# Tool-agnostic chamber platform — Kanban

Human view of [`cards.json`](cards.json). Machine source of truth for agents: update **both** when moving work.

**Project:** AI Outcomes — tool-agnostic coordinator/chamber stack  
**Plan:** [`writing/tool-agnostic-work-plan-v0.1.md`](../../writing/tool-agnostic-work-plan-v0.1.md)  
**Coordinator hub:** [`docs/coordinator-guide.md`](../coordinator-guide.md)

## Columns

| Column | Meaning |
| --- | --- |
| backlog | Scoped but not started |
| ready | Dependencies satisfied; assignable |
| in_progress | Active implementation |
| review | Needs verification or Michael review |
| done | Gate met; evidence in `process/` |
| blocked | External gate (e.g. secure admission) |

## Board (2026-10-19)

Current continuation (2026-11-17): the [ranked plan](../../process/setup-2026-11-17-agent-infrastructure-plan/plan-v0.1.md) and [current support matrix](../agent-infrastructure.md) supersede the earlier implementation ordering. Historical gates below remain historical; live qualification and secure admission are not completed by offline tests.

| Current card | State | Dependency / gate |
| --- | --- | --- |
| AIP-WP0 | done (offline code gate) | Software-only preflight; selected-route auth |
| AIP-WP1 | done (offline code gate) | WP0; frozen offline A1/B1/A2 handoff journey |
| AIP-WP2 | done (offline code gate) | WP1; durable reservations and no repeated ambiguous inference |
| AIP-WP3-4 | done (offline code gate) | WP2; fake staged routes and candidate adapter contract tests |
| AIP-WP5-6 | blocked | Exact gateway OS/tool/upstream evidence missing; secure refusal preserved |
| AIP-WP7 | review | WP1; current operator path/support, second-operator gate separate |

Exact current verification and filing: [implementation record](../../process/setup-2026-11-17-agent-infrastructure-build.md). TAP-S2 manual transport is now optional backlog rather than a prerequisite to reimplement working broker transport. TAP-S3 depends on AIP-WP1/WP2; its live two-backend gate remains open.

### Done

- **TAP-S1** — Stage 1 code gate only (tier 0 and schema/doctor contract). Publication stays on TAP-S1-FILING ([process record](../../process/setup-2026-10-19-tool-agnostic-stage1.md))
- **TAP-S1-SCHEMAS**, **TAP-S1-DOCS**, **TAP-S1-DOCTOR**, **TAP-S1-MANIFEST**

### Review

- **TAP-S1-FILING** — `origin/main` `6af79a5` is published. Stays here until Notion read-back is confirmed. Live GitBook rendered the record body at 2026-10-19 12:31 EDT.

### In progress

- **TAP-ROADMAP** — Stages 2–7 remain

### Ready

- **TAP-S2** — Manual export/import transport
- **TAP-S6** — Portable filing bundle (parallel after S1)

### Backlog

- **TAP-S3**, **TAP-S4**, **TAP-S7**

### Blocked

- **TAP-S5** — Secure admission (requires S4 + adversarial evidence)

## Stage gates (summary)

| Stage | Gate |
| --- | --- |
| 1 | Coordinator + tier 0 without Codex; schema-valid manifests |
| 2 | Synthetic fixture via files only; no secure claim |
| 3 | Two backends, same transport contract |
| 4 | Isolation receipts documented |
| 5 | Secure gate opens only with evidence |
| 6 | Filing without Codex connectors |
| 7 | Second operator reproduces from clean checkout |

## Agent instructions

1. Before moving a card to **done**, cite verification (tests, process record, doctor JSON).
2. Do not move **TAP-S5** out of **blocked** without updating [`process/setup-2026-10-15-secure-runtime.md`](../../process/setup-2026-10-15-secure-runtime.md) admission section and adversarial receipts.
3. Keep card `depends_on` consistent when reordering work.
