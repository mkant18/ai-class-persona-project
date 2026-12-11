# Michael's decisions on the 3b persona-input editing step (10 Dec 2026)

Registered by the coordinator from Michael's messages on 10 Dec 2026. Status: registered, NOT yet implemented. Implementation starts after context compaction.

## Governing context
- This session only gathers persona inputs. A separate later session compiles them and decides what to keep or remove.
- **No word cap** at this stage. Do not state one to any agent. The real cap belongs to the final merge run (still part of the proposal). The "about 800 words" figure in the original dispatch text was wrongly applied as a hard limit in steps B to D. `memo-v2.md` and `memo-v3.md` are therefore artefacts of that cap.
- Originals (`../<persona>/memo.md`), receipts, gates, scripts, packet and persona cards stay untouched. v1 to v3 and their notes stay as history; the new version is a new file (v4), never a rewrite.
- GitBook and Notion filing: ignore for now. The process is documented another way.

## Decisions
1. **Length cap.** None. See above.
2. **Cuts made only to fit the cap.** Restore all of them in the next version (including safety-community's two "Not established" repeats under Citations, truth-defenders' "It does not make the assumed ruling real.", and every other cut listed in the nine `trim-note.md` files). Build the next version from `memo-v1.md` (sourced and uncapped), not from v2 or v3.
3. **Power-critics.** Restore the dropped E8 and E3 rows and the "power center" / "domination" wording ("Restore"). Keep the trailing part (7) sentence ("Calling hosting a power center and a domination is our framing.") **cut for now**, as Michael said. Tension to report back, not to resolve silently: if the wording returns, the framing disclaimer is the sentence that was cut. Follow Michael's literal instruction and mention it. The E8 header then matches the restored row.
4. **Displaced, "AI-native firms amortise fixed costs".** Accepted (Michael agrees).
5. **Disruptors, part (4).** Restore the original "are the ones buying access" (Michael agrees).
6. **Methods.** No standardised Methods sentence and no editor-pass sentences in the memos. Methods is a whole section handled in the general project-level record (README), so the memos do not need their own methods line about editors. **Do none of the Methods work I proposed** (no uniform sentence, no OpenRouter naming, no deslop mention in memos). Keep only what the memo format and the gate require (a Methods section with the resolver steps, receipt hash and post-hoc disclosure as in the original). If the gate fails, fix only what it flags and say so.
7. **Sourcing.** Fix the sources properly with subagents, and actually verify, so Michael gets a fully finished, clean version.
   - Dispatch subagents (Sonnet) to read the primary sources and check every cited claim and every quotation, not only link reachability.
   - Specific known items: ABA Formal Op. 512 primary text (ABA PDF returns 403 to automated fetch; find the primary text or a faithful mirror; LawSites copy stays labelled secondary until then); *United States v. Heppner* quotes (check against the opinion text, not page images); the *Warner* (E.D. Mich.) reference in displaced (verify or drop); evidence-sheet E5 error (add an errata file, do not edit the frozen sheet; NALP shows firms of 250 or fewer grew most, 1,000+ least); L1 "our inference" labels; the memos' part (7) claims about earlier memos (check the quotes); every "unverified" mark.
   - Every retained claim still needs Michael's human disposition (AGENTS.md rule). The sourcing pass produces evidence for that, not the disposition.

## Planned implementation order (after compaction)
1. Sourcing verification agents (per persona, Sonnet), working on v1 claims and the known items above; outputs under `edited/<persona>/` as new files (suggest `refs-v4.json`, `receipt-v4.json`, `sourcing-v4-note.md`). Plus one errata file for E5 and a primary-source check for Op. 512 and *Heppner*.
2. Build `memo-v4.md` per persona from v1 plus verified sourcing fixes plus the restorations above, with the seven-part structure and no length limit. Honour decisions 3 to 6.
3. Polish with quiron, humanizer and unslop (Haiku candidates), Opus merge, as before but with no cap in any brief. Keep the part (2) arrows unless Michael says otherwise.
4. Independent coordinator verification (gate from the repo root, checker, banned words, originals untouched), word diffs, README entry, commit and push (Michael authorised commit and push).
