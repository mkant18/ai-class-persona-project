# Step 9–10: assembly and Word render (2026-12-10)
- `assemble.py OUT.md` builds `writing/deliverable/deliverable-2026-12-10-v0.2.md`.
- `build-docx-assembled.js` is a copy of `step0/scripts-used/build-docx.js` that accepts `sN_` footnote prefixes and starts each H1 on a new page. Run: `NODE_PATH=<dir with npm docx> node build-docx-assembled.js IN.md OUT.docx`.
- Output: `output/docx/shock-opinion-document-2026-12-10-v0.2.docx` (58 footnotes). Not opened in Word; zip and footnote counts checked only.
- `consistency-check.md`, `page-count-2026-12-10.txt`: findings and the page overrun.
- Subagents: Claude Haiku only (Michael's instruction). The Antigravity/Gemini step did not run (quota), so the DOCX was built locally.
- Defaults applied after Michael said "go with your defaults" (all provisional, his to overrule): background v0.2 glosses World A/B/C, signpost, falsifier and inertia rival; Scenario 3 v0.3 replaces "sells contract review" with "calls itself an AI-powered law firm" (gate exit 0, check-memo exit 0, outputs in `s3-v0.3/`); provisional title "Who Checks, Who Pays: Three Shocks to AI-Assisted Legal Work" (M12).
- Left alone by default: the S-ID collision (renumbering breaks sealed receipts), cuts to meet the page cap (M11), Michael's commentary and methodology (placeholders), Shealy / S61–S62, M13–M16.
