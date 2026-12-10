# Run plan: Scenarios 2 and 3 through the Scenario 1 pipeline

Planner: Opus. Plan only; nothing in the repo was edited. Written December 10, 2026.
Grounding read: AGENTS.md; writing/plan/outline-three-shocks-2026-12-08-v3.md; writing/plan/deliverable-plan-shock-document-2026-12-10-v0.4.md and v0.5.md; process/decision-2026-12-10-shock-document-deliverable.md (D1-D9); docs/sop-three-shocks-multi-agent.md; docs/stress-test-ars-shocks.md; docs/ars-portable.md; process/setup-2026-12-08-shocks-exploratory/ (packet.json, supplement/README.md, synthesis/, review/); writing/deliverable/ (Scenario 1 v0.1-v0.11, unified-beliefs/); process/setup-2026-12-10-scenario-1-opus-pass/; process/setup-2026-12-10-scenario-1-sources-verification(.md); process/revision-2026-12-10-scenario-1-economist-pass/; process/audit-2026-12-10-process-audit/08-gaps.md; the scratch advisor-brief.md, plan/economist-ready-plan.md, research/ and helper scripts; git log.
Skill routing: skill_route was called on this task (top: figure-it-out 0.77, work-playbooks 0.74, academic-pipeline 0.51; not degraded). No skill was loaded: the task is a bounded planning brief with the method already fixed by the project's SOP. The plan's ARS step uses the project's pinned route by project rule, not by router choice (the router missed ARS in Scenario 1: process/setup-2026-12-10-scenario-1-sources-verification/skill-router-miss-log.md).

Nothing below forecasts or rates the research content. All time and compute statements are in stage terms.

---

## 1. What already exists for Scenarios 2 and 3

Scenario N is Shock N of outline v3. Scenario 2 = "The money and the buyers move" (branches 2a shared vendor failure reprices risk; 2b clients bypass the billable hour). Scenario 3 = "The rule-makers move" (3a courts require certified verification; 3b a privilege ruling; 3c AI-native firms are allowed), plus the stress question, whose full nine-persona treatment plan v0.5 puts once, in Scenario 3.

### 1.1 Persona runs: complete for all three shocks (no new run is needed for coverage)

Every persona memo already argued all three shocks. Files (all under process/setup-2026-12-08-shocks-exploratory/):

| Generation | Path | Covers S2/S3? |
|---|---|---|
| Frozen packet (map, duty statement, shocks, evidence sheet E1-E8) | packet.json (id shocks-exploratory-pre-freeze-2026-12-08; still exploratory, not frozen by Michael) | yes |
| Pass 1 (local Qwen via chamber_shocks, gated) | pass1/round1/<persona>.md (8 personas), pass1-truth-defenders-100turns/round1/truth-defenders.md; logs/, receipts/, failures/, manifest.json | yes |
| Pass 2 (portable route, self-revision) | pass2-portable/<persona>/memo.md + refs.json + receipt.json (8), pass2-portable-truth-defenders/truth-defenders/memo.md (+ geopolitical-hawks memo.attempt1.md kept) | yes |
| Edited generation | edited/<persona>/memo.md (9) | yes |
| Coverage supplement (D7; pi/openrouter/qwen4-35b-a3b, recorded SOP rule-2 deviation) | supplement/<persona>/memo.md, refs.json, receipt.json, gate.json; README.md | Shock 3 only (none owed for Shock 2) |
| Reviews | review/pass1.5-gemini-4-hydrogen-and-qwen4.md, review/pass2.5-qwen4-35b-a3b.md, review/independent-synthesis-note-batch{1,2,3}.md | yes |
| Cross-persona synthesis (Qwen) | synthesis/cross-persona-synthesis-qwen4-35b-a3b.md: Part 2 (Shock 2, line 136) and Part 3 (Shock 3 + stress, line 241) | yes |

Supplement cells relevant here (supplement/README.md, "Owed branches"): Shock 2: none (each persona argued both branches in the blind run). Shock 3: 3a Disruptors; 3b Builders, Displaced, Environmental Critics, Geopolitical Hawks, Humanists, Safety Community; 3c Power Critics, Truth Defenders. Matrix status there: complete.

### 1.2 Unified-belief sheets: complete for all branches

writing/deliverable/unified-beliefs/{builders,displaced,disruptors,environmental-critics,geopolitical-hawks,humanists,power-critics,safety-community,truth-defenders}.md (D8, Phase 1b). Each has 2a, 2b, 3a, 3b, 3c sections (Geopolitical Hawks and Power Critics organize by shock rather than branch: "## Shock 2", "## Shock 3"). Rough size from a quick word count: Shock 2 about 470-650 words per sheet, Shock 3 about 800-970 words per sheet. Stress-question answers are locatable on all nine sheets (Scenario 1 v0.11 note b25 lists them: builders.md:11; disruptors.md:142; displaced.md:161; environmental-critics.md:123; geopolitical-hawks.md:143; humanists.md:7; power-critics.md:135; safety-community.md:147 (heading); truth-defenders.md:17). Builders, Humanists and Truth Defenders have no separate stress heading.

Known sheet defect to carry over: supplement status is not always in the sheet heading (Scenario 1 found truth-defenders.md:21 and disruptors.md:12 unlabeled). For Shock 3 the [SUPP] tags must come from the supplement/README.md matrix, not from sheet headings.

### 1.3 Evidence

- Packet evidence sheet E1-E8 (pre-freeze, never approved by Michael). Shock 2 memos lean on E1, E3, E4, E5; Shock 3 memos on E1, E2, E3, E8.
- A quick parse with the Scenario 1 extraction logic (heuristic, not a registry) found persona-added outside links in the Shock 2 and Shock 3 sections, e.g. crosby.ai/blog/ai-agent-insurance, artificiallawyer.com (Crosby interview), finance.yahoo.com and reinsurancene.ws (Testudo), insurancebusinessmag.com (Lloyd's-backed cover), dig-in.com, jdsupra.com (two), lawsitesblog.com (ABA 512), blog.tmcnet.com, techcrunch.com (Crosby launch, E8), azcourts.gov (Alternative Business Structures), abovethelaw.com (three, incl. Heppner/Warner rulings), doi 10.56201/jlgp.vol.10.no3.2025.pg150.176, doi 10.1093/jla/laae003 (Dahl, E2), and a Safety Community "R6" with no URL. Order of size: roughly a dozen distinct sources for Shock 2 and under twenty for Shock 3, several shared with Scenario 1's S01-S21. The real count comes from Stage 2.

### 1.4 What does NOT exist for Scenarios 2 and 3

- No draft (no writing/deliverable/scenario-2-* or scenario-3-*).
- No source registry, refs.json, receipt.json, claims-by-source.json or content audit (Scenario 1's receipt covers Shock 1 sections only).
- No advisor brief, humanizer pass, style review, fidelity audit, tokcheck, URL audit, footnote check, Word render.
- No process record, Notion mirror or GitBook filing.
- No shared background page; Scenario 1's Primer and "The panel" table currently carry material that D9 assigns to the shared 1-page background.

### 1.5 Scenario 1 state this plan builds on

On disk: v0.1-v0.11 (.md) and v0.11.docx; v0.11 untracked, uncommitted (git status). v0.12 is not on disk at time of reading; the uncited-claims research for it sits in scratch only (scratchpad/research/web-refs.json W1-W7 and web-receipt.json, all seven "verified" by resolver or link, plus downloaded pages in research/dl/). The helper gates used for v0.11 also live in scratch only: scratchpad/{fncheck.py,urlaudit.py,wc.py,sent.py} and scratchpad/docxbuild/build.js (node "docx" renderer). The repo holds tokcheck.py and tokcheck-v0.11.py. Scratch can be cleared; Stage 0 copies these into the repo run folders.

Scenario 1 step map (what each version added), used as the template below:

| S1 version | Step | Actor |
|---|---|---|
| v0.1 | Analysis condensed from nine unified sheets, E-tokens only | coordinator (Opus) |
| v0.2 | Humanizer pass (skill-router -> humanizer); E7 marker restored | Opus + humanizer skill |
| v0.3 | Haiku humanizer pass | Haiku |
| v0.4 | Magazine-register rewrite | Fable sub-agents |
| v0.5 | Edit-only pass, about 25% shorter, 1c regrouped | Fable sub-agents |
| v0.6 | House-style line edit (NYT/WSJ/Economist notes), style review, fidelity audit | Opus editor + separate reviewers |
| v0.7 | Fidelity-audit and style-review fixes | Opus |
| v0.8 | Three Haiku humanizer passes A/B/C, Opus merge review, fidelity audit | Haiku x3, Opus |
| v0.9 | Sources restored: registry S01-S21, ARS verify x2, four content auditors, footnotes, Citations, Methods, check-memo | coordinator, Sonnet 5.5 auditors x4 |
| v0.10 | Plain-English primer from an advisor brief | Opus advisor + writer |
| v0.11 | Economist-ready copy pass: panel table, b-notes (sheet locators), two-layer layout and appendix, short-form notes, American dates, counting language; DOCX render | Opus writer, four read-only audit agents |
| v0.12 | Uncited-claims research (W-sources) | in progress |

Lessons that change the order for 2 and 3: (a) v0.2-v0.8 lost every source because the draft carried only E-tokens; sources were rebuilt at v0.9. Build the registry and footnotes before any style pass. (b) Seven style passes before length was measured; v0.11 analysis is 1,345 words against about 1,080 (D9). Set the length target in the first draft and measure at every gate. (c) The v0.11 audit produced 14 UNCITED items and many "partly supported" attributions; drafting with sheet locators from v0.1 catches these early. (d) Several gate scripts lived in scratch.

---

## 2. Decisions Michael makes before or during the run

Ask once, with these defaults, as a one-page decision sheet at Stage 1. Nothing marked "Michael" starts without his word.

| # | Decision | Default if he agrees | When needed |
|---|---|---|---|
| M1 | Go-ahead for Scenario 2 and 3 production on this plan (repo writes under writing/deliverable/ and process/) | as planned | before Stage 0 |
| M2 | Persona runs: confirm no new persona runs (matrix complete). Any new persona text (e.g. to fill a gap found later) needs local Qwen on the PC (SOP rules 2 and 6, his explicit go-ahead per task) or an explicitly recorded deviation like D7/D8 | no new runs | before Stage 3 |
| M3 | Version ladder: compressed ladder (section 3, same step types, sources first) or a replica of Scenario 1's v0.1-v0.12 sequence | compressed | before Stage 3 |
| M4 | Shared background page: move the two questions, persona-panel explanation, panel table, map definition, [SUPP] explanation and the meaning of "verified" out of the scenario primers into one shared page; retrofit Scenario 1 accordingly (a new Scenario 1 version) | yes | before Stage 3 |
| M5 | Map definition wording (he owns it; must match his methodology section). Candidate is the v0.11 sentence sourced to outline v3 lines 9 and 12 | v0.11 sentence | Stage 3 |
| M6 | Source ID scheme: one global registry (S01-S21 keep their IDs when reused; new sources S22 onward) vs per-scenario IDs | global registry | Stage 2 |
| M7 | Evidence approval per scenario: accept the located sources and the auditors' over-reading findings (as the open S1 proposal "accept the locators found for E4-E6") | his review | after Stage 2 |
| M8 | [SUPP] form: keep [SUPP] inline on every supplement-based attribution (D7) | keep | Stage 3 |
| M9 | b-notes (sheet locators per paragraph) as in S1 ruling 3, or one locator table in Methods | as S1 (b-notes) | Stage 3 |
| M10 | Do notes, Citations and Methods count against the 27-page cap? (open since S1 v0.9; decides whether the appendix moves to a companion file) | his ruling | before Stage 8 |
| M11 | Length cuts: approve or reject each ranked cut-list item per scenario | his ruling | Stage 8 |
| M12 | Headline and standfirst per scenario (S1 kept its title; ruling 9) | keep "Scenario N — <shock title>" | Stage 8 |
| M13 | Uncited claims: accept new W-sources or cut the sentence | his ruling | Stage 9 |
| M14 | Claim dispositions (retain/revise/reject with reasons) for every retained factual or legal claim; v1.0 only after this | required | after Stage 10 |
| M15 | Legal-source register: whether new legal sources (court rulings on privilege, Arizona ABS page, rule changes) also go into sources/ with templates/legal-source.md | flag only | Stage 2 |
| M16 | Filing: process records, Notion mirror, commit/branch/push, GitBook Git Sync, live-render check | his go-ahead | Stage 12 |
| M17 | Renderer: node docx build.js (used for v0.11.docx) vs python-docx in ~/.venvs/docx-render (D5) | build.js, persisted in repo | Stage 11 |

---

## 3. Version ladder (compressed default; same step types as Scenario 1)

Per scenario N in {2, 3}; <D> = the date the file is written (YYYY-MM-DD). No version number is ever reused; history files are never edited.

| Version | Scenario 1 step(s) it replaces | Content |
|---|---|---|
| v0.1 | S1 v0.1 + v0.9 + b-notes of v0.11 | First draft from the sheets, with numeric source footnotes, Citations, Methods stamp line and sheet-locator b-notes from the start, at the D9 length |
| v0.2 | S1 v0.2, v0.3, v0.8 | Three Haiku humanizer passes in parallel, Opus merge |
| v0.3 | S1 v0.4, v0.6, v0.10 | Opus house-style line edit (Economist notes) with plain-English scenario primer from an advisor brief |
| v0.4 | S1 v0.5, v0.7 | Fidelity and style fixes; Fable edit-only cut pass if over length |
| v0.5 | S1 v0.11 | Economist-ready copy pass, two-layer layout, appendix |
| v0.6 | S1 v0.12 | Uncited-claims research applied |
| v0.6.docx | S1 v0.11.docx | Word render |
| v0.7 (if needed) | none | Cross-scenario consistency fixes |
| v1.0 | none | Only after Michael's claim dispositions (M14) |

If Michael chooses the replica ladder (M3), stages 4-6 split into the S1 sequence one-for-one; gates stay the same.

---

## 4. Numbered run plan

Two lanes, L2 (Scenario 2) and L3 (Scenario 3), run side by side from Stage 2 to Stage 11. "Auto" = autonomous once M1 is given. Every stage ends with the gates listed for it (section 5) and a changelog line.

### Stage 0. Freshness, freeze and tool persistence (Auto, after M1)
- Do: git fetch; ff-only merge only if existing work stays intact (AGENTS.md); confirm untracked S1 files are untouched; python3 -m scripts.ars_portable check (pin 140a4d60ec04, clean tree).
- Create process/setup-<D>-scenarios-2-3-pipeline/ with:
  - inputs-sha256.txt: sha256 of packet.json, all nine unified-beliefs sheets, all nine agents/persona-*-v0.1.json cards, outline v3, plan v0.5, decision record, supplement/README.md, every memo/refs/receipt under process/setup-2026-12-08-shocks-exploratory/, Scenario 1 v0.1-v0.11 (+ v0.12 if present) and every file in process/setup-2026-12-10-*/ and process/revision-2026-12-10-*/ (aggregate hash as in S1 sha256s.txt).
  - scripts-used/: copies of scratchpad fncheck.py, urlaudit.py, wc.py, sent.py, docxbuild/build.js (+ package.json), and tokcheck-s23.py (see Gate G4), each with its own sha256.
- Output: the folder above. No draft text.

### Stage 1. Decision sheet to Michael (Auto to write; Michael to answer)
- Output: scratch decision sheet only (not a repo file unless he asks): M1-M6, M8, M9, M15, M17 with defaults. Stages 2 can start on M1 alone; Stage 3 waits for M2-M5, M8, M9.

### Stage 2. Source registry, ARS verification and content audit (Auto; L2 and L3 in parallel)
Inputs: memos of all four generations for that shock (pass1, pass2, edited, supplement), their refs.json/receipt.json/Citations tables, packet evidence sheet.
- 2.1 Extract: adapt scripts-used/reg.py and reg2.py from the S1 sources folder (their shock1() selector becomes shockN(); supplement section matching 2[ab] / 3[abc]; for Shock 3 also the stress-question section, which Scenario 3 carries). Resolve persona-local N-/L-/R-/S- numbers per persona as S1 did. Output refs-provenance.json and claims-by-source.json (the exact memo sentences that rely on each source). Flag link-less references (e.g. Safety Community R6) as "not located" rather than guessing.
- 2.2 Resolver check 1: python3 -m scripts.ars_portable verify --refs refs-1-initial.json --out receipt-1-initial.json.
- 2.3 Content audit: four fresh-context auditors per scenario (S1 used Claude Sonnet 5.5, general-purpose; keep the same model and the same prompt text for comparability, only source group and report path vary). Rules as S1: quote the source, no inference from titles, no support mark without reading the passage. Output audit-A.md ... audit-D.md.
- 2.4 Locate and resolver check 2: update to refs.json (old copy kept as refs-1-initial.json), python3 -m scripts.ars_portable verify --refs refs.json --out receipt.json. This receipt is the scenario's own receipt (Gate G1 runs against it, never against the S1 receipt).
- 2.5 please-review.md: items not confirmed (publisher blocks, abstract-only reads, mirrors, the S1 note that ABA 512 blocks automated access). Over-reading findings listed for Michael (M7).
- Outputs, per scenario N: process/setup-<D>-scenario-N-sources-verification/{refs-1-initial.json, receipt-1-initial.json, refs.json, receipt.json, refs-provenance.json, claims-by-source.json, audit-A.md, audit-B.md, audit-C.md, audit-D.md, please-review.md, scripts-used/}.
- Global registry (M6 default): process/setup-<D>-scenarios-2-3-pipeline/source-registry.json mapping every S-ID to its URL/DOI and to the scenarios that cite it; S01-S21 reuse their IDs; new IDs from S22, never reused.
- Michael: M7 (evidence approval) and M15 at the end of this stage. Drafting may begin before M7, but nothing is "verified" beyond the receipt and audits.

### Stage 3. Shared background page and scenario advisor briefs (Opus advisor; Auto after M4/M5)
- 3.1 Shared background (one page, about 250 words, D9): the two questions; the fixed duty with the single Scenario 3 test case; the panel (composite viewpoints, AI-played, wrote alone, assumed the shock, agreement is not evidence); the map sentence (M5); what [SUPP] means; what "verified" means. Built only from S1 v0.11 Primer text, outline v3 and the cards. The nine-row panel table (126 words in S1) does not fit inside 250 words; place it per M10 (default: the background page's companion table, outside the word count only if Michael rules so; else into his methodology placeholder). Output: writing/deliverable/shared-background-<D>-v0.1.md.
- 3.2 Advisor brief per scenario (as scratchpad/advisor-brief.md for S1): shorthand inventory for that shock (e.g. "vendor", "correlated failure", "fixed-fee panel", "certification", "work product", "ABS", "Rule 5.4", "sandbox"), slop risks, rules, and the branch/word budget. Output: process/setup-<D>-scenario-N-opus-pass/advisor-brief.md.
- Advisor does not edit; writer edits.

### Stage 4. v0.1 draft from sheets with sources from the start (Opus writer; L2, L3 in parallel)
Inputs: the nine sheets (shock sections and, for L3, stress answers), supplement/README.md matrix, the scenario receipt.json and claims-by-source.json, shared background v0.1, advisor brief, plan v0.5 structure.
Structure (plan v0.5, per scenario): scenario primer about 180 words (shock, branches assumed, the common questions, the coverage note naming supplement branches) -> branch sections with every persona named inside each branch with its unified position, coalitions by named membership, divergences with cause labels a1/a2/b/c/d/e, never counted -> cross-cutting themes plus stress-question linkage for this shock -> [MICHAEL COMMENTARY — Scenario N — target 3 pp] with prompt bullets from that scenario's divergences -> appendix (Notes, Citations, Methods with the stamp line first, About this draft).
- L3 additionally carries the full nine-persona stress treatment, compactly (plan v0.5), and links back to Scenarios 1 and 2.
- L2 links to Scenario 3 for the stress test case; both link to Scenario 1 where a mechanism repeats (e.g. local-model migration and residency; correlated gate errors) by "see Scenario 1, branch 1b", never by restating it.
- Footnotes: numeric notes per source in first-use order; b-notes per paragraph with sheet file:line locators (M9); short-form repeats from the start ("see note N").
- [SUPP]: L2 none; L3 tags on Disruptors (3a), Builders, Displaced, Environmental Critics, Geopolitical Hawks, Humanists, Safety Community (3b), Power Critics, Truth Defenders (3c), each carrying the skip reason per D7 where the full tag is used.
- Output: writing/deliverable/scenario-N-draft-<D>-v0.1.md. Gates G1-G8, G10.
- Fidelity audit (separate Opus reader): process/setup-<D>-scenario-N-opus-pass/v0.1-fidelity-audit.md.

### Stage 5. v0.2 humanizer (Haiku x3 + Opus merge; Auto)
- Load humanizer only after skill_route on the turn text (CLAUDE.md); S1 route was skill-router -> humanizer 0.94. Apply copy rules from scratchpad/advisor-brief.md section 3 (no thesis/forecast drift, no list-paragraphs, no added contrasts, no inflated framing, no announcing structure, AI-lean word list, no synonym cycling, single hedges, no punchy closers; "we"/"I" banned; humanizer's "add soul, use I" rejected). Do not run third-party audit scripts from cloned skill repos.
- Three Haiku passes in parallel on v0.1 (A, B, C), each told: footnote markers, [SUPP], URLs, marks, persona names and "not established" are frozen.
- Opus merge review (as v0.8-opus-review.md): best/worst rewrites, swapped tics, meaning drift; merge into v0.2.
- Outputs: process/setup-<D>-scenario-N-opus-pass/{v0.2-haiku-A.md, v0.2-haiku-B.md, v0.2-haiku-C.md, v0.2-opus-review.md, v0.2-fidelity-audit.md, tokcheck-v0.2.txt}; writing/deliverable/scenario-N-draft-<D>-v0.2.md. Gates G1-G10.

### Stage 6. v0.3 house-style line edit and plain-English primer (Opus editor; Auto)
- Inputs: style-economist-notes.md (and NYT/WSJ notes for reference) from process/setup-2026-12-10-scenario-1-opus-pass/, advisor brief.
- Style review by a separate read-only Opus reviewer (top 12 by payoff). Editor applies; changelog maps every changed sentence to an item.
- Outputs: process/setup-<D>-scenario-N-opus-pass/{v0.3-style-review.md, v0.3-editor-changelog.md, v0.3-fidelity-audit.md, v0.2-to-v0.3-text-diff.txt}; writing/deliverable/scenario-N-draft-<D>-v0.3.md. Gates G1-G10.

### Stage 7. v0.4 fidelity fixes and length (Opus; Fable edit-only optional; Auto)
- Apply audit and style-review findings. If the analysis is still over about 1,080 words, one Fable edit-only pass (cut, join, reorder; no rewording of positions), as S1 v0.5.
- Cold reader (fresh Opus, sees only the reader layer of v0.4 and the shared background, never the sheets): lists undefined terms, unclear attributions, places a newcomer gets lost. Output process/setup-<D>-scenario-N-opus-pass/v0.4-cold-read.md. This replaces S1's late shorthand inventory.
- Outputs: v0.4-editor-changelog.md, v0.4-fidelity-audit.md, v0.4-cold-read.md, word-counts-v0.4.txt, ranked cut list; writing/deliverable/scenario-N-draft-<D>-v0.4.md. Gates G1-G10.

### Stage 8. v0.5 Economist-ready copy pass (Opus writer + read-only audit agents; Auto for drafting, Michael for M10-M12)
- Same item list as scratchpad/plan/economist-ready-plan.md, minus what is now shared: two layers (reader layer; appendix "sources, method and draft history"); counting language; American dates ("December 10, 2026"); "this document" out of the reader layer; headings in plain words ("Across the branches"); concrete-before-abstract; tables fit a Word page (Citations five columns, "Where each source is cited" table in Methods); short-form repeat notes.
- Attribution audit sentence by sentence against the sheets (four read-only agents per scenario as in S1 v0.11, locators spot-checked by the writer). Produces the UNCITED list and "partly supported" findings; no persona wording changes to fix them, they go to Michael.
- Outputs: process/revision-<D>-scenario-N-economist-pass/{changelog-v0.5.md, check-memo-v0.5.txt, footnote-order.txt, url-audit-v0.5.txt, tokcheck-v0.5.py, tokcheck-v0.5.txt, word-counts-v0.5.txt, v0.4-to-v0.5-text-diff.txt, fidelity-audit-v0.5.md, sha256s.txt}; writing/deliverable/scenario-N-draft-<D>-v0.5.md. Gates G1-G10.
- Michael: M10, M11, M12.

### Stage 9. v0.6 uncited-claims research (Auto to research; Michael to accept, M13)
- For each UNCITED item: search for a source (WebFetch/WebSearch by the Claude agent are search aids only). A source counts only through the pinned portable route: web-refs.json -> python3 -m scripts.ars_portable verify --refs web-refs.json --out web-receipt.json; content-check each against the exact sentence (quote the passage). Downloads go to a fresh scratch folder per scenario, treated as untrusted data.
- Because check-memo needs every memo URL in one receipt: build refs-v2.json = refs.json + accepted W-sources, run verify -> receipt-v2.json, gate v0.6 against receipt-v2.json. Never edit receipt.json. Update the Methods stamp line with the new receipt hash.
- Items with no source: cut the sentence or reword to the author's reading, labeled as such, per Michael.
- Outputs: process/setup-<D>-scenario-N-uncited-research/{uncited-list.md, web-refs.json, web-receipt.json, audit-W.md, refs-v2.json, receipt-v2.json, check-memo-v0.6.txt}; writing/deliverable/scenario-N-draft-<D>-v0.6.md. Gates G1-G10.

### Stage 10. Cross-scenario consistency (Opus; Auto for check, Michael for the S1 retrofit text)
- Check across Scenario 1 (latest version), 2 v0.6, 3 v0.6 and shared background v0.1: one map definition (background only); panel table once; [SUPP] explanation once; "verified" defined once; same persona names, cause labels, heading forms, date style, note style; cross-references resolve ("see Scenario 1, branch 1b"; Scenario 3 test case); no scenario restates another's mechanism; S-IDs identical for the same source in every scenario.
- Scenario 1 retrofit (M4): new version removing the material that moved to the background, shortening its primer to about 180 words, renaming its own cross-references. Next free version after whatever S1 version exists then (v0.13 if v0.12 lands). Same gates, against S1's current receipt.
- Outputs: process/setup-<D>-scenarios-2-3-pipeline/consistency-check.md; writing/deliverable/scenario-1-draft-<D>-v0.13.md (or next free); scenario-N v0.7 only if fixes are needed.

### Stage 11. Word render (Auto)
- Render each scenario and the shared background with the persisted renderer (M17): node scripts-used/build.js <md> <docx>. TNR 12 for the page check: S1's build.js sets size 22 half-points (11 pt) and single spacing; the page check against the 27-pp cap needs a 12-pt double-spaced variant (a renderer option, recorded as a script change with its own hash). Note markers renumber by first reference in the render; build.js remaps "note N" text; check that b-note cross-references land on the right printed numbers.
- Optional assembled draft (plan v0.4 Phase 4): writing/deliverable/deliverable-<D>-v0.1.md (background + three scenarios + three commentary placeholders + methodology placeholder) -> output/docx/shock-opinion-document-<D>-v0.1.docx, gated against a combined receipt (refs union of all scenarios, verify -> receipt-combined.json, check-memo on the assembled file).
- Outputs: writing/deliverable/scenario-N-draft-<D>-v0.6.docx (or v0.7), shared-background-<D>-v0.1.docx; process/.../page-count-<D>.txt (rendered page count with placeholders visible).

### Stage 12. Filing (Michael's go-ahead, M16; nothing here is autonomous)
- Process records via python3 -m scripts.new_process_record for each run folder (setup-<D>-scenarios-2-3-pipeline, setup-<D>-scenario-N-sources-verification, setup-<D>-scenario-N-opus-pass, revision-<D>-scenario-N-economist-pass, setup-<D>-scenario-N-uncited-research), with sha256 blocks, decisions vs proposals, limitations, and the filing block left pending.
- Outstanding Scenario 1 filing debt to clear in the same go (from economist-ready-plan item 13 and the S1 records): v0.10 and v0.11 have no process record entry; process/setup-2026-12-10-scenario-1-sources-verification.md says "Notion mirror not written"; its filing block is all pending; revision-2026-12-10-scenario-1-economist-pass/ has no .md record; v0.11 .md/.docx and that folder are untracked.
- process/SUMMARY.md and writing/SUMMARY.md entries.
- Notion mirror under the parent named in the S1 record, with read-back receipt.
- Branch (claude/<topic>), commit with the attribution lines, push; PR; Michael merges. GitBook Git Sync (writing/ and process/ are mapped in gitbook-docs.yaml); live-render check.
- Three separate receipts: Notion read-back, GitHub publication, live GitBook render; each stays pending until confirmed.

### Stage 13. Claim dispositions and v1.0 (Michael, M14)
- Claim-disposition register per scenario (retain/revise/reject with reasons), covering S-sources, W-sources, the "partly supported" attributions and the UNCITED list. v1.0 of each scenario only after this.

---

## 5. Gates (run on every new draft file; save output in that stage's folder)

| Gate | What | Pass condition |
|---|---|---|
| G1 check-memo | python3 -m scripts.ars_portable check-memo --memo <draft> --receipt <that scenario's own receipt> | passed: receipt intact, pinned 140a4d60ec04, at least two resolvers answered, Citations and Methods present, every URL in the receipt with the same mark. Scenario 2 and 3 each get a NEW receipt (Stage 2); later receipt-v2 (Stage 9); combined receipt for the assembled document. Never gate S2/S3 against S1's receipt |
| G2 URL audit | urlaudit.py regex https?://[^\s<>()\]|]+; flag ?, #, &, utm_, ref=, source=, srsltid, gclid, fbclid, msclkid, :~:text= and AI-tool names (claude, anthropic, openai, chatgpt, gpt, copilot, gemini, perplexity, bing, mistral, llama, deepseek, grok, poe, phind) | 0 flagged; every unique URL in the receipt; all unique URLs in the Citations table; no URL in the reader layer; every URL line carries verified/unverified. Non-URL AI-tool mentions listed: disclosure in Methods is allowed (D3); private links (e.g. the skill-router GitHub issue) never enter a draft. Content mentions (a source that tests ChatGPT) are allowed |
| G3 footnote order | fncheck.py | numeric markers first appear in order 1..n, no gaps, each defined once, no orphan definitions; b-notes b1..bn in order; short-form notes point to an earlier full note with the same S-ID and carry no URL |
| G4 tokcheck | tokcheck-s23.py OLD NEW, generalized from tokcheck-v0.11.py: persona list; FIXED tokens ([SUPP], [COVERAGE SUPPLEMENT], "not established", "verified", "unverified", E1-E8, "signpost", "the map", "this document", "all nine", "every persona", scenario cross-refs); per-branch persona-name sets (2a, 2b / 3a, 3b, 3c, stress); likelihood list (more likely, likely, probably, inevitabl, bound to, will almost, certainly, unlikely, odds) | likelihood = 0; per-branch persona sets unchanged (a dropped name is a lost position); [SUPP] count equals the supplement matrix (S2: 0; S3: one per supplement attribution); every other difference listed in the changelog as expected |
| G5 history sha256 | recompute the Stage 0 list | every earlier version of every scenario, S1 run folders, sheets, packet and memos unchanged; new sha256s.txt per stage |
| G6 sentence diff | sent.py old new | every changed sentence maps to a changelog item; unmapped changes reverted |
| G7 word counts | wc.py | primer about 180; analysis to end of "Across" about 1,080 per scenario (D9); recorded every stage with the over/under figure |
| G8 house rules grep | grep reader layer | no forecasts/"will" about the world, no counts of personas ("all nine" for panel size only), American spelling, no "we"/"I" |
| G9 fidelity audit | separate Opus reader, sheets as ground truth | no new fact, source, analogy or position; glosses traced to card/outline/sheet line; drift items listed and ruled |
| G10 attribution trace | every persona attribution has a b-note locator that supports it, or is listed "partly supported" | no silent attribution |

---

## 6. Cross-scenario consistency rules

- One shared background page (about 1 page) for all three scenarios: the two questions, the fixed duty and the Scenario 3 test case, the panel explanation, the map definition (once, M5), [SUPP] meaning, "verified" meaning. Scenario primers keep only shock-specific matter (about 180 words each).
- Panel table once (placement per M10).
- Map defined once; scenarios use "the map" without redefining.
- Stress question: full nine-persona treatment once in Scenario 3; Scenarios 1 and 2 carry one linkage sentence each pointing to it.
- Shared cross-references by name: "see Scenario 1, branch 1b"; "the test case in Scenario 3".
- One source registry; same S-ID and same short form for a source in every scenario.
- Same heading forms ("## Branch 2a — ..."), same cause labels, same date and note style, same appendix layout.
- Sources cited in more than one scenario keep the same content-check wording, or the difference is explained.

---

## 7. Page budget (27-page hard cap, 12-pt TNR double-spaced, about 250 words a page; D9)

| Part | Pages | Words |
|---|---|---|
| Shared background | 1 | about 250 |
| Scenario 1 analysis + commentary placeholder | about 4.3 + 3 | about 1,080 + 750 |
| Scenario 2 analysis + commentary placeholder | about 4.3 + 3 | about 1,080 + 750 |
| Scenario 3 analysis + commentary placeholder | about 4.3 + 3 | about 1,080 + 750 |
| Methodology placeholder | 4 | about 1,000 |
| Total | about 27 | about 6,750 |

Working splits (targets, not rules): Scenario 2: primer 180, 2a about 370, 2b about 370, across about 160. Scenario 3: primer 180, 3a/3b/3c about 210 each, stress treatment about 200, across about 70. Scenario 3 is the tightest: nine named positions per branch in about 210 words leaves about 20-25 words a persona. If it does not fit, the choices are Michael's (M11): compress coalitions harder, move part of the stress treatment into his methodology placeholder, or accept the overrun elsewhere.
Not yet in the budget: notes, Citations and Methods (S1 v0.11 numeric notes 1,644 words and b-notes 1,188, Citations plus Methods plus About 2,133). Unless M10 puts the appendix outside the cap, footnotes alone exceed it. S1 itself is over: v0.11 reader layer 2,108 words against 1,080 + a share of the background.

---

## 8. Parallelization

- Lanes L2 and L3 run concurrently at Stages 2, 4, 5, 6, 7, 8, 9, 11 (inputs are disjoint shock sections; only the registry file in Stage 2 and the shared background are common; assign S-IDs in one serialized step).
- Within Stage 2: verify runs per scenario in parallel; 8 auditors (4 per scenario) in parallel.
- Within Stage 5: Haiku A/B/C x 2 scenarios = 6 passes in parallel; Opus merges after.
- Fidelity auditor and cold reader run in parallel after each version.
- Stage 3.1 (shared background) runs alongside Stage 2; Stage 4 waits for both.
- Stage 10 Scenario 1 retrofit runs alongside Stages 8-9 of L2/L3 once M4/M5 are given.
- Strictly sequential: Stage 8 audit -> Stage 9 research (the UNCITED list comes from Stage 8); any URL change -> new receipt -> gate; filing last.
- Never parallel on one file: two agents never write the same draft; each version has one writer.

---

## 9. Compute, effort and risk in stage terms

| Stage | Agent calls (per scenario unless noted) | Main risks |
|---|---|---|
| 0 | coordinator only | stale fork; S1 untracked files touched by accident |
| 2 | 2 verify runs, 4 auditors, coordinator parsing | Semantic Scholar 429 (recorded as error, needs two other resolvers); publisher blocks (ABA); link-less refs (Safety Community R6); persona-local ID collisions; sources that are news or blogs about the same Crosby/Testudo event |
| 3 | 1 advisor (+1 for background) | background cannot hold the panel table in 250 words |
| 4 | 1 writer, 1 fidelity auditor | length; counting language in 3b (six of nine positions there are supplement-based); [SUPP] tags taken from sheet headings instead of the matrix |
| 5 | 3 Haiku, 1 Opus merge | meaning drift (S1 lost hedges and "together"), tags or markers dropped |
| 6 | 1 editor, 1 reviewer, 1 auditor | style adding content (glosses) |
| 7 | 1 editor, optional Fable, 1 cold reader, 1 auditor | cuts that drop a persona from a branch |
| 8 | 1 writer, 4 read-only auditors | gate breakage from note edits |
| 9 | 1-2 researchers, 1 verify run, 1 auditor | new receipt hash must replace stamp line and every "receipt <hash>" mention; scope creep into new claims |
| 10 | 1 checker, 1 writer (S1 retrofit) | S1 retrofit breaking S1's gate or marker order |
| 11 | renderer | footnote renumbering vs "see note N"; 11-pt single-spaced renderer default vs the 12-pt double-spaced page check |
| 12 | coordinator + MCP tools on Michael's go | claiming sync without content check |

Cross-cutting risks: the material stays exploratory and pre-freeze (packet never frozen; agreement is not evidence); every claim still needs Michael's disposition; the sheets are Qwen working syntheses, one step removed from the memos; legal claims in Scenario 3 (privilege rulings, Arizona/Utah, Rule 5.4) were "unverified"/"not established" in the outline and packet and need content audits, not just resolver hits; scratch-only tools (mitigated in Stage 0).

---

## 10. Preservation of cuts and history

- Every version is a new file; earlier versions stay byte-identical (G5).
- Each changelog lists every cut sentence verbatim with its reason and the sheet line it came from, so nothing cut is lost: process/.../v0.N-editor-changelog.md or changelog-v0.N.md, plus the text diff file.
- Haiku passes A/B/C, failed or rejected drafts, superseded receipts (receipt-1-initial.json, receipt.json when receipt-v2 replaces it), audit reports and cold-read notes are kept.
- Cut-list items Michael rejects stay in the draft; items he approves are cut with the verbatim text kept in the changelog.
- Unified sheets remain the full-fidelity record (D9); nothing on the page is invented at condensation time.

---

## 11. Filing items outstanding (all need Michael's go-ahead)

1. Process records (python3 -m scripts.new_process_record) for each new run folder, and for Scenario 1 v0.10 and v0.11, which no record covers yet.
2. Notion mirror for S1 v0.9-v0.11 and all S2/S3 records, with read-back.
3. Branch, commit (S1 v0.11 .md/.docx and revision-2026-12-10-scenario-1-economist-pass/ are untracked), push, PR, Michael merges.
4. GitBook Git Sync and live-render check.
5. Three separate receipts per record; each pending until confirmed.
6. SUMMARY.md entries in process/ and writing/.

---

## 12. Open questions to ask once

- Is the shared background meant to replace Scenario 1's Primer content now (retrofit), or only from the assembled document onward?
- Does Michael want any new persona consultation for Scenario 3 where six 3b positions are supplement-only? Default: no; tags carry it.
- Should Scenario 3's new legal sources enter the sources/ register?
- Do the appendices count against 27 pages (M10)? This decides the scale of every cut list.
