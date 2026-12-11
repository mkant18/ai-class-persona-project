# Changelog: Scenario 1 v0.10 -> v0.11 (Economist pass, Phase A+C)

File: `writing/deliverable/scenario-1-draft-2026-12-10-v0.11.md`. Base: v0.10 (sha256 a78b1a5e...). v0.1-v0.10 unchanged (sha256s.txt). Not committed. No process record, Notion or GitBook item made (ruling 12). receipt.json not edited. No URL changed.

Rulings applied: 1-12 as given by Michael. Plan items applied: 4, 6, 7, 8, 10, 11, 17, 18, 20, and 19 in part. Item 16 left as is. Items 2 (concordance), 3 (map), 5 (short form), 9 (residency), 12 (name) and 15 (headline) follow the rulings.

## Changes by plan item / ruling

**Ruling 1 (panel table).** New section "## The panel" after the Primer: nine rows, Persona | Card subtitle | Currency, caption "From each persona's v0.1 card." Source: line 1 of each card's `card.text` (subtitle, with the trailing " v0.1" version label dropped) and the "Currency:" line (value only; the label "Currency:" and the clause "Scope: AI governance and professional/legal choices.", which is identical on all nine cards, dropped). Framework and Status lines skipped. Rows for verification:

| Card file | Row as printed |
|---|---|
| agents/persona-builders-v0.1.json | Builders / The Access and Capability Builder / Capability, affordable expertise, productive opportunity. |
| agents/persona-displaced-v0.1.json | Displaced / The Worker Voice and Formation Advocate / Livelihood, dignity, bargaining power, professional formation. |
| agents/persona-disruptors-v0.1.json | Disruptors / The Contestable Gatekeepers and Commons Builder / Entry, autonomy, access, freedom to challenge gatekeepers. |
| agents/persona-environmental-critics-v0.1.json | Environmental Critics / The Material Limits and Ecological Justice Advocate / Carbon, water, material throughput, ecological justice. |
| agents/persona-geopolitical-hawks-v0.1.json | Geopolitical Hawks / The Strategic Capacity and Sovereignty Advocate / Relative security, resilience, technological sovereignty. |
| agents/persona-humanists-v0.1.json | Humanists / The Judgment and Human Relationship Advocate / Meaning, independent judgment, reciprocity, civic agency. |
| agents/persona-power-critics-v0.1.json | Power Critics / The Accountability and Non-Domination Advocate / Contestability, democratic agency, non-domination. |
| agents/persona-safety-community-v0.1.json | Safety Community / The Controllability and Course-Correction Advocate / Controllability, reversibility, preserved future options. |
| agents/persona-truth-defenders-v0.1.json | Truth Defenders / The Evidence Commons and Due Process Advocate / Warranted trust, verifiable evidence, public reason. |

**Ruling 2 / item 2.** S-IDs and E/N/L references kept in every note and in the Citations "Packet / persona ref" column. No concordance. All 12 [SUPP] tags kept.

**Ruling 3 (cite all sources).** Reader layer audited sentence by sentence against S01-S21 and the nine unified-beliefs sheets (four read-only audit agents; locators spot-checked by the writer: about 150 file:line locators printed and read). Result: 26 new notes, b1-b26, one per paragraph with persona attributions, citing `writing/deliverable/unified-beliefs/<persona>.md:<line>`. Each note gives the supporting lines and, where a sheet carries only part of the sentence, says so ("not on this sheet", "the author's reading"). This follows the convention already used in the S-notes' content checks. No persona wording in the body changed because of the audit; the findings are listed below for Michael. Labels b1-b26 keep numeric notes 1-30 unchanged (ruling 5). No plan cut dropped a source citation: [^1] stays on the shortened Jev sentence, [^2]-[^8] stay in place, and the short-form notes keep their S-IDs. The Primer sentence citing Dahl keeps [^2], and the Citations table still lists all 21 sources.

**Ruling 4 / item 3 (the map).** Primer sentence replaced: old "They also had a simple frame built on the two questions, which they and this document call "the map"; the Process section sets it out." -> new "They also worked from a simple frame, "the map", which sets out two axes, how costly checking is and whether the loss stays with the parties or moves to new third parties, and marks three worlds on them: scaled work, delegated work and an expert bottleneck." Wording source: `writing/plan/outline-three-shocks-2026-12-08-v3.md` line 9 ("two axes (how costly checking is; whether the loss stays with the parties or moves to new third parties)") and line 12 ("the map the shocks move firms across (World A scaled work, World B delegated work, World C expert bottleneck)"); line 112 (persona prompt, "a map of three worlds"). The pointer "the Process section sets it out" is dropped (no Process section exists in this file). World letters A/B/C left out, since the body no longer uses them. 1c paragraph 5 (v0.10 line 59): three uses of "the map" become one plus "it" twice: "Environmental Critics note that it has no axis measured in physical units, and they insist on rebound, since cheaper legal action means more of it; ..." and "Displaced adds that it lets review absorb the savings but ignores the people who become reviewers, ...". The phrase "names a missing variable" goes with the rewrite.

**Ruling 5 / item 5 (short-form notes).** Notes 9, 11, 17, 18, 21, 22, 24, 25 and 26 now keep the "Cited in" clause (verbatim), the short author/title, [S-ID; E-ref], "see note N" (8, 2, 6, 7, 1, 2, 5, 3 and 3) and any note-specific sentence (9, 22, 24, 26). They drop the URL, mark, date and repeated content check. Numbering 1-30 unchanged. URL occurrences fall from 51 to 42; 21 unique, all in the Citations table.

**Ruling 6 / item 9.** 1a: "tracks neither exclusion nor residency" -> "tracks neither exclusion nor data residency, where the computing and storage for a matter physically sit". The next sentence keeps "residency". Gloss basis is cited in note b7: geopolitical-hawks.md:17, 65; humanists.md:75; environmental-critics.md:111. Audit finding: Humanists' 1a section has no residency point (see below).

**Ruling 7.** Name v0.11. Title line changed only "v0.10" -> "v0.11".

**Ruling 8 / item 17.** American dates throughout, outside URLs: e.g. "10 Dec 2026" -> "December 10, 2026", "29 July 2024" -> "July 29, 2024", "12 Oct 2026" -> "October 12, 2026", "Aug 2025" -> "August 2025", "10 December" -> "December 10". URL strings such as 2024.07.29 are untouched. Residual-pattern check: none left.

**Ruling 9 / item 15.** Title kept as in v0.10 (including "for the author's spot-check"); no standfirst.

**Ruling 10 / item 11.** Primer 637 words (this script; v0.10 = 639 by the same method, 641 by the plan's), including the map sentence. Cuts: (a) Jev sentence "The Thoughtworks article on Jev was read in the 10 December check: it presents Jev as a confidence gate in a coding-agent setting and gives no size or accuracy figures, so its application to legal gates is an extrapolation." -> "Thoughtworks sets Jev in a coding-agent setting and gives no size or accuracy figures, so its use for legal gates is an extrapolation." [^1] is in the same place, and the check date is in note 1 and Methods. (b) "Verified" clause loses "; the notes check what it supports". (c) "with a short name such as Builders or Truth Defenders" cut; "listed in the table below" added. (d) "Every persona faced the same questions." -> "The personas were given the same questions." The signpost sentence is kept as a sentence, since folding it into a question read badly. (e) The gaps paragraph is kept (the [SUPP] safeguard).

**Ruling 11 / item 14.** No analysis cut. Pages and a ranked cut list are below.

**Ruling 12.** Outputs only in `process/revision-2026-12-10-scenario-1-economist-pass/` as check artifacts.

**Item 4 (two layers).** Order: title; Primer; The panel; 1a; 1b; 1c; Across the branches; ---; commentary placeholder; ---; "## Appendix: sources, method and draft history" with ### Notes, ### Citations, ### Methods (stamp line still first), ### About this draft. The v0.10 Status paragraph moves into "About this draft", unchanged apart from date style. It sits under a two-sentence lead saying it is carried over from v0.10. New Methods entry "**Changes in v0.11 (December 10, 2026).**" names `check-memo-v0.11.txt`. Methods step (6) still names check-memo-v0.9.txt, because it records the v0.9 run.

**Item 6 (counting).** "All nine positions share one chain of effects." -> "One chain of effects runs through the positions on 1a." "Here agreement is total:" -> "The positions start from common ground:". "which Scenario 3 puts to all nine personas" -> "put to the whole panel". Commentary: "given every persona leaves it not established" -> "given that no position establishes it". "original run" -> "first round" (1a; the Primer's term, item 4).

**Item 7.** Heading -> "## Across the branches". "The stress question, which Scenario 3 puts to all nine personas, asks" -> "The test case in Scenario 3, put to the whole panel, asks".

**Item 8.** Commentary bullet -> "Whether the 1a split over whether dearer tokens make cheap checking fail outright or only degrade changes the thesis or confirms it." (Michael's placeholder; wording only.)

**Item 10.** "personas whose belief cards (the written composites that state each persona's priorities) put" -> "personas whose cards put".

**Item 18.**
- "One study, by Dahl et al., is verified" -> "One item, a 2024 study by Dahl and colleagues, is verified".
- 1c juniors: "For junior lawyers the drafting apprenticeship disappears, and a checking apprenticeship may produce reviewers who lack a drafter's judgment; which happens is not established (Displaced, Geopolitical Hawks)." -> "On junior lawyers, Displaced holds that the drafting apprenticeship disappears, and Geopolitical Hawks that a checking apprenticeship could rebuild the ladder or produce reviewers who lack a drafter's judgment; which happens is not established." "could rebuild the ladder" is from geopolitical-hawks.md:51 and restores the alternative that "which happens" refers to. The drafting-apprenticeship point is Displaced's (displaced.md:55, 59). FLAG: Michael to confirm.
- "quietly" kept: it is the Truth Defenders sheet's own word (truth-defenders.md:43).
- The four "rather than" contrasts (lines 25, 43, 45, 53 of v0.10) are kept, since each carries a persona's contrast; cutting one would drop a position.
- The 58-88% figure was not moved into the Primer (optional, and the Primer budget is tight).

**Item 19 (in part).** Citations table now has five columns: ID | Packet / persona ref | Source | Link and mark | Content check. The E/N/L column stays (ruling 2). The "Cited in (branch: personas)" column moves, unchanged, to a two-column table "Where each source is cited" in Methods. This is gate-valid: every URL line keeps its mark (check-memo: 21 links, problems none). FLAG: revert if Michael reads ruling 2 ("no concordance move") as covering this column.

**Item 20.** "this document" removed from the reader layer (map sentence). "for the author's spot-check" stays in the title per ruling 9.

**Item 16.** Marker clusters left as is ([^3]-[^8]).

## UNCITED - needs Michael

These reader-layer claims have no support in S01-S21 or the unified-beliefs sheets. Nothing was invented. Where a candidate exists elsewhere in the record, it is named.
1. Primer P1 s1: "one of three what-if scenarios in a study of how AI could change who does, checks and answers for legal work in the United States through 2035". Candidate: outline v3 lines 5, 31; project brief.
2. Primer P1 s3: "so the cost of checking decides how far using AI pays". This is the author's paraphrase of the thesis (outline v3 line 32).
3. Primer P1 s4: who pays for an error (firm, insurer, client; courts and the public). This is the scenario's axis (outline v3 line 9); only partly on sheets (displaced.md:15; humanists.md:47).
4. Primer P3: the scenario and branch definitions and glosses (tokens, frontier models, gates). Candidate: outline v3 lines 43-49. The Jev facts are cited by note 1.
5. Primer P4: the six common questions and the signpost request. Candidate: outline v3 lines 51-57, 116.
6. Primer P5 s1: "a short, uneven evidence sheet". "Uneven" is the author's judgment.
7. 1a P5 s1: "split along the same lines". This is the author's reading (said so in b8).
8. 1a P6: "for two reasons" (priority; evidence posture). This is the author's inference. The Opinion 512 posture is a change across Power Critics' generations, not a split between personas (b9).
9. 1b P2 s1: "come close to a coalition". Only four sheets carry the complaint (b11).
10. 1b P4 s1: "The sharpest disagreement". All nine 1b sections put the loss on the parties, lawyer or firm (b13).
11. Across P1 s3: "because no payer measured the work, whether through a gate, a triage classifier or a token budget". This is close only to environmental-critics.md:33 (supplement).
12. Across P2 s3: "Yet the gate vendor and the triage owner would be the natural loss-bearers, and the chains above show where such a transfer would break." This is in no sheet. The stress answers name contracts, insurers, capital or certifiers.
13. Across P3 s2: "such publication is what would move any branch off its default". This is in no sheet. "In every branch the signpost is ..." holds for 1b only (b26).
14. Commentary bullet 3 (Michael's placeholder): "no position establishes it". Only Humanists mark who funds checking "not established" (humanists.md:45); Disruptors call it "open"; the other seven place the cost.

## Attribution findings (wording unchanged; disclosed in the b-notes; Michael to dispose)

PARTLY supported (from the audit):
- 1a chain: not all nine. Displaced has no local-model step; Environmental Critics have no firm-size split; Power Critics hold that loss stays with the parties "nominally" (b4).
- 1a: Geopolitical Hawks do not say verification cost rises. "Fails rather than degrades" is Environmental Critics' wording only, and they keep the loss with the parties. Displaced, Disruptors and Builders also hold that checking gets dearer and are not named (b6).
- 1a: Humanists' 1a section has no residency point; residency is in their 2b section (b7).
- 1a juniors: Geopolitical Hawks do not hold concentration or weaker judgment; Environmental Critics' "routine junior tasks regain value" is unnamed (b8).
- 1a: Displaced put formation second, not first (b9).
- 1b: Environmental Critics do not list the four meanings explicitly (b10). Safety Community: the sheet says the cheapness, not the cost, is inherited (b14). Environmental Critics: the sheet says "watts"; the v0.9 source correction gave "energy and carbon" (b15).
- 1b signposts: five sheets name published criteria; four name acceptance or pricing; "bar body" is only on Environmental Critics' supplement sheet. Four of nine falsifiers are "habit". Junior agreement is contradicted by displaced.md:45 (b16).
- 1c: Environmental Critics add insurers and Displaced add would-be lawyers as loss-bearers; junior outcomes are also disputed, so "all about mechanism" overstates (b17). Humanists' first challenge is conditional on courts adopting triage, and the second is not framed as a map challenge (b20). The 1c signposts are not all court-centered; "route of appeal" is on Power Critics' supplement sheet only; the detector-only falsifier is Truth Defenders' (b23).
- Across: "nobody prices trust" rests mainly on 1b supplement text; 1b loss is left open by Power Critics and Safety Community; the disclaiming is 1b-only (b24, b25).
- Primer P5: the edited generation marks E3 link-verified and adds link-verified secondary rows for E4-E6, so "unverified when the personas wrote" holds for P1, P2 and supplement only (b2).

Footnote anchors whose source does not bear on the sentence's persona claim: [^21] (Jev source on the Truth Defenders sentence), [^24]/[^25] on the signpost sentence, [^26] for the loss clause, [^27] (court-filing news on Truth Defenders' contestability), [^28] (judges' AI use on Humanists' firms-to-courts point). Each is now noted in the matching b-note; the numeric notes are unchanged.

[SUPP] safeguard gaps (no tags added; count stays 12): Displaced and Geopolitical Hawks' 1b positions are supplement-only and untagged. They are disclosed in prose ("the supplement positions of"), but they also feed the 1b signpost and junior syntheses. Power Critics' 1c is supplement-only and feeds 1c syntheses ([^26], appeal route) untagged. Sheet headings truth-defenders.md:21 and disruptors.md:12 are not labeled as supplements, although their content is.

## Expected tokcheck differences

See tokcheck-v0.11.txt (tail): commentary changed (items 6, 8); heading renamed (item 7); Dahl et al. -> Dahl and colleagues (item 18); Jev 3 -> 2 (item 11a); "the map" 12 -> 10 (ruling 4); "this document" 1 -> 0 (item 20); all nine/All nine -> 0 (item 6); Builders 6 -> 5 and Truth Defenders 7 -> 6 (item 11c, Primer example names; per-branch counts unchanged). Unchanged: [SUPP] 12, "not established" 4, likelihood words 0, backticked strings, numeric note count 30, S-IDs, E/N/L refs and "Cited in" clauses in notes.

## Length (250 words per page; word-counts-v0.11.txt)

Reader layer (Primer 637 + panel 126 + 1a 432 + 1b 376 + 1c 383 + Across 154) = 2,108 words = 8.4 pages, notes excluded. Analysis alone (1a-Across) = 1,345 words = 5.4 pages, against D9's about 4.3 pages per scenario. Including notes: + numeric notes 1,644 (6.6 pp) + sheet notes 1,188 (4.8 pp) = 19.8 pages; reader + numeric notes only = 15.0 pages. Citations + Methods + About = 2,133 words, 8.5 pages or more (tables render longer). Commentary placeholder 86 words.

## Ranked cut list (least information lost first; nothing applied)

1. Move "About this draft", the v0.8/v0.10 correction paragraphs of Methods and the "Where each source is cited" table to the process record (about 1,000 words of appendix; loses nothing the record does not hold).
2. Collapse notes b1-b26 into one locator table in Methods, keyed by paragraph (about 4.8 pp of notes to about 2 pp; loses per-paragraph markers, not locators). This conflicts with ruling 3 as read here; Michael's call.
3. Cut the uncited author inferences in Across (UNCITED 11-13, about 70 words) and 1a's "two reasons" paragraph (UNCITED 8, 50 words).
4. Primer: drop the recheck sentence and "Verified" clause (about 40 words; duplicated in the Citations intro) and P1's last sentence (about 30; the map sentence now carries the loss axis).
5. Primer: drop the six questions paragraph (75 words; the branches answer them).
6. 1b: compress Truth Defenders' four-sentence scene to one sentence (about 40 words saved).
7. 1a: compress Environmental Critics' infrastructure detail (about 25) and 1c Geopolitical Hawks' parallelism clause (about 20).

## Needs Michael

- Render numbering: Markdown renderers (pandoc, GitHub) number notes by order of first reference, so with b-notes interleaved a Word render will not show labels 1-30. "see note N" and "note b16"-style cross-references will then point to the wrong printed numbers. Options: keep labels in the render (a filter), or change cross-references to S-IDs ("see S06 in Citations").
- Map sentence wording (yours to own), and the dropped pointer to a Process section.
- Panel rows: subtitle without "v0.1"; currency value without the "Scope" clause.
- The 1c juniors rewrite (item 18), which adds Geopolitical Hawks' "could rebuild the ladder".
- Item 19: "Cited in" column moved to Methods; revert if ruling 2 covers it.
- UNCITED list and attribution findings above; [SUPP] gaps.
- Title still says "for the author's spot-check" (ruling 9 vs plan item 20).
- The unified-beliefs sheets are working syntheses, not persona memos. The b-notes trace attributions to those syntheses; the memos behind them are one step further back.
