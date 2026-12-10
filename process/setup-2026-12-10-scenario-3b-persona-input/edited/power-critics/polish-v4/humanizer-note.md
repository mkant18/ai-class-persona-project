# Humanizer polish note — power-critics (Brief C v4)

Input: `edited/power-critics/memo-v4-base.md` (unmodified). Skill: humanizer v2.5.1. One agent, wording only, parts (1)–(7). Two passes: pass 1 made the changes below; pass 2 (anti-AI audit) found no further applicable patterns and stopped.

## (a) Word count (`wc -w`, record only)

- Before: 1430
- After: 1427

## (b) Changes

1. Part (1): "so checking stays lawyer review — now on privilege-safe infrastructure rather than vendor endpoints." -> "so checking stays lawyer review, now on privilege-safe infrastructure rather than vendor endpoints." — pattern: Em Dash Overuse (skill pattern 14).
2. Part (3): "The map's axes — cost of checking, location of loss — have no infrastructure-access axis" -> "The map's axes, cost of checking and location of loss, have no infrastructure-access axis" — pattern: Em Dash Overuse (14).
3. Part (6): "beyond Heppner (a district-court ruling on a defendant's own use of a public AI platform) — or a safe-harbor rule" -> "beyond Heppner (a district-court ruling on a defendant's own use of a public AI platform), or a safe-harbor rule" — pattern: Em Dash Overuse (14).

No other patterns applied: the memo has no AI-vocabulary words, filler phrases, promotional language, negative parallelisms, false ranges, signposting, or superficial -ing analyses. Pass 2 confirmed the remaining em dash is in the protected title heading.

## (c) Changes wanted but refused because protected

- The em dash in the title heading "# Power Critics — Branch 3b further-input memo" — headings are protected (never change wording).
- "the firm, its malpractice cover, or the client" (part 1) — a rule-of-three shape, but it is the memo's claim; removing or merging items would drop or weaken a claim.
- "This memo changes three things." (part 7) — a rule-of-three shape, but it is a genuine enumeration of three real changes; rewording would alter the claim.
- Hedges such as "at least in part", "could narrow", "might still answer" (parts 2, 4, 6) — carry sourcing/epistemic meaning; protected under "empty hedging stacks that carry no sourcing meaning" (these are not empty).
- The quoted earlier-memo language and all "not established" / "our inference" / "designed commitment" passages — protected text and claims.
- Anything in Citations rows, status marks, the Methods section, the part (2) arrows and step order — protected; untouched.

## (d) Gate exit code

Command: `cd /home/micha/dev/ai_ap_outcomes && python3 -m scripts.ars_portable check-memo --memo process/setup-2026-12-10-scenario-3b-persona-input/edited/power-critics/polish-v4/humanizer.md --receipt process/setup-2026-12-10-scenario-3b-persona-input/edited/power-critics/receipt-v4.json; echo "exit $?"`

Result: `passed: true`, all five checks ok (receipt_intact, pinned_skill, resolver_calls, required_sections, citations_match_receipt — 6 links, no problems).

Gate exit code: 0. No change needed to be undone.
