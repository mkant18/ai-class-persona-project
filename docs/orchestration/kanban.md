# Tool-agnostic chamber platform — Kanban

Human view of [`cards.json`](cards.json). Machine source of truth for agents: update **both** when moving work.

**Project:** AI Outcomes — tool-agnostic coordinator/chamber stack  
**Plan:** [`writing/tool-agnostic-work-plan-v0.1.md`](../../writing/tool-agnostic-work-plan-v0.1.md)  
**Coordinator hub:** [`docs/coordinator-guide.md`](../coordinator-guide.md)
**Board revision:** red-team kanban patch 2026-10-19 (`cards.json` → `revision`)

## Columns

| Column | Meaning |
| --- | --- |
| backlog | Scoped but not started |
| ready | Dependencies satisfied; assignable |
| in_progress | Active implementation |
| review | Needs verification or Michael review |
| done | Gate met; evidence in `process/` |
| blocked | External gate (e.g. secure admission) |

## Board (2026-10-19, post red-team)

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
- **TAP-S2** — Manual reference transport umbrella ([process record](../../process/setup-2026-10-19-manual-transport.md))
- **TAP-S2-SPEC**, **TAP-S2-CLI** — `docs/chamber-manual-transport.md` and `export-stage` / `import-stage`

### Review

- **TAP-S1-FILING** — `origin/main` `6af79a5` is published. Stays here until Notion read-back is confirmed. Live GitBook rendered the record body at 2026-10-19 12:31 EDT.

### In progress

- **TAP-ROADMAP** — Stages 2–7 (refined subcards)
- **TAP-S6** — Umbrella; **S6a** ready, **S6b** waits on S6a and TAP-S1-FILING (manual transport CLI is done)

### Ready

- **TAP-S4-RECONCILE** — Map existing secure-runtime code to roadmap gaps (parallel with S2)
- **TAP-S6a** — Portable evidence contract (parallel after S1)

### Backlog

- **TAP-S3** — TextInvocation refactor (after **TAP-S2-SPEC** + **TAP-S4-RECONCILE**; spec is done, reconcile is still open)
- **TAP-S4-GATEWAY-ADV**, **TAP-S4** — E2E isolation + model-side probes (after S3)
- **TAP-S5-*** subcards — Admission record, native tools proof, nine-justice infra synthetic
- **TAP-S6b** — Filing bundle + three-destination validator
- **TAP-S7-PROTO** — Protocol matrix (after S3 + S6a); does **not** wait on S5
- **TAP-S7** — Umbrella (PROTO + SECURE)

### Blocked

- **TAP-CASE-PREREQS** — Writer/exposure + first-case authorization (Michael)
- **TAP-S5** — Secure admission (S4 + all S5 subcards + case prereqs)
- **TAP-S7-SECURE** — Secure matrix row (after S5)

## Dependency highlights

| Card | Depends on | Notes |
| --- | --- | --- |
| TAP-S3 | TAP-S2-SPEC, TAP-S4-RECONCILE | Avoid adapter churn before spec; reconcile before refactor |
| TAP-S6b | TAP-S6a, TAP-S2-CLI, TAP-S1-FILING | No run bundles until transport + honest filing baseline |
| TAP-S7-PROTO | TAP-S3, TAP-S6a | Operator docs without secure admission |
| TAP-S5 | TAP-S4 + S5 subcards + TAP-CASE-PREREQS | Infra ≠ case authorization |

## Stage gates (summary)

| Stage | Gate |
| --- | --- |
| 1 | Coordinator + tier 0 without Codex; schema-valid manifests |
| 2 | Synthetic fixture via files only; no secure claim; no instruction-only without authorization artifact |
| 3 | Two V1 backends, same transport contract |
| 4 | E2E binding + scoped adversarial receipts (container vs gateway labeled) |
| 5 | Admission manifest admitted; secure-start still fail-closed until record complete |
| 6a | Evidence contract portable without Codex heartbeat |
| 6b | Filing bundle; `synced` only with three destinations |
| 7 proto | Second operator reproduces protocol path from clean checkout |
| 7 secure | Post-admission isolated reproduction |

## Agent instructions

1. Before moving a card to **done**, cite verification (tests, process record, doctor JSON).
2. Do not move **TAP-S5** or **TAP-S7-SECURE** out of **blocked** without updating [`process/setup-2026-10-15-secure-runtime.md`](../../process/setup-2026-10-15-secure-runtime.md) admission section and adversarial receipts.
3. Keep card `depends_on` consistent when reordering work; update **both** this file and `cards.json`.
4. Umbrella cards (**TAP-S2**, **TAP-S4**, **TAP-S6**, **TAP-S7**) move to **done** only when all listed children are **done**.
