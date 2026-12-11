# Plan: Scenario 1 to Economist-ready (from v0.10)

Advisor plan only; no repo file edited. Grounding read: v0.10 draft, style-economist-notes.md, advisor-brief.md, check-memo-v0.10.txt, scripts/ars_portable.py (check_memo), receipt.json, the nine agents/persona-*-v0.1.json cards, unified-beliefs sheets, outline v3, decision-2026-12-10-shock-document-deliverable.md, process/setup-2026-12-10-scenario-1-sources-verification.md, tokcheck.py.

Measured baseline (v0.10): Status header 212 words; Primer 641; Branches 1a/1b/1c 436/385/388; Cross-cutting 160; body Primer to end of Cross-cutting 2,010; Notes 2,130; Citations 971; Methods 803. Footnote markers [^1]..[^30] appear in strict first-use order (checked). No "will"/"likely"/"probably"/"inevitably" in body. No British -ise/-our spellings in body. "receipt 637ee41f" appears 32 times.

## 0. Ground rules for the pass

- New file only. Proposed name: writing/deliverable/scenario-1-draft-2026-12-10-v0.11.md (v1.0 only if Michael says so; see item 12). v0.1-v0.10 stay byte-identical; check with sha256 before and after.
- Style may cut, reorder, join, split and reword. It may not add facts, sources, analogies, persona positions or glosses that are not already in the draft, the unified-belief sheets, the persona cards or outline v3. Every gloss taken from a card or the outline is listed for Michael's verification.
- No forecast or likelihood language (D1). No persona counts (outline v3). Name, never count. "All nine" is allowed only for the size of the panel.
- American spelling. One date style throughout (item 17).
- Do not change any URL. Do not change any verified/unverified mark. Do not renumber footnotes unless the short-form decision (item 5) is taken, and then only by the rule in 5.

## 1. URL hygiene (audit done; result: clean)

Method: regex over every line of the v0.10 draft and every file under process/setup-2026-12-10-scenario-1-sources-verification/ (including scripts-used/ and the JSON receipts, walked field by field). Flagged any URL with "?", "#", "&", utm_, ref=, source=, srsltid, gclid, fbclid, msclkid, #:~:text=, or the strings claude, anthropic, openai, chatgpt, gpt, copilot, gemini, perplexity, bing, mistral, llama, deepseek, grok, poe, phind. Then case-insensitive grep for the AI-tool names in non-URL text.

v0.10 draft (writing/deliverable/scenario-1-draft-2026-12-10-v0.10.md):
- 51 URL occurrences, 21 unique. Locations: Notes lines 75-133 (one per note, 30) and Citations table lines 141-161 (21). None in the title, Status, Primer, body, Methods or commentary.
- Zero query strings, zero fragments (no #:~:text=), zero tracking parameters, zero AI-tool referrers. The only trailing characters are canonical slashes (aclanthology.org/P19-1355/, nationaljurist.com/.../, thedailyrecord.com/.../, americanbar.org/.../formal-opinion-512/).
- All 21 match receipt.json exactly (check-memo-v0.10.txt: "21 links; problems: none").
- Non-URL AI-tool mention: line 169 (Methods) "four independent sub-agents (Claude Sonnet 5.5)". This is a disclosure, not a tag. Keep it (D3: disclosure lives in methodology). Line 9 "each was played by an AI model" is also disclosure; keep it.

Source records (process/setup-2026-12-10-scenario-1-sources-verification/):
- 125 URL occurrences, 44 unique. receipt.json: 21 .url fields (refs[10], [13], [14] carry DOIs only and are matched by DOI) plus OpenAlex match IDs; none has a query or fragment.
- Four URLs have query strings. All are functional API or content IDs, not tracking:
  - audit-C.md:16 api.semanticscholar.org/graph/v1/paper/DOI:10.1126/science.aba3758?fields=title,abstract,authors,year,venue
  - audit-C.md:51 same API, DOI:10.1177/0309132516662147?fields=...
  - audit-D.md:54 www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:38265047 AND SRC:MED&resultType=core&format=json
  - audit-B.md:25 www.legalnews.com/Home/Articles?DataId=1606451
- No AI-tool referrer or tracking tag anywhere.
- Non-URL AI-tool strings (not tracking; historical, do not edit): scripts-used/reg2.py:3,27; bmap.py:4,6,7,22; claims.py:3,6,7 embed /tmp/claude-1000/... scratch paths (dead outside this machine). please-review.md:5 names "Claude Sonnet 5.5" auditors. audit-A.md:31,33 and audit-D.md:55 mention ChatGPT as the models the sources tested (content, correct). skill-router-issue-draft.md links a private GitHub issue (github.com/mkant18/local-llm-processing-system/issues/1); it must never reach the deliverable.
- Redirect, not tracking: crosbylegal.com/blog/ai-agent-insurance redirects to crosby.ai (note 5 says so). Leave the cited URL as is.

Recommendation: change no URL. Nothing requires it.

If any URL ever has to change (consequences to plan for): receipt.json is URL-bound and self-hashed (receipt_sha256 over its own body; check_memo requires every memo URL to be in the receipt with the same mark). Do not edit receipt.json or refs.json (history). Instead: write refs-v2.json in the new process folder, run python3 -m scripts.ars_portable verify --refs <refs-v2.json> --out <receipt-v2.json>, then in the new draft update the Methods stamp line ("receipt sha256 <new hash>") and all 32 "receipt 637ee41f" mentions, re-run check-memo against receipt-v2.json, and record both file sha256 and receipt_sha256 in the process record (they differ: file c1137130..., content 637ee41f...). A non-URL edit (marks unchanged) needs none of this.

Automated guard for every later version (run, save output): rerun the same regex; expected output "51 occurrences / 21 unique / 0 flagged" or, if notes are short-formed (item 5), "N occurrences / 21 unique / 0 flagged" with all 21 still present in Citations.

## 2. Structure: what an Economist reader sees vs the research apparatus

Recommendation (Michael decides): one file, two layers.
- Reader layer, in order: headline; standfirst; Primer; "The panel" (item 1); 1a; 1b; 1c; "Across the branches" (item 7); commentary placeholder.
- Appendix layer after a rule, titled "Appendix: sources, method and draft history": Notes; Citations; Methods (stamp line first); "About this draft" (today's Status header, unchanged in content).
- Why one file: check_memo needs the strings "Citations" and "Methods" and every URL line marked, and Michael verifies claims against footnotes. Two files would mean two gates and drift.

## 3. Open items, each with a recommendation

(1) Persona names not glossed. Allowed source: each card's first line and "Currency:" line in agents/persona-*-v0.1.json (e.g., "Builders: The Access and Capability Builder. Capability, affordable expertise, productive opportunity."). Recommend a nine-row table "The panel" after the Primer: name | card subtitle | currency line, quoted verbatim, with a one-line caption "From each persona's v0.1 card." About 110 words. Do not paraphrase into new claims; do not add the cards' "Framework:" attribution to a real scholar (it would read as an endorsement the card disclaims). Michael verifies all nine rows. Note: the cards still say "Status: proposed composite; not adopted"; personas/roster-adoption-2026-10-15.md records his adoption. Do not quote the Status line. DECISION: Michael (adopt table yes/no). Autonomous: drafting the rows.

(2) E-numbers and [SUPP]. Body has no E-numbers left (only S-ids in the Status header, line 3). E/N/L IDs remain in note brackets ("[S07; E7]") and the Citations column "Packet / persona ref". Recommend: notes keep only the S-id; the E/N/L mapping moves to a "Concordance" table in Methods (same data, one ID system for readers). This touches no URL or mark. [SUPP]: 12 inline tags (lines 21 x5, 25, 27 x2, 29 x2, 45) plus the explanation at line 17. D7 requires the tagging safeguard, so keep a marker on every supplement-based attribution. Recommend removing only the five on line 21, which the sentence already says ("did so afterward"); rephrase to "...set it out in the first round; Builders, Disruptors, Humanists, Safety Community and Truth Defenders did so in the supplement round." Keep the other seven. Optional: a dagger in place of [SUPP], defined once in the Primer. DECISION: Michael (line-21 removal; dagger or keep [SUPP]). Default if no answer: keep all [SUPP].

(3) "the map": 14 uses on 8 body lines (9, 25, 27, 37, 43, 57, 59, 67), defined only by a pointer to a Process section that does not exist in this document. Recommend one defining sentence in the Primer, using outline v3 (lines 9, 12) as source: the map lays the two questions out as axes and marks out three worlds, A (scaled work), B (delegated work) and C (expert bottleneck). Drop "the Process section sets it out" unless Michael's methodology section is certain to precede. Keep "the map" in the body (it carries persona objections; brief section 1). Cut the triple use on line 59 to one "the map" plus "it". DECISION: Michael (he owns the map's wording; the definition must match his methodology section).

(4) Status header and Methods read like a lab notebook. Move the Status paragraph unchanged into the appendix as "About this draft". Retitle line 1 to a headline (item 15). Methods: keep it in the appendix, stamp line first (the protocol requires it; check_memo only checks the heading). Change in Methods only: (6) "check-memo-v0.9.txt" is stale for the new file; the new Methods entry names check-memo-v0.11.txt. Replace "pass 1/pass 2/edited generation" in reader-layer text with "first round"/"later rewrite" (already used in the Primer). Autonomous, listed in the changelog.

(5) Repeated footnotes. Nine notes repeat a full entry: 9 (S06, first in 8), 11 and 22 (S02, first in 2), 17 (S04, first in 6), 18 (S05, first in 7), 21 (S07, first in 1), 24 (S03, first in 5), 25 and 26 (S01, first in 3). Recommend short form for repeats, keeping the "Cited in ..." provenance clause and dropping URL, mark and content check: "[^9]: Cited in 1a by Builders (supplement); ... Thomson Reuters Institute, LFFI Q3 2026 [S06]; see note 8." Keep numbering 1-30 unchanged (no renumbering risk). check-memo still sees all 21 URLs via first notes and the Citations table; every remaining URL line keeps its mark. Saves roughly 600-800 words of Notes. DECISION: Michael (citation form); low risk, recommend yes.

(6) Counting language. Line 21 "All nine positions share one chain of effects" -> "One chain of effects runs through the positions on 1a." Line 51 "Here agreement is total:" -> "The positions start from common ground:". Line 69 "puts to all nine personas" is panel size; allowed, but "puts to the whole panel" is cleaner. Commentary "given every persona leaves it not established" -> "given that no position establishes it". Leave "nobody" (it describes the scenario, not a tally). Autonomous; listed for Michael.

(7) Heading "Cross-cutting themes and stress-question linkage" -> "Across the branches". Also line 69 "The stress question, which Scenario 3 puts..." -> "The test case in Scenario 3" to match the Primer's own term (line 7). Autonomous.

(8) Commentary bullet "1a's axis-direction divergence (cheap checking fails rather than degrades)" -> "the 1a split over whether dearer tokens make cheap checking fail outright or only degrade". The placeholder is Michael's; change only the wording. Autonomous, flagged.

(9) "residency" (line 27, twice). The sheets mean data residency: where a matter's compute and storage physically sit (environmental-critics.md:111; disruptors.md:114; humanists.md:75). Recommend "data residency, where the computing and storage for a matter physically sit" at first use, "residency" after. Gloss is grounded but new to the draft: Michael verifies.

(10) "belief cards" (line 31). The Primer already defines "card" (line 9). Replace "personas whose belief cards (the written composites that state each persona's priorities) put access..." with "personas whose cards put access...". Autonomous.

(11) Primer 641 words vs 450-550. Cuts that lose no content: (a) the Jev check sentence (line 11, "The Thoughtworks article on Jev was read in the 10 December check: ...") is near-verbatim in note 1; keep a short clause and footnote [^1] in the same place so marker order holds (about -40). (b) "'Verified' means only..." (line 15) duplicates the Status header, which moves to the appendix; keep one short clause (about -15). (c) The panel table (item 1) lets "with a short name such as Builders or Truth Defenders" go (about -8). (d) The six questions paragraph (line 13) can lose "Every persona faced the same questions." and fold the signpost sentence into the last question (about -15). (e) The gaps paragraph (line 17): keep (it is the [SUPP] safeguard). Target about 540, plus the one map sentence from item 3 (about +30): about 570, inside tolerance only if Michael accepts it; otherwise move the gaps paragraph to the appendix. DECISION: Michael (whether 550 is hard).

(12) Version name. Recommend v0.11 for this pass and reserve v1.0 for the version after Michael's claim dispositions (retain/revise/reject), because "1.0" implies verified. DECISION: Michael.

(13) Outstanding project-rule items (all need Michael's go-ahead; do not do autonomously):
- process/ record: python3 -m scripts.new_process_record revision-2026-12-10-scenario-1-economist-pass "Scenario 1 v0.11: Economist pass" plus folder process/revision-2026-12-10-scenario-1-economist-pass/ (artifacts in section 5). The v0.10 changes are not yet in any record: process/setup-2026-12-10-scenario-1-sources-verification.md stops at v0.9 (sha list lines 50-65) and says "Notion mirror not written" (line 75); its filing block is all pending (lines 85-90). Either add a v0.10 revision record or cover v0.10 and v0.11 in the new record (recommend the latter, with both file hashes).
- Notion mirror for v0.9, v0.10, v0.11 under the parent in that record (line 6); read-back receipt.
- Commit on a branch, push, Git Sync to GitBook, live-render check: three separate receipts, each pending until confirmed. Check gitbook-docs.yaml mapping for writing/deliverable/ first (no hit found in a quick grep).

## 4. Further copy-desk items (Economist)

(14) Length vs the binding budget. D9 (decision record) allots about 4.3 pages per scenario for analysis (about 1,075 words at 250 words/page) and 1 page of background for the whole document. v0.10 body is 2,010 words (Primer 641 + analysis 1,369). Footnotes and tables also count toward 27 pages in a Word render. This is the largest open risk. DECISION: Michael (does the Primer become the 1-page shared background for all three scenarios; which analysis sentences go). Autonomous: a cut list ranked by information lost, no cuts applied.

(15) Headline and standfirst. Economist pieces have a short headline and a one-sentence standfirst; neither forecasts. Offer Michael two pairs built only from existing text, e.g. headline "Intelligence gets repriced"; standfirst from Primer P1: "When AI drafts legal work, the questions are who checks it and who pays when an error gets through." No question-mark teasers, no "will". DECISION: Michael.

(16) Footnotes vs house style. The Economist runs no footnotes; this is a research document whose claims Michael must verify, so keep markers, but keep them off headings and at most one cluster per sentence: line 15 has six in a row ([^3]..[^8]); acceptable, but render as "notes 3-8" only if the gate and Michael accept. Recommend leave as is.

(17) Dates. Mixed forms: "10 Dec 2026" (title, Status, Methods), "10 December" (Primer), "29 July 2024", "Aug 2025", "May 2026" (notes). Pick one. Recommend American "December 10, 2026" in reader text and in notes ("July 29, 2024"); the Economist's "December 10th" is British practice. Mechanical; do it in notes too (marks untouched). DECISION: Michael (style choice); default American.

(18) Prose snags. "Dahl et al." in reader text -> "a 2024 study by Dahl and colleagues" (year already in note 2). Line 59 trailing "(Displaced, Geopolitical Hawks)" -> lead with the actors ("For Displaced and Geopolitical Hawks, ..."). Line 55 "quietly" (AI-lean word; check the Truth Defenders sheet; if not its word, "without notice"). Four "rather than" contrasts (lines 25, 43, 45, 53): cut one or two. Optional concrete-before-abstract move: the 58-88% figure from note 2 into line 15 (number already in the draft; Michael verifies). "not established" repeats often; keep it (project term, tracked by tokcheck).

(19) Tables. Citations has six columns and long cells; it will not fit a Word page. Recommend: reader appendix keeps ID | Source | Link and mark | Content check; "Cited in" and the E/N/L column move to the Methods concordance (item 2). Every URL line must still carry its mark.

(20) Self-reference. Remove "this document" and "for the author's spot-check" from reader text; keep "the author" only where the Primer says the material is for the author's judgment.

## 5. Phases

Phase A, autonomous (no repo edits until Michael answers B, except scratch):
A1. Freeze inputs: sha256 of v0.10, receipt.json, unified-beliefs/*.md, agents/persona-*-v0.1.json, outline v3. Save to scratch.
A2. Draft v0.11 in scratch with items 4, 6, 7, 8, 10, 11(a-d), 18, 20 applied, plus items 1, 2, 3, 5, 9, 15, 17, 19 as marked options (each change tagged with its item number in a sidecar changelog).
A3. Run checks (section 6) on the scratch file.
A4. Send Michael a one-page decision sheet: items 1, 2, 3, 5, 9, 11, 12, 14, 15, 17, 13.

Phase B, Michael decides (items listed above). Nothing in Phase C starts before his answers.

Phase C, write and gate:
C1. Write writing/deliverable/scenario-1-draft-2026-12-10-v0.11.md (or v1.0).
C2. Run all checks; save outputs in process/revision-2026-12-10-scenario-1-economist-pass/: check-memo-v0.11.txt, v0.10-to-v0.11-text-diff.txt, tokcheck-v0.11.txt, footnote-order.txt, url-audit-v0.11.txt, changelog-v0.11.md, fidelity-audit-v0.11.md, sha256s.txt.
C3. Michael's spot-read of the diff and the gloss list (cards, map, residency).

Phase D, filing (only on Michael's go): process record (item 13), Notion mirror with read-back, branch + commit + push, Git Sync, live GitBook check; three receipts.

## 6. Checks (run every time a draft file changes)

1. ARS gate: python3 -m scripts.ars_portable check-memo --memo writing/deliverable/scenario-1-draft-2026-12-10-v0.11.md --receipt process/setup-2026-12-10-scenario-1-sources-verification/receipt.json > .../check-memo-v0.11.txt. Must pass all five checks with "21 links; problems: none". (Run from repo root with python3; same as check-memo-v0.10.txt.)
2. URL guard: section 1 regex; 21 unique URLs, each equal to a receipt URL or https://doi.org/<receipt doi>; 0 flagged.
3. Footnote order and integrity: first appearance of markers in the body runs 1..30 with no gaps; each [^n] defined exactly once; no definition without a marker; short-form notes still point to an earlier full note.
4. Token check: tokcheck.py v0.10 v0.11. It asserts identical headings and commentary, which this pass changes on purpose; either copy it to the new folder as tokcheck-v0.11.py with an expected-change list (renamed heading, commentary bullets, Status moved) or record the expected failures line by line. Persona name counts per section must not drop (a dropped name is a lost position). Likelihood list must stay at 0. [SUPP] count: 12 or 7 per item 2 decision.
5. Text diff v0.10 -> v0.11 at sentence level; every changed sentence maps to an item number in changelog-v0.11.md. Any sentence without an item number is reverted.
6. Fidelity audit (separate reader, not the writer): each changed sentence against the sheets; no new fact, position or source; glosses traced to card/outline/sheet line.
7. Word counts per section against targets (Primer 450-550, or Michael's ruling; scenario analysis against D9).
8. History guard: sha256 of v0.1-v0.10 and of everything in the two 2026-12-10 setup folders unchanged.
9. Slop pass by copy rules only (quiron word list, kill-ai-slop copy rules 13-14, advisor-brief section 3); do not run third-party scripts from the cloned skill repos.

## 7. Risks

- Length: v0.10 is about twice the D9 analysis budget once the Primer is counted. Polishing before Michael rules on cuts wastes work.
- Gloss drift: card, map and residency glosses are the only new wording with content; they must be verbatim or traced, and Michael verifies them.
- Gate breakage: dropping a "verified" mark from any line that keeps a URL, or editing a URL, fails check-memo. Short-form notes must drop the URL with the mark.
- Footnote order: moving the Jev sentence or the evidence paragraph can reorder [^1]/[^2]/[^3]; keep their positions.
- Tag safeguard: removing [SUPP] beyond line 21 breaks D7.
- Counting: "every"/"all" phrasing can return in edits; grep before each gate.
- Map definition mismatch with Michael's future methodology section.
- Filing: v0.10 is unrecorded and unmirrored; publishing v0.11 first would leave a gap in the record.
- Claims: nothing is manuscript-ready until Michael disposes each retained claim; "Economist-ready" prose is not verification.
