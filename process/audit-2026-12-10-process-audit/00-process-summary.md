# 00 — Process Summary: AI Outcomes, Inception → 2026-12-10

**Worker 9 (Synthesis), process audit 2026-12-10.** Narrative built exclusively from the eight worker outputs in this directory (`02-decisions-ledger.md` W1, `03-changes-ledger.md` W2, `04-passes-receipts.md` W3, `05-transcripts-claude.md` W4, `06-transcripts-codex-pi.md` W5, `07-transcripts-cross-harness.md` W6, `09-commit-trace.md` W7, `10-artifacts-versions.md` W8). Citations use `[Wn:…]` locators; `[W7:SHA]` references the full-SHA trace tags in W7's timeline and W2's ledger. Nothing here is inferred beyond what the workers recorded.

---

## 1. Project scope & authorization

The project is a **research project, not a software product**. Its research question: under what conditions could AI change **who performs legal work, who verifies its quality, and who bears responsibility for its consequences**, scoped to U.S. legal services through **2035** with a **2030 checkpoint**; corporate legal services are central, with access to justice, lawyer formation and courts as wider tests [W1:AGENTS.md/decisions.md sources; W8:docs/project-brief.md v0.1]. Verification/responsibility is a hypothesis tested against capability, cost, regulation and organizational inertia — never stated as established findings.

**Michael is the sole author** with no co-author, confirmed 2026-10-15 and recorded verbatim; he owns persona selection, synthesis and conclusions [W1:2026-10-15 sole-authorship row; W8:revision-2026-10-15-sole-authorship]. The supplied Roberts Dragonfly proposal of 2026-10-14 is source material only, with no embedded authority [W1:2026-10-14 intake row].

The **chamber panel equals the jury**: the nine existing v0.1 composites were confirmed on 2026-10-15; additions require Michael's explicit adoption and must leave the voting total odd; clerks do not vote; the proposal's five-juror count was superseded [W1:2026-10-15 chamber-jury row]. Roster adoption was Michael's verbatim "I accept the roster proposal" — nine named composites and unmodified v0.1 cards adopted in the proposed order; sixteen other candidate lenses remain unselected; two historical placeholders sit outside the roster [W1:2026-10-15 roster adoption; W8:personas section]. Michael also approved two task clerks per chamber as workflow assignments only [W1:2026-10-15 clerks row].

**Authorization mode throughout:** secure chamber admission has been blocked from the start — broker `secure-start` fails closed, and shared-workspace subagents or instruction-only attestations do not qualify isolation [W1:2026-10-15 secure-admission row]. Michael explicitly approved **NON-SECURE** continuation twice: for chamber01's first substantive question (2027 hiring at large U.S. firms) on 2026-10-15, and for the live real-data research desk on 2026-11-24 [W1:2026-10-15 chamber01 row; W1:2026-11-24 live-app row]. Every completed run in this history is NON-SECURE by explicit authorization [W3:pending-verification table, standing security posture].

## 2. Timeline by era

**2026-10-14 — Inception.** Framework initialized with two test rounds; process filing defaults set (Notion + GitBook dual receipts, then GitBook made primary with freshness rules); Roberts Dragonfly narrative intake; nine composite personas *proposed* (not adopted); four + twelve additional constituency lenses researched as unselected candidates; tool-agnostic work plan; deep persona/group library published; round03 blind diagnostic completed and preserved (9 completions, stopped at Michael's request) [W1:2026-10-14 rows; W2:commits 942f5d4…c271fea; W3:round03 row]. The first gated forum broker (`scripts/chamber_forum.py`) landed 2026-10-14 [W2:commit:c271fea].

**2026-10-15/16 — Adoption and first chamber.** Roster adopted; chamber procedure v0.2 effective; `MAIN_Chamber` named per Michael's instruction with private per-justice chambers; OAuth-only gateway and Codex/Pi launch infrastructure planned; planning documents v0.1→v0.2 drafted (Word + GitBook citations + Zotero filing produced); question rehearsal boundary set with failures preserved; **chamber01 completed 2026-10-16 with an operative-answer deadlock** (top candidate 4/9, five required — no winner, no synthesized majority invented) [W1:2026-10-15/16 rows; W2:commits 3c1e4c5, f81d0f1; W3:chamber01 row]. A chamber-visualization web app was planned, filed, reviewed with Taste, and reverted the same day — retained as historical design evidence [W1:2026-10-15 visualization row].

**2026-10-19 → 2026-11-16 — First silence.** Stage 1 coordinator entry, schemas and Kanban added; cross-platform operator bootstrap merged as PR #1 [W1:2026-10-19 row; W2:commits 646e672, ded63f0, 4073c27]. Then the **largest git-silent window: 29 days (2026-10-19 → 2026-11-17)** with no commits and no in-repo artifact bearing a date in that span [W7:gap analysis].

**2026-11-17/19 — Review gates.** CI workflow removed with receipt; decision-record template added with three standing decisions (D1 writer assignments, D2 writer/juror exposure, D3 proposed 9→11 panel additions) recorded as **open, awaiting Michael**; full-brief policy adopted (every justice produces its own brief; no bare "join"); frozen agent contracts, durable supervision and gated provider candidates implemented; offline run library designed and implemented. Worktree integration followed: Michael requested all three worktrees with most-recent-work precedence and a plan-first stop ("merge all the branches" then lifted the stop for steps 1–3, accepting P01, P02, P03, P08; P04–P07 remain pending review) [W1:2026-11-17/19 rows; W2:commits 74035fa, 2dfe69c, 47783ca, 0213250, 3bcb975, 3905e48].

**2026-11-23/25 — Live research authorization.** Whole-repository review yielded ten findings with bounded repairs; runtime retention guarded with lifecycle locks. Michael requested launch/verification of both web apps and publication of all active source on main, then **replaced fictional data with a usable live app: chose NON-SECURE research mode**, supplied a new question (law-firm AI-stack proficiency as a client-selection criterion), and selected open source [W1:2026-11-24 rows; W2:commits 0679d50, 8cab4c0, b3790a2]. On Michael's verbatim instruction ("prepare a fix to BREAK the deadlocks…") the `no-self-runoff-v1` policy was frozen: recorded-proposer self-vote ban, one candidate per justice, one top-two runoff with frozen roster-order cutoff ties, full-roster majority; historical stores keep `single-v1` [W1:2026-11-24 no-self-runoff row; W2:commit:bffc266]. A further Michael instruction ("Gotcha. Ok, can you please fix that?") produced neutral separate brief positions (`live-complete-text-v4`) and durable safe gateway diagnostics [W1:2026-11-24 diagnostics row; W2:commit:80fddf1]. Five grounded hiring hearings (Q1–Q5) ran on one frozen packet 2026-11-25, with sequential brief exposure disclosed; GitBook sync was verified the same day [W1:2026-11-25 rows; W3:hiring-cycle row].

**2026-12-07/10 — Shock runs & synthesis.** Graphify active-project graph built (340 files), PR #2 cleanup reviewed, paper plan and persona outline v2.1 adopted; v2.2 followed 2026-12-08 with the NON-SECURE non-voting stress-test mode (nine fresh single-message persona calls on local Ollama) and the three-shock persona run with the pinned academic-research-skills plugin enforced by a pass/fail session-log gate. Pass-1 gate outcomes 2026-12-08/09: most personas passed attempt 1; displaced, builders and environmental-critics needed attempts 2–3; truth-defenders failed pass-1 and passed a 100-turn retry kept in its own run folder [W1:2026-12-08/09 rows; W3:shock rows]. 2026-12-09 added the multi-agent SOP and the model/provider-agnostic `ars_portable` route plus the pass-2 handoff SOP [W1:2026-12-09 row; W2:commits 07674ab, 0a662df, 2a30ea5]. 2026-12-10 completed Pass 2 (self-revision) and Pass 2.5 review, cross-persona synthesis and independent review prose (PRs #7, #9, #10 merged), recorded deliverable decisions D1–D9, and launched the branch-coverage supplement round on Michael's "go" — all nine supplement gates passed [W1:2026-12-10 rows; W2:commits 08a1eb4, 22fa707, 770c1c8, 3f78147…a0dad573]. This audit ran the same day [W6:audit thread].

## 3. Key decisions (from W1)

Decisions carrying a recorded verbatim Michael instruction:

- **Sole authorship, no co-author** (2026-10-15) [W1:2026-10-15].
- **Roster adoption** — "I accept the roster proposal" (2026-10-15); panel equals jury; odd voting total; clerks non-voting [W1:2026-10-15].
- **chamber01 question + NON-SECURE approval** (2026-10-15): 2027 hiring at large U.S. firms, "Large U.S. firms only", full simulation with clerk research [W1:2026-10-15].
- **Worktree integration** (2026-11-19): "merge all the branches"; P01–P03, P08 accepted [W1:2026-11-19].
- **Live research mode** (2026-11-24): NON-SECURE chosen; new question supplied; open source selected [W1:2026-11-24].
- **Deadlock fix** (2026-11-24): `no-self-runoff-v1` frozen per Michael's words [W1:2026-11-24].
- **Brief-position separation** (2026-11-24): "Gotcha. Ok, can you please fix that?" → `live-complete-text-v4` [W1:2026-11-24].
- **Deliverable decisions** (2026-12-10): D1 no likelihood discussion anywhere; D7 supplement round GO "with the tagging safeguards"; D8 opinions full-fidelity through unification via per-persona sub-agent consultations on `pi/openrouter/qwen4-35b-a3b`; D9 hard page cap ~27 pp double-spaced (~6,750 words) with the resolved allocation (background 1 pp, methodology placeholder 4 pp, 3×3 pp commentary placeholders, 13 pp analysis, A-style branch coalition prose, no per-persona opinion blocks) [W1:2026-12-10 rows].

AI-proposal/coordinator-record decisions (approved or recorded without a verbatim instruction) include the dual-filing defaults, the chamber procedure v0.2, the full-brief policy, the frozen agent contract stack, and the stress/shock protocol chain [W1:ledger throughout].

## 4. Major outputs (pass/fail status per W3)

| Output | Status |
| --- | --- |
| round03 blind diagnostic (2026-10-14) | Passed; historical, preserved unchanged [W3:round03] |
| chamber00 transport checks v0.1–v0.5 | Passed; secure execution remained blocked [W3:chamber00] |
| AI-contracts rehearsal (2026-10-15) | Partial — passed with two retained deviations (21/26 bodies over word cap; one unsupported characterization kept) [W3:rehearsal] |
| nine-personas rehearsal | Failed attempt 1 (0/9) retained; passed attempt 2 (9/9) [W3:rehearsal] |
| chamber01 full simulation (2026-10-16) | Completed — **deadlock** (4–2–2–1, 5 required); 9 sealed ballots, 9 deadlock briefs; claim dispositions still pending [W3:chamber01] |
| Native ChatGPT/Codex launcher acceptance | Passed; secure gate stayed closed [W3:chatgpt-launch] |
| Live web research desk (2026-11-24, 4 runs) | Passed; Michael-authorized NON-SECURE real sources [W3:live-web-research] |
| recent-query reruns (2026-11-24) | **Partial** — 2/3 complete; hiring stopped on unknown gateway outcome, never retried (fail-closed), superseded [W3:reruns] |
| Both web apps on main (2026-11-24) | Passed — but companion `notion-upload-receipt.json` malformed [W3:web-main] |
| Five grounded hiring hearings Q1–Q5 (2026-11-25) | Passed, all five complete; Q1 winner Truth Defenders 6–3 after one runoff; sequential exposure disclosed [W1:2026-11-25; W3:hiring-cycle] |
| Stress test run-001 (2026-12-08) | Completed 9/9 memos — **exploratory, not paper evidence**; packet not frozen by Michael [W3:stress] |
| Shocks ARS packet draft | Prepared, never executed; superseded [W3:shocks-ars] |
| Shocks pass 1 (2026-12-08/09) | Passed with 7 failed attempts retained; Truth Defenders via 100-turn retry folder [W3:shocks-pass1] |
| Pass 2 / pass2-portable + Pass 2.5 | Completed (2026-12-10) [W3:shocks-pass2; W5:waves 2–4] |
| Edited generation (pass1.5 Gemini / pass2.5 Qwen) | Completed 9/9 with 4 failed attempt receipts retained [W3:edited] |
| Coverage supplement (D7) | Passed — 9/9 gates green [W3:supplement; W5:wave 5] |
| Cross-persona synthesis + independent review | Completed; merged/treated as reviewed per decision D2 [W3:synthesis; W1:2026-12-10] |
| **Word shock-document deliverable** | **Planned, not built** — plan v0.4/v0.5 active; no completion receipt [W3:decision record; W8:generated outputs] |
| Generated outputs | PDF planning doc v0.1 (superseded, preserved by design); DOCX v0.2 (current) [W8:generated outputs] |

## 5. Harness usage (W6/W7 coverage shape)

Commit attribution on `main` (269 commits): 210 direct `mkant18`-identity commits (including machine-generated shock-run commits under Michael's git identity), 20 Claude Code, 12 branch-integration merges, 11 Pi coordinator, 10 GitHub PR merges, 4 Cursor, 2 Gemini [W7:harness distribution]. A further 177 T3 Code orchestration checkpoint commits (70 threads, all 2026-12-10) sit off `main` [W7:checkpoint section].

Transcript coverage is **concentrated in two windows**: 2026-11-29 (four Codex `codex_exec` bounded workers plus matching Claude Code coordinator-dispatched workers — a multi-provider coordinator verification day, no research dialogue) and **2026-12-10 05:29–07:39 UTC** (82 T3 threads, 63 Pi sessions on `openrouter/qwen4-35b-a3b`, 18 Antigravity/Gemini-model threads, covering Pass 1 review → Pass 2 → synthesis → independent reviewers → supplements → this audit) [W5:inventory; W6:coverage table]. Claude Code's store holds only those two dates plus the audit itself; its only human (Michael) message in scope is the 2026-12-10 audit permission grant [W4:instructions]. OpenCode holds zero sessions for this project; Gemini/Antigravity standalone caches are empty; five harnesses (Cursor, Grok Build, fx, Kiro, Muse) have no local stores at all — the audit brief said three [W6:coverage table]. **October–November 2026 has no harness transcript coverage anywhere on this machine**; that era rests entirely on git history, process records and artifacts [W4:gap; W6:coverage verdict; W7:gap analysis].

## 6. Process & receipt tracking (W3)

The project runs a **three-destination filing model**: Notion (required archival mirror), GitBook repository (primary reference via Git Sync), and live rendering — tracked as three separate receipts; a destination failure stays pending. Scale at audit time: 4,659 files under `process/`, 117 top-level records, and **77 machine-readable destination receipts — all 77 report at least one pending, unknown or unreadable destination** [W3:scale context]. One receipt is outright malformed (`verification-2026-11-24-web-main/notion-upload-receipt.json`) [W3:web-main]. A versioned `run-filing-receipt-v1` schema exists but no historical receipt declares it; stress/shock manifests carry hash bindings without a registered schema [W3:manifests & schemas]. Legacy destination statuses are unvalidated declarations, not current attestations [W3:caveats].

## 7. Methodology

- **Deterministic, offline-first chamber machinery** on three independent axes (host, model backend, isolation): coordinator broker (`chamber_forum`), durable runtime (`chamber_runtime`), text-only OAuth gateway (`chamber_gateway`), packet-only Docker isolation (`chamber_isolation`) — changing one must not silently change another; all scripts stdlib-only Python [W2:era map; W8:scripts inventory].
- **Fails-closed discipline**: unknown/failed provider attempts never auto-retry; torn JSONL tails fail closed; failed attempts and rejected outputs are preserved, never overwritten (chamber01's 11 format rejections; shocks' 7 pass-1 failures + 5 edited attempt-1 receipts; the supplement Truth Defenders gate.attempt1) [W1:no-retry policy rows; W3:supersession hygiene].
- **Frozen inputs**: run manifests, prompts and packets frozen before dispatch (supplement round frozen at `b5fbca1`); only broker-applied outputs cross release barriers [W1:2026-12-10 supplement row; W3:schema section].
- **ARS routing**: shocks ran under the pinned academic-research-skills plugin (commit 140a4d6) enforced by a session-log gate; 2026-12-09's `ars_portable` route extended the same deep-research protocol to any model/provider (persona text stayed local-Qwen-only) [W1:2026-12-08/09 rows; W3:shocks].
- **Human verification gate**: every retained factual/legal claim and AI recommendation requires Michael's retain/revise/reject disposition before manuscript retention; rejected outputs preserved [W1:standing policy row; W3:pending verifications].

## 8. Open items (awaiting Michael)

From W1's status rows and W3's pending-verification table:

- **D1/D2/D3** (writer assignments; writer/juror exposure; proposed 9→11 panel additions) — recorded open in `process/decisions.md`; nothing decided by coordinators or agents [W1:status rows].
- **P04–P07** (support-dispatch adapter; prototype/reader separation; decision-head/rationale ballot; single offline next-run entry) — pending review [W1:2026-11-19 row].
- **chamber01 claim dispositions** — every row "Human verification pending" [W3:chamber01 dispositions].
- **Stress/shock memos** — all claims unchecked; stress packet not frozen; memos are pre-freeze, not paper evidence [W3:stress/shocks rows].
- **Word shock-document deliverable** — authorized under D1–D9 but not built; D8 unification consultations have no completion receipt [W3:decision record row].
- **Destination reconciliation** — 77/77 receipts with ≥1 pending destination; malformed receipt to repair; AGENTS.md test-count caveat stale [W3:pending table].
- **Workspace hygiene** — `t3.json` untracked at repo root with no process record [W8:untracked items].

These open items are preserved, not resolved, in `08-gaps.md`.
