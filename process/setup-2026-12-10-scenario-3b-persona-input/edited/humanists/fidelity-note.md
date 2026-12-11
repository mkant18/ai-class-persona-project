# Fidelity note: humanists, memo-v3 (Brief D merge, Claude Opus editor, 10 Dec 2026)

Editor-in-chief under Brief D, not the persona. Base: memo-v2.md (unchanged). Candidates: polish/quiron.md, polish/humanizer.md, polish/unslop.md (unchanged). Original memo (../../humanists/memo.md) read only for fidelity.

## (a) Per-candidate decisions

quiron (2 changes; 2 accepted)
1. Part (1) "3b introduces a loss" -> "3b adds a loss". ACCEPTED: flagged style word, plainer, same meaning.
2. Part (7) em dash -> colon ("conditions of practice: juniors"). ACCEPTED: em-dash tell; colon keeps the elaboration inside the same "our inference" sentence. (See cold-read item 1 for the knock-on fix.)

humanizer (2 changes; 1 accepted)
1. Part (2) arrow chain rewritten as separate sentences ("The ruling leaves firms to choose... Small firms and solos cannot, so they..."). REJECTED: Brief D step 2. It drops the explicit step order and "so" adds a causal claim at one link only; "leaves firms to choose" also reads stronger than the arrow.
2. Part (7) em dash -> colon. ACCEPTED (same as quiron 2).

unslop (2 changes; 0 accepted as written, 1 modified)
1. Part (2) arrow chain as sentences, plus "Large firms choosing infrastructure fund...". REJECTED: adds a condition the memo does not state, and loses the step order (Brief D step 2).
2. Part (7) em dash -> full stop ("practice. Juniors at firms..."). MODIFIED to the colon form: a full stop would put the juniors claim in a new sentence, detached from the "as our inference, not a sourced finding" label.

## (b) Own cold-read and disclosure changes

1. Part (7): with the colon accepted, the sentence had two colons. Changed "not a sourced finding: the sharpest" -> "not a sourced finding, that the sharpest". Label stays attached; meaning unchanged.
2. Methods, disclosure (Brief D step 4 and Michael's instruction): "Deviations: none. Audit by a Claude Sonnet editor, 10 Dec 2026, on Michael's instruction; persona argument unchanged." -> "Deviations: original run, see round README; editor passes (Michael's instruction, 10 Dec 2026): sourcing audit, structure/trim (Claude Sonnet editors); polish candidates (Claude Haiku editors; quiron, humanizer, unslop skills); merge (Claude Opus editor); persona argument unchanged." "Deviations: none" was inaccurate: the README records the original run's deviations (OpenRouter persona route `pi/openrouter/qwen/qwen4-35b-a3b`; post-hoc disclosure), so Methods now points there instead of restating them. The exact string "Claude Sonnet editor" is present. deslop (code-only) was not applicable and not run; not mentioned in the memo to save words.
3. "By hand" sentence: memo-v1.md has no sentence saying the skill's Claude Code agents, hooks and tools were unavailable, so nothing to restore.
4. Room for item 2, by plainer wording (no protected item dropped):
   - Part (4) parenthetical: "(our inference: laterals are lawyers already in practice, so they do not by themselves add entrants)" -> "(our inference: laterals already practice law, so they add no entrants by themselves)". Label and scope kept.
   - Part (5): "It is not a ruling on lawyer-directed vendor processing" -> "It does not reach lawyer-directed vendor processing".
   - Part (6): "a further reported ... decision, beyond Heppner (R1)" -> "a reported ... decision, beyond Heppner (R1)" ("further" duplicated "beyond Heppner").
   - Part (7): "My pass 1 and pass 2 memos" -> "My pass 1 and 2 memos"; "my supplement is the only earlier memo on it" -> "only my supplement addressed it"; "still treats which track better forms judgment as not established" -> "still leaves which track better forms judgment not established".
   - Methods Gaps: "designed commitments of the card: not read or checked in this round, not cited in the body, no links" -> "designed commitments: not read or checked in this round, not cited, no links". The protected phrases "designed commitment" and "not read or checked" keep their scope. "not cited" is still true: the names appear only in this Methods line, not as citations.
5. Arrows in part (2), headings, the Citations table, URLs, quotations, numbers, dates, ids, receipt sha256, command, resolvers, the post-hoc disclosure, the assume-the-ruling frame and "The professional duty stays with licensed lawyers" are byte-identical to v2. The title's em dash is part of the heading, so it was left alone.

## (c) Checker and counts

- `python3 -I tokcheck_b.py memo-v2.md memo-v3.md receipt-v1.json`: HARD CHECKS PASS. No URLs dropped or added; no quoted strings, numeric tokens or ids lost; headings identical and in order; phrase counts equal (not established 5/5, our inference 2/2, designed commitment 1/1, verified 11/11, Heppner 3/3). The checker printed no "dropped" or "Citations table differ" lines. "MUST receipt sha" and "MUST assume ruling" show False for both A (v2) and B (v3): the checker's patterns do not match v2's wording either. The sha256 and "Assume the ruling happens" text are unchanged from v2.
- Banned-word grep (probability, likelihood, odds, vote, voting, rank, ranking, percent chance): no hits. No probability, ranking or voting language added.
- `wc -w memo-v3.md`: 799 (limit 800). It misses the 790 aim because the required disclosure added about 20 net words, and the remaining text is mostly protected.
- Gate: `python3 -m scripts.ars_portable check-memo --memo .../memo-v3.md --receipt .../receipt-v1.json`: passed, exit 0 (gate-v3.txt).

## (d) Meaning or hedge movement (quoted before/after)

- Part (5): "It is not a ruling on lawyer-directed vendor processing" -> "It does not reach lawyer-directed vendor processing". The scope limit is the same. "Reach" is a legal-register word for the same limit, not a stronger or weaker claim.
- Part (6): dropping "further" leaves the signpost unchanged, because "beyond Heppner (R1)" already carries it.
- Part (7): "my supplement is the only earlier memo on it" -> "only my supplement addressed it". Same fact; "earlier" is implied by the context ("My pass 1 and 2 memos ... my supplement").
- Methods: "not cited in the body" -> "not cited". Slightly broader, and accurate: there is no Citations row or body citation for any card influence.
No hedge was strengthened or weakened, and no "our inference" or "not established" label moved off its claim.

## (e) For Michael

- Methods now says "Deviations: original run, see round README" instead of restating the OpenRouter route. If you want the route named in the memo itself, that costs about 6 words, and the memo has 1 word of room.
- 799 words leaves no slack for later edits under the 800 cap.
