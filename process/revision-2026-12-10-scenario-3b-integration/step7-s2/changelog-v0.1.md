# Changelog — Scenario 2 v0.1 (Stage 4, compressed ladder)

Written December 10, 2026 by the implementation sub-agent (coordinator thread 6f1b04f2). Output: `writing/deliverable/scenario-2-draft-2026-12-10-v0.1.md`. This folder holds the gate outputs. No frozen input was touched (history guard PASS); no commit, push or branch change was made.

Grounding read: AGENTS.md; run-plan-scenarios-2-3.md (§4 Stage 4, §5 gates, §6 consistency, §7 budget); deliverable-plan v0.5; outline v3 §4; scenario-1 v0.14 (style/layout template); shared-background v0.1; step1 answers (Michael, incl. M10 and answer 5 titles); step6-s2-s3-sources (source-registry.json, receipt-s2.json, claims-by-source-s2.json, audit-notes.md, please-review.md); the nine unified-beliefs sheets' Shock 2 sections; style-economist-notes.md; supplement/README.md (owed branches).

## 1. Structure decisions

1. **H1** is the M12 default working title, "Scenario 2 — The money and the buyers move". No stylistic title invented; candidate titles remain Michael's (answers item 5). A one-sentence standfirst traces to outline v3 line 62 ("Drives axis 2, who bears the loss") plus the branch definitions.
2. **Primer (~189 words)** carries shock-specific matter only: the two branches defined from outline v3 lines 65–66 / pass-1 prompt lines 82–83, each assumed with no likelihood judgment; the shared questions (who works / who checks / where the loss lands); the coverage fact (no supplement owed for Shock 2); one linkage sentence to Scenario 3 for the stress question. Nothing restated from the shared background (panel, map definition, evidence marks, [SUPP] meaning all live there).
3. **Coverage claim.** The supplement matrix (`supplement/README.md`, "Owed branches") lists no Shock 2 branch for any persona; geopolitical-hawks.md:61 and power-critics.md:63 record both branches chosen in every generation. Builders skipped 2a in pass 1 and argued it from pass 2 onward (builders.md:37) — a generation skip covered by the portable round, not a coverage supplement. Hence "No position below rests on a coverage supplement" and zero `[SUPP]` tags (gate-confirmed count 0).
4. **Branch headings** mirror v0.14 forms: "## Branch 2a — A shared vendor failure reprices risk", "## Branch 2b — Clients bypass the billable hour", "## Across the branches", "## Appendix: sources and method".
5. **Cause labels** follow the v0.14 practice of naming the cause in plain prose rather than literal a1/a2 tokens. Mapping: normative red line (a2) — 2a insurer-regulator dispute ("on a normative red line: appealability and public reason"); mechanism (b) — 2b sign-off split ("divides the positions, on mechanism") and 2a Humanists' pricing mechanism; evidence & epistemic posture (c) — 2a "Evidence posture converges on restraint"; map-forced framing (d) — 2a Geopolitical Hawks' "the actor the map has no slot for", 2b "One map challenge recurs: the map treats 'the parties' as a single block", Safety Community's "third case the two-axis map misses"; unresolved counterfactuals (e) — 2b inertia rival ("no sheet settles it — an unresolved counterfactual"); card salience (a1) — Builders' "the card's central access risk", Truth Defenders' least-resourced-party concern.
6. **Coalitions by named membership, never counted**; no counting/ranking words (gate-confirmed: "all nine", "coalition", "majority" etc. all 0 in the reader layer).
7. **Footnotes**: 8 numeric notes, first-use order 1..8; short-form repeat "see note 2" in 2b points back at the S01 note. Each source note carries [S##; E#] tokens where applicable. Note 1 is a repo-record note (no URL needed), mirroring v0.14's practice.
8. **S01 handling**: unverified mark kept exactly as receipt-s2.json says; content-check wording copied from Scenario 1 (v0.14 note 10) with the step-6 addition (read from the LawNext-hosted mirror S22, recorded byte-identical to the archived ABA file; do not cite for privilege/waiver). No upgrade anywhere.
9. **Crosby/Testudo wording** follows the please-review §B items 2–3 proposals *pending Michael's M7 rulings*: "$5 million policy ... obtained through Testudo and described by trade press as Lloyd's-backed", attributed to the company/trade press, with "scope, exclusions, limits and paid claims not established". The draft never says "no lawyers needed", never presents the figure as independent verification, and never calls Testudo an insurer in the reader text (note 5 attributes "insurer" to the Testudo release, per proposal 3).
10. **"Under current rules" (please-review §B item 1)** does not arise in Scenario 2: S23 (TechCrunch) is not in receipt-s2, and the phrase appears nowhere in this draft.
11. **Appendix**: Notes, Citations (all 15 receipt refs, marks exactly per receipt-s2.json, content-check column from audit-notes.md with Scenario 1 wording carried verbatim where Scenario 1 audited the source), Methods (stamp line with receipt sha256 f76265ab…, pinned ARS commit 140a4d60ec04…, exploratory/pre-freeze status, model/route note, short labels, sheet-locator table), and "### About this draft" (retained per the task brief although v0.14 dropped it in v0.12 — flagged here for the coordinator).
12. **Sheet-locator key (M9, as v0.14)**: inline b-note markers are banned by the footnote gate, so, as in v0.14 after its v0.12 change, persona attributions are keyed in the "Sheet locators for persona attributions" table under Methods, one row per reader-layer paragraph, with a "what the sheets do and do not support" column. The full attribution-by-attribution audit is in `fidelity-v0.1.md` in this folder.

## 2. Word counts (G7 manual; gates.py INFO agrees)

| Section | Words | Working split (§7) | Delta |
|---|---|---|---|
| Primer | 189 | ~180 | +9 |
| Branch 2a | 390 | ~370 | +20 |
| Branch 2b | 353 | ~370 | −17 |
| Across the branches | 161 | ~160 | +1 |
| **Sections sum** | **1,093** | **~1,080 (D9)** | **+13 (+1.2%)** |
| Reader layer incl. H1+standfirst | 1,142 | — | ≈4.6 pp at 250 w/p |
| Appendix (outside the 27-page count per M10) | 2,638 | — | — |

Drafting cuts applied in-run (verbatim, per run-plan §10): (a) the 2a signposts/falsifiers sentence "Signposts converge on AI exclusions in malpractice policies, or insurers pricing by verification standard, by 2030; the falsifiers differ." — signposts survive in "Across the branches"; (b) the 2b sentence "Humanists add that the business-model pressure is reported, not proven — coverage of a forecast, not a forecast verified.[^7]" — Humanists remain named in the access-split group; S45 stays in the Citations table and its sheet wording is kept correct in the locator row; (c) per-persona junior enumerations in both branches compressed to one clause each (locators carry the detail); (d) smaller clause trims: Displaced's "every firm calls the same indemnity in the same week" (displaced.md:73), Disruptors' 2a objection-and-answer (disruptors.md:68), Humanists' loss-pull-back-if-duty-survives clause (humanists.md:73), Displaced's matter-driver-to-warranty-giver chain (displaced.md:91), Geopolitical Hawks' "rather than premium" and "if correlated failure hits critical matters" conditions (geopolitical-hawks.md:65), Truth Defenders' "the record loses contestability even though the money moved cleanly" clause (truth-defenders.md:63). All are recoverable from the cited sheet lines.

Remaining overrun is +1.2% on the analysis total, sitting mostly in 2a (+20 against its 370 split, partly offset by 2b at −17; Primer +9; Across +1). Named-position density (nine personas per branch, each with its unified position, plus sourced coalitions and divergences) is what costs the words. If Michael rules (M11) that strict splits matter, the ranked further-cut candidates, in order, are: (1) 2a "Junior readings diverge too, and no net effect is established." (−10); (2) primer study-scope clause (−12; v0.14 precedent keeps it); (3) Across "The second shared theme" sentence compression (−8); (4) 2a Geopolitical Hawks state sentence (−30; drops GH's only named 2a position — violates the nine-names rule unless replaced); (5) 2a Environmental Critics lifecycle sentence (−25; same violation). None applied without a ruling.

## 3. Attributions and locators

Every persona attribution in the reader layer is keyed in the Methods sheet-locator table (paragraph → file:line → support/limits) and audited sentence-by-sentence in `fidelity-v0.1.md`. Counts: 9 personas named in 2a, 9 in 2b (gate-confirmed); 35 attribution rows in the fidelity file; 0 silent attributions. Sources behind named positions: the nine sheets' Shock 2 sections (locators in the Methods table and fidelity file).

## 4. Sources carried, held back, and dropped

- **Carried into the reader text (footnoted):** S01/S22 (note 2, unverified), S03 (note 3), S26 (note 4), S25 (note 5), S24 (note 6), S04 (note 7), S05 (note 8).
- **In the Citations table, not footnoted:** S07 (over-reading flag, please-review §B item 4 — the builders' "(the E7 ecosystem)" gloss is dropped, not carried), S15 (abstract-level/framing only; the infrastructure-concentration claim is the persona's own argument per audit-notes), S29 (**not located** — link lands on the TMCnet blog index; CONTENT NOT CONFIRMED; deferred to Michael), S30, S35 (headline-level only), S39, S45 (sentence cut for length, see §2(b)).
- **Mark discrepancy noted, receipt governs:** the sheets label E4/E5 "(unverified)" as written at run time; receipt-s2.json marks S04/S05 verified (link answered 200). The draft cites them through notes 7–8 with the receipt marks and keeps only the audited reading ("no AI-caused signal"), which audit-notes confirms ("AI" not found in the S04 text; no AI cause in S05).
- **Nothing outside receipt-s2.json is cited.** No URL appears in the draft that is not in the receipt with the same mark (gate-confirmed: 15 unique URLs, 0 problems).

## 5. Items deferred to Michael

1. **M7 evidence rulings** on please-review §B items 2–3 (Crosby coverage-chain wording; Testudo as insurer) — the draft uses the proposed wordings pending his rulings; item 4 (E7 gloss) was resolved by dropping it.
2. **S29 (TMCnet, "underwriters as regulators")**: not located. Decision needed: leave uncited (current state), source the point from S35 at headline level, or cut. The Safety Community position itself is carried from the sheet without the trade citation.
3. **Title candidates** for the final H1 (answers item 5; M12). Current H1 is the default working title.
4. **Length ruling (M11)** if the +20 words in 2a against its split must come out — ranked candidates in §2.
5. **Commentary body** (~3 pp) — placeholder with four prompt bullets drawn from this scenario's divergences (insurer-regulator split; small-client fault line; weight of the coverage chain; junior readings).
6. **Claim dispositions (M14)** for every retained factual/legal claim before v1.0.
7. **"About this draft" section**: retained here per the task brief although v0.14 dropped it in its v0.12 change — confirm whether the appendix layout should match v0.14 exactly (drop the section) or keep it for S2/S3.
8. **Cross-reference target check**: "Across the branches" points to Scenario 1 branches 1a and 1b by name; verify when the Scenario 1 retrofit (run-plan Stage 10) lands that those branch labels remain the right anchors.

## 6. Gate results (outputs in this folder)

1. `check-memo-v0.1.txt` — `python3 -m scripts.ars_portable check-memo --memo <draft> --receipt <receipt-s2.json>`: **passed: true**, exit 0 (receipt intact; pinned 140a4d60ec04; resolvers arxiv/crossref/openalex/semantic-scholar; Citations and Methods present; 15 links, 0 problems).
2. `gates-scenario-2-draft-2026-12-10-v0.1.md.txt` — `gates.py OLD=NEW step7-s2 receipt-s2.json inputs-sha256.txt`: **exit 0, HARD FAILS: []**. Details: URLs all in receipt (15 unique, 0 flagged, marks match); footnotes 1..8 in first-use order, every marker defined, every def used, "see note N" points earlier; no provisional/b-note markers; persona sets unchanged and all nine names present in each branch (manual re-check, same result); likelihood words 0; no we/I/our; no counting/ranking words; American-spelling heuristic clean; history guard PASS (all frozen inputs unchanged); sentence diff trivial (OLD=NEW first draft).
3. Manual checks recorded in §2 (word counts) and §3 (attributions); URL/mark/persona checks re-run manually after the final edits with the same results.
