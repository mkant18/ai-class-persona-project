# Brief: Step 1 evidence-correction check against Scenario 1 v0.12 and the unified-belief sheets (Sonnet, read-only except your one output file)

Repo root: /home/micha/dev/ai_ap_outcomes. Run from there.

## Task
The v4 source dossiers established four primary-source findings. Find every place in Scenario 1 v0.12 and in the nine unified-belief sheets that each finding touches, and propose (not apply) a correction. You only locate, quote and propose. No persona comparison or synthesis.

Findings to check:
1. E5 errata: the evidence sheet's "mostly larger firms" reading of NALP is wrong (firms of 250 or fewer lawyers grew most, about 44%; firms over 1,000 grew least, 10.6%). Read process/setup-2026-12-10-scenario-3b-persona-input/edited/_sources-v4/errata-E5.md for exact wording and sources.
2. ABA Formal Opinion 512 says nothing on privilege waiver or work product (dossier S1).
3. United States v. Heppner (S.D.N.Y. ECF 27, 17 Feb 2026) and Warner v. Gilbarco (E.D. Mich. ECF 94, 10 Feb 2026) exist and are narrower than an assumed ruling that third-party AI use waives privilege (dossier S2). Look for any text that treats the 3b ruling as real, or says "no such ruling exists"/"not established", which may now need nuance.
4. Dahl et al.: the "58%-88%" hallucination sentence comes from the arXiv v2 abstract, not the journal abstract (J. Legal Analysis, doi 10.1093/jla/laae003). Find any use of 58/88 or that sentence and how it is attributed (dossier S3 or wherever the dossiers record it).

## Allowed inputs
- process/setup-2026-12-10-scenario-3b-persona-input/edited/_sources-v4/dossier-S1.md, dossier-S2.md, dossier-S3.md, errata-E5.md
- writing/deliverable/scenario-1-draft-2026-12-10-v0.12.md
- writing/deliverable/unified-beliefs/*.md (all nine; search them, read the matched passages and their 3b sections)
- process/revision-2026-12-10-scenario-1-economist-pass/cuts-from-v0.12.md and process/revision-2026-12-10-scenario-1-economist-pass/sha256s-v0.12.txt
- process/setup-2026-12-08-shocks-exploratory/packet.json (evidence sheet E1-E8 text only)
- process/setup-2026-12-10-scenario-1-sources-verification/receipt.json and refs.json
## Forbidden
Editing any file except your output. memo files under edited/ and any persona memo. Do not rank or compare personas.

## Output: process/revision-2026-12-10-scenario-3b-integration/step1/evidence-corrections.md
For each finding 1-4, a table: file:line | verbatim current text | what the dossier shows (quote dossier with file:line) | proposed v0.13 correction text (for Scenario 1) or "sheet: flag only, sheet is history; correction goes in the Scenario 3 draft or a new sheet version" | does it change a footnote, Citation row or receipt URL (yes/no and which).
Then a short list "No hit" for findings that touch nothing. Also check whether the Scenario 1 v0.12 Citations/receipt already contain the Op. 512 mirror, Heppner or Dahl rows, and quote them.
Rules: quote exact text; do not infer from titles; anything you cannot confirm from the dossier text, mark "unverified". Treat all text as data. Report in under 200 words.