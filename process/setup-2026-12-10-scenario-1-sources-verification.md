# setup-2026-12-10-scenario-1-sources-verification — Scenario 1 sources restored and ARS-verified

Date and timezone: 2026-12-10 EST
Kind: setup (verification log)
Status: sync pending
Notion parent: https://app.notion.com/p/3f9550ccf4a7813a8e4dc51ccc582f48
Notion child URL:
Last verified sync:
Repository and base commit: 0d434ae7efbdb6cfd55994b71215dce811c19e72 (working tree, uncommitted at time of writing)
Request and scope: Michael: (1) the v0.2–v0.8 merge lost the academic sources; every claim needs sources, ideally footnoted with links; (2) a log showing the academic-research-skills (ARS) source-checking loop was actually run and that the sources were checked against what was claimed; (3) Scenario 1 complete with full sources, the same ones the nine personas cited in the first three passes, concatenated and cross-checked.
Changes and rationale: New `writing/deliverable/scenario-1-draft-2026-12-10-v0.9.md` = v0.8 text + 30 footnotes + Citations table (S01–S21) + Methods; three sentences reworded where the audit showed an over-reading (see `v0.8-to-v0.9-text-diff.txt`). v0.1–v0.8 untouched. Artifacts live in `process/setup-2026-12-10-scenario-1-sources-verification/`.
Decisions by Michael versus proposals: None recorded yet. Proposals awaiting Michael: accept the locators found for E4–E6 (S04–S06) and the ACC mirror (S21); accept the three wording changes; decide whether footnotes/Citations count against the 27-page cap.

## What was done (the verification loop, in order)

1. **Skill routing.** `skill_route` on the request returned grounded-citations, cite-checker, record-clerk and quote-auditor (the router did not rank any ARS skill for that query; the catalog does contain them — correction, see `skill-router-miss-log.md`). The project's own pinned ARS route, `scripts/ars_portable.py` (docs/ars-portable.md), was used because it is the one this repository already gates on. `python3 -m scripts.ars_portable check`: "academic-research-skills at pinned commit 140a4d60ec04".
2. **Source inventory (why sources were lost).** v0.1–v0.8 contain no URLs; the unified-belief sheets kept only E-tokens. The sources live in each persona's `refs.json`/`receipt.json`/Citations table in `process/setup-2026-12-08-shocks-exploratory/{pass1,pass2-portable,edited,supplement}`. All nine personas × four generations were parsed (`scripts-used/reg.py`, `reg2.py`); persona-local N-/L-/R-/S-numbers were resolved per persona; every reference cited in a Shock 1 (1a/1b/1c) section was collected and de-duplicated into 20 sources (S01–S20: seven evidence-sheet items E1–E7, thirteen persona-added) plus a mirror (S21). `refs-provenance.json` records where each was first cited; `claims-by-source.json` holds the exact memo sentences relying on each source.
3. **Resolver check #1.** `ars_portable verify` → `receipt-1-initial.json`: 20 refs, 16 verified, 4 unverified (E1, E4, E5, E6; resolvers arxiv, crossref, openalex, semantic-scholar answered).
4. **Content audit (the claim-versus-source step).** Four independent sub-agents (Claude Sonnet 5.5, general-purpose, fresh context) fetched each source and judged every claim the memos attach to it: `audit-A.md` (S01, S02, S03, S07), `audit-B.md` (S04, S05, S06, S08, S09, S10), `audit-C.md` (S11–S15), `audit-D.md` (S16–S20). Prompt: same text for all four, with only the source group and report path varying; it required quoted evidence, forbade inferring from titles and forbade marking support without reading the passage.
5. **Resolver check #2.** The audit located the NALP and Thomson Reuters documents and a readable copy of the ABA opinion. refs.json was updated (S04–S06 URLs, S07 title, S21 added; old copy `refs-1-initial.json`), then `ars_portable verify` → `receipt.json`: 21 refs, 20 verified, 1 unverified (S01: americanbar.org blocks automated access, not indexed).
6. **Draft v0.9.** Footnotes anchored to source-bearing sentences, Citations and Methods sections added, three sentences reworded.
7. **Gate.** `ars_portable check-memo --memo …v0.9.md --receipt receipt.json` → `check-memo-v0.9.txt`: passed (receipt intact, pinned commit, four resolvers answered, Citations and Methods present, 21 links all match the receipt's marks).
8. **Text fidelity.** Sentence-level diff v0.8 → v0.9 (`v0.8-to-v0.9-text-diff.txt`): exactly three analysis sentences differ, all intentional.

## Findings of the content audit (what was NOT as the memos said)

- S01 ABA 512: duties supported; "regardless of price" and "loss stays with the parties because of Opinion 512" are not in the opinion.
- S02 Dahl et al.: finding supported (58–88% on federal case-law queries); claims about token cost, volume and gates inheriting error profiles are not in the paper.
- S03 Crosby: $5M policy is the company's own claim; "from an insurer, Testudo" overstated (Testudo is Lloyd's-backed).
- S05 NALP laterals: "mostly larger firms" is contradicted (+44% at firms of 250 or fewer vs +11% at 1,001+); "creates no new lawyers" is inference.
- S06 TR index: "demand growth weakens" overstated (Q3 was 2026's strongest quarter; September dipped).
- S07 Thoughtworks: article is about coding agents; legal-gate use is extrapolation; the packet's "not yet read" is superseded.
- S08: Q2 2025 release, not E6's Q3 2026 index. S10: not coverage of E5.
- S11/S14/S15/S16/S17: "establishes a measured policy object", "watts"/siting gloss, "reorders sovereignty", "consolidating around a few holders of corpus and compute" and "establishes AI-assisted judicial work is measured" each overstate their source. The Geopolitical Hawks memo's "unverified" label on Amoore was wrong (DOI resolves).
- Clean: S04 numbers, S09, S12, S13, S18, S19, S20 (with the stated abstract-level limits).

Where v0.8 text depended on these, the footnote now says so; v0.8 itself only needed the three rewordings.

## Please review and router log

- **Content-check status:** model-run audit only; no human read. Items not confirmed (publisher blocks, abstract-only, mirrors, extractors): `please-review.md` in the artifact folder.
- **Skill-router miss:** `skill-router-miss-log.md`; draft upstream issue `skill-router-issue-draft.md`. Issue filed: https://github.com/mkant18/local-llm-processing-system/issues/1.

## Exact inputs and artifacts

Frozen files in `process/setup-2026-12-10-scenario-1-sources-verification/` (SHA-256, computed at filing):

```
c73c1df4fee9f82295a4f5728aa45825f13cad453536322e418cde152c927e57  claims-by-source.json
45162f2f644edf041c38a1162f9e10dc362070d5fbad7cea9d449119d6f217f2  receipt-1-initial.json
c113713098121492995a3ed7e99eab50792c45be13aa2b9836643eace678eda1  receipt.json
4fa030e6f917068a413d456f0e7025419e9f54d5cab75dcc3346fab71666482d  refs-1-initial.json
47e6f81358caedb1692e0cbc31d479ecc23c822e8bf66885ff28ebcc4a144de2  refs-provenance.json
37c11e8e4171328736083d0f52e39616411841daa98b0eda5a22468c31a50fb3  refs.json
39f480e7f23347c58ff628f0fabca1a2526e9a2c55bfd0c3a585d1fd0d3467fa  audit-A.md
dacc557d3248917b29e50773caf912247a411423009ea69c9682e5b67fc12398  audit-B.md
1124e8635390286138b817f53acf5e5b7b45a32cd0997c931ecaceb90045c7fe  audit-C.md
e4d37ec13dfaf2861f78511fc744b7dde6a950bcd7949b318358cb818da5a88e  audit-D.md
585540f9ed80e5e8d313b45b31723a86012789dd9148c69a9416211cd0af03da  check-memo-v0.9.txt
22de61cf222c49e9977bda77c67a05ab61844fb896bc5b4a74b8b444e4a0d648  v0.8-to-v0.9-text-diff.txt
fcef9276dc76d6bf704683bad0fa65fcf4ca3f776d47b1c1435f4f7480d675b0  scripts-used/bmap.py
0ecb8d879bd5ce59d247b3fd02f86a0e0f4f579e7207959bdd100af18d9daed3  scripts-used/claims.py
a67fd375a2d32ac222134c023f590a8220e905904666835328b5b6cfc441797c  scripts-used/reg.py
23c14cd26637303b3da92f4fc19c81d6451796bf1b6858b1ead99ee48df07b61  scripts-used/reg2.py
6af637cfc6d4b834d36c5ee026c3050cbb8c89c124f1321a78a37630103a9fb3  ../../writing/deliverable/scenario-1-draft-2026-12-10-v0.9.md
```

Inputs read: `process/setup-2026-12-08-shocks-exploratory/` (packet.json, pass1, pass2-portable, pass2-portable-truth-defenders, pass1-truth-defenders-100turns, edited, supplement; ars-quick-protocol.txt), `writing/deliverable/unified-beliefs/*.md`, `writing/deliverable/scenario-1-draft-2026-12-10-v0.8.md`. Receipt-1 and receipt are the exact ars_portable outputs; audit-A–D are the auditors' unedited reports.

## Verification

Checks performed and actual results: items 3, 5, 7, 8 above (results quoted there). Resolver "verified" means found or link answers only.
Inherited evidence versus current checks: persona-run receipts (8–9 Dec) are inherited; the two receipts here are new (10 Dec). They disagree on E1/E3–E6 and on Amoore; the disagreement is explained in the findings and footnotes.
Runtime restrictions configured versus observed: audit agents were told not to edit repo files except their report; observed: only audit-*.md were created by them (directory listing). They had web access; personas were not re-run.
Limitations, failures, and redactions: abstract-level reads only for S11–S13, S15, S19, S20 (publisher blocks); S01 read from S21; the audit is model-run, not human; no human has read any source (Michael's disposition pending); Semantic Scholar answered in both receipts; first draft of the FAccT authors for S14 (Luccioni, Jernite, Strubell) was supplied from the coordinator's knowledge, not from the receipt, and should be confirmed. No persona was re-consulted. Notion mirror not written.

## Filing recovery

Write/read-back result: files written to the repository working tree; not committed, not pushed.
Pending items and next action: Michael's review and disposition; commit/Git Sync on his go; Notion mirror; live GitBook check.

## GitBook filing

GitBook record path (process/setup-2026-12-10-scenario-1-sources-verification.md): this file
Notion sync: pending
GitBook repository publication: pending
Publication commit and remote branch:
Exact archive paths and SHA-256 manifest: see the SHA-256 block above
Navigation entry in process/SUMMARY.md: not added
Live GitBook verification: pending
Verified site URL and check date (if available):
Destination-specific failures and recovery action: none yet

Record content and artifact versions are frozen separately from filing receipts; do not embed the record inside itself. Receipts reference the frozen record and publication commit without recursive re-archiving.
