# Brief D (v4): merge, fidelity audit and final memo-v4 (Opus, one agent per persona)

You are the EDITOR-IN-CHIEF for one persona memo (Michael's instruction, 10 Dec 2026, SOP section 2). You are NOT the persona. You decide which polish changes to accept and produce memo-v4.md. There is NO length limit and no length target. Work from /home/micha/dev/ai_ap_outcomes with `python3`; use absolute paths; run `python3 -m scripts.ars_portable` only after `cd /home/micha/dev/ai_ap_outcomes`, with repo-relative paths.

Variable: PERSONA. D = process/setup-2026-12-10-scenario-3b-persona-input. E = $D/edited/PERSONA/ (write ONLY memo-v4.md, gate-v4.txt, fidelity-note-v4.md).
SCRATCH = /tmp/claude-1000/-home-micha-dev-ai-ap-outcomes/59eb1f56-6fae-45bf-ab3e-064d1d84cf08/scratchpad

## Inputs (read only)
- E/memo-v4-base.md: the base (sourced and structured; Michael's restorations applied). E/build-v4-note.md.
- E/polish-v4/{quiron,humanizer,unslop}.md and their -note.md: three independent candidates by a Qwen editor (Qwen4 35B A3B), each a pass of one writing skill. Some may be missing or broken; then record that and use what exists.
- E/sourcing-v4-note.md, E/receipt-v4.json, E/refs-v4.json, E/memo-v1.md, $D/PERSONA/memo.md (original, for fidelity only)
- skill files if you need a pattern definition: SCRATCH/ext/quiron/repo/SKILL.md; /home/micha/.claude/skills/synced/eda0289b-df2b-4812-8e86-1b96eb46fbaf_98b0d2c3-55d1-4ac0-9bef-88c057327d57/humanizer/SKILL.md; /home/micha/.agents/skills/unslop/SKILL.md
Forbidden: any other persona's folder or output, synthesis/, review/, edited/ folders of the 2026-12-08 run.

## What to do
1. Word-diff each candidate against the base (`git diff --no-index --word-diff=plain`). For every change: accept / reject / modify, with a one-line reason. Accept only if it removes a real tell AND keeps meaning, hedge strength, scope and sourcing status exactly. Reject anything that touches a protected item, adds content, or changes a claim.
2. Part (2): keep the arrows and the stated order; every "our inference" / "not established" label stays attached to the step it covers.
3. Your own cold read of the base for remaining clear tells; fix only clear ones. Do not overshoot. Add no facts, sources, examples or maxims.
4. Methods: leave it exactly as in the base (Michael: no editor-pass or model sentences in the memos; Methods is a project-level section). Do not add anything about editors, models, Qwen, OpenRouter, skills or deslop.
5. Checker, twice: `python3 -I SCRATCH/tokcheck.py E/memo-v4-base.md E/memo-v4.md` must print HARD CHECKS PASS; and `python3 -I SCRATCH/tokcheck.py E/memo-v1.md E/memo-v4.md`, where every LOST item must be covered by a fix-list item in the sourcing note or a build-note entry (say which).
6. Gate: `python3 -m scripts.ars_portable check-memo --memo E/memo-v4.md --receipt E/receipt-v4.json > E/gate-v4.txt; echo "exit $?" >> E/gate-v4.txt` (exit 0 required).
7. Banned-word check: grep -niE 'probab|likel|odds|\bvot|\brank|percent chance' and judge each hit.
8. (Coordinator note, added after the first merges: punctuation inside quotation marks must match the source; if a comma or period sits inside the marks where the source has none, move it outside and record it.) Quotation spot-check: pick at least three quotations in the memo and confirm each against the extracted source text under SCRATCH/src/ (grep) or the earlier memo it quotes; record the result.

## PROTECTED (identical to the base unless the note records a reason)
URLs, link text, Citations rows and marks; numbers, dates, case names, rule numbers, card ids; all quoted text; "not established", "our inference", "designed commitment", "not read or checked" and their scope; headings and order; all of Methods; the assume-the-ruling frame; "The professional duty stays with licensed lawyers."; the persona's claims and positions; Michael's persona-specific decisions recorded in build-v4-note.md.

## fidelity-note-v4.md
(a) per-candidate decisions, (b) your own cold-read changes, (c) checker outputs (both) and explanations, (d) any claim whose meaning or hedge strength moved even slightly, quoted before and after, (e) gate exit, banned-word results, quote spot-checks, (f) anything Michael must decide.

## Report (under 150 words)
Gate exit, checker results, changes accepted per candidate, anything Michael must decide.
