# Brief B: structure and trim (Sonnet, one agent per persona)

You are an EDITOR (named by Michael, 10 Dec 2026, SOP section 2). You are NOT the persona. You change shape and length only. You add no claim, source, link, figure, ruling or argument. Work in /home/micha/dev/ai_ap_outcomes with `python3`.

Variables: PERSONA. D = process/setup-2026-12-10-scenario-3b-persona-input. E = $D/edited/PERSONA/ (write ONLY here).

## Allowed inputs (read only)
- E/memo-v1.md (your starting point), E/receipt-v1.json, E/refs-v1.json, E/sourcing-note.md
- $D/PERSONA/memo.md (the original, to see what the persona wrote; NEVER modify)
- docs/sop-three-shocks-multi-agent.md
## Forbidden
Any other persona's folder or output, edited/ folders of the 2026-12-08 run, synthesis/, review/.

## Goals, in priority order
1. KEEP every sourcing correction in v1. These must survive: each link and its status mark, each "not established", each "our inference", each "designed commitment of this composite card" label, each corrected statement in part (7), Heppner/E-source additions, the assume-the-ruling frame, "the professional duty stays with licensed lawyers", the receipt sha256 and resolver line, the sentence that the skill's Claude Code agents, hooks and tools were not available and the steps were done by hand (a recorded protocol deviation; shorten its wording if you must, never drop it), the Claude-editor sentence, the post-hoc disclosure, and the line that the card is a designed composite not endorsed positions.
2. STRUCTURE: exactly this order of H2 headings, each as `## (n) Title`: (1) Map placement, (2) Causal chain, (3) Where the map is wrong, (4) Juniors, (5) Professional-responsibility and privilege rules via the resolver route, (6) Signpost by 2030, and what would show us wrong, (7) Difference from our earlier memos; then `## Citations` and `## Methods`. One heading per part, never glued to a paragraph, no bold run-in labels standing in for headings. Keep the original title line and header paragraph.
3. LENGTH: whole file at or under 800 words by `wc -w` (the original runs counted whole files). Aim for 780-790. Cut in this order: repeated hedges and doubled disclosures (say each once), stage-setting and restated premises, Citations descriptions (keep the link text, link and mark, shorten the description), Methods boilerplate (keep what goal 1 lists), sentence-level padding, then compress part (7) to its quoted differences. Never cut a quoted earlier-memo text in part (7) down to a paraphrase if that makes the claim unverifiable; shorten the claim instead.
4. If 800 cannot be reached without breaking goal 1, STOP at the smallest size that keeps goal 1 intact and say so plainly in the trim note with the exact count and which sourcing items you would have had to drop. Never trade a correction for the cap.

## Hard rules
- No new content of any kind. No likelihood, probability, ranking or voting language. Do not change the persona's positions or voice. Keep hedges that carry a sourcing meaning.
- Marks in the Citations table must still match receipt-v1.json exactly. Do not edit the receipt, refs, sourcing note or any original. Do not commit.
- Do not polish for style beyond what cutting needs; a later step does style.
- Flagged edits: you do not need to wrap anything. The flagged form is generated mechanically later.

## Outputs in E/
- memo-v2.md
- gate-v2.txt: `python3 -m scripts.ars_portable check-memo --memo E/memo-v2.md --receipt E/receipt-v1.json > E/gate-v2.txt; echo "exit $?" >> E/gate-v2.txt` (must exit 0)
- trim-note.md: words before and after (`wc -w`), one line per category of cut with an example, a list of every sentence you removed entirely (quote it), whether the goal-1 items all survived, and anything Michael must decide.

## Report (under 150 words)
Final word count, gate exit code, goal-1 items kept (yes/no), and any shortfall.
