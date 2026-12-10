# Worker 8 — Artifacts & Versions Audit

Audit date: 2026-12-10. Auditor: research sub-agent (Worker 8), T3 process audit 2026-12-10.
Method: filesystem inspection + `git log --diff-filter=A` (add commit) and `git log -1` (last touch) per file; `.gitattributes` review; header inspection. No files outside this audit directory were modified. `rounds/` was read only.

Repository HEAD at audit time: `7f84af3`. All commits below are on the current branch history.

## Artifact Version Chains (by category)

### Manuscripts

No manuscript chapter files (v0.x drafts of the paper itself) exist yet in `writing/`. What exists is the visualization workplan chain, the planning-document chain and the paper planning chain under `writing/plan/`.

| File | Version | Date (add commit) | Producer (commit/process/run) | Status | Notes |
| --- | --- | --- | --- | --- | --- |
| `writing/chamber-visualization-inspiration-research-v0.1.md` | v0.1 | 2026-10-15 | commit `47e8525` | archived (superseded by v0.2) | v0.1 and v0.2 both introduced in the same commit; intermediate step preserved in-file history |
| `writing/chamber-visualization-inspiration-research-v0.2.md` | v0.2 | 2026-10-15 | commit `47e8525` | draft | Same-commit pair with v0.1 |
| `writing/chamber-visualization-skill-use-ledger-v0.1.md` | v0.1 | 2026-11-19 | commit `3905e48` (worktree import); process `revision-2026-10-15-chamber-visualization-workplan-v0.4` | draft | Process record dated 2026-10-15; file entered main history via the 2026-11-19 import (see `.gitattributes` comment "Imported 2026-11-19 from the … visualization worktrees") |
| `writing/chamber-visualization-taste-review-v0.1.md` | v0.1 | 2026-10-15 | commit `3f9895a` | draft | Review of the visualization plan |
| `writing/chamber-visualization-workplan-subagent-prompt-v0.1.md` | v0.1 | 2026-10-15 | commit `47e8525` | archived | Paired prompt for workplan chain |
| `writing/chamber-visualization-workplan-v0.2.md` | v0.2 | 2026-10-15 | commit `3f9895a` | archived (superseded) | Chain starts at v0.2 — no v0.1 workplan exists [audit gap, see below] |
| `writing/chamber-visualization-workplan-v0.3.md` | v0.3 | 2026-10-15 | commit `47e8525` | archived (superseded) | |
| `writing/chamber-visualization-workplan-v0.4.md` | v0.4 | 2026-11-19 | commit `3905e48` (import); process record `process/revision-2026-10-15-chamber-visualization-workplan-v0.4.md` + `-receipt.md` | current (of that chain) | Record name dated 2026-10-15, committed 2026-11-19 — consistent with the documented worktree-import lineage |
| `writing/tool-agnostic-work-plan-v0.1.md` | v0.1 | added 2026-10-14, last touched 2026-10-19 | added `5c8da50`; touched `646e672`; process `revision-2026-10-14-tool-agnostic.md`, `setup-2026-10-19-tool-agnostic-stage1.md` | draft | Only writing/ file whose last touch differs from its add commit; both producers documented |

**Lineage flags:** none of the above is `[artifact: unverified-lineage]` — every file traces to a commit, and the visualization chain additionally has a named process record.

### Planning Documents

| File | Version | Date | Decisions Recorded | Status |
| --- | --- | --- | --- | --- |
| `writing/planning-document-2026-10-15-v0.1.md` | v0.1 | 2026-10-15 (`38b1077`) | First sourced three-page project plan; sole author; prerequisites for first case | archived (superseded by v0.2) — process `revision-2026-10-15-planning-document.md` |
| `writing/planning-document-2026-10-15-v0.2.md` | v0.2 | 2026-10-15 (`55c230e`) | Word conversion + GitBook citations + Zotero filing; no substantive rewrite | current — process `revision-2026-10-15-planning-word-zotero.md` |
| `writing/plan/independent-review-2026-12-07.md` | — (dated) | 2026-12-07 (`643567c`) | Independent review of paper plan v2.1 cycle | current (reference) |
| `writing/plan/persona-outline-2026-12-07-v2.1.md` | v2.1 | 2026-12-07 (`643567c`) | Paper plan v2.1 + persona outline v2.1 | archived (superseded by v2.2) |
| `writing/plan/persona-outline-2026-12-08-v2.2.md` | v2.2 | 2026-12-08 (`8218c60`) | Paper plan v2.2 + persona outline v2.2 | archived (superseded by outline v3) |
| `writing/plan/what-to-submit-2026-12-07-v2.1.md` | v2.1 | 2026-12-07 (`643567c`) | Submission-scope decisions, plan v2.1 cycle | archived |
| `writing/plan/what-to-submit-2026-12-08-v2.2.md` | v2.2 | 2026-12-08 (`8218c60`) | Submission-scope decisions, plan v2.2 cycle | current (of that chain) |
| `writing/plan/outline-three-shocks-2026-12-08-v3.md` | v3 | 2026-12-08 (`b767644`) | Three-shock outline; pinned ARS skill mandatory; referenced by `docs/sop-three-shocks-multi-agent.md` | current |
| `writing/plan/deliverable-plan-shock-document-2026-12-10-v0.1..v0.4.md` | v0.1–v0.4 | 2026-12-10 (working-session mtimes 02:15–02:28) | Iterative deliverable planning | archived — see lineage flag |
| `writing/plan/deliverable-plan-shock-document-2026-12-10-v0.5.md` | v0.5 | 2026-12-10 (`770c1c8`) | Freeze of coverage-supplement round; companion decision record `process/decision-2026-12-10-shock-document-deliverable.md` | current |

**Lineage flag — shock-document plan v0.1–v0.4:** all four intermediate versions plus v0.5 were committed together in the single freeze commit `770c1c8` ("…and deliverable plan v0.1-v0.5…"). They are preserved as distinct files but have **no per-version commit lineage**; their production is verified only as a batch. Recorded as `[artifact: unverified-lineage]` for the intermediate versions (bytes preserved, individual producers undocumented).

Also: `writing/README.md` and `writing/SUMMARY.md` carry no version headers or dates (index files).

### Personas (deep homes)

All nine composite homes live under `personas/nine-composites/<lens>/` with `card-v0.1.md`, `claims-v0.1.md`, `dossier-v0.1.md`, `sources-v0.1.md` and a README. Card baselines carry cutoff **2026-10-14** and the header "proposed composite; not adopted or interviewed", which `personas/roster-adoption-2026-10-15.md` explicitly supersedes for the nine roster versions.

| Persona | Version | Adoption Date | Producer | Status | Link to process/ |
| --- | --- | --- | --- | --- | --- |
| Builders | card v0.1 (cutoff 2026-10-14), doc home v0.2 | 2026-10-15 | roster adoption; proposal `process/chamber00/roster-proposal-v0.1.md`; machine cards `agents/persona-builders-v0.1.json` (commit `9e032bd`, 2026-11-17) | **adopted** (reconfirmed 2026-10-15) | `personas/roster-adoption-2026-10-15.md`; `process/chamber00/` |
| Displaced | same | 2026-10-15 | same | adopted | same |
| Disruptors | same | 2026-10-15 | same | adopted | same |
| Environmental Critics | same | 2026-10-15 | same | adopted | same |
| Geopolitical Hawks | same | 2026-10-15 | same | adopted | same |
| Humanists | same | 2026-10-15 | same | adopted | same |
| Power Critics | same | 2026-10-15 | same | adopted | same |
| Safety Community | same | 2026-10-15 | same | adopted | same |
| Truth Defenders | same | 2026-10-15 | same | adopted | same |

Adoption record: `personas/roster-adoption-2026-10-15.md` (committed `3c1e4c5`, 2026-10-15), quoting Michael's "I accept the roster proposal." Nine names, ordered, odd voting total preserved. Machine-readable personas: `agents/persona-registry-v1.json` + nine `persona-*-v0.1.json`, added `9e032bd` (2026-11-17), LF-pinned via `.gitattributes`.

**Dual-home observation (not a mismatch):** each lens also exists at the personas root (`personas/builders/` … `personas/truth-defenders/`). These are the GitBook export mirrors ("documentation home v0.1", added `7c8256c`/`4d1022b`, 2026-10-14); their `card/claims/dossier/sources` files are **byte-identical** to `nine-composites/` (verified with `cmp`/`diff -rq`), and only the README differs (home v0.1 vs v0.2, mirror lacks the "Decision lens" section). Version headers therefore disagree (v0.1 vs v0.2 README) while content baselines match — flag as `[artifact: version-mismatch]` (cosmetic, README version only) if the mirrors are still meant to be maintained; otherwise they are frozen GitBook exports.

### Candidate Lenses & Historical

Sixteen unselected candidate lenses, all `personas/candidates/<slug>.md`, all header "candidate home v0.1 — Status: unselected research lead; no adopted card, interview or behavioral calibration":

1. children-and-evolving-agency.md
2. civic-co-authors.md
3. dependent-adopters.md
4. development-first-coalitionists.md
5. disability-self-determination.md
6. everyday-buyers.md
7. indigenous-knowledge-stewards.md
8. language-bridge-builders.md
9. patients-and-treatment-sovereignty.md (marked "working title")
10. place-bargainers.md
11. prove-it-pragmatists.md
12. public-budget-stewards.md
13. public-goods-custodians.md
14. research-pluralists.md
15. risk-poolers.md
16. service-maintainers.md

Grouped as `personas/first-four-candidates/` (1, 5, 8, 9) and `personas/further-twelve-candidates/` (2–4, 6–7, 10–16) — each file also mirrored in those group directories. Count matches AGENTS.md (16 unselected). Status: **candidate** (unselected).

Two historical placeholders:

| Placeholder | Paths | Status |
| --- | --- | --- |
| Placeholder A ("Resilience advocate") | working card `personas/placeholder-a.md`; index `personas/history/placeholder-a.md`; group index `personas/historical-placeholders/placeholder-a.md` | **historical** — temporary test lens, explicitly "not Michael's selected persona"; used in rounds/round01–02 |
| Placeholder B ("Systemic risk skeptic") | same three-path pattern | **historical** |

The three placeholder paths are three distinct views (card vs two link pages), not version copies — verified by content comparison; the historical-placeholders pages deliberately link back to the working card.

### Documentation

Only some `docs/*.md` carry explicit version headers; the rest are dated only by commit. Last-touch commits below (HEAD history).

| Doc | Version (header) | Last Updated (commit) | Producer | Status |
| --- | --- | --- | --- | --- |
| `docs/README.md` | Version 0.2 | 2026-11-24 (`bffc266`) | coordinator | current |
| `docs/project-brief.md` | Version 0.1 | 2026-11-17 (`47783ca`) | Michael (frame) | current |
| `docs/legal-research-method.md` | Version 0.1 | 2026-10-15 (`574437f`) | coordinator | current |
| `docs/panel-coverage.md` | Version 0.1 | 2026-10-15 (`574437f`) | Michael decision record | current |
| `docs/coordinator-guide.md` | Version 1.0.0 | 2026-11-24 (`b3790a2`) | coordinator | current |
| `docs/chamber-artifacts.md` | Version 1.0.0 | 2026-11-17 (`6da9030`) | coordinator | current |
| `docs/chamber-manual-transport.md` | Version 1.0.0 | 2026-11-24 (`a1c2443`) | coordinator | current |
| `docs/chamber-runtime.md` | status line 2026-11-17 | 2026-11-17 (`5bbb5bf`) | coordinator | current |
| `docs/chamber-operator.md` | none | 2026-11-17 (`9e032bd`) | coordinator | current |
| `docs/chamber-oauth-launch.md` | none | 2026-11-17 (`0d81b19`) | coordinator | current |
| `docs/chamber-run-library.md` | none | 2026-11-24 (`8cab4c0`) | coordinator | current |
| `docs/chamber-run-library-design-v0.1.md` | v0.1 (filename) | 2026-11-17 (`be650eb`) | coordinator | current |
| `docs/agent-infrastructure.md` | none | 2026-11-24 (`80fddf1`) | coordinator | current |
| `docs/chambers.md` | none | 2026-11-25 (`86fbc56`) | coordinator | current |
| `docs/live-research-desk.md` | none | 2026-11-25 (`86fbc56`) | coordinator | current |
| `docs/getting-started.md` | none | 2026-11-24 (`b3790a2`) | coordinator | current |
| `docs/gitbook-metadata.md` | none | 2026-11-25 (`0ec174d`) | coordinator | current |
| `docs/gitbook-structure.md` | none | 2026-10-15 (`e677896`) | coordinator | current |
| `docs/notion-process.md` | none | 2026-10-14 (`c271fea`) | coordinator | current |
| `docs/persona-design.md` | none | 2026-10-15 (`574437f`) | coordinator | current |
| `docs/persona-research.md` | none | 2026-10-15 (`574437f`) | coordinator | current |
| `docs/reading-and-storage.md` | none | 2026-11-25 (`c792888`) | coordinator | current |
| `docs/reading-guide.md` | none | 2026-10-15 (`e677896`) | coordinator | current |
| `docs/project-process-map.md` | none | 2026-11-24 (`80fddf1`) | coordinator | current |
| `docs/ars-portable.md` | none | 2026-12-09 (`07674ab`) | coordinator | current |
| `docs/stress-test-local-llm.md` | none | 2026-12-08 (`b94e70a`) | coordinator | current |
| `docs/stress-test-ars-shocks.md` | none | 2026-12-08 (`64b1b7f`) | coordinator | current |
| `docs/sop-three-shocks-multi-agent.md` | Status v1, 9 Dec 2026 | 2026-12-09 (`0a662df`) | Michael/coordinator SOP | current |
| `docs/sop-pass2-handoff.md` | Status v1, 9 Dec 2026 | 2026-12-09 (`2a30ea5`) | coordinator SOP | current |
| `docs/chamber-specialist-workflow-plan-v0.1.md` | v0.1 (filename) | 2026-11-19 (`3905e48`) | coordinator | current |
| `docs/chamber-specialist-implementation-handoff.md` | none | 2026-11-19 (`3905e48`) | coordinator | current |
| `docs/supervisor-feedback-workflow-plan-v0.1.md` | v0.1 (filename) | 2026-11-24 (`042d642`) | coordinator | current |
| `docs/worktree-merge-plan-v0.1.md` | v0.1 (filename) | 2026-11-19 (`715f527`) | coordinator | current |

`docs/orchestration/` contains `cards.json` and `kanban.md` (no README, unversioned).

**Observation:** versioning is inconsistent — five docs carry explicit "Version x.y" headers, four use "Status: vN, date", five encode version in filenames, and ~19 carry no version marker at all. Commit history is the only universal version record. Recorded as an audit gap (documentation hygiene), not a content mismatch.

### Generated Outputs

| Output File | Format | Date Generated | Source Run/Process | Status |
| --- | --- | --- | --- | --- |
| `output/pdf/ai-outcomes-planning-document-v0.1.pdf` | PDF (3 pages) | 2026-10-15 (commit `38b1077`) | process `revision-2026-10-15-planning-document.md` (+ `-receipt.md`, `-sources.md`); PDF skill, page-by-page visual QA recorded | superseded (by DOCX v0.2) but **preserved by design** — the process record explicitly says "Preserved historical PDF and v0.1" |
| `output/docx/ai-outcomes-planning-document-v0.2.docx` | DOCX (3 pages) | 2026-10-15 (commit `55c230e`) | process `revision-2026-10-15-planning-word-zotero.md` (+ `-receipt.md`); rendered via installed Word COM, six Zotero entries filed | current |

Both are pinned `-text` in `.gitattributes` (binary-exact markers). No other generated outputs exist under `output/`. Lineage: verified for both.

## Artifact Lineage Cross-Check

Verified with documented producers: all `writing/` chain files, both `output/` files, all nine persona cards (roster-adoption record + `process/chamber00/`), the machine persona registry (`9e032bd`), and the visualization workplan v0.4 (named process record + receipt).

Flags recorded:

- `[artifact: unverified-lineage]` — `writing/plan/deliverable-plan-shock-document-2026-12-10-v0.1.md` through `v0.4.md`: committed only as part of batch freeze `770c1c8`; individual authoring steps not separately recorded (bytes preserved, decision record `process/decision-2026-12-10-shock-document-deliverable.md` covers the freeze).
- `[artifact: version-mismatch]` (cosmetic) — personas root mirrors (`personas/<lens>/README.md`, "home v0.1") vs deep homes (`personas/nine-composites/<lens>/README.md`, "home v0.2"): README version and content differ while all baseline artifacts are byte-identical.
- `[artifact: version-gap]` — `chamber-visualization-workplan` chain starts at v0.2; no v0.1 exists in history (earliest add is `3f9895a` for v0.2). Not a mismatch, but the version numbering implies an unrecorded predecessor.
- Date-vs-name note (verified, not flagged): `revision-2026-10-15-chamber-visualization-workplan-v0.4*` records are named 2026-10-15 but committed 2026-11-19 via `3905e48`; `.gitattributes` documents the worktree import, so the discrepancy has a documented cause.
- All other artifacts: producer commit or process record found; version filenames match add-commit history. No silent rewrites detected (no versioned file shows a same-name edit after its add commit except `tool-agnostic-work-plan-v0.1.md`, touched by `646e672` with its own process record).

## Frozen/Read-Only Inventory

### rounds/ (complete — READ-ONLY, untouched by this audit)

- `rounds/round01/`: `README.md`, `SUMMARY.md`, `original-landing-output-v0.1.md`, `placeholder-a.md`, `placeholder-b.md`, `prompt-a.txt`, `prompt-b.txt` (7 files)
- `rounds/round02/`: same 7-file structure

Both READMEs are headed "**Historical record** … do not establish research findings, an adopted roster or enforced isolation"; index added 2026-10-14. No other directories exist under `rounds/`. Note: `round03` exists only as process records (`process/round03*`), not under `rounds/` — consistent with the chamber series having replaced the blind-round procedure.

### LF line-ending verification

- `.gitattributes` pins `agents/persona-*.json` and `workflows/chamber-personas-v1.json` to `text eol=lf`. ✓
- Working-tree check: `file` reports plain JSON text for all ten `agents/persona-*.json` + registry and `workflows/chamber-personas-v1.json`; `grep -l $'\r'` finds **no CR bytes** in any of them. ✓ Verified LF.
- Also LF-pinned (same mechanism, listed for completeness): the nine chamber scripts, `run_library*.py`, `run_bundle.py`, `run_receipts.py`, `persona_agents.py`, `provider_adapters.py`, `setup-2026-11-17-persona-agent-loops/archive/*.zip` (`-text`), `setup-2026-10-15-secure-runtime/sol/native-text-catalog.json`.

### Binary / frozen markers on historical process artifacts

`.gitattributes` pins the following as `-text` (published bytes preserved): `process/setup-2026-11-17-agent-infrastructure-build/**` and `-plan/**`, `process/runs/**`, `process/setup-2026-11-17-run-library-design/**`, `process/setup-2026-11-18-run-library-implementation/**`, `process/run-editions/**` (with `report.md` whitespace exceptions), `process/revision-2026-11-18-persona-agent-revalidation` (+ dir), `process/implementation-2026-10-15-chamber-prototype-v0.1/**`, `process/revision-2026-10-15-chamber-visualization-workplan-v0.4/**`, `prototype/**`, `process/verification-2026-11-24-web-main` (+ dir), `process/setup-2026-11-24-live-web-research/**` (blob snapshots `binary`), `process/setup-2026-11-25-hiring-cycle/**`, `agents/support-routes-v1.json`, `tests/legacy_chamber_ask.py` related pins, and both `output/` binaries. All directories named in these markers exist in the tree; markers verified present.

### Untracked items observed (context only, not modified)

`process/audit-2026-12-10-process-audit/` (this audit), `process/setup-2026-12-08-shocks-exploratory/supplement/{environmental-critics,safety-community}/`, and `t3.json` at repo root are untracked. `t3.json` has no process record — noted as an audit gap for the workspace-hygiene worker if in scope.

## Audit Gaps Summary

1. Shock-document deliverable plan v0.1–v0.4 lack per-version producer records (batch freeze commit only).
2. Visualization workplan chain has no v0.1; version numbering implies an unrecorded predecessor.
3. Personas root mirrors vs nine-composites deep homes carry divergent README version headers over identical baseline bytes.
4. Most `docs/*.md` carry no version header; version truth rests on commit history alone.
5. `t3.json` untracked at repo root with no provenance record.
