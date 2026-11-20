Proposed accessibility and validation contribution. Read AGENTS.md and all four requested writing files. No files edited, app launched, instrumentation installed, runtime checks performed, chamber personas run, or external records written.

### Complete equivalent interaction

Use the same authorized projection and selected phase/issue for board, ledger and matrix. Text view must contain every artifact, relationship, review state, gap and replay step represented visually. A board connection reads as a sentence: “J5 round-3 passage P27 qualifies candidate A on cost; proposed interpretation; input artifact v3; awaiting Michael’s review.” Source and destination links open exact versioned passages. Decorative edges stay outside the accessibility tree.

Keyboard route:

1. Skip to case content; read synthetic label, case question, selected version and phase.
2. Activate a native phase link or Michael-only “Trigger phase” button. Explain unavailable actions beside the control. Trigger sends one request; duplicate activation cannot start another protocol phase.
3. Completion announces “Prepared version …, N artifacts, N proposed relationships, N gaps” through one polite status region. Keep current focus and reading position; never open a drawer automatically.
4. Activate “Review prepared changes.” Focus its heading, followed by Previous, Next, “Step N of M,” issue selector and full ledger link. No automatic playback.
5. Activate J5’s prepared change; read earlier text, later text, final ballot rationale after release, and distinct answer/rationale/scope/evidence/remedy/reservation fields.
6. Activate exact-passage link; focus passage heading/anchor with enough surrounding text, version and locator. Return restores originating link, filters and scroll.
7. Confirm, correct or reject a proposed annotation with native controls. Correction form retains input on failure and explains errors at fields and form summary. Successful save announces durable revision, review status and unchanged source version.
8. Jump to another released phase or leave replay without losing place. Reset affects navigation/filter state, never annotations or original artifacts.

No drag, spatial navigation, hover, timed task, board arrangement, forced sequence or unadvertised shortcut is required. Native buttons/links first; avoid custom grid interaction in prototype. Optional matrix uses actual table headers and detail links. Give each repeated control a name including justice/issue/round rather than twenty identical “Open” labels.

Reader drawer should be an ordinary labeled complementary region on wide screens. Do not trap focus merely because it is beside content. If narrow layout genuinely uses a modal, define initial focus, Escape, focus containment and return to trigger; preferably navigate to a normal reader page to reduce complexity.

Screen-reader route follows document order: question → phase/status → issue → prepared changes → artifact index → exact reader → review actions. Use headings, lists, table captions and row/column headers. Announce loading, partial results, save failures and completion without repeatedly reading the whole board. “Withheld,” “not stated,” “not in source,” “proposed,” “rejected” and “human verified” require distinct text; no color-only state.

### Responsive and motion proposal

At narrow widths, replace board with a vertical prepared evidence trail; show one issue and nine justice rows, not a squeezed nine-column matrix. Earlier/later comparison stacks with repeated labels and links. Keep source text selectable. Long IDs/URLs wrap without altering copied values. Preserve version/phase/issue and reading place when changing views.

Proposed checks: 320 CSS-pixel width, ordinary desktop, wide desktop with constrained reading measure, 200% text enlargement, 400% browser zoom/reflow, portrait/landscape, touch with software keyboard open. No horizontal page overflow or clipped actions. Graph-specific optional panning cannot replace the complete reflowing text path. Use actual phone runs before claiming touch/browser-chrome/safe-area behavior verified; emulation supports layout checks only.

Keep zoom enabled. Capability queries govern hover effects. Use generous targets, visible focus, adequate contrast and controls that expand for long labels. Do not globally disable selection, browser scrolling or pull-to-refresh simply to mimic a native app.

Reduced motion removes movement, animated edge tracing, smooth scrolling and spatial transition effects. It preserves the same completed state, text announcements, focus target and manual step sequence. No automatic replay in either motion mode. Initial prototype needs at most brief CSS opacity/transform feedback; no motion dependency is justified.

### Synthetic acceptance matrix

Preserve supplied synthetic corporate-clause fixture: nine fictional justices and clerks; eighteen 1,500–3,000-word notes; three public rounds; twenty-seven cited passages; four conflicting objections; missing cost study; J5 changes B→A while retaining a cost reservation; final A 5/B 4 with differing rationales. These are fixture assertions, not legal findings or an actual chamber assignment.

| Scenario | Acceptance evidence |
|---|---|
| Automatic preparation | After one Michael trigger and completed export, index, passage pins, source trails, candidate links, alignments, comparisons, gaps and manual replay exist without pinning/arranging/linking by Michael. |
| Explain 5–4 | Michael can identify operative-answer result and explain that five A voters do not share one rationale. Each rationale grouping links only to explicit authorized passages. |
| J5 change | Overview → prepared J5 change → comparison → exact passage requires at most three deliberate activations; keyboard and text paths reach same immutable records. Any causal explanation remains proposed unless explicitly stated. |
| Missing study | Reads “not in source”; no invented citation, inferred completion, zero-value cost, or silently omitted gap. |
| Long content | Full notes remain readable/selectable/searchable; long titles, source paths and IDs cannot cover actions. Truncated preview always links to full content; exact quotations never silently clamp. |
| Empty/one/many | Zero results explains filters; one item uses correct count; large realistic artifact index remains navigable. Choose pagination before virtualization unless measured need justifies added accessibility complexity. |
| Permission barrier | Unauthorized client receives no private/sealed text, snippets, passage pins, hidden metadata, relationship edges or derived tally. Test response bodies, preload state, search, deep links, export and caches, not screenshots alone. |
| Permitted withholding | Only explicitly authorized existence/status appears. “Withheld” cannot masquerade as “unstated” or “no evidence.” |
| Partial projection | Exact successful input/output versions and missing/failed units remain visible. Previous complete version stays accessible and labeled. Partial state never says “complete.” |
| Reprocessing | Same immutable input and rule versions yield same deterministic IDs/results. Reprocessing cannot erase reviewed annotations or supersede earlier versions silently. |
| Failed correction | Entered correction survives 500/offline/expired session; no false success. Reload after successful save shows saved revision; concurrent stale edit produces visible conflict. |
| Citation mismatch | Wrong version, missing passage, duplicate locator and quote mismatch show unresolved anchor; never bind to nearest plausible text. |
| Delayed/out-of-order jobs | Older result cannot replace newer projection. Retry targets processing job/export, never reruns chamber phase by accident. |
| Native keyboard | Actual Tab/Shift+Tab order, Enter/Space operation, no trap, Escape where relevant, visible focus and focus return checked independently. |
| Screen reader | Full question→change→passage→correction journey performed with one chosen desktop screen reader/browser; phone screen-reader path added if supported audience requires it. Automated tree inspection alone is insufficient. |
| Reduced motion/reflow | Same content and tasks succeed with motion off, narrow layout and enlarged text; no required spatial inference. |
| Injection/untrusted text | Synthetic HTML/script/Markdown and instruction-like source text render as data; imported prose cannot execute scripts or alter tool/protocol instructions. |
| Export/version history | Snapshot includes permitted exact IDs, input versions, review states, gaps and durable source targets; no unreleased content. |
| Restart/reload | Selected authorized phase and replay position recover safely; permission is rechecked before restoring a prior deep link. |

Optional second fixture variant: no candidate reaches strict majority (e.g. A4/B4/C1). Label deadlock explicitly, show denominator and rule, and avoid awarding a winner or selecting an author. This tests outcome handling without changing roster size.

### Implementation gate dependencies

Define fixture oracle and observable outcome for each slice before building it. Begin with authorized text index and exact reader; board and matrix use their proven projection. Add review persistence before claiming annotation correction works; add phase completion jobs only against frozen synthetic exports; add broker trigger integration after its contract is fixed. Permission checks require server-level negative tests even when prototype UI uses synthetic data.

Runtime checks should reconcile displayed counts and exact passages against fixture/export, plus durable review storage and request outcomes. A rendered “Saved” label or app-emitted signal alone cannot prove persistence. Record only critical asserted flows: trigger→prepared result, J5→exact source, correction→reload, withheld deep-link denial, partial-job retry. Avoid broad assertion-free click recordings.

Later failure tests should force malformed export, missing artifact, source version mismatch, 500, empty result, stalled job, expired session, access revocation and stale correction. Assert visible recovery and honest state, not merely absence of a crash. Polling/timeouts can use a controlled clock where supported. Clear mocks/reset clocks afterward. Security role tests should use real authorization boundaries, not just mocked “403” UI responses.

### Consulted skill ledger

All paths below are exact local paths. Duplicate `.agents` installations need no second reading. Consultation informs proposal only; none implies execution or verification passed.

| Skill path | Decision informed; prescriptions excluded |
|---|---|
| `C:/Users/micha/.codex/skills/fixing-accessibility/SKILL.md` | Native names/semantics, focus management, associated form errors, restrained announcements. Avoid redundant ARIA and UI-library migration. |
| `C:/Users/micha/.codex/skills/verify-keyboard-access/SKILL.md` | Separately verify focusability and keyboard consequence; real Tab-order/focus-trap checks remain necessary. Reticle synthetic Tab cannot prove either. |
| `C:/Users/micha/.codex/skills/mobile-native/SKILL.md` | Zoom, selectable evidence, capability-gated hover, phone hardware/keyboard/safe-area checks. Reject blanket native-look CSS, global selection/scroll suppression and PWA scope creep. |
| `C:/Users/micha/.codex/skills/break-ui/SKILL.md` | Plausible stress data enters fixture boundary; empty/one/large variants, long IDs, large text and narrow widths. Dev fixture switch only after implementation authorized; no mock app now. |
| `C:/Users/micha/.codex/skills/break-ui/CATALOG.md` | Long names/paths, markup, mixed states, Unicode and timestamp stress values. Do not test meaningless random strings or make unsupported RTL/theme features mandatory. |
| `C:/Users/micha/.codex/skills/fixing-motion-performance/SKILL.md` | Brief transform/opacity only where useful; avoid continuous layout, scroll-driven effects, broad blur and permanent layer promotion. No animation library requirement. |
| `C:/Users/micha/.codex/skills/verify-ui-change/SKILL.md` | Declare outcome before action; require non-DOM corroboration; unknown remains unknown. No runtime tests now. |
| `C:/Users/micha/.codex/skills/install-and-verify/SKILL.md` | Machine tool presence/config/session is not app verification; require real verdict later. Reject all-agent installer, approval changes and `@latest` boilerplate in favor of pinned installed tool. |
| `C:/Users/micha/.codex/skills/reticle/SKILL.md` | Future app-specific instrumentation and durable checks; current available daemon has no app connection. No setup claim. |
| `C:/Users/micha/.codex/skills/replay-user-flows/SKILL.md` | Save a few asserted product journeys after first real drive; assertion-free replay is not product verification; drift requires diagnosis. |
| `C:/Users/micha/.codex/skills/agentic-tdd/SKILL.md` | Define meaningful consequences before implementation; preserve same oracle through fixes. App signals alone are not independent persistence/security proof. |
| `C:/Users/micha/.codex/skills/audit-my-app/SKILL.md` | Future bounded dev-only control inventory and reconcile/coverage audit. Broad crawl never substitutes for role/phase-barrier testing. |
| `C:/Users/micha/.codex/skills/test-error-states/SKILL.md` | Force failures and assert recovery/state honesty; network mocking requires appropriate driven/leased browser, not SDK connection alone. |
| `C:/Users/micha/.codex/skills/verify-form-validation/SKILL.md` | Correction validation: linked app errors, real submit state, no invalid write after settling, valid recovery. Do not prescribe JS validation merely to duplicate adequate native constraints; server validation remains mandatory. |
| `C:/Users/micha/.codex/skills/verify-unattended/SKILL.md` | Future CLI fallback only if compatible; no saved flow means nothing verified. No installer/approval/config modifications during planning. |

Compatibility: project’s installed Reticle is pinned 3.6.0. Inspect actual advertised tool schemas/CLI help at implementation time before using leases, mock interception, clocks, durable assertions or replay commands from skill examples. Preserve configured Codex state directory and telemetry choice. Do not silently upgrade, register other agents, change approvals or send feedback containing project data. No external capability claims were needed or researched for this planning review.

Michael still owns supported browser/device/screen-reader matrix, eventual audience and release policy, whether correction writes remain local or use coordinator storage, preferred reading density, and approval of proposed visual direction. None is assumed adopted.

### Methods and archival handoff

Tool-using planning reviewer, not a chamber persona. Read local project instructions, four requested source documents, and the listed skill instructions. No app implementation, runtime check, instrumentation, chamber case or persona run occurred. The opening sentence “No files edited” describes the initial returned review; this subsequent archival step creates only this exclusively owned report file and preserves that exact returned report above.

Coordinator receives this exact output for process archival and any required Notion mirror, preserving provenance, version and limitations. GitBook publication and live rendering verification are excluded by Michael’s explicit branch-work instruction. This report and recommendations remain proposed, not adopted. Other agents share the codebase; no other files or agents’ edits were changed or reverted.
