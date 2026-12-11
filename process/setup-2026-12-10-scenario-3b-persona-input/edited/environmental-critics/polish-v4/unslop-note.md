# Unslop polish note — environmental-critics, memo-v4-base

Skill: unslop (`/home/micha/.agents/skills/unslop/SKILL.md`, read in full). Editor role, not the persona. Wording only; no content, claims, numbers or markers added or removed. Two clean passes; diff confined to parts (1), (2), (3), (6).

## (a) Word count

- Before (`memo-v4-base.md`): 1772 words (`wc -w`)
- After (`polish-v4/unslop.md`): 1773 words (`wc -w`)

Record only; no length target applied.

## (b) Changes

1. (1) "still owe the checks: E1's competence" -> "still owe the checks. E1's competence" — rule 14, colon as mid-sentence connector; split into two sentences.
2. (1) "Our inference, not a sourced finding: loss lands on three bearers." -> "Our inference, not a sourced finding, is that loss lands on three bearers." — rule 14, colon connector; protected phrase "our inference" and its claim unchanged.
3. (1) "the physical burdens of new private inference — water, energy, land, grid load — land on host communities" -> "the physical burdens of new private inference, water, energy, land and grid load, fall on host communities" — rule 13, em dashes to commas; "land" -> "fall" to avoid repeating "lands on three bearers" earlier in the paragraph.
4. (2) "private capacity is sited by cost — power, water, permitting — not consent" -> "private capacity is sited by cost, by power, water and permitting, not consent" — rule 13, em dashes to commas; repeated "by" keeps the apposition clear inside the arrow step. Arrows and step order untouched.
5. (3) "Our inference: the ruling also need not shrink AI use; it can simply redistribute who can afford protected use." -> "Our inference is that the ruling also need not shrink AI use; it can redistribute who can afford protected use." — rule 14, colon connector; rule 30/23, cut filler adverb "simply". Claim unchanged.
6. (3) "We add the infrastructure reading: rerouting compute changes" -> "We add the infrastructure reading. Rerouting compute changes" — rule 14, colon connector; split into two sentences.
7. (6) "privileged work — above all, prices showing protected use splitting into tiers." -> "privileged work, above all prices showing protected use splitting into tiers." — rule 13, em dash to comma.
8. (6) "keep protection without rerouting — no new footprint, no tier split — and our material objection has no trigger." -> "keep protection without rerouting, with no new footprint and no tier split, and our material objection has no trigger." — rule 13, em dashes to commas; rule 33, fragment made into a whole clause.

## (c) Changes wanted but refused

- Intro paragraph em dashes ("We assume the ruling happens — courts hold … — and say nothing") and its colon: the intro is not part of (1)–(7), and the "assume" framing of the ruling is protected. Left alone.
- Heading em dash: headings are protected.
- Citations-row em dashes: Citations rows and link text are protected.
- The ": not established" status labels throughout (e.g. "Land, grid load and who bears them: not established.", "AI-caused training effects: not established.", "Whether current waiver law already reaches vendor-hosted models generally: not established."): kept. They are consistent label-style markers carrying the protected "not established" phrase; rule 14 permits colons before list/status items.
- The dense nested parenthetical in (2) ("(our inference: that dedicated capacity carries more infrastructure per task …)") and its inner colon: refused restructure. It sits inside an arrow step (arrows and step order protected), contains protected numbers (0.3 g versus 10 g CO2eq per 1,000 inferences) and a protected "not established"; splitting it risked disturbing protected content.
- "By 2030:" colon in (6): kept as a list lead-in (rule 14 allows colons before lists/examples).
- "E4 (NALP, 26 January 2026):" / "E5 (NALP Bulletin+, May 2026):" label colons in (4): kept; source-label lead-ins followed by genuinely new detail, not mid-sentence connectors.
- "That ruling is narrower than the one we assume: one defendant, a publicly available platform, no direction by counsel": kept; colon introduces a list.
- Passive "is sited by cost": kept. Naming an actor (firms, vendors) would add content the memo does not state.
- "prices showing protected use splitting into tiers": kept. The -ing phrases here carry real content (rule 3 targets superficial ones).
- No AI-vocabulary (rule 7), chatbot phrases (20/22), curly quotes (19), emojis (18), title-case headings (17) or false ranges (12) found in parts (1)–(7). Plain sentences left alone.

## (d) Gate

`cd /home/micha/dev/ai_ap_outcomes && python3 -m scripts.ars_portable check-memo --memo process/setup-2026-12-10-scenario-3b-persona-input/edited/environmental-critics/polish-v4/unslop.md --receipt process/setup-2026-12-10-scenario-3b-persona-input/edited/environmental-critics/receipt-v4.json` -> exit 0 (passed: true; receipt_intact, pinned_skill, resolver_calls, required_sections, citations_match_receipt all ok). No undo needed.
