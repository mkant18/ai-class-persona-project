# Scenario 3b persona input (further round, frozen 10 Dec 2026)

**Purpose.** Get fresh persona input on Scenario 3, branch 3b (a privilege ruling: courts hold that using a third-party AI waives privilege or work-product protection, status unverified, pushing sensitive work onto private or local models). One fresh consultation per persona, all nine. Source plan: `process/revision-2026-12-10-scenario-1-economist-pass/orchestrator-prompt-scenario-3b-persona-input.md`.

**Status: EXPLORATORY and post-hoc.** Not the paper evidence run. No voting, tally, ranking or likelihood language. Personas argue conditionally ("assume the ruling happens").

**Authorization.** Michael, 10 Dec 2026, asked for this plan to be run "with model:pi/openrouter/qwen/qwen4-35b-a3b sub-agents acting as the personas". This is the SOP rule 2 deviation class already recorded for the pass-2 and coverage-supplement rounds (`process/decision-2026-12-10-shock-document-deliverable.md`, D7/D8). Dispatch go-ahead (SOP rule 6): **GIVEN by Michael, 10 Dec 2026 ("Go for it")**, after seeing the prompt hashes, the new Instructions block and the two deviations below. The deviations are stated plainly in the next section; Michael reviewed them after the run and does not endorse them (see "Post-run record").

**Settings.** SUBAGENT_MODEL_ROUTE = `pi/openrouter/qwen/qwen4-35b-a3b` (provider `pi`, model `openrouter/qwen/qwen4-35b-a3b`, confirmed available via orchestrator_capabilities). CONCURRENCY = 3 (plan default). EXTRA_EVIDENCE = none.

**Freshness (10 Dec 2026).** `git fetch origin` run; branch `scenario-economist-v012-cuts-20261210-1505` is up to date with its origin; nothing to merge. HEAD `ea3e9d30df1999ae80c2d3a1cdbc71bf4b1c448a`. `python3 -m scripts.ars_portable check`: pinned commit 140a4d60ec04, passed.

**Frozen inputs.** `manifest.json` (packet sha256, protocol bundle sha256, per-persona prompt sha256 and own-earlier-memo sha256s). Each `prompts/<persona>.txt` is the coverage-supplement prompt copied byte for byte up to its "## Instructions (coverage supplement)" heading, followed by the new frozen 3b block.

**Allowed inputs per persona:** card and packet (inside the prompt), its own pass-1, pass-2 and supplement memos, the protocol bundle. **Forbidden:** `edited/`, `synthesis/`, `review/`, `writing/deliverable/unified-beliefs/`, any other persona's output.

**Output per persona:** `<persona>/refs.json`, `receipt.json`, `memo.md`, `gate.json`; failed attempts kept as `*-attempt-N`.

## Deviations from the plan text (stated plainly)

Deviations 1 and 2 were in force for all nine dispatches. Michael saw them before dispatch, reviewed them again after the run, and chose NOT to rerun the personas on corrected prompts. He does not endorse them. Items 3 and 4 were found on review. All four are recorded here so no reader assumes the run followed the plan text exactly.

1. The new block's heading reads "## Instructions (scenario 3b further input)" instead of keeping "## Instructions (coverage supplement)", so the model is not told it is writing a coverage supplement. Block text itself is verbatim from the plan.
2. The plan says to mention existing memos in a "prior work" line, but the frozen block has no such line. I left the frozen text untouched; the sub-agent is told by the dispatch message which of its own earlier memos it may read.
3. **Truth-defenders fix attempt exceeded the plan's fix rule.** The plan allows one fix attempt limited to marks and sections. Attempt 2 split Part 5 as intended but also trimmed and reworded prose in parts 1, 2, 3, 7, Citations and Methods (diff recorded; no marks, links or sections added or removed). Michael accepted this on review, 10 Dec 2026.
4. **Length.** Four memos exceed the "under about 800 words" cap (builders 959, disruptors 911, power-critics 836, environmental-critics 817); safety-community sits at 800 and displaced, geopolitical-hawks and truth-defenders just under (798, 798, 799). The ars_portable gate does not enforce length, so they passed the gate. Power-critics and displaced were trimmed by the agent before the final gate was saved (same files).

## Post-run record (10 Dec 2026)

- **Commit and push.** The plan said not to commit or push unless Michael said so, and the README recorded his go-ahead for dispatch only. The eleven commits were pushed to origin; Michael authorized the commit and push on review, 10 Dec 2026. That authorization is recorded here after the fact.
- **Review.** An independent read-only review replayed every gate (all exit 0), re-checked the prompt, packet, bundle and memo hashes, and found the quality caveats in the Results table below. Edited copies that address them are produced under `edited/` (see the follow-up log). Original memos, receipts and gates in this folder are unchanged.

## Dispatch log

- 10 Dec 2026: prompts built and hashed; Michael gave the go-ahead. Dispatch in waves of 3 (builders, displaced, disruptors first; then environmental-critics, humanists, geopolitical-hawks; then power-critics, safety-community; truth-defenders last). All nine returned by 10 Dec 2026, eight gates passed on the first attempt, truth-defenders on the second. Provider `pi`, model `openrouter/qwen/qwen4-35b-a3b`, shared checkout.

## Results

| Persona | Gate (replayed read-only) | Attempts | Words (total / before Citations) | Links verified / unverified | Receipt sha256 | Defects |
|---|---|---|---|---|---|---|
| disruptors | passed (exit 0) | 1 | 911 / ~639 | 1 / 3 (+ privilege rulings "not established") | 00c1e18f6345…5929 | Over the ~800 cap (911 total) and over ~500 body; E1, E3, E4 listed with "no link on evidence sheet" although the instructions ask for a link on every source; OpenAlex budget and Semantic Scholar 429 recorded in receipt; no banned-word hits; part (7) claims about its earlier 3b memos not checked against them (unverified). |
| displaced | passed (exit 0) | 1 (agent re-ran after a length trim; same files) | 798 / ~650 | 2 / 1 (ABA Op. 512 link 403, no resolver match) | 7b691db026ff…1415 | Total just under the ~800 cap, body over ~500; Semantic Scholar and part of OpenAlex rate-limited (in receipt); privilege rulings, rule text on vendor-side processing and junior-hiring effect marked "not established"; no banned-word hits; part (7) says its pass-2 memo skipped 3b and does not mention the earlier supplement memo on 3b (not checked against the memos). |
| builders | passed (exit 0) | 1 | 959 / ~667 | 1 / 3 (E1, E4, E5 no link, unverified) | 19a7a04b0afe…821d | Over the ~800 cap (959 total) and ~500 body; E4/E5 figures (2L summer associates, lateral hiring) rest on unverified sheet sources; OpenAlex budget exhausted and Semantic Scholar 429 (in receipt); memo records a deviation from the card's "no tools" clause (the mandatory resolver step); no banned-word hits other than its own "no likelihood estimated; no rankings" compliance note (allowed); agent reported my brief's supplement-memo path as wrong, but it read the memo at the correct supplement/ path. |
| environmental-critics | passed (exit 0) | 1 | 817 / ~579 | 2 / 1 (E1 no link, unverified) | bc7881e74942…fce8 | Slightly over the ~800 cap by `wc -w` (817; agent counts 765 word tokens); E4 and E5 are mentioned in part (4) as "unverified" but have no Citations rows or refs.json entries; part (2) attributes to L1 (Power Hungry Processing) a claim that dedicated private clusters carry more embodied infrastructure per task than shared systems, which L1 may not support (needs human check against the source); L1 is outside-sheet, carried from the earlier supplement and resolver-verified; OpenAlex budget and Semantic Scholar 429 in receipt; no banned-word hits (one compliance note). |
| humanists | passed (exit 0) | 1 | 765 / ~530 | 1 / 3 (E1, E4, E5 no link, unverified) | 714bca4286ab…e68d | Thinnest citation base again (E2 the only verified source, no outside-sheet source); within the ~800 cap; Methods names card influences (Chiang, Turkle, Lee/Sarkar, Bastani, Brynjolfsson/Li/Raymond) as designed commitments with no links; part (7) says the supplement "treated 3b mainly as a market-split story" (not checked against the memo); no banned-word hits (one compliance note). |
| geopolitical-hawks | passed (exit 0) | 1 | 798 / ~545 | 2 / 3 (E2, E8 verified; E1 link 403 and no resolver match, and that E1 URL is not on the evidence sheet (agent-supplied); E4, E5 no link; all unverified) | bba6d271da8e…755f | Just under the ~800 cap, body over ~500; E4/E5 figures (2L summer associates, laterals) rest on unverified sheet sources; privilege rulings, ruling scope and junior-training effect marked "not established"; OpenAlex budget exhausted and Semantic Scholar 429 in receipt; no banned-word hits; part (7) says its supplement treated the ruling as hypothetical (not checked against the memo). |
| safety-community | passed (exit 0) | 1 | 800 / ~556 | 2 / 0 (R1 = E2 Dahl et al. verified; R2 = LawSites secondary confirmation of ABA Op. 512 verified) | 0d435f3d07b9…c57b | At the ~800 cap by `wc -w` (800), body over ~500; the ABA opinion itself (E1) is cited only through a secondary blog post (R2), so "verified" covers the LawSites link, not the opinion text; E3, E4–E6 and the privilege ruling listed as "not established"; E4–E6 not used as evidence; OpenAlex budget and Semantic Scholar 429 in receipt; banned-word grep hit only its own "stress question is not answered here" compliance note; part (7) says its supplement framed migration mainly as cost-and-segmentation with vendor gatekeeping (not checked against the memo); part (7) also says the ruling "may improve" control properties for firms that can fund private stacks, a conditional argument, not a forecast. |
| power-critics | passed (exit 0) | 1 (agent trimmed from 946 words before saving the final gate; same files) | 836 / ~601 | 2 / 2 (E2, E8 verified; E1 and E4 unverified) | 83dcb36adb90…5aeb | Over the ~800 cap (836) and ~500 body; formatting slip: the "## (7)" heading is glued to the end of part (6) with no line break; the E1 URL in Citations is not on the evidence sheet (the sheet gives no E1 link; the agent supplied one, receipt marks it unverified); E4 has no link; part (4) says "2025 offers near flat" while the sheet says offers for summer 2026 were nearly unchanged (wording mismatch, human check); part (2) uses card items C105/C106 and a "state process" point for public-sector hosting that no cited source supports; Arizona/Utah, privilege rulings and AI causation marked "not established"; no banned-word hits; part (7) says earlier memos framed the split as "large firms build or buy; small firms rent or exit" (not checked against them). |
| truth-defenders | passed (exit 0) on attempt 2; attempt 1 FAILED (exit 2, kept as `memo-attempt-1.md` and `gate-attempt-1.json`) | 2 (one fix attempt, the plan's maximum) | 799 / ~520 | 2 / 3 (E2, FRCP26 verified; E1, E4 unverified; MR16 in receipt unverified (403) but not cited in the memo) | 276ae463ec69…68bc | Attempt-1 failure: a Cornell URL shared a paragraph with the word "unverified" (E1), so the mark check saw conflicting marks and 845 words exceeded the cap. DEVIATION from the plan's "marks/sections only" fix rule: the fix split Part 5 into three paragraphs as intended, but the agent also trimmed and reworded prose in parts 1, 2, 3, 7, Citations and Methods (diff against attempt 1 recorded; no marks, links or sections were added or removed); body over ~500; E1 and E4 "none in sheet" links; FRCP 26 is outside the sheet and "verified" means only that the Cornell page answered 200, not that the memo's reading of Rule 26(b)(3) was checked; part (3) claims waiver would make the verification record discoverable and that private models "double as surveillance" with no cited source (human check); privilege rulings and the Model Rule 1.6 lookup marked "not established"; no banned-word hits; part (7) says earlier memos read the split as an "evidentiary caste system" (not checked against them). |

## Editing follow-up (10 Dec 2026, after the run above)

The run above and its nine original `memo.md` files are unchanged. Edited copies live in `edited/<persona>/`. Michael named Claude editors for this step and said to run quiron, humanizer, unslop and "deslop". All of it was on his instruction on 10 Dec 2026.

**Steps (briefs in `edited/_briefs/`)**
1. A, sourcing audit (Claude Sonnet, one per persona): `memo-v1.md`, `refs-v1.json`, `receipt-v1.json`, `gate-v1.txt`, `sourcing-note.md`. Rebuilt Citations and the receipt; corrected claims against sources.
2. B, seven-part structure and trim to about 800 words (Claude Sonnet): `memo-v2.md`, `gate-v2.txt`, `trim-note.md`.
3. C, polish (Claude Haiku, three independent candidates per memo, one each with quiron, humanizer and unslop): `edited/<persona>/polish/<skill>.md` and `<skill>-note.md`. Quiron is the illien-dev/quiron skill (commit c0168b6).
4. D, merge and fidelity audit (Claude Opus): `memo-v3.md`, `gate-v3.txt`, `fidelity-note.md`.
5. `memo-v3.worddiff.md` is a mechanical word diff from the original `memo.md` to `memo-v3.md`.

All v3 memos pass `check-memo` against `receipt-v1.json` (exit 0), are at or under 800 words by `wc -w` and have no banned-word hits. The coordinator re-ran each gate and a token checker (URLs, quoted strings, numbers, ids, headings, Citations table against v2) independently of the editors.

| Persona | Original words | v1 | v2 | v3 |
| --- | --- | --- | --- | --- |
| builders | 959 | 1370 | 795 | 799 |
| displaced | 798 | 1595 | 799 | 795 |
| disruptors | 911 | 1628 | 798 | 800 |
| environmental-critics | 817 | 1383 | 798 | 799 |
| geopolitical-hawks | 798 | 1294 | 794 | 800 |
| humanists | 765 | 1097 | 799 | 799 |
| power-critics | 836 | 1138 | 800 | 789 |
| safety-community | 800 | 1692 | 788 | 799 |
| truth-defenders | 799 | 1780 | 799 | 800 |

**Deviations and things to know**
- **deslop was not run.** The dabit3/deslop repository (commit a594d94) is an npm tool that finds AI "slop" in code diffs (obvious comments, needless try/catch, verbose names). It does not apply to prose memos. If Michael meant a prose tool, stop-slop or another writing skill could be run as a further pass.
- **Persona text was edited by Claude models, not local Qwen.** The SOP says persona text normally comes from local Qwen; Michael named Claude editors for these passes. Persona argument was meant to stay unchanged, but the 800-word whole-file cap forced cuts (see each `trim-note.md`).
- **Flagged-edit format.** The SOP (section 5) asks for `[[edit: who, date, reason]]` markers. These were not hand-made; the diff is mechanical and the reasons are in the per-persona notes.
- **Cross-persona note display.** Two sourcing editors printed another persona's `sourcing-note.md` by accident (safety-community displayed builders'; truth-defenders displayed power-critics'). Both state they used nothing from it.
- **Gate scope.** `check-memo` checks receipt integrity, resolvers and sections, and link marks. It does not check word count, banned words or whether a source says what the memo claims. "Verified" means a reachable link or resolver match.
- **Opus kept the part (2) arrows** in every memo, over all three polish candidates, to preserve the stated order of the causal chain.
- **Coordinator edit after merge:** power-critics lost one trailing sentence in part (7) that disclaimed wording the trim had already removed (see its `fidelity-note.md`).
- **Not done:** GitBook and Notion filing; no synthesis or comparison across personas.

**Length cap (correction, 10 Dec 2026).** Michael said the 800-word cap does not make sense for these memos and that no cap should be given at this stage. The real cap belongs to the final merge run, which is still part of the proposal and is the next step. The "about 800 words" figure came from the original dispatch text, and steps B to D applied it as a hard limit on the whole file. So `memo-v2.md` and `memo-v3.md` carry cuts of persona argument that were made only to fit it (listed in each `trim-note.md`). `memo-v1.md` (sourced, structured by the persona, uncapped) still holds the full argument. Treat v2 and v3 lengths as an artefact of that cap, not as a decision about length.

## v4 build (10 Dec 2026)

This build implements Michael's decisions in `edited/DECISIONS-2026-12-10.md`. Each persona has a new `edited/<persona>/memo-v4.md`. It is built from `memo-v1.md` and has no length cap: everything v2 and v3 cut to fit the old 800-word limit is back. Originals, receipts, gates, packet, cards and all v1–v3 files are unchanged. This is still persona input: the later compile session sets the real cap and decides what to keep. No claim here has Michael's human disposition yet.

**Steps and models**
1. **Shared source dossiers.** Three Claude Sonnet agents read primary texts (`edited/_sources-v4/dossier-S1..S3.md`, plus `errata-E5.md`). Extracted texts went to the session scratchpad, and each file's sha256 is recorded in the dossiers. The frozen evidence sheet is not edited.
2. **Per-persona sourcing.** One Sonnet agent per persona wrote a claim ledger and a fix list with exact old and new text. Outputs: `refs-v4.json`, `receipt-v4.json` from `ars_portable verify`, and `sourcing-v4-note.md`.
3. **Build.** One Sonnet agent per persona wrote `memo-v4-base.md`: v1, plus the fix list, plus Michael's restorations, in the seven-part structure. There is no editor-pass sentence in Methods.
4. **Polish.** Three candidates per persona (quiron at c0168b6, humanizer, unslop) were written by **Qwen4 35B A3B** (`openrouter/qwen/qwen4-35b-a3b`) through the Pi provider. They are in `polish-v4/`. A capability probe confirmed that Qwen could read and write files and run commands.
5. **Merge.** One Claude Opus agent per persona wrote `memo-v4.md`, `gate-v4.txt` and `fidelity-note-v4.md`.
6. **Coordinator verification.** Claude Opus ran these checks independently of every agent:
   - gate exit 0 for all nine against `receipt-v4.json`;
   - seven numbered headings, then Citations and Methods;
   - zero "unverified" marks;
   - the banned-word grep, judged hit by hit (the remaining hits are quoted rule text or the memo's own no-probability disclaimer);
   - a checker run of base against v4 and of v1 against v4, where every v1 loss traces to a fix-list item;
   - a mechanical check of every quotation in the body against the extracted primary texts and the persona's earlier memos.

   The quotation check found all quotations. The only misses were Op. 512 sentences split by a page break with footnotes in between, which were checked by eye, and two definitional scare quotes in truth-defenders.
7. **Word diffs.** Each persona has `memo-v4.worddiff.md`, a mechanical diff from the original `memo.md` to `memo-v4.md`.

| persona | original | v1 | v3 | v4 | gate | links | unverified |
|---|---|---|---|---|---|---|---|
| builders | 959 | 1370 | 799 | 1460 | 0 | 5 | 0 |
| displaced | 798 | 1595 | 795 | 1980 | 0 | 7 | 0 |
| disruptors | 911 | 1628 | 800 | 1819 | 0 | 6 | 0 |
| environmental-critics | 817 | 1383 | 799 | 1766 | 0 | 7 | 0 |
| geopolitical-hawks | 798 | 1294 | 800 | 1486 | 0 | 6 | 0 |
| humanists | 765 | 1097 | 799 | 1277 | 0 | 7 | 0 |
| power-critics | 836 | 1138 | 789 | 1428 | 0 | 6 | 0 |
| safety-community | 800 | 1692 | 799 | 1873 | 0 | 8 | 0 |
| truth-defenders | 799 | 1780 | 800 | 2183 | 0 | 6 | 0 |

Word counts are `wc -w` of the whole file. They are a record, not a target.

**What the primary sources showed (summary)**
- **ABA Formal Op. 512.** The Internet Archive copy of the ABA's own PDF is byte-identical to the LawNext copy that the memos link, so that link is now labelled a faithful mirror. Op. 512 does not discuss privilege waiver or work product.
- ***United States v. Heppner*** (S.D.N.Y., ECF No. 27, memorandum of 17 Feb 2026 explaining a bench ruling of 10 Feb).
  - No native text layer exists. Quotations were checked against Akin Gump's OCR copy and the page images.
  - CourtListener storage ids 652137 and 652138 serve the same scan; the docket is 71872024.
  - The ruling concerns a defendant's own use of a public AI platform. Waiver appears only as an "even if" alternative in footnote 3.
- ***Warner v. Gilbarco*** (E.D. Mich., ECF No. 94, 10 Feb 2026) was verified from its primary text. It is a magistrate judge's work-product order for a pro se plaintiff. Displaced now cites the opinion itself, not the Proskauer alert. Other trial-level rulings (Morgan, Tate and others) are in dossier S2. They were added only where a memo's "none found" statement would otherwise be false.
- **E5 (NALP).** "Mostly larger firms" is wrong. Firms of 250 or fewer lawyers grew most (about 44%) and firms of more than 1,000 grew least (10.6%). See `errata-E5.md`.
- **Dahl et al.** The 58%–88% sentence quoted in several memos is from the arXiv v2 abstract, not the journal abstract the DOI points to. The memos now use the journal's own wording.

**Coordinator edits (each recorded in an addendum in that persona's notes)**
- **displaced:** exact Dahl title and the *Heppner* ECF 27 link in `refs-v4.json`. Verify was rerun and all 8 refs are verified; the agent's receipt is kept as `receipt-v4-agent.json`.
- **displaced:** added a Gibson Dunn Citations row, because the body names that source.
- **builders:** removed an optional, unverified docket row.
- **disruptors and humanists:** moved quotation punctuation outside the marks.
- **humanists:** Methods cites only `receipt_sha256` and names `gate-v4.txt`.
- **power-critics:** replaced the builder's "appellate" signpost with the smaller "a further … decision … beyond Heppner".

**Deviations and things to know**
- **deslop was not run.** It is a code-diff tool and does not apply to prose.
- **Polish by Qwen through OpenRouter.** The OpenRouter key stayed in the environment.
- **Upstream failures.** Four Qwen runs failed upstream (Chutes: "Malformed Qwen4 tool call: text outside a parameter") and wrote nothing: disruptors quiron, environmental-critics unslop, truth-defenders humanizer, and safety-community unslop (twice). Each was retried once. Safety-community unslop failed both times, so that merge used two candidates. No other model was substituted.
- **File naming.** One Qwen note was saved as `SKILL-note.md` and renamed to `humanizer-note.md`; its content is unchanged.
- **Quiron path.** The polish brief gave the quiron path as `ext/quiron/repo`; the clone is at `ext/repo`. The agents found it there.
- **Hash convention.** Methods cites each receipt's own `receipt_sha256` field, as the original memos do, not the file's sha256.
- **Provenance phrases in the body.** Phrases such as "The editor read …", "editor-added" and "the editor checked these quotations against page images" are kept in builders, disruptors, geopolitical-hawks and humanists. They disclose material the persona did not supply, and OCR-only checks. They are not Methods editor-pass sentences. Michael may want them reworded.
- **Cross-persona displays.** No agent reported reading another persona's output in this build.
- **What stays unverifiable:**
  - card tags (the cards are not editor inputs);
  - *Heppner* native text (none exists);
  - the ACM version of Luccioni et al. (403; arXiv was read);
  - NALP's members-only full reports;
  - Bloomberg Law beyond its readable portion;
  - reporter citations for *Heppner* and *Warner*.
- **Not done:** GitBook and Notion filing; any synthesis or comparison across personas; any Methods standardisation.
