# Scenario 1 v0.13: proposals for the 14 uncited sentences

Prepared December 10, 2026 (sourcing agent). Basis: v0.12 (`writing/deliverable/scenario-1-draft-2026-12-10-v0.12.md`) and the candidates file (`process/revision-2026-12-10-scenario-1-economist-pass/research-uncited-14/uncited-14-candidates.md`). For each item the FIRST action listed under **Action** is applied. No file outside this folder was edited. OLD text below is copied verbatim from v0.12 by script.

Conventions. PROMPT = `process/setup-2026-12-08-shocks-exploratory/pass1/prompts/builders.txt` (the map block, lines 33-60, and the evidence sheet and instructions, lines 107-137, are byte-identical in all nine copies; the Shock 1 block at lines 64-69 sits there only in the Builders, Displaced and Disruptors copies, because shock order rotates; the Builders copy is cited). OUTLINE = `writing/plan/outline-three-shocks-2026-12-08-v3.md`. UB = `writing/deliverable/unified-beliefs/`. Footnote labels [^U1] etc. are provisional; the merger renumbers them. Every new Primer note falls before the current note 1 (v0.12 line 7), so all numeric notes shift. Supplement holders used for [SUPP] tags are those at v0.12 line 11.

## Summary table

| # | v0.12 line | Status in v0.12 | Applied first action | NEW differs from OLD? | Outside source |
|---|---|---|---|---|---|
| 1 | 3 | present | add note | no (marker only) | none |
| 2 | 3 | present | cite duty; mark "so" clause as working hypothesis | yes | none |
| 3 | gone | cut in v0.12 (cut 4) | none to apply | n/a | none |
| 4 | 7 | present | add note; reword glosses | yes | W3, W4 verified |
| 5 | gone | cut in v0.12 (cut 5) | none to apply | n/a | none |
| 6 | 9 | present | keep and cite | no (marker only) | none |
| 7 | 39 | present | reword; fix Geopolitical Hawks | yes | none |
| 8 | 41 | present | cut | cut | none |
| 9 | 47 | present | reword; name holders | yes | none |
| 10 | 51 | present | reword | yes | none |
| 11 | 77 | present | hedge to the one supporting position | yes | none |
| 12 | 79 | present | cut | cut | none |
| 13 | 81 | present | reword first clause; cut second | yes | none |
| 14 | 91 (and 71) | present | reword | yes | none |

Outside sources used: W3 (OpenAI Help Center) and W4 (Google, Frontier Model Forum announcement) only, both for item 4. W1, W2, W6 and W7 are not needed: item 2's first action is the working-hypothesis route, and items 3 and 5 are already cut. See work/uncited/quote-match-log.md and receipt-uncited.json.

---

## 1. Primer, study framing (v0.12 line 3, first sentence)

**v0.12 line:** 3. Present, unchanged from v0.11.

**OLD**
````text
This is one of three what-if scenarios in a study of how AI could change who does, checks and answers for legal work in the United States through 2035.
````

**NEW** (text unchanged; add a marker)
````text
This is one of three what-if scenarios in a study of how AI could change who does, checks and answers for legal work in the United States through 2035.[^U1]
````

**Footnote [^U1]**
````text
[^U1]: Study scope: docs/project-brief.md:7 ("Under what conditions could AI change who performs legal work, who verifies its quality, and who bears responsibility for its consequences? Map plausible futures for U.S. legal services through 2035, with a 2030 checkpoint."); working title and question at writing/plan/outline-three-shocks-2026-12-08-v3.md:5 and :31. Three scenarios: process/decision-2026-12-10-shock-document-deliverable.md:13 (D6) and :15 ("~4.3 pp per scenario"). Repo records only; no outside source is needed for a description of the study itself.
````

**Verification:** repo lines read in this session (brief:7, outline:5, :31, decision:13, :15). **Judgment call:** none. (Optional, not applied: add "with a 2030 checkpoint" after "2035" to match the brief.)

---

## 2. Primer, duty and checking cost (v0.12 line 3, third sentence)

**v0.12 line:** 3. Present.

**OLD**
````text
The professional duty stays with licensed lawyers throughout, apart from one test case in the third scenario, so the cost of checking decides how far using AI pays.
````

**NEW** (duty cited; the "so" clause becomes a stated working hypothesis, the candidates file's first option)
````text
The professional duty stays with licensed lawyers throughout, apart from one test case in the third scenario.[^U2a] The study's working hypothesis is that, at any given level of capability, the cost of checking helps decide how far using AI pays.[^U2b]
````

**Footnotes**
````text
[^U2a]: The duty is fixed in the map the personas received: "In every world and every shock, the professional duty stays with licensed lawyers ... The only exception is the one stress question at the end of the instructions" (process/setup-2026-12-08-shocks-exploratory/pass1/prompts/builders.txt:33; same text in all nine prompt copies). The stress question is sub-question 5 of Shock 3 (builders.txt:104; writing/plan/outline-three-shocks-2026-12-08-v3.md:90) and is restated in the closing instructions (builders.txt:137).

[^U2b]: The thesis is stated at writing/plan/outline-three-shocks-2026-12-08-v3.md:32 ("at any given level of capability: where checking costs more than doing, expert review stays the bottleneck; where checking is cheap, the loss moves to whoever can price and hold it") and the working hypothesis at docs/project-brief.md:9, which says it is to be tested and is not an established result. "Helps decide how far using AI pays" is a plain-language paraphrase of that thesis, not a finding.
````

**Verification:** repo lines read (builders.txt:33, :104, :137; outline:32, :90; brief:9). **Judgment calls for the merger:** (a) "decides" became "helps decide", and the sentence is framed as the study's hypothesis, which is how the repo states it. (b) Tension to flag: decision record D6 (decision-2026-12-10-shock-document-deliverable.md:13) says the stress question sits "inside ALL three scenarios", while this Primer sentence, the packet (Shock 3, sub-question 5) and the "Across the branches" text place the test case in the third scenario. The packet supports "third scenario" for what the personas were asked; D6 may describe how the document handles it. Keep wording consistent with Scenario 3's own text.

---

## 3. Primer, who pays for an error (v0.11 line 3, last sentence)

**v0.12 line:** none. Cut 4 removed the sentence (cuts-from-v0.12.md, section 7: "An error that gets through is paid for by the firm, its insurer or the client, or by outsiders such as the courts and the public."). The remaining v0.12 line 3 text ("who pays when an error gets through") is a question, not a claim about payers, and needs no note beyond [^U2a].

**OLD:** none in v0.12. **NEW:** none. No connecting words change.

**If the merger restores the sentence** (not proposed): the first action was "Cite PROMPT:33, 40": builders.txt:33 (axis 2: loss "stays with the parties to the legal work or moves to new third parties") and builders.txt:40 (World A: "The firm absorbs it, its ordinary malpractice cover pays, or the client bears it"). "The courts and the public" rests on one position only (UB/humanists.md:47, 1c: "an uncosted transfer from the well-resourced to the public"), not on the map. The candidates file's outside options (W2 Mata v. Avianca; W6, W7) would need the full verification, which was not run because the sentence is cut.

---

## 4. Primer, branch definitions and glosses (v0.12 line 7)

**v0.12 line:** 7. Present; note 1 (S07) already sits on the Jev sentences and covers the confidence-gate gloss.

**OLD** (opening sentences and 1a clause; the 1b sentences and note 1 are unchanged)
````text
In this first scenario the price of machine intelligence moves sharply, in three different ways. It has three branches, labeled 1a, 1b and 1c below; each is assumed, and no branch is tested for likelihood. In 1a, tokens, the units in which AI use is billed, get severely dearer for frontier models, the most capable general-purpose systems, through the end of subsidized pricing, limits on compute and energy, or export controls.
````
````text
In 1c, generation becomes nearly free while checking stays costly, and each side sends the other machine-made work in bulk.
````

**NEW**
````text
In this first scenario the price of machine intelligence moves sharply, in three different ways. It has three branches, labeled 1a, 1b and 1c below; each is assumed, and no branch is tested for likelihood. In 1a, tokens, the units of text that models process and that API usage is billed by, get severely dearer for frontier models, the most advanced general-purpose models, through the end of subsidized pricing, limits on compute and energy, or export controls.[^U4a]
````
````text
In 1c, generation becomes nearly free while checking stays costly, and each side sends the other machine-made work in bulk.[^U4b]
````

Wording changes: "the units in which AI use is billed" became "the units of text that models process and that API usage is billed by"; "the most capable general-purpose systems" became "the most advanced general-purpose models".

**Footnotes**
````text
[^U4a]: Branch definition: Shock 1, branch 1a, "Frontier model prices rise sharply (end of subsidised pricing, compute or energy limits, export controls)" (process/setup-2026-12-08-shocks-exploratory/pass1/prompts/builders.txt:67; writing/plan/outline-three-shocks-2026-12-08-v3.md:47). Tokens: OpenAI Help Center, "Understanding and counting tokens" (undated; page showed "Updated: 9 days ago" on December 10, 2026) [W3], <https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them> (redirects to .../4936856-understanding-and-counting-tokens) — verified (ARS resolver check, receipt d6c2f38a). Content check (full page text): "Tokens are the units that OpenAI models use to process text"; reasoning tokens "count toward output usage and are billed as output tokens"; "For token-based API pricing, the rate depends on the model and token category." This is one vendor's definition; applying it to AI services generally is the draft's gloss. Frontier models: Google (The Keyword), "Frontier Model Forum: A new partnership to promote responsible AI" (July 26, 2023; joint announcement by Anthropic, Google, Microsoft and OpenAI) [W4], <https://blog.google/outreach-initiatives/public-policy/google-microsoft-openai-anthropic-frontier-model-forum/> — verified (ARS resolver check, receipt d6c2f38a). Content check (full page text): "The Forum defines frontier models as large-scale machine-learning models that exceed the capabilities currently present in the most advanced existing models, and can perform a wide variety of tasks." The Forum's definition is relative to existing models; "the most advanced general-purpose models" is a plain-language paraphrase of it.

[^U4b]: Branch definitions 1b and 1c: builders.txt:68-69; outline:48-49; the shock title "Intelligence gets repriced" is at builders.txt:64 and outline:43. The confidence-gate gloss in 1b rests on note 1 (S07); "before anyone relies on it" is the draft's own gloss, not Thoughtworks' wording.
````

**Verification status:** W3 and W4 verified. Receipt `work/uncited/receipt-uncited.json` (sha256 d6c2f38a13a42b1dd5619396524574bbe5c28c36ec54e83b235d9ccdcbe04df7): both "verified" on link 200 only (Crossref and arXiv answered with no match; OpenAlex budget exhausted; Semantic Scholar 429; no DOI). Primary text read in full; three quotes matched verbatim (quote-match-log.md). Repo lines read (builders.txt:64, :67-69; outline:43, :47-49). **Judgment calls:** (a) the token gloss still generalizes one vendor's page to "API usage"; for zero generalization write "tokens, the units of text that models process" and drop the billing clause. (b) The Forum definition is relative; "most advanced" mirrors it. (c) The candidates file said "consider rewording" the frontier gloss; applied here.

---

## 5. Primer, the six questions (v0.11 line 9)

**v0.12 line:** none. Cut 5 removed the paragraph (cuts-from-v0.12.md, section 9). **OLD:** none. **NEW:** none. No connecting words change.

**If the merger restores it:** cite builders.txt:71-77 (Shock 1 sub-questions in the Builders copy; other copies at other offsets), builders.txt:133 ("(5) one signpost to watch by 2030, and what would show you were wrong") and outline:51-57, :116, and say "abridged", because the paragraph omitted several sub-questions (candidates file, item 5).

---

## 6. Primer, evidence sheet (v0.12 line 9, first sentence)

**v0.12 line:** 9. Present.

**OLD**
````text
The personas shared a short, uneven evidence sheet.
````

**NEW** (text unchanged; add a marker)
````text
The personas shared a short, uneven evidence sheet.[^U6]
````

**Footnote [^U6]**
````text
[^U6]: The evidence sheet is items E1-E8 plus a closing line (process/setup-2026-12-08-shocks-exploratory/pass1/prompts/builders.txt:107-125; identical in all nine prompt copies, and the same sheet is in process/setup-2026-12-08-shocks-exploratory/packet.json, key evidence_sheet). The sheet marks its own limits: E3 "It is the company's own claim" (:113); E6 "The publisher sells legal technology" (:119); E7 and E8 "Not yet read for this sheet" (:121, :123); the inertia rival, the Arizona and Utah reforms and privilege rulings are "not established" (:125). "Short" and "uneven" are the draft's characterization of these labels.
````

**Verification:** builders.txt:107-125 re-read; lines 107-125 checksum-identical across all nine copies; packet.json key evidence_sheet present (value start read, not compared line by line). **Judgment call:** "uneven" remains the author's word; the optional concretization ("eight items, some unread or company claims") was not applied because the first action is keep-and-cite. The Primer text names the E1-E6 sources; E7 (Jev) is covered by note 1, and E8 is not carried into this scenario (see "Not carried into this scenario" in Citations).

---

## 7. 1a, junior lawyers (v0.12 line 39)

**v0.12 line:** 39. Present.

**OLD**
````text
On junior lawyers the personas split along the same lines. Builders [SUPP] and Safety Community [SUPP] argue that routine human work regains value and the apprenticeship is restored. Power Critics and Geopolitical Hawks hold that training concentrates in fewer places and tool-mediated review weakens judgment. No position establishes the net training effect.[^17][^18][^19][^20]
````

**NEW**
````text
On junior lawyers the personas also split. Builders [SUPP] and Safety Community [SUPP] argue that routine human work regains value and the apprenticeship is restored. Power Critics hold that training concentrates in fewer places and tool-mediated review weakens judgment; Geopolitical Hawks hold that training volume shrinks, though firms could hire juniors as verifiers. No position establishes the net training effect.[^17][^18][^19][^20]
````

**Edits:** "split along the same lines" became "also split". **Misattribution fix (flagged):** Geopolitical Hawks no longer carry "training concentrates in fewer places and tool-mediated review weakens judgment"; that rests on Power Critics alone. Geopolitical Hawks stay in the sentence with their own sheet position. Note numbers are unchanged.

**Sheet-locator table, replacement for the row "1a, junior lawyers (b8)"**
````text
| 1a, junior lawyers (b8) | Builders (supplement): builders.md:19, 21. Safety Community (supplement): safety-community.md:29, 33. Power Critics: power-critics.md:31 (training concentrates in fewer places; tool-mediated review may thin judgment training). Geopolitical Hawks: geopolitical-hawks.md:23 (training volume shrinks; firms could hire juniors as verifiers; whether they do is not established). Environmental Critics also hold that routine junior tasks regain value: environmental-critics.md:25. No net effect established: environmental-critics.md:25; displaced.md:25; humanists.md:19; truth-defenders.md:27. | Builders' point is limited to human-intensive firms (builders.md:19). Geopolitical Hawks' sheet has no concentration or weaker-judgment claim. The sheets give restoration, concentration and shrinkage as separate readings; that the personas "also split" is the author's summary. |
````

**Verification:** locators read this session (builders.md:19, 21; safety-community.md:29, 33; power-critics.md:31; geopolitical-hawks.md:23; environmental-critics.md:25). displaced.md:25, humanists.md:19 and truth-defenders.md:27 were carried from the existing b8 row, not re-read. **Judgment calls:** Environmental Critics hold the restoration reading too (environmental-critics.md:25) but stay unnamed to keep the persona set unchanged; the merger may add them. Power Critics' sheet says "may thin" judgment training; "weakens" is unchanged from v0.12 and could be hedged to "may thin".

---

## 8. 1a, "two reasons" paragraph (v0.12 line 41)

**v0.12 line:** 41. Present.

**OLD**
````text
The personas agree on the price chain and split on what follows from it, for two reasons. One is priority: personas whose cards put access, control or formation first read the same shock differently. The other is evidence posture: some positions took ABA Formal Opinion 512 as grounding, others downgraded it to an assumption of their own card.
````

**NEW**
````text
(cut)
````

**Connecting words:** none need to change. Line 39 ends with the note markers [^17]-[^20], and the next element is the heading "## Branch 1b", so the 1a section ends on the juniors paragraph. The opening claim "The personas agree on the price chain" goes too: the sheets show positions that differ from the chain in places (row "1a, price chain (b4)": Displaced has no local-model move; Power Critics hold the loss stays with the parties only nominally), and the two reasons are the author's reading (b9). **Sheet-locator table:** delete the row "1a, two reasons for the split (b9)". Record the cut text verbatim in the v0.13 cuts file. No footnote.

**Judgment call:** a one-sentence trace of the priority point, with the card Priorities lines and power-critics.md:33 for Opinion 512, is the candidates file's hedged option; not applied.

---

## 9. 1b, "close to a coalition" (v0.12 line 47)

**v0.12 line:** 47. Present.

**OLD**
````text
On a second point the personas come close to a coalition around one complaint about the map: a gate changes who decides as well as who pays. Checking can be cheap while control of the gate is concentrated, and Power Critics observe that the map's two questions have no place for metric power, the authority that comes with owning the score.
````

**NEW**
````text
On a second point, Power Critics, Disruptors, Builders and Geopolitical Hawks [SUPP] share one complaint about the map: a gate changes who decides as well as who pays. Checking can be cheap while control of the gate is concentrated, and Power Critics observe that the map's two questions have no place for metric power, the authority that comes with owning the score.
````

**Edits:** the coalition claim is replaced by the named holders; the second sentence is unchanged. Geopolitical Hawks take [SUPP] (they skipped 1b; v0.12 line 11).

**Sheet-locator table, replacement for the row "1b, who decides (b11)"**
````text
| 1b, who decides (b11) | power-critics.md:15, 37 (metric power; "A gate changes who *decides*, not just who pays"); disruptors.md:32, 34 (the gate owner decides; cheap checking can coexist with concentrated gate power); geopolitical-hawks.md:33 (supplement; the gate owner sets the threshold for what counts as checked); builders.md:25 (who owns the gate; a cheap gate concentrates judgment power in whoever controls the model). | The 1b sections of Displaced, Environmental Critics, Humanists, Safety Community and Truth Defenders carry no equivalent complaint. Builders' own map challenge is under-checking (builders.md:25); their ownership point comes in the mechanism and the objection-and-answer. |
````

**Verification:** all four locators read this session. **Judgment call:** Builders is the weakest of the four holders (right-hand cell); the merger may drop Builders and keep three names. "Share one complaint" is the author's synthesis; the sheets word it differently.

---

## 10. 1b, "sharpest disagreement" (v0.12 line 51)

**v0.12 line:** 51. Present; the Truth Defenders scene is already one sentence (cut 6).

**OLD**
````text
The sharpest disagreement is over who answers when a gate passes a frontier model's error. Truth Defenders have the vendor say it only scored, the lawyer that the gate was trusted and the insurer that an exclusion applies. With no independent test record, nobody can establish what happened. On this reading, the evidence infrastructure fails before liability does.
````

**NEW**
````text
A third point is who answers when a gate passes a frontier model's error. Truth Defenders have the vendor say it only scored, the lawyer that the gate was trusted and the insurer that an exclusion applies. With no independent test record, nobody can establish what happened. On this reading, the evidence infrastructure fails before liability does.
````

**Edits:** "The sharpest disagreement is over" became "A third point is" (the ranking is gone; "a second point" is already used at line 47). No agreement-on-outcome claim is added, because Power Critics and Safety Community leave loss allocation open in 1b (power-critics.md:37; safety-community.md:37).

**Sheet-locator table, replacement for the row "1b, who answers (b13)"**
````text
| 1b, who answers (b13) | The scene: truth-defenders.md:33. Positions on who answers: builders.md:25; disruptors.md:30; displaced.md:35, 37; environmental-critics.md:33, 35; geopolitical-hawks.md:33, 35; humanists.md:31, 33; power-critics.md:37, 41; safety-community.md:37, 39; truth-defenders.md:33. | Several 1b sheets put the loss on the parties, the lawyer or the firm; Power Critics and Safety Community leave loss allocation open (power-critics.md:37; safety-community.md:37). They differ on mechanism. No ranking of the disagreements is claimed. |
````

**Verification:** truth-defenders.md:33, power-critics.md:37, 41, safety-community.md:37, 39, displaced.md:35, 37, environmental-critics.md:33, 35, geopolitical-hawks.md:33, 35, disruptors.md:30 and builders.md:25 read this session; humanists.md:31, 33 carried from b13. **Judgment call:** none beyond the numbering ("third point" depends on 1b keeping two earlier points).

---

## 11. Across the branches, "in every branch the loss ends with the parties" (v0.12 line 77)

**v0.12 line:** 77. Present.

**OLD**
````text
The branches share two themes. First, the map prices checking, but nobody prices trust. In every branch the loss ends with the parties, because no payer measured the work, whether through a gate, a triage classifier or a token budget.
````

**NEW** (hedged to the one position that gives the reason; the generalization to every branch is dropped)
````text
The branches share two themes. First, the map prices checking, but nobody prices trust. Environmental Critics [SUPP] make this point about 1b gates: when a gate passes an error, the loss lands on the signing lawyer, firm and client because no payer priced the gate.
````

**Edits:** "In every branch the loss ends with the parties, because no payer measured the work, whether through a gate, a triage classifier or a token budget" is replaced by the one sheet that gives that reason. The triage-classifier and token-budget extensions are cut. The first two sentences are unchanged. Environmental Critics take [SUPP] (they skipped 1b).

**Sheet-locator table, replacement for the row "Across the branches, first theme (b24)"**
````text
| Across the branches, first theme (b24) | "The map prices checking, not trust": environmental-critics.md:35 (1b, supplement); related at power-critics.md:39 and displaced.md:41 (supplement). Loss on the signing lawyer, firm and client "because no payer priced the gate": environmental-critics.md:33 (1b, supplement). | No other sheet gives the "no payer priced it" reason. In 1b, Power Critics and Safety Community leave the loss open (power-critics.md:37; safety-community.md:37); in 1c, Humanists add a transfer to courts and the public (humanists.md:47). The 1a sections keep the loss with the parties (row "1a, price chain"), but not for this reason. |
````

**Verification:** environmental-critics.md:33, 35, power-critics.md:37, safety-community.md:37, humanists.md:47 read this session; power-critics.md:39 and displaced.md:41 carried from b24. **Judgment call:** "nobody prices trust" rests on environmental-critics.md:35 with two related lines; if Michael wants it attributed, fold it into the Environmental Critics sentence. The candidates file's "in the author's reading" wording was not used.

---

## 12. Across the branches, "natural loss-bearers" (v0.12 line 79)

**v0.12 line:** 79. Present.

**OLD**
````text
Yet the gate vendor and the triage owner would be the natural loss-bearers, and the chains above show where such a transfer would break.
````

**NEW**
````text
(cut)
````

**Connecting words:** only "Yet" goes, with the sentence. Resulting paragraph:
````text
The test case in Scenario 3, put to the whole panel, asks what happens if the duty did not stay with licensed lawyers. The duty arguments here already have vendors and gate owners disclaiming responsibility. In 1b, responsibility fragments before liability is reached; in 1c, checking passes to control points nobody designed.
````

**Sheet-locator table:** in the row "Across the branches, the Scenario 3 test case (b25)", drop the right-hand cell's sentence about "natural loss-bearers"; the locators stay (stress question: builders.md:11; disruptors.md:142; displaced.md:161; environmental-critics.md:123; geopolitical-hawks.md:143; humanists.md:7; power-critics.md:135; safety-community.md:149; truth-defenders.md:17; disclaiming in 1b: truth-defenders.md:33, environmental-critics.md:35, geopolitical-hawks.md:35; the 1c clause: safety-community.md:55). **Judgment call:** the cut text could move to Michael's commentary as his own view; not applied.

---

## 13. Across the branches, "where to look" (v0.12 line 81)

**v0.12 line:** 81. Present.

**OLD**
````text
The second theme is where to look. In every branch the signpost is an insurer, a court or a bar body publishing audit or acceptance standards, and such publication is what would move any branch off its default.
````

**NEW** (first clause rewritten branch by branch with holders named; second clause cut)
````text
The second theme is where to look, and the signposts differ by branch. In 1b, Displaced [SUPP], Environmental Critics [SUPP], Power Critics, Safety Community and Truth Defenders name an insurer or court publishing audit or acceptance criteria for gates, and Environmental Critics [SUPP] add a bar body. In 1c, Builders, Disruptors, Environmental Critics, Humanists, Safety Community and Truth Defenders name court or agency rules on machine-made filings, and Power Critics [SUPP] name an appeal route. In 1a the signposts include vendor pricing and firm behavior, with bar guidance from Safety Community [SUPP] and Truth Defenders [SUPP].
````

**Edits and flags:** (a) "In every branch the signpost is ..." becomes named holders per branch; the causal clause ("such publication is what would move any branch off its default") is cut. (b) The section previously named no personas; the sets come straight from the locator rows, and no persona moved between branches. (c) Builders, Disruptors, Geopolitical Hawks and Humanists in 1b name acceptance by an insurer or court without a published criterion (builders.md:25; disruptors.md:40; geopolitical-hawks.md:37; humanists.md:37) and are left out of the "published criteria" list on purpose. (d) Outside the 14: v0.12 line 57 ("Unusually, the personas' signposts converge on one event...") and line 73 ("The signposts here concern the courts") make the same kind of overstatement; the merger should treat them together with this item. Shorter unnamed alternative from the candidates file: "In 1b the signpost is an insurer, a court or a bar body publishing audit or acceptance criteria for gates; in 1c it is published court triage rules; in 1a it is pricing and firm behavior." It keeps the 1b overstatement, so it is not the proposed text.

**Sheet-locator table, replacement for the row "Across the branches, where to look (b26)"**
````text
| Across the branches, where to look (b26) | 1b signposts: row "1b, signposts and juniors" (published criteria: displaced.md:43 and environmental-critics.md:37, both supplement; power-critics.md:41; safety-community.md:47; truth-defenders.md:35). 1c signposts: builders.md:31; disruptors.md:56; environmental-critics.md:49; humanists.md:51; safety-community.md:63; truth-defenders.md:45; appeal route: power-critics.md:53 (supplement). 1a signposts: vendor pricing or firm behavior at builders.md:19; disruptors.md:24; displaced.md:23; environmental-critics.md:23; geopolitical-hawks.md:21; humanists.md:21; power-critics.md:29; bar guidance at safety-community.md:31 (supplement) and truth-defenders.md:25 (supplement). | "Bar body" is on environmental-critics.md:37 only. Displaced (displaced.md:61, job postings) and Geopolitical Hawks (geopolitical-hawks.md:49, firm review-time metrics) name other 1c signposts. Whether publication would move a branch off its default is on no sheet and is no longer claimed. |
````

**Verification:** every locator in the NEW text was read this session. **Judgment call:** the paragraph grows (about 90 words against 35); shorten to 1b only if space is tight.

---

## 14. Commentary bullet 3 (v0.12 line 91), with its body counterpart (line 71)

**v0.12 line:** 91 (commentary bullet 3). The same claim is in the body at line 71.

**OLD (line 91)**
````text
- Your judgment on who funds checking in 1c, given that no position establishes it.
````

**NEW (line 91)**
````text
- Your judgment on who funds checking in 1c, given that Humanists call it not established, Disruptors call it open, and the other positions place the cost on different parties.
````

**Companion edit for line 71 (consistency; not one of the 14)**

OLD (first sentence of the paragraph)
````text
Who funds adversarial checking is not established.
````
NEW
````text
Humanists call who funds adversarial checking not established and Disruptors call it open; the other positions place the cost on different parties.
````

**Sheet-locator table:** the row "1c, funding and juniors (b22)" already carries the locators and the explanation; no change.

**Verification:** humanists.md:45, disruptors.md:46, builders.md:31, displaced.md:55, environmental-critics.md:47, geopolitical-hawks.md:47, power-critics.md:51, safety-community.md:55, 57 and truth-defenders.md:43 read this session (safety-community.md:57 as quoted in the candidates file, not re-read). **Judgment calls:** (a) "place the cost on different parties" is the sheets' reading, not a claim that each names a funder: Environmental Critics list "court, agency, losing party" (environmental-critics.md:47) and Safety Community "whichever side can least afford review" (safety-community.md:57). (b) The candidates file's "none cites evidence" was not applied: it would need a check of every 1c position's sources. (c) The bullet is Michael's placeholder, so this is a proposal to him.

---

## Outside-source verification record

| ID | Source | Receipt verdict (basis) | Primary text | Quote and locator |
|---|---|---|---|---|
| W3 | OpenAI Help Center, "Understanding and counting tokens" | verified (link answered 200; no index match; OpenAlex budget exhausted, Semantic Scholar 429) | read in full (curl, stripped) | "Tokens are the units that OpenAI models use to process text." (Overview); "For token-based API pricing, the rate depends on the model and token category."; "Reasoning tokens are not visible as answer text, but they count toward output usage and are billed as output tokens." (input and output tokens table) |
| W4 | Google, "Frontier Model Forum: A new partnership to promote responsible AI" (July 26, 2023) | verified (link answered 200; no index match) | read in full | "The Forum defines frontier models as large-scale machine-learning models that exceed the capabilities currently present in the most advanced existing models, and can perform a wide variety of tasks." (Membership criteria) |

Receipt: `process/revision-2026-12-10-scenario-3b-integration/step2-s1-v0.13/work/uncited/receipt-uncited.json`, sha256 d6c2f38a13a42b1dd5619396524574bbe5c28c36ec54e83b235d9ccdcbe04df7. A reachable link is not verification of the claim; the content match is the check, and Michael should still read both pages. Each page is one vendor's or consortium's own statement.

## Not verified / limits

- No index resolver matched W3 or W4 (web pages without DOIs); their "verified" rests on link status plus the quote match.
- Locators carried from the existing table and not re-read: displaced.md:25, humanists.md:19, truth-defenders.md:27, power-critics.md:39, displaced.md:41, humanists.md:31, 33, safety-community.md:57.
- The candidates file's W1, W2, W6 and W7 were not re-verified, since no first action uses them.
- Items 3 and 5 have nothing to apply in v0.12.
