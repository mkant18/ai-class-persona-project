# Decision sheet for Michael: 3b v4 integration and Scenarios 1-3 (December 10, 2026)

Nothing after Step 1 starts until you answer. Reply with item numbers, e.g. "A ok; B1 keep; C ii; D1-D2 yes, D3-D5 no". Backing files: `step1/open-items-<persona>.md` (every item quoted with file:line) and `step1/evidence-corrections.md`. Step 0 freeze: `step0/inputs-sha256.txt` (HEAD 46fa386, in sync with origin; ARS pin 140a4d60ec04 passed).

## A. Run-plan decisions (default applies unless you say otherwise)
Already answered (handoff): **M4** shared primer, background and method page, with Scenario 1 retrofitted; **M6** one global registry, new sources from S22; **M15** legal sources go into `sources/`, verified. Taken as given by this prompt: **M1** go-ahead; **M16** commit and push only after the gates and your yes, with GitBook and Notion skipped for now.
Open, with defaults:
- **M2** no new persona runs; the v4 round is the further input.
- **M3** compressed version ladder.
- **M5** map sentence = v0.11 wording.
- **M7** you review evidence after Stage 2.
- **M8** keep [SUPP] inline.
- **M9** b-note locators in a working file only. v0.12 cut them from the reader file (cut 2).
- **M10** notes, Citations and Methods sit OUTSIDE the 27 pages (recommended: notes alone exceed the cap).
- **M11** cuts per your ruling.
- **M12** headline and standfirst per scenario. Scenario 1 uses "The price of checking" (handoff). I will offer two standfirsts built only from existing text.
- **M13** W-sources accepted only by you.
- **M14** claim dispositions before v1.0.
- **M17** build.js, persisted.
- **S1-R** "Research option 1": I read this as applying the FIRST action listed for each of the 14 uncited items in `research-uncited-14/uncited-14-candidates.md`: cite repo support where it exists, and reword to what the sheets show for items 7-14. No W-source enters without M13. **Please confirm.**

## B. v4 open items (all nine notes, duplicates grouped; current v4 state in brackets)
1. **Power-critics part (7):** "The hosting contract is a power center … is a domination the map never counts" now stands with no disclaimer. Every other evaluative step in that memo is labeled. Options: (a) leave as is [current]; (b) add "in our terms" before "power center"; (c) restore the cut disclaimer. Also: restore "new"? [omitted]
2. **Body provenance phrases** ("The editor read …", "The sourcing editor added …", "editor-added", "checked against page images / OCR"), found in builders, disruptors, geopolitical-hawks, humanists, environmental-critics and displaced. Options: keep [current]; or move all of them to Citations/Methods and leave the body persona-voiced. **Recommend: move.** They do not travel into the scenario text in any case.
3. **Name further rulings** (Warner, Morgan, Tate, Shealy, Fontainebleau). Current state varies by persona: Warner+Morgan+Tate named (disruptors), Warner+Morgan (humanists), Warner (displaced), and the rest "others exist, not read". Options: (a) leave per persona [current]; (b) name none in the memos and let the Scenario 3 text state the trial-level split once, from dossier S2. **Recommend (b) for the scenario text; leave the memos as history.**
4. **Dahl rows the body never cites** (displaced, environmental-critics, geopolitical-hawks, humanists, disruptors; also E8 in geopolitical-hawks and power-critics). Keep [current] or drop. **Recommend: no effect on the scenario** (it cites the S-registry, not memo rows). Decide only if the memos get a v5.
5. **Power-critics signpost:** "a further reported … decision beyond Heppner" [current, the coordinator's wording] vs requiring an appellate decision vs the v1 wording (already met at trial level by Heppner). Related: humanists' falsifier baseline was widened to the Warner/Morgan rulings.
6. **"Not established" headers vs Heppner** (disruptors header; power-critics and humanists Methods). Keep, since the assumed ruling is a general one [current], or reword to "a narrower ruling exists".
7. **Optional additions not made:** Heppner fn 3 waiver sentence (displaced, disruptors); Op. 512 "same firm" sentence (safety-community); Dahl bespoke-firm passages (truth-defenders); E9d/CourtListener docket rows; Gibson Dunn/HLR/Proskauer/ABA Journal rows. Default: not added.
8. **Housekeeping (default: leave):** punctuation inside quotation marks; em dashes; receipt-hash convention; the missing safety-community unslop candidate (two failures upstream).
9. **Not verifiable (carried as limits):** Heppner native text (OCR only); NALP members-only reports; ACM Luccioni; card tags C103/C105; Rule 1.6 comments.
10. **Your disposition** of every retained claim (all nine): open.

## C. How v4 enters the pipeline. Recommendation: (ii)
(ii) A separate cited input to the Scenario 3 draft, tagged in the reader text like [SUPP] (proposed tag **[3B-R2]**, defined once in the background). Reasons:
- The unified sheets are frozen history and Qwen syntheses. A v4 section (i) would mix Claude-edited, post-hoc text into the record that D9 calls full-fidelity, and would mean nine new sheet versions.
- (iii) would leave the primary-source corrections (Heppner/Warner exist and are narrower; Op. 512 is silent on privilege) out of the reader text, where they matter most.
- With (ii), the 3b section keeps the sheet positions as the base and adds the v4 round only where a persona's v4 position adds to or changes its sheet position. Each such clause is tagged and gets a locator in the working file.

**Compression to about 210 words for 3b:** one condensation agent per persona reads only that persona's 3b sheet section and its memo-v4.md. Each returns two candidate clauses of 25 words or fewer, with locators. The scenario writer (Opus) then groups positions by named membership. No counts ("all", "most", "six of nine"), no ranking, no "sharpest". Each persona is named, and a dropped name fails the gate.

## D. Evidence corrections for Scenario 1 v0.13 (not applied)
- **D1. fn 2 (Dahl):** "58–88% … varying by task and court" is wrong in source and gloss. The range comes from the journal's Section 1 and the arXiv v2 abstract; the journal abstract says "at least 58%"; and the two figures are two models on one query type. Proposed: "supports that, on a direct, verifiable question about a randomly selected federal court case, tested models hallucinated between 58% (ChatGPT 4) and 88% (Llama 2) of the time (journal Section 1; the journal abstract says 'at least 58%')." No URL change. **Recommend yes.**
- **D2. line 190, "privilege rulings: not established":** proposed "no controlling or appellate ruling on third-party AI and privilege is established; two narrower district-level rulings (Heppner, S.D.N.Y., Feb. 17, 2026; Warner v. Gilbarco, E.D. Mich., Feb. 10, 2026) belong to Scenario 3." No new URL in Scenario 1. **Recommend yes.**
- **D3. fn 3:** add "It does not address privilege, waiver or work product." **Recommend yes.**
- **D4. fn 7 (E5):** already correct in v0.12. Optional: add "smallest, 10.6%, at firms over 1,000". **Recommend yes** (no URL change).
- **D5. S21 ACC mirror:** the dossier verified the LawNext/Wayback copies, not ACC. Adding LawNext would require a new receipt and stamp line. **Recommend no in Scenario 1**; it enters the registry with Scenario 3.
- Sheets: the 3b lines that read "no ruling exists" (displaced:127, humanists:103) and environmental-critics:101 ("bar opinion … in the manner of E1") are flagged only. The correction lives in the Scenario 3 text.
