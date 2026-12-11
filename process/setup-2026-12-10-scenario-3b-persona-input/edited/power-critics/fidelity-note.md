# Fidelity note: power-critics, memo-v2 to memo-v3 (Brief D, Claude Opus editor, 10 Dec 2026)

Inputs: memo-v2.md (base), polish/quiron.md, polish/humanizer.md, polish/unslop.md and their notes, memo-v1.md, receipt-v1.json, sourcing-note.md, trim-note.md, and the original `power-critics/memo.md` (read only, for fidelity). Nothing else was edited. Not committed.

## (a) Per-candidate decisions

### quiron (4 changes): 0 accepted
| Change | Decision | Reason |
|---|---|---|
| Part (2): five arrows turned into separate sentences | rejected | Brief D step 2: the arrows carry the causal order. Separate sentences hide that each step follows from the last. Arrows kept. |
| Part (1): "checking stays lawyer review" to "checking stays with lawyers" | rejected | "lawyer review" is the persona's original term for the checking mode (it is in the original memo). "with lawyers" names who checks, not how. |
| Part (6): "a safe-harbor rule preserving privilege" to "that keeps privilege" | rejected | "preserving privilege" is the ordinary legal phrase and is in the original. Not a tell. Also costs a word. |
| Methods: "designed composite, not endorsed positions" to "designed composite; its positions are not endorsed" | rejected | Same meaning, one word longer, and no tell removed. |

### humanizer (1 change): 1 accepted
| Change | Decision | Reason |
|---|---|---|
| Part (1): "models; the licensed lawyer" to "models. The licensed lawyer" | accepted | Breaks a long run-on. Same words and meaning. (unslop made the same change.) |

### unslop (11 edits): 6 accepted, 5 rejected
| Change | Decision | Reason |
|---|---|---|
| Part (1): semicolon to full stop | accepted | Same as humanizer. |
| Part (2): arrows to sentences, and "contestability: hosting" to two sentences | rejected | Brief D step 2, as for quiron. |
| Part (4): "in total, and the average" to "in total. The average" | accepted | Splits a dense sentence. Same facts, one word shorter. |
| Part (4): "2024; the release" to "2024. The release" | accepted | Same reason. I also changed ", and AI causation" to "; AI causation" (cold read, below). |
| Part (4): "drafting, pushing training" to "drafting and push training" | rejected | "pushing" is the original's wording. It marks the training effect as a result of the narrowing. "and push" makes it a separate parallel effect. |
| Part (5): "(E1-secondary, verified): lawyers should" to "verified). Lawyers should" | rejected | The colon marks the next words as the ABA Journal's report. As a new sentence they read as the memo's own claim, which changes their sourcing status. |
| Part (5): "Privilege rulings on third-party AI use: nothing found through the resolver route; not established." to "The resolver route found no privilege rulings on third-party AI use; not established." | accepted | Removes a label-colon. Same scope (resolver route only) and the same "not established". One word shorter. |
| Part (6): "Signpost:" to "A signpost is" and "Wrong-us evidence:" to "Wrong-us evidence is ... that" | rejected | These are section labels. The second version is also ungrammatical ("evidence is ... deployments"). Costs words. |
| Part (6): "not evidence; under C106's" to "not evidence. Under C106's" | accepted | Two separate claims. The full stop does not change the "designed commitments ... not evidence" scope. |
| Part (7): "New here:" to "New here," and the list's semicolons to full stops | rejected | The colon and semicolons hold the three new points under "New here". Split into sentences, the second and third points lose that label. |

## (b) My own cold-read changes
1. Part (3): "The map's axes (cost of checking, location of loss) lack an infrastructure-access axis" to "The map lacks an infrastructure-access axis". Plainer. The claim (a missing axis) is the same. The parenthesis repeated the map's own axes, which the round's readers already have. Made only to free up words; see (d).
2. Part (4): "the release shows no AI cause, and AI causation is not established" to "The release shows no AI cause; AI causation is not established." Plainer; saves one word.
3. Part (5): "The receipt marks the ABA link unverified (HTTP 403)" to "Its link is unverified (HTTP 403)". The mark and the 403 stay, and the Citations header already names receipt-v1.json as the source of the marks. See (d).
4. Part (5): "lawyers should have a reasonable understanding of the technology's capabilities and limitations and independently verify what it returns" to "lawyers should reasonably understand the technology's capabilities and limitations and independently verify its output". Same duty, fewer words. Not inside quotation marks. See (d).
5. Part (5): "binding state law in every jurisdiction" to "binding state law everywhere". Same meaning.
6. Part (2): "we read no source, and C105 is" to "we read no source; C105 is". Saves a word. The "not established" label and the C105 "designed commitment ... not evidence" label stay on the same step.
7. Methods, disclosures (Brief D step 4):
   - Restored the v1 sentence (cut in v2) in shorter form: "The skill's Claude Code tooling was unavailable; we did its steps ourselves." (v1: "The Claude Code agents, hooks and tools named in the skill are not available here; we did the same steps ourselves.")
   - Replaced "Sourcing and claim audit by a Claude Sonnet editor, 10 Dec 2026, on Michael's instruction; persona argument unchanged." with "On Michael's instruction, 10 Dec 2026: Claude Sonnet editors (sourcing audit, structure/trim), Claude Haiku (polish candidates: quiron, humanizer, unslop skills), Claude Opus (merge); persona argument unchanged." (26 words). This keeps the string "Claude Sonnet editor", which the checker requires. deslop is a code-only tool and was not run, so it is not named as a pass.

Left as found, though a cold reader may stumble: "Wrong-us evidence" (a label), "so checking stays lawyer review" (the persona's term), and the H1's em dash (a heading, protected).

## (c) Checker and gate
- `python3 -I $SCRATCH/tokcheck_b.py memo-v2.md memo-v3.md receipt-v1.json`: **HARD CHECKS PASS**. URLs dropped/added: none. Quoted strings lost: none. Numeric tokens lost: none. Ids lost: none. Counts are equal in v2 and v3 for "not established" 5, "our inference" 2, "designed commitment/composite" 3, "verified" 6, "unverified" 2. Headings: (1) to (7), then Citations and Methods, in order. Banned-word hits: none. The checker printed no "dropped" line with content and no "Citations table differ" note. The Citations table is byte-identical.
- Two soft lines, both also printed for v2 against itself (so they predate this pass):
  - `MUST receipt sha A=False B=False`: the checker looks for the sha256 of the receipt *file*. The memo carries the receipt's content hash (bc77e2a3...), which the gate's receipt_intact check confirms.
  - `memo urls not in receipt: https://doi.org/10.1093/jla/laae003`: the receipt has this ref under `doi`, not `url`, so the checker misses it. The gate's citations_match_receipt check passes it.
- Gate: `gate-v3.txt`, exit 0, 5 of 5 checks ok (receipt_intact, pinned_skill 140a4d60ec04, resolver_calls 4, required_sections, citations_match_receipt 4 links, no problems).
- Word count (`wc -w`, whole file): v2 800, v3 **800**. That meets the cap, but I missed the 790 target. The two disclosures added 20 words net, and the room came from the edits in (a) and (b). I found no further cut that left every protected item intact.
- Banned-word grep (probability, likelihood, odds, vote, voting, rank, ranking, percent chance): no hits. No probability, ranking or voting language added.

## (d) Claims whose wording moved (before / after)
- Part (3). Before: "The map's axes (cost of checking, location of loss) lack an infrastructure-access axis". After: "The map lacks an infrastructure-access axis". The claim is unchanged. The memo no longer names the two existing axes.
- Part (5). Before: "The receipt marks the ABA link unverified (HTTP 403)". After: "Its link is unverified (HTTP 403)". The status is unchanged. The attribution to the receipt now comes only from the Citations header.
- Part (5). Before: "lawyers should have a reasonable understanding of the technology's capabilities and limitations and independently verify what it returns". After: "lawyers should reasonably understand the technology's capabilities and limitations and independently verify its output". The duty and its strength ("should") are unchanged. The wording is a little further from the ABA Journal's "reasonable understanding" phrase (sourcing-note.md). It was never in quotation marks.
- Part (5). Before: "binding state law in every jurisdiction". After: "binding state law everywhere". Same meaning; the sheet's own words are "binding state law in every jurisdiction".
- Methods. The editor sentence is reworded and widened as described in (b)7. The persona's argument is not affected.
No hedge was strengthened or weakened. No "not established" or "our inference" label moved to a different step. The part (2) arrow chain is unchanged except for one semicolon inside the public-sector step.

## (e) For Michael to decide
- Part (7) ends "Calling hosting a power center and a domination is our framing." The v1 trim cut the "power center / domination" wording itself, so the sentence now disclaims a framing the memo no longer uses. Choose between restoring a short form of the framing (it would put v3 over 800 unless something else goes) and cutting the disclaimer (saves 11 words, but it removes a persona-position trace). I left it unchanged.
- The (3), (5) and Methods wording changes listed in (d) were made only to fit the restored disclosures under 800. Revert any of them if you prefer the v2 wording, and allow the matching overage.
- Carried over from trim-note.md and still open: the header names E8, but there is no E8 row or E8 claim; the "may leave" paraphrase before the shortened part (7) quote.

## Post-merge edit by the coordinator (10 Dec 2026)
Cut the last sentence of part (7), "Calling hosting a power center and a domination is our framing." The trim in v2 had already removed the "power center" and "domination" wording from the body, so the sentence disclaimed words the memo no longer uses. No claim, source, quote or label changed. Gate re-run: exit 0 (see gate-v3.txt). The header still names E8, although there is no E8 claim or citation; left unchanged for Michael to decide.
