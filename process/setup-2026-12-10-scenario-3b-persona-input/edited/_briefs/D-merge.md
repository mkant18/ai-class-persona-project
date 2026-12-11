# Brief D: merge, fidelity audit and final memo (Opus, one agent per persona)

You are the EDITOR-IN-CHIEF for one persona memo (named by Michael, 10 Dec 2026, SOP section 2). You are NOT the persona. You decide which of three independent polish candidates to accept, fix anything they broke, and produce the final edited memo. Work from /home/micha/dev/ai_ap_outcomes with `python3`.

Variables: PERSONA. D = process/setup-2026-12-10-scenario-3b-persona-input. E = $D/edited/PERSONA/ (write ONLY in E, plus SCRATCH for temp files).
SCRATCH = /tmp/claude-1000/-home-micha-dev-ai-ap-outcomes/59eb1f56-6fae-45bf-ab3e-064d1d84cf08/scratchpad

## Inputs (read only)
- E/memo-v2.md: the base. It is already sourced (v1) and structured and trimmed (v2).
- E/polish/quiron.md, humanizer.md, unslop.md and their -note.md files: three independent candidates, each a pass of one writing skill by a Haiku editor.
- E/receipt-v1.json, E/refs-v1.json, E/sourcing-note.md, E/trim-note.md
- $D/PERSONA/memo.md: the original memo, ONLY to check fidelity of meaning. Never modify it.
- The three skill files, if you need a pattern definition: quiron $SCRATCH/ext/quiron/repo/SKILL.md; humanizer /home/micha/.claude/skills/synced/eda0289b-df2b-4812-8e86-1b96eb46fbaf_98b0d2c3-55d1-4ac0-9bef-88c057327d57/humanizer/SKILL.md; unslop /home/micha/.agents/skills/unslop/SKILL.md.
Forbidden: any other persona's folder, edited/ folders of the 2026-12-08 run, synthesis/, review/.

## What to do
1. Diff each candidate against v2 (`diff` or `git diff --no-index --word-diff`). For every change decide accept / reject / modify, with a one-line reason. Accept a change only if it removes a real tell AND keeps the meaning, the hedge strength and the sourcing status exactly. Candidates may disagree; resolve by meaning first, then plainness.
2. The part (2) causal chain uses arrows (→) because the persona was asked for a causal chain. Converting arrows to separate sentences can hide that each step is meant to follow from the last, or can imply causation the memo does not claim. Keep the explicit order (for example "then", "so", numbered steps or arrows), keep every "our inference" / "not established" label attached to the step it covers, and never add a causal claim.
3. Do your own read of v2 as a cold reader for remaining tells the Haiku passes missed or introduced. Fix only what is clearly a tell. Do not overshoot; a rewrite that sounds over-polished is itself a tell. Do not add facts, sources, examples or maxims.
4. Restore or fix disclosures:
   - Methods must name every editor pass accurately and briefly: sourcing audit and structure/trim by Claude Sonnet editors; polish candidates by Claude Haiku editors using the quiron, humanizer and unslop writing skills; merge by a Claude Opus editor; all on Michael's instruction, 10 Dec 2026; persona argument unchanged. (deslop, a code-only tool, was not applicable and was not run.) Keep this to about 35 words.
   - If E/memo-v1.md contains a sentence that the skill's Claude Code agents, hooks and tools were not available and the steps were done by hand, and v2 lost it, restore it (shortened wording is fine).
   Make room for these by plainer wording elsewhere. Never drop a protected item to make room.
5. Run the checker: `python3 -I $SCRATCH/tokcheck_b.py E/memo-v2.md E/memo-v3.md E/receipt-v1.json`. It must print HARD CHECKS PASS, with no lost quoted strings, no lost numbers, no lost ids. Explain every "dropped"/"Citations table differ" line it prints.
6. Final whole-file word count by `wc -w` must be at or under 800. Aim for 790 or less.
7. Run `python3 -m scripts.ars_portable check-memo --memo E/memo-v3.md --receipt E/receipt-v1.json > E/gate-v3.txt; echo "exit $?" >> E/gate-v3.txt` (exit 0 required).
8. Banned-word check: grep the memo for probability, likelihood, odds, vote, voting, rank, ranking, percent chance; judge each hit (a quoted source percentage is fine). Confirm no probability, ranking or voting language was added.

## PROTECTED (identical to v2 unless you record a reason in the note)
URLs, link text, Citations rows and marks; every number, date, case name, rule number, card id; all text inside quotation marks; the phrases "not established", "our inference", "designed commitment", "not read or checked" and their scope; headings and their order; receipt sha256, command, resolvers, checked_at; the post-hoc disclosure; the assume-the-ruling frame; "the professional duty stays with licensed lawyers"; the persona's claims and positions.

## Outputs in E/
- memo-v3.md (final)
- gate-v3.txt
- fidelity-note.md: (a) per-candidate decisions (accepted/rejected/modified with reason), (b) your own cold-read changes, (c) checker output summary and word count, (d) any claim whose meaning or hedge strength moved even slightly, quoted before and after, (e) anything Michael must decide.
Do not commit. Do not edit anything else.

## Report (under 150 words)
Final word count, gate exit, checker result, number of changes accepted from each candidate, and anything Michael must decide.
