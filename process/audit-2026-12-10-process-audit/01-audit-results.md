# 01 — Audit Results: Findings by Category

**Worker 9 (Synthesis), process audit 2026-12-10.** This file reports what the eight worker audits found — completeness, contradictions, unverifiable items. Citations use `[Wn:…]` locators into the worker outputs in this directory. Where the orchestration brief's expectations differed from what a worker actually recorded, the worker's own output is reported and the divergence flagged.

## Overall Verdict

The project's history is **well accounted for on the documentary axis and poorly accounted for on the transcript axis**. Git history is complete and harness-attributed: all 269 `main` commits (267 at W2's `62cd165` snapshot, +2 landing during the audit) are mapped in W2's changes ledger and W7's trace, plus 177 T3 orchestration checkpoint commits accounted for separately; every significant commit cross-checks against the other ledger [W2:snapshot note; W7:method, verification]. The decisions ledger carries 55 dated decision rows plus 5 open/status rows, each with a source locator and deciding-actor classification, plus a standing claim-disposition policy row [W1:ledger; count verified against the file]. Artifact lineage is verified for all nine persona composites, both generated outputs, and the writing/planning chains, with three flags recorded [W8:lineage cross-check]. By contrast, **transcript coverage exists only for 2026-11-29 (coordinator verification) and 2026-12-10 (the synthesis/audit day)**; the core research period (roughly 2026-10-15 → 2026-11-29) has zero Claude Code/Codex/Pi/T3 capture, and no OpenCode/Gemini/Antigravity-store coverage at all [W4:coverage; W5:coverage table; W6:coverage verdict]. Confidence in the documentary record is high (multiple independent sources per claim); confidence in *how* October–November decisions were made with Michael is limited to what `process/` records and commits preserve. Known gaps: four git-silent windows, 77/77 receipts with ≥1 pending destination, one malformed receipt, all claim dispositions pending, and the unbuilt Word deliverable [W7:gap analysis; W3:scale context, web-main, pending table].

## Findings by Category

### Decisions (W1 audit)

- **Complete:** 55 dated decision rows plus 5 status rows (60 total), each with source locator and provenance tag; deciding actors classified into recorded-verbatim Michael, approved/selected Michael, AI-proposal/coordinator-record, and open-awaiting-Michael [W1:method, ledger]. *Note:* the orchestration brief said 51 rows; the actual ledger contains 55 dated rows — recorded here per the file, not the brief.
- **Contradictions:** none found within W1. One brief-level discrepancy: W4 flagged `CORE_DECISIONS.md` as absent from the repo layout [W4:ai-proposals note], but the file **does exist** at the repository root (last touched `b3790a2`, 2026-11-24) and W1 cites it as a valid source with [record:CORE_DECISIONS.md] tags. W4's worker ran inside a `.agent-coordinator` worktree where the root apparently differed; the flag is resolved in W1's favor. The "C01–C08 fully decided" claim remains open (see 08-gaps).
- **Unverifiable (intentionally open, not audit gaps):** D1–D3 standing decisions awaiting Michael; P04–P07 pending proposals; the standing human-verification/disposition policy [W1:status rows]. Git count at W1's read was 260 commits; the brief's 258 matched no counting convention — both discrepancies are recorded, not reconciled by invention [W1:coverage notes; W7:method].

### Changes (W2 audit)

- **Complete:** 267 reachable commits mapped at snapshot `62cd165`, typed mechanically (feature/bug-fix/refactor/schema-version/fixture/test/persona-card/docs/merge/maintenance/record), with linked runs/versions and full-SHA provenance [W2:header, ledger]. W7 independently traced 269 commits on `main` (266 at `7f84af3` + concurrent arrivals) [W7:method].
- **Contradictions:** none between W2 and W7 on content; both reconcile the snapshot growth. Classification is mechanical (paths × message keywords); ~30 GitBook export-sync commits are typed `docs` by that rule [W2:header].
- **Gaps:** commits after W2's `62cd165` snapshot must be appended by any later reader (W2's own instruction); W7 found exactly two such orphaned commits (`503a3bbc`, `a0dad573` — Pi Coordinator coverage-supplement commits) and recommends W2 be regenerated or appended [W2:snapshot note; W7:orphaned commits]. Three concurrent shock/supplement commits landed during the audit window generally — expected, recorded [W7:post-snapshot arrivals].

### Passes & Receipts (W3 audit)

- **Complete:** all run families inventoried with declared status preserved — chamber simulations (round03, chamber00, chamber01 deadlock), rehearsals (one partial with retained deviations, one failed-then-passed), gateway diagnostics, live web routes (one partial 2/3), stress/shock runs (one prepared-never-executed draft), and the 2026-12-10 supplement/synthesis chain [W3:received passes].
- **Issues:** (1) `process/verification-2026-11-24-web-main/notion-upload-receipt.json` is **malformed** (top-level JSON not an object) — `scripts.filing_status` marks all three destinations unreadable [W3:web-main, pending table]. (2) **All 77 machine-readable receipts report ≥1 pending/unknown/unreadable destination** — no destination can currently be claimed synced [W3:scale context]. (3) Schema gaps: stress/shock and edition manifests have no declared `$schema`/version contract; no historical receipt declares `run-filing-receipt-v1` [W3:manifests & schemas].
- **Contradiction (delivery promise vs receipt status):** the Word shock deliverable was authorized and planned under decisions D1–D9 with plan v0.4/v0.5 active, but is **not built** and the D8 unification consultations have no completion receipt [W3:decision record row, pending table; W1:2026-12-10 rows].

### Transcripts (W4–W6 audit)

- **Severe gap:** 2026-10-15 → 2026-11-29 (and 2026-11-30 → 2026-12-09) has **zero** Claude Code capture; `~/.claude/history.jsonl` has zero project references (last activity 2026-10-24) [W4:coverage table, gaps].
- **Codex/Pi coverage:** only 2026-11-29 (4 `codex_exec` sessions, ~6.8 min total, incl. 2 synthetic self-tests) and 2026-12-10 (63 Pi sessions, all T3-dispatched, 05:38–07:39 UTC) [W5:inventory, coverage table]. Codex `session_index.jsonl` and `history.jsonl` are stale — they omit all four Nov-29 sessions; the rollout JSONLs are the authoritative record [W5:inventory, errors].
- **Cross-harness:** T3 holds 82 threads, all within the 2026-12-10 05:29–07:39 UTC window (~2h10m); status mix 48 completed / 12 idle / 9 running / 7 interrupted / 5 failed / 1 waiting; models split 63 qwen / 18 antigravity-Gemini / 1 claude-haiku [W6:T3 section]. OpenCode: 10 sessions, all for a different project. Gemini/Antigravity standalone stores: empty for this project. Disabled harnesses: **five** (Cursor, Grok Build, fx, Kiro, Muse), not the three the brief listed [W6:coverage table].
- **Coverage verdict:** October–November research history relies **entirely** on git/process records/artifacts; no harness transcripts exist for that period, so transcript-level verification of AI decisions is possible only for the Dec-10 window plus the Nov-29 verification day [W6:coverage verdict, implications; W4:gaps].

### Commit-History Trace (W7 audit)

- **Complete:** 269 commits on `main` fully attributed (210 direct mkant18-identity, 20 Claude Code, 12 mkant18 merges, 11 Pi coordinator, 10 PR merges, 4 Cursor, 2 Gemini), plus 177 off-main T3 checkpoints across 70 threads [W7:method, distribution]. Machine-generated shock-run commits under Michael's git identity are flagged as operator-runtime output, not human authorship [W7:verification].
- **4 git-silent windows** (no commits, and no in-repo dated artifacts either): 2026-10-16→19 (3 d), 2026-10-19→2026-11-17 (**29 d, largest**), 2026-11-19→23 (4 d), 2026-11-25→2026-12-07 (12 d). Weekly cadence confirms zero-commit weeks W44–W46 and W49 [W7:gap analysis].
- **2 orphaned entries:** `503a3bbc`, `a0dad573` landed after W2's snapshot; not anomalies, but W2 needs an append [W7:orphaned commits].
- **Decision linkage:** *not* verified against W1 — W1 was absent from the audit directory when W7 ran, so every decision cross-link carries `[trace: W1 unavailable]` and the coordinator must re-run the cross-check. The orchestration brief's claim that "all 51 rows linked or marked open" is **not supported by W7's output** and is not adopted here [W7:method, verification]. W1's own ledger does carry commit SHAs for its decision rows, so a manual re-link is feasible [W1:ledger].

### Artifacts & Versions (W8 audit)

- **Complete:** nine persona composites, v0.1 cards (cutoff 2026-10-14), adopted 2026-10-15 via `roster-adoption-2026-10-15.md`; **never revised since adoption**; machine registry (`agents/persona-registry-v1.json` + nine cards) added 2026-11-17, LF-verified [W8:personas, LF verification].
- **Generated outputs:** PDF planning document v0.1 (superseded, preserved by design) and DOCX v0.2 (current); both binary-pinned; lineage verified [W8:generated outputs].
- **3 lineage flags:** `unverified-lineage` — deliverable plan v0.1–v0.4 committed only in batch freeze `770c1c8` (no per-version producer records); `version-mismatch` (cosmetic) — personas-root GitBook mirrors carry README "home v0.1" over byte-identical deep-home v0.2 content; `version-gap` — chamber-visualization workplan chain starts at v0.2 with no recorded v0.1 [W8:lineage cross-check].
- **Frozen inventory verified:** `rounds/` untouched (7+7 files, historical headers); LF pins and `-text`/binary markers on historical process artifacts all present and correct [W8:frozen inventory].
- **Additional flags:** most `docs/*.md` carry no version header (version truth rests on commit history); `t3.json` untracked at repo root with no provenance record; round03 exists only as process records, not under `rounds/` [W8:audit gaps].

## Contradictions & Anomalies

1. **Stale harness records:** Codex `session_index.jsonl` (3 threads, last 2026-10-24) and `history.jsonl` (5 entries) omit all four 2026-11-29 sessions [W5:inventory].
2. **Path deviations:** Truth Defenders pass-2 work wrote to nonstandard `pass2-portable-truth-defenders/` — visible in transcripts and in commit `08a1eb4`; flagged for follow-up [W5:known gaps; W2:commit 08a1eb4].
3. **Incomplete incidents:** the T3 server restart (~06:51 UTC, 2026-12-10) killed Independent Reviewer batches 1–3 mid-work; resume/retry chains were required (batch 1 needed three further attempts) [W5:errors; W6:T3 section]. The Claude Code Nov-29 diagnosis session `cee287c2` also ended incomplete and was recorded, not repaired [W4:coverage].
4. **Unverified lineage:** shock-document deliverable plan v0.1–v0.4 batch-committed without per-version producer records [W8:lineage flags].
5. **Malformed receipt:** `verification-2026-11-24-web-main/notion-upload-receipt.json` [W3:web-main].
6. **Brief-vs-record divergences (this synthesis):** W1 has 55 dated rows (brief: 51); W7 did not verify decision linkage (brief: verified); five disabled harnesses (brief: three); 269 commits (brief: 258/267); W4's CORE_DECISIONS.md absence flag resolved — the file exists [W1:ledger; W7:verification; W6:coverage; W7:method; existence check at root, last touched `b3790a2`].

## Unverifiable Items

- **Michael's claim disposition for chamber01** — disposition register shows every row "Human verification pending"; nothing retained or adopted [W3:chamber01 dispositions].
- **Oct–Nov research exchanges (Michael ↔ AI)** — no harness transcripts exist for that period; exchanges must be inferred from `process/` records, commits and artifacts, and the audit says so explicitly rather than implying transcript-level verification [W6:coverage verdict; W4:gaps].
- **Notion/GitBook sync completion** — all 77 receipts show ≥1 pending destination; legacy strings are unvalidated declarations; no independent rendered-destination confirmation exists in the audit [W3:scale context, caveats].
- **Stress/shock memo approval** — all memos marked unchecked/pre-freeze; the stress packet was never frozen by Michael; no Michael sign-off on any memo appears in the audit [W3:stress/shocks rows].
- **Word shock deliverable completion** — authorized under D1–D9; planned (plan v0.4/v0.5), not built; no receipt [W3:decision record row].
- **CORE_DECISIONS.md "C01–C08 fully decided"** — W1 cites the file's "Confirmed constraints" section for the 2026-11-19 worktree decision, but the audit did not independently verify the full C01–C08 content as decided; treated as recorded-in-file, not independently attested [W1:2026-11-19 rows].

## Audit Methodology Note

- 8 workers (read-only) scanned: git history (267–269 commits on `main`, 177 T3 checkpoint refs), 4,659 `process/` files with 117 top-level records and 77 machine receipts [W3:scale], 5 harness session stores (Claude JSONL, Codex rollouts, Pi sessions, T3 server API, OpenCode SQLite), Gemini/Antigravity caches, and all versioned artifacts under `writing/`, `personas/`, `agents/`, `docs/`, `output/` [W4–W8:method sections].
- Findings tagged with provenance: `[trace:SHA]`, `[record:path]`, `[transcript:harness/session]`, `[artifact:flag]`.
- No source files or worker outputs were modified; audit outputs went only to this new directory [W2/W3/W4/W5/W6/W7/W8:rules statements].
- Concurrent shock-run activity during the audit grew the commit count (266→269 on `main`); this is expected and recorded [W7:post-snapshot arrivals].
