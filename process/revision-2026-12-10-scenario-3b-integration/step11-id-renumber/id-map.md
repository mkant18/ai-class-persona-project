# Source-ID renumbering (2026-12-10)

**Why.** Michael's M6 ruling was one global registry, with new sources numbered from S22. Scenario 1 v0.13 had already
taken S22 and S23 for two primer glosses, and the Step 6 registry reused S22 and S23 for two other sources while
labelling Scenario 1's rows "unchanged". So the same number named different sources in different scenarios. The Step 6
claim of "no renumbering" was wrong for S22 and S23. (S03 and S18 look different in the old tables only because of a URL
form: `crosbylegal.com` redirects to `crosby.ai`, and the Daily Record path has `2026/11/09` against `2026-11-09`. They
are the same sources.)

**Fix.** The registry numbers stay (S01–S65, used by Scenarios 2 and 3). Scenario 1's two colliding sources get new numbers.

| Old (Scenario 1 v0.13 and v0.14) | New (Scenario 1 v0.15) | Source |
|---|---|---|
| S22 | **S66** | OpenAI Help Center, "Understanding and counting tokens" |
| S23 | **S67** | Google (The Keyword), "Frontier Model Forum: A new partnership to promote responsible AI" (July 26, 2023) |

S22 in Scenarios 2 and 3 is the LawNext-hosted copy of ABA Formal Opinion 512; S23 in Scenario 3 is the TechCrunch Crosby article. Neither
changed. S01–S21 are the same in all three scenarios.

**Files.**
- `writing/deliverable/scenario-1-draft-2026-12-10-v0.15.md`: v0.14 with S22→S66, S23→S67 and one "Changes in v0.15" paragraph. Gate sentence diff shows footnote and appendix lines only; no sentence of the reader text changed. v0.14 is kept.
- `writing/deliverable/deliverable-2026-12-10-v0.3.md`: reassembled with Scenario 1 v0.15 (`assemble.py` here; the step 9 copy is kept as it was).
- `output/docx/shock-opinion-document-2026-12-10-v0.3.docx`: re-rendered. v0.2 is kept.
- `source-registry-v2.json`: Step 6 registry plus S66 and S67, and Scenario 1 `id_scope` relabelled (67 entries). `refs-v0.15.json`: the Scenario 1 reference list under the new numbers.
- `check_ids.py`, `check-ids-result.txt`: one table across the three appendices.
- `s1-v0.15/`: gates and check-memo output for Scenario 1 v0.15.

**Receipts.** Not touched. `receipt-v0.13.json` and the step-2 audit files keep S22 and S23 for these two sources. check-memo on v0.15
still passes against that receipt (23 links, no problems), because it matches links, not numbers. No new receipt was
made; read S22 as S66 and S23 as S67 in the sealed files.

**Checks run.**
- Before (v0.14, v0.2, v0.3): `check_ids.py` finds two conflicts, S22 and S23.
- After (v0.15, v0.2, v0.3): 59 IDs, 59 distinct URLs, 0 conflicts.
- Gates, Scenario 1 v0.14→v0.15: exit 0, `HARD FAILS: []`. check-memo: exit 0.
- Assembled v0.3: 58 footnote definitions, 58 references, none undefined or unreferenced. DOCX: valid zip, 58 footnotes, no `sN_` leftovers, S66 six times and S67 seven times, S22 and S23 only where Scenarios 2 and 3 mean them.
- Not done: Scenarios 2 and 3 were not re-gated (their text is unchanged); the DOCX was not opened in Word.
