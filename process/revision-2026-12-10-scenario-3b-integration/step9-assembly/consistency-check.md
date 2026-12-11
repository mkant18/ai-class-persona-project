# Step 9 consistency check — 2026-12-10

Inputs: shared background v0.1, Scenario 1 v0.14, Scenario 2 v0.2, Scenario 3 v0.3 (v0.2 plus the Crosby wording fix), background v0.2. Output: `writing/deliverable/deliverable-2026-12-10-v0.2.md`, built by `assemble.py`.

## Passed
- Footnotes: 58 definitions, 58 references, none orphaned or undefined (ids prefixed `s1_`/`s2_`/`s3_`). In the DOCX, 58 real Word footnotes; every "note N" in the text was remapped; no `sN_` ids remain.
- Cross-references "Scenario 1, branch 1a/1b" (in Scenarios 2 and 3) point to branches that exist.
- `[SUPP]` is defined once, in the shared background, before first use.
- Each scenario's own gate (`gates.py`) and `check-memo` ran against its own receipt: S1 v0.14 earlier, S2 v0.2 and S3 v0.2 on 2026-12-10, no hard fails. These were NOT re-run on the assembled file, and there is no combined-receipt gate (see below).

## Failed / open
1. **S-ID collision (run-plan rule "same source, same S-ID in every scenario" is broken).** The Step 6 registry said IDs were reused from Scenario 1 without renumbering. That is wrong for these:

| S-ID | Scenario 1 | Scenarios 2/3 |
|---|---|---|
| S22 | OpenAI tokens help page | LawNext ABA-512 PDF mirror |
| S23 | Frontier Model Forum blog | TechCrunch Crosby article |
| S03 | crosbylegal.com | crosby.ai (same source? not checked) |
| S18 | thedailyrecord.com, URL style differs | probably the same source |

   Effect: no single combined Citations table or combined receipt is valid. The assembly therefore keeps three per-scenario appendices, each tied to its own receipt. Renumbering changes hash-sealed receipts and forces re-verification, so it is a v0.3 job and needs Michael's go-ahead.
2. **Undefined terms in the background:** glossed by default in background v0.2 (World A/B/C, signpost, falsifier, inertia rival). The glosses are my wording; Michael may rewrite them.
3. **Not applied, waiting on rulings:** Crosby/Testudo wording in Scenario 2 (already hedged as a company claim; M7), the Shealy / S61–S62 question, the composite statement, a date-consistency item, the Fontainebleau mention.
4. **Placeholders:** three commentary placeholders and one methodology placeholder are empty, as designed. The document title is pending (M12); the banner line at the top is a working label.
