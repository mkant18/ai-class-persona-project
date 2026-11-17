# analysis-2026-11-17-evaluation-findings — Evaluation batch review and swarm plan

Date and timezone: 2026-11-17, America/New_York.
Kind: analysis / coordinator review (no runtime, provider, isolation or filing changes).
Status: frozen content; destination receipt separate.
Reviewed range: 12 commits `4131c03..9f6ccaa` on top of base `30f529d`.
Scope: review of the 2026-11-17 evaluation implementations, comparison against project goals
(`docs/project-brief.md`, `docs/legal-research-method.md`, `docs/chambers.md`,
`process/decisions.md`), and a swarm-ready cleanup plan. No chamber question, persona
discussion, secure-gate or CI change is involved; decisions D1–D3 remain reserved for Michael.

## Premise correction

The reviewed range contains **12 commits, not 14**. The AGENTS.md rewrite (`5588647`),
CI workflow removal (`74035fa`) and process map (`30f529d`) sit **below** the range —
`30f529d` is the base. Only the CI-removal *process record* (`9f6ccaa`) is in range.

## Verified current state (commands actually run)

- `python -m unittest discover -s tests` (no skip env needed): **166 tests, 4 Docker skips, all pass.**
- `python -m scripts.claim_disposition process/chamber01/claim-dispositions.md`:
  16 entries — 14 pending human verification, 1 rejected, 1 deferred, **0 human-verified**.
- `python -m scripts.filing_status`: dashboard works; live-GitBook rendering pending across
  ~18 records (chronic filing debt, tracked separately; Michael's side).
- `python -m scripts.runtime_retention`: dry-run correct; all stores PROTECTED within the
  7-day window (conservative; an active machine rarely quarantines anything).
- `python -m scripts.project_doctor --quick`: prints `overall: pass` while docker-daemon and
  process-receipts lines show `[fail]`.

## What the changes got right

- All new tooling is read-only, dry-run, or advisory-only — consistent with the project's
  fails-closed, never-delete philosophy.
- `process/decisions.md` + `templates/decision-record.md` correctly leave D1–D3 open for
  Michael; no drift into reserved territory.
- `process/chamber01/convergence-memo.md` carries explicit "no new findings" disclaimers,
  cites archived artifacts only, and routes candidate consolidation to Michael.
- `process/revision-2026-11-17-ci-removal.md` preserves the exact deleted workflow bytes
  with SHA-256 and honest "sync pending" status.
- Native-status capture (`scripts/chamber_gateway.py`) is bounded (20 entries),
  operator-local, and never changes check outcomes; the pre-dispatch byte estimate
  (`scripts/prepare_agent_stage.py`) never blocks preparation.
- `process/ARCHIVE-INDEX.md` is an accurate inventory of frozen archives and legacy CLI routes.

## Gaps and inconsistencies introduced

1. **Dead metric (most severe).** `classify()` in `scripts/claim_disposition.py` can never
   return `human-verified`: only rejected/deferred/pending markers exist, else "unparsed".
   A future "Verified against R04" disposition would bucket as *unparsed*, and the headline
   "0 of N entries human-verified" is structurally frozen at 0. The pending listing also
   drops the register's evidence/locator column, which is what Michael needs at the
   verification session.
2. **No tests** for `scripts/filing_status.py`, `scripts/claim_disposition.py`, or
   `scripts/runtime_retention.py` (only `--quick` got tests) — against the project's
   convention of testing new features.
3. **Misleading `--quick` summary.** `overall` reflects only the unittest line while docker
   and receipts lines fail; on this workstation it always prints fails beside "overall: pass".
4. **Doc drift / unfilial records.**
   - `AGENTS.md` says "162 tests, 4 Docker skips" (now 166) and omits all three new scripts,
     `--quick`, `process/decisions.md`, and the process map.
   - `docs/coordinator-guide.md` never mentions the new dashboards.
   - `docs/project-process-map.md` diagram 3 is already stale ("158-test suite: 157 pass;
     Docker test fails").
   - `process/SUMMARY.md` has no entries for `decisions.md`, `ARCHIVE-INDEX.md`, or
     `chamber01/convergence-memo.md`.
   - Unlike the CI-removal commit, the other 11 commits of the batch have **no process record**.

## Central tension

Infrastructure and process discipline are far ahead of research output: secure admission
is blocked by design, live model execution is unqualified, and the human-disposition gate
stands at 0 of 16 chamber01 claims verified. Everything else (D1–D3, destinations, filing
pushes, new cases) is Michael's or blocked — correctly out of agent scope. Highest-leverage
next steps therefore target the gate and the trustworthiness of the tooling that tracks it.

## Swarm-ready cleanup plan

The full plan (5 items, disjoint files, guardrails) is preserved verbatim below; it is
also the prompt handed to the follow-on swarm session.

### Item 1 — Fix claim_disposition verified bucket and show evidence column

Files: `scripts/claim_disposition.py`, `tests/test_claim_disposition.py`

Task: add a positive `VERIFIED_MARKERS` bucket (at minimum `"verified"`, plus `"retained"`
if it does not over-match); negative markers are evaluated before positive ones so
`"unverified"`/`"not verified"` never classify as verified; first match wins, keep the
literal-substring style. Keep the register's evidence cell (column 3 of 4) in `parse_rows`
and print it alongside each pending and unparsed item so a verification session has
locators in one screen; update the module docstring to describe the bucket rules and the
evidence listing. Add `tests/test_claim_disposition.py` (stdlib unittest, temp-file
registers) covering: a verified row counts in the human-verified bucket; "unverified" /
"not verified" / "pending" rows never do; the existing 16-row chamber01 register parses to
14 pending / 1 rejected / 1 deferred; separator and header rows are skipped; evidence text
appears in pending output.

Verify: `CHAMBER_SKIP_DOCKER=1 python -m unittest tests.test_claim_disposition -v` passes;
`python -m scripts.claim_disposition process/chamber01/claim-dispositions.md` still prints
16 parsed entries with 14 pending and now prints the evidence column for pending items.

Depends on: none

### Item 2 — Unit tests for filing_status and runtime_retention

Files: `tests/test_filing_status.py`, `tests/test_runtime_retention.py`

Task: write stdlib-unittest suites using `tempfile.TemporaryDirectory` fixtures. For
filing_status: exercise `_bucket` negative-wins classification, each destination resolver
(`_notion_status`, `_repository_status`, `_live_gitbook_status`) against documented receipt
shapes (camelCase flags, snake_case, `parts` arrays, free-text status), malformed JSON
producing a `malformed` row, and `collect()` over a synthetic process dir. For
runtime_retention: `classify()` suffix stripping (date, ISO date, `-vNN`, hex) for known
stems, unknown names returning None, `_quarantine` excluded, the 7-day protect window, and
`--apply` moving only eligible older duplicates into `_quarantine` while never deleting.
Do not modify the scripts under test; if a test exposes a genuine bug, report it instead of
fixing it.

Verify: `CHAMBER_SKIP_DOCKER=1 python -m unittest tests.test_filing_status tests.test_runtime_retention -v` passes.

Depends on: none

### Item 3 — Make project_doctor --quick state its basis

Files: `scripts/project_doctor.py`, `tests/test_project_doctor.py`

Task: label the non-unittest lines as advisory (e.g. `advisory-fail`/`advisory-pass` status,
or an explicit "advisory (does not affect overall)" grouping) and make the overall line
name its basis (e.g. `overall (unittest gate): pass`). Do not change exit-code semantics,
the `--json`/`--write-report` path, or unittest subset selection. Extend
`tests/test_project_doctor.py`: receipts/docker fail + unittest pass yields overall pass,
advisory labels on failing lines, overall line names the unittest gate.

Verify: `CHAMBER_SKIP_DOCKER=1 python -m unittest tests.test_project_doctor -v` passes;
`python -m scripts.project_doctor --quick` still exits 0 here with failing docker/receipts
lines visibly advisory.

Depends on: none

### Item 4 — Sweep docs for the 2026-11-17 tooling

Files: `AGENTS.md`, `docs/coordinator-guide.md`, `docs/project-process-map.md`

Task: (1) `AGENTS.md` — correct the "Verified state" test count to the fresh verified
number; add the three read-only operator tools (`claim_disposition`, `filing_status`,
`runtime_retention`) to the runtime/scripts description; mention
`python -m scripts.project_doctor --quick` in build/test commands. (2)
`docs/coordinator-guide.md` — one short "Status dashboards" note pointing at the three
`python -m scripts.*` read-only commands. (3) `docs/project-process-map.md` — correct
diagram 3's stale test/docker state to the current verified state. Minimal edits in each
file's existing voice; no restructuring.

Verify: `grep -c "claim_disposition" AGENTS.md docs/coordinator-guide.md` ≥ 1 in each;
corrected state appears in `docs/project-process-map.md`; fresh
`python -m unittest discover -s tests` run confirms the claimed counts.

Depends on: Item 1, Item 3

### Item 5 — Navigation and process record for the evaluation batch

Files: `process/SUMMARY.md`, `process/revision-2026-11-17-evaluation-implementations.md` (new)

Task: create the batch record via
`python -m scripts.new_process_record revision-2026-11-17-evaluation-implementations "Record 2026-11-17 evaluation implementation batch"`,
filled per `templates/process-document.md` conventions in the style of
`process/revision-2026-11-17-ci-removal.md`: list each of the 12 commits (`4131c03..9f6ccaa`)
with intent, the verification commands run and their actual results, an explicit statement
that no chamber question, persona, secure-gate or CI change is involved, and pending
status/sync fields (no Notion or GitBook filing attempts). Add SUMMARY.md entries (existing
format) for the new record, `decisions.md`, `ARCHIVE-INDEX.md`, and
`chamber01/convergence-memo.md`.

Verify: the new record exists and names all 12 commit subjects; SUMMARY.md links for all
four additions resolve.

Depends on: Item 1, Item 2, Item 3

### Guardrails (verbatim for every item)

- stdlib only, python -m scripts.<module>, match existing style, no comments narrating changes
- no git commits/pushes subagents; parent reviews and commits
- no new chamber question, no persona discussion, no touching secure gate or CI
- targeted tests only, never the full suite from a subagent
- if the premise is wrong, report that instead of forcing a change

## Filing

Notion sync: deferred (Michael, 2026-11-17 — Notion filing set aside for now). GitBook repository publication: published (commit a73f3a5 on main; GitBook "GitBook (./docs)" and "GitBook (./process)" checks both success on that commit).
Live GitBook verification: unavailable; the rendered reader redirects to the GitBook administration app from this environment. Navigation: entry in `process/SUMMARY.md`; destination receipt at `process/analysis-2026-11-17-evaluation-findings-receipt.json`.
Destination-specific failures and recovery action: none for GitBook; Notion deferred.
