# Candidate support for the 14 UNCITED reader-layer sentences (Scenario 1 v0.11)

Prepared December 10, 2026 for Michael's verification. These are candidates, not accepted citations. No repo file was edited.
Draft: `writing/deliverable/scenario-1-draft-2026-12-10-v0.11.md` (line numbers below are from this file). List source: `process/revision-2026-12-10-scenario-1-economist-pass/changelog-v0.11.md:68-84`.

Abbreviations:
- **PROMPT** = `process/setup-2026-12-08-shocks-exploratory/pass1/prompts/builders.txt`, the frozen pass-1 prompt actually sent to the personas. Builders' copy is cited. All nine copies are 139 lines, but shock order rotates, so the Shock 1 block sits at lines 66-77 in three of the nine copies only. The map, duty, evidence sheet and instruction lines (33-60, 107-137) are the shared block.
- **OUTLINE** = `writing/plan/outline-three-shocks-2026-12-08-v3.md`
- **UB/** = `writing/deliverable/unified-beliefs/`

Web-source check: `python3 -m scripts.ars_portable verify` at pinned commit 140a4d6 (`check` passed). Receipt: `/tmp/claude-1000/-home-micha-dev-ai-ap-outcomes/990c02b4-be50-47d8-ad60-46371815f65a/scratchpad/research/web-receipt.json`, sha256 b040f3534e97526273eeb3c7962df622159f10a01ed9a8675fb422e0a2493054. All 7 references came back `verified`. For W1 the basis was resolver matches on all four indexes; for W2-W7 it was "link answered 200". OpenAlex's daily budget was exhausted and Semantic Scholar returned 429, so those refs got no index match. As docs/ars-portable.md:33 says, `verified` means indexed or reachable, not that the source says what the draft claims. **Separately**, I downloaded each page with curl, stripped the HTML/PDF to text, and found every quote below verbatim in it, except where a note says otherwise. Michael should still read each one.

---

## 1. Primer P1 s1 (draft line 5)
> "This is one of three what-if scenarios in a study of how AI could change who does, checks and answers for legal work in the United States through 2035."

**Repo support:**
- `docs/project-brief.md:7`: "Under what conditions could AI change who performs legal work, who verifies its quality, and who bears responsibility for its consequences? Map plausible futures for U.S. legal services through **2035**, with a **2030 checkpoint**."
- OUTLINE:5 (working title "Who Checks, Who Pays: Three Shocks to U.S. Legal Work, 2030 to 2035"); OUTLINE:31 ("how AI changes who checks legal work and who pays when it fails, to 2035 with a 2030 checkpoint").
- Three scenarios: `process/decision-2026-12-10-shock-document-deliverable.md:13` (D6: "inside all three scenarios") and :15 ("~4.3 pp per scenario"); `writing/plan/deliverable-plan-shock-document-2026-12-10-v0.4.md:14`.

**Status:** SUPPORTED-IN-REPO (framing of the study, from the project's own brief).
**Action:** Add a note citing project-brief.md:7 and OUTLINE:5, 31, plus the decision record for "three scenarios". Optional: add "with a 2030 checkpoint" to match the brief. No outside source is needed for a description of the study itself.

## 2. Primer P1 s3 (draft line 5)
> "The professional duty stays with licensed lawyers throughout, apart from one test case in the third scenario, so the cost of checking decides how far using AI pays."

**Repo support:**
- Duty clause: PROMPT:33 ("In every world and every shock, the professional duty stays with licensed lawyers ... The only exception is the one stress question at the end of the instructions"); PROMPT:104 and OUTLINE:90 put the stress question in Shock 3; OUTLINE:9.
- "cost of checking decides how far using AI pays": OUTLINE:32 (thesis: "where checking costs more than doing, expert review stays the bottleneck; where checking is cheap, the loss moves to whoever can price and hold it"); PROMPT:60 (World C signpost: "review time eats most of the drafting savings").

**Web support (published framing of the same idea):**
- W1. Joshua Yuvaraj, "The Verification-Value Paradox: A Normative Critique of Gen AI in Legal Practice", arXiv:2510.20109, submitted October 23, 2025 (also SSRN, DOI 10.2139/ssrn.5621550 per Crossref). https://arxiv.org/abs/2510.20109. Abstract, verbatim: "That paradox suggests increases in efficiency from AI use in legal practice will be met by a correspondingly greater imperative to manually verify any outputs of that use, rendering the net value of AI use often negligible to lawyers."

**Status:** Duty clause SUPPORTED-IN-REPO. The "so ... decides how far using AI pays" clause is AUTHOR-INFERENCE (it paraphrases the thesis). W1 is SUPPORTED-WEB-VERIFIED as related published framing: ARS-indexed on 4 resolvers, quote matched in the abstract.
**Action:** Cite PROMPT:33 for the duty. For the "so" clause, either mark it as the study's working thesis ("the study's working assumption is that ...", citing OUTLINE:32) or cite W1 as a published argument in the same direction, with "compare". W1 is a normative argument, not evidence that checking cost decides adoption, so do not present it as establishing the claim.

## 3. Primer P1 s4 (draft line 5)
> "An error that gets through is paid for by the firm, its insurer or the client, or by outsiders such as the courts and the public."

**Repo support:**
- PROMPT:40 (World A): "The firm absorbs it, its ordinary malpractice cover pays, or the client bears it". PROMPT:33 (axis 2: loss "stays with the parties to the legal work or moves to new third parties"); OUTLINE:9.
- Courts and the public: UB/humanists.md:47 ("firms ... without [review capacity] pass machine-made work downstream to courts — an uncosted transfer from the well-resourced to the public"); UB/displaced.md:15 (firm margin, malpractice cover, client bill).
- Note: the packet's third-party payers are vendors and AI insurers (PROMPT:49, World B), not courts and the public. "Courts and the public" in this sentence comes from Humanists' 1c position, not from the map.

**Web support:**
- W2. *Mata v. Avianca, Inc.*, No. 22-cv-1461 (PKC), Opinion and Order on Sanctions (S.D.N.Y. June 22, 2023) (Castel, J.), reported at 678 F. Supp. 3d 443 per secondary citations. The PDF was fetched from the U.S. District Court for the District of New Hampshire site: https://www.nhd.uscourts.gov/sites/default/files/pdf/Mata-v-Avianca-sanctions-order.PDF (header: "Case 1:22-cv-01461-PKC Document 54 Filed 06/22/23"). Verbatim: "Many harms flow from the submission of fake opinions. The opposing party wastes time and money in exposing the deception. The Court's time is taken from other important endeavors. The client may be deprived of arguments based on authentic judicial precedents." (The last two sentences were confirmed in the Volokh/Reason reproduction, https://reason.com/volokh/2023/06/22/sanctions-issued-in-case-where-lawyers-cited-chatgpt-hallucinated-precedents/. In the PDF text the passage breaks across a footnote at page 1-2.)
- W6. Mark Bassingthwaighte, "Insurance Coverage Issues for Lawyers in the Era of Generative AI", Utah State Bar guest blog, February 14, 2026. https://www.utahbar.org/insurance-coverage-issues-for-lawyers-in-the-era-of-generative-ai/. Verbatim: "At the time of this writing, lawyers' professional liability (LPL) policies typically do not exclude coverage for claims alleging negligence arising as a result of the use of generative AI. That said, coverage may depend upon on ..." (the source's own typo, "upon on").
- W7. Pamela Langham, "Legal Malpractice in the Age of AI", Maryland State Bar Association, November 3, 2026. https://msba.org/site/content/News-and-Publications/News/General-News/Legal%20Malpractice%20in%20the%20Age%20of%20AI.aspx. Verbatim: "However, this does not necessarily mean that a malpractice carrier will accept coverage for an AI-related error." (It cites a third-party "Legal AI Governance" survey that I did not read.)

**Status:** Firm/insurer/client SUPPORTED-IN-REPO (map wording). Courts/public is partly in repo (humanists.md:47, one persona). W2 is SUPPORTED-WEB-VERIFIED: link 200, quote in the PDF text. It shows a court and the opposing party bearing costs of an AI error in one 2023 case; it says nothing about "the public". W6 and W7 are SUPPORTED-WEB-VERIFIED (link 200, quotes matched) for the insurer channel and its uncertainty.
**Action:** Cite PROMPT:33, 40 for the parties. For courts, cite W2 (one illustrative case, not a pattern) and humanists.md:47. Consider "outsiders such as the courts" and drop "the public", or attribute "the public" to Humanists. W6/W7 are optional and could hedge "its insurer" (coverage is not assured).

## 4. Primer P3 (draft line 9): scenario and branch definitions and glosses
> "In this first scenario the price of machine intelligence moves sharply, in three different ways. ... In 1a, tokens, the units in which AI use is billed, get severely dearer for frontier models, the most capable general-purpose systems, through the end of subsidized pricing, limits on compute and energy, or export controls. In 1b, tiny specialist models become trusted, and narrow decision models such as Jev ... act as cheap confidence gates: small checkpoints that score work and decide what passes before anyone relies on it. ... In 1c, generation becomes nearly free while checking stays costly, and each side sends the other machine-made work in bulk."

**Repo support (branch definitions):** PROMPT:66-69 and OUTLINE:43-49 (1a "Frontier model prices rise sharply (end of subsidised pricing, compute or energy limits, export controls)"; 1b "Narrow decision models such as Jev ... act as cheap confidence gates"; 1c "Filing, demand-letter and discovery volume explodes on both sides"). The packet's shock title "Intelligence gets repriced" is at OUTLINE:43.

**Web support (glosses):**
- Tokens: W3. OpenAI Help Center, "Understanding and counting tokens" (no date; page shows "Updated: 9 days ago" on December 10, 2026; the URL redirects to .../4936856-understanding-and-counting-tokens). https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them. Verbatim: "Tokens are the units that OpenAI models use to process text." and "For token-based API pricing, the rate depends on the model and token category."
- Frontier models: W4. Google (The Keyword), "Frontier Model Forum: A new partnership to promote responsible AI", July 26, 2023 (joint Anthropic/Google/Microsoft/OpenAI announcement; same text at https://openai.com/index/frontier-model-forum/). https://blog.google/outreach-initiatives/public-policy/google-microsoft-openai-anthropic-frontier-model-forum/. Verbatim: "The Forum defines frontier models as large-scale machine-learning models that exceed the capabilities currently present in the most advanced existing models, and can perform a wide variety of tasks."
- Confidence gate: already in **S07** (Thoughtworks, Mugrage, October 12, 2026; same URL as note 1). The page text, verbatim: "it can even supply users with confidence scores. In other words, Jev makes it easier to think about and integrate the human-in-the-loop : it's an effective 'confidence gate'." Coding-agent setting: "Jev could be used in the harness around a coding agent, acting as a kind of evaluative guardrail for the code that the agent produces." (Re-checked December 10, 2026, link 200.)

**Status:** Branch definitions SUPPORTED-IN-REPO. Token gloss SUPPORTED-WEB-VERIFIED (W3; link 200, quote matched). The source is one vendor's billing definition, so "the units in which AI use is billed" generalizes it slightly. The frontier-model gloss is SUPPORTED-WEB-VERIFIED (W4) but is a paraphrase: the Forum's definition is relative ("exceed ... the most advanced existing models"), not "the most capable general-purpose systems". The confidence-gate gloss is already supported by S07. Its second half ("small checkpoints that score work and decide what passes") is close to S07's "confidence scores" and true/false output, but "before anyone relies on it" is the author's gloss.
**Action:** Add one note citing PROMPT:66-69 or OUTLINE:47-49 for the branch definitions, W3 for tokens and W4 for frontier models. Consider rewording the frontier-model gloss to "the most advanced general-purpose models" to stay closer to W4. Point the confidence-gate gloss at note 1 / S07.

## 5. Primer P4 (draft line 11): the six questions and the signpost request
**Repo support:** PROMPT:71-77 (the six sub-questions, verbatim in the packet, including "6. All branches: effect on junior hiring and training; one signpost by 2030"); PROMPT:133 ("(5) one signpost to watch by 2030, and what would show you were wrong"); OUTLINE:51-57, 116.
Discrepancy for Michael: the draft's six questions compress the packet's sub-questions. Packet questions not reflected: "which go back to people?", "Does checking become dearer than doing?", "Do firms move to cheaper local models, and who bears the risk then?", "Which decisions get handed to a decision model, and which never should?", and "Do courts and agencies adopt automated triage?". The draft also calls the signpost "an observable event". The prompt says "one signpost to watch by 2030", and "observable event" is the author's gloss.
**Status:** SUPPORTED-IN-REPO.
**Action:** Cite PROMPT:71-77, 133 (or OUTLINE:51-57, 116). Optionally say "abridged" or add the omitted sub-questions. Fine to keep the "observable event" gloss.

## 6. Primer P5 s1 (draft line 13)
> "The personas shared a short, uneven evidence sheet."

**Repo support for "short" and for the unevenness the sheet itself declares:** PROMPT:107-125 (evidence sheet E1-E8 plus a gaps line). The sheet's own caveats differ by item: E3 "It is the company's own claim" (PROMPT:113); E7 and E8 "Not yet read for this sheet" (PROMPT:121, 123); E6 "The publisher sells legal technology" (PROMPT:119); the closing line marks the inertia rival, Arizona/Utah reforms and privilege rulings "not established" (PROMPT:125). The same caveats are in `process/setup-2026-12-08-shocks-exploratory/packet.json`, key `evidence_sheet`.
**Status:** AUTHOR-INFERENCE, but the sheet documents its own unevenness, so the inference has a direct repo basis.
**Action:** Keep it and cite PROMPT:107-125 (or packet.json `evidence_sheet`). Optionally make it concrete ("eight items, some unread or company claims"), so "uneven" rests on the sheet's own labels rather than a judgment.

## 7. 1a P5 s1 (draft line 43)
> "On junior lawyers the personas split along the same lines."

**Sheet pattern (from note b8):** restoration at UB/builders.md:19, 21 and UB/safety-community.md:29, 33 (both supplement); concentration/weaker judgment at UB/power-critics.md:31. UB/geopolitical-hawks.md:23 does **not** carry concentration or weaker judgment. UB/environmental-critics.md:25 also holds that routine junior tasks regain value, and that position is unnamed in the sentence.
**Status:** AUTHOR-INFERENCE. "The same lines" is not borne out: Geopolitical Hawks is on the wrong side per its own sheet, and the restoration camp (Builders, Safety Community) does not match either side of the preceding disputes.
**Action:** Reword. Cut "along the same lines" ("On junior lawyers the personas also split.") and fix the Geopolitical Hawks attribution per b8. Cite b8's locators.

## 8. 1a P6 (draft line 45)
> "... for two reasons. One is priority ... The other is evidence posture: some positions took ABA Formal Opinion 512 as grounding, others downgraded it to an assumption of their own card."

**Sheet/card pattern (from note b9):** priorities on the cards' "Priorities" lines (agents/persona-*-v0.1.json). Opinion 512 posture: UB/power-critics.md:33 (Power Critics' own change across generations); UB/builders.md:19 and UB/truth-defenders.md:23 mark it unverified.
**Status:** AUTHOR-INFERENCE. The priority link is plausible from the cards but is not stated anywhere. The evidence-posture reason describes one persona changing over time, not a split between personas, so the sentence overstates.
**Action:** Cut (cut list item 3 in the changelog), or hedge as the author's reading ("One reading is that ...") and keep only the priority point, citing the card Priorities lines. If the Opinion 512 point stays, attribute it to Power Critics' revision (power-critics.md:33).

## 9. 1b P2 s1 (draft line 51)
> "On a second point the personas come close to a coalition around one complaint about the map ..."

**Sheet pattern (from note b11):** the complaint is at UB/power-critics.md:15, 37; UB/disruptors.md:32, 34; UB/geopolitical-hawks.md:33 (supplement); UB/builders.md:25. That is four of nine. No equivalent appears in the 1b sections of Displaced, Environmental Critics, Humanists, Safety Community or Truth Defenders.
**Status:** AUTHOR-INFERENCE. Four of nine is not "close to a coalition". The phrase also counts personas in effect, which OUTLINE:9 rules out ("no persona counts").
**Action:** Reword to name the holders without a coalition claim, e.g. "Power Critics, Disruptors, Builders and Geopolitical Hawks [SUPP] share one complaint about the map: ...". Cite the b11 locators.

## 10. 1b P4 s1 (draft line 55)
> "The sharpest disagreement is over who answers when a gate passes a frontier model's error."

**Sheet pattern (from note b13):** every 1b section puts the loss on the parties, lawyer or firm: UB/builders.md:25; UB/disruptors.md:30; UB/displaced.md:35, 37; UB/environmental-critics.md:33, 35; UB/geopolitical-hawks.md:33, 35; UB/humanists.md:31, 33; UB/power-critics.md:41; UB/safety-community.md:39; UB/truth-defenders.md:33. They differ only on mechanism: fragmentation (truth-defenders.md:33), reversion (humanists.md), displaced cost (safety-community.md), access/rework (builders.md:25).
**Status:** AUTHOR-INFERENCE. "Sharpest disagreement" ranks the disagreements, and the sheets show agreement on the outcome.
**Action:** Reword, e.g. "The personas differ most on how responsibility breaks down when a gate passes a frontier model's error, though all leave the loss with the parties." Or simply "On who answers when ...". Cite b13.

## 11. Across P1 s3 (draft line 81)
> "In every branch the loss ends with the parties, because no payer measured the work, whether through a gate, a triage classifier or a token budget."

**Repo support:** only UB/environmental-critics.md:33 (1b, supplement): "loss lands on the signing lawyer, firm and client (map's A/C channel), because no payer priced the gate". "Loss ends with the parties": all nine 1a sections (note b4). In 1b, Power Critics and Safety Community leave it open (power-critics.md:37; safety-community.md:37). In 1c, Humanists add a transfer to courts (humanists.md:47).
**Status:** AUTHOR-INFERENCE. It extends one persona's 1b supplement reason to all three branches, and "in every branch" is contradicted for 1b and 1c by the sheets cited.
**Action:** Hedge or cut (changelog cut item 3). Suggested: "In the author's reading, the loss mostly stays with the parties because no payer measures the work; Environmental Critics make this point about gates [SUPP]." Cite environmental-critics.md:33 and note the 1b/1c exceptions.

## 12. Across P2 s3 (draft line 83)
> "Yet the gate vendor and the triage owner would be the natural loss-bearers, and the chains above show where such a transfer would break."

**Repo support:** no sheet says it (note b25). The stress-question answers name contracts, insurers, capital or certifiers: UB/displaced.md:161; UB/disruptors.md:142; UB/geopolitical-hawks.md:143; UB/power-critics.md:135 ("vendors, insurers, certifiers, courts"); UB/environmental-critics.md:123; UB/safety-community.md:149; UB/humanists.md:7; UB/builders.md:11; UB/truth-defenders.md:17. The closest map basis is World B, where "AI vendors give warranties and indemnities that actually pay" (PROMPT:49). That is the map's own third-party channel, not a persona claim and not a claim about gate or triage owners. Power Critics' stress answer (power-critics.md:135) is the only one that names vendors as possible duty-holders.
**Web:** not searched as a factual claim. "Natural loss-bearers" is a normative judgment, and no published source would establish it for this scenario.
**Status:** AUTHOR-INFERENCE (normative).
**Action:** Cut (changelog cut item 3), or move it to Michael's commentary as his own view. If kept in the reader layer, reword to what the record shows: "The stress answers would move the loss to contracts, insurers, capital or certifiers (power-critics.md:135 names vendors among them); the chains above show where such a transfer would break." Cite PROMPT:49 if referring to the map's World B.

## 13. Across P3 s2 (draft line 85)
> "In every branch the signpost is an insurer, a court or a bar body publishing audit or acceptance standards, and such publication is what would move any branch off its default."

**Repo support:** first clause holds for 1b only (note b16: published criteria at displaced.md:43, environmental-critics.md:37, power-critics.md:41, safety-community.md:47, truth-defenders.md:35). The 1a signposts are mostly vendor pricing or firm behaviour (builders.md:19; disruptors.md:24; displaced.md:23; environmental-critics.md:23; geopolitical-hawks.md:21; humanists.md:21; power-critics.md:29), with bar guidance only at safety-community.md:31 and truth-defenders.md:25. The 1c signposts are court/agency triage rules (note b23). Second clause: in no sheet. The nearest map basis is PROMPT:51 (World B signpost: "AI-specific insurance policies ... with published terms and paid claims").
**Status:** AUTHOR-INFERENCE. The first clause is overstated for 1a and 1c. The second clause is a causal claim with no support.
**Action:** Reword the first clause to "In 1b the signpost is ...; in 1c it is published court triage rules; in 1a it is pricing and firm behaviour" (cite b16, b23, b26). Cut the second clause, or mark it as Michael's reading in the commentary.

## 14. Commentary bullet 3 (draft line 95; Michael's placeholder)
> "Your judgment on who funds checking in 1c, given that no position establishes it."

**Sheet pattern (note b22):** "not established" only at UB/humanists.md:45 (and :135); "open" at UB/disruptors.md:46 ("who funds checking is open — firms, clients, or courts via triage"). The other seven place the cost: builders.md:31; displaced.md:55; environmental-critics.md:47; geopolitical-hawks.md:47; power-critics.md:51; safety-community.md:57; truth-defenders.md:43. The body text at draft line 75 ("Who funds adversarial checking is not established.") has the same issue.
**Status:** AUTHOR-INFERENCE (overstated). The intended meaning is that no position supports its funding answer with evidence, but the sheets show that seven positions do name a funder.
**Action:** Reword, e.g. "given that the positions name different funders and none cites evidence for its answer". Or: "Humanists call it not established and Disruptors open; the others name a funder". Check line 75 for consistency.

---

## Summary table

| # | Draft line | Status | Best candidate |
|---|---|---|---|
| 1 | 5 | SUPPORTED-IN-REPO | docs/project-brief.md:7; OUTLINE:5, 31; decision record :13 |
| 2 | 5 | Duty: SUPPORTED-IN-REPO; "so..." clause: AUTHOR-INFERENCE (+ SUPPORTED-WEB-VERIFIED related framing W1) | PROMPT:33; OUTLINE:32; Yuvaraj arXiv:2510.20109 |
| 3 | 5 | Parties: SUPPORTED-IN-REPO; courts: SUPPORTED-WEB-VERIFIED (W2, one case); "the public": one persona only | PROMPT:33, 40; humanists.md:47; Mata v. Avianca; W6, W7 (insurer) |
| 4 | 9 | Branches: SUPPORTED-IN-REPO; glosses: SUPPORTED-WEB-VERIFIED (W3, W4; S07 for gate) | PROMPT:66-69; OUTLINE:47-49; OpenAI Help; Frontier Model Forum |
| 5 | 11 | SUPPORTED-IN-REPO (abridged) | PROMPT:71-77, 133; OUTLINE:51-57, 116 |
| 6 | 13 | AUTHOR-INFERENCE (sheet self-documents unevenness) | PROMPT:107-125 |
| 7 | 43 | AUTHOR-INFERENCE (not borne out) | note b8 locators |
| 8 | 45 | AUTHOR-INFERENCE (overstated) | card Priorities lines; power-critics.md:33 |
| 9 | 51 | AUTHOR-INFERENCE (4 of 9) | note b11 locators |
| 10 | 55 | AUTHOR-INFERENCE (sheets agree on outcome) | note b13 locators |
| 11 | 81 | AUTHOR-INFERENCE (one persona's reason, generalized) | environmental-critics.md:33 |
| 12 | 83 | AUTHOR-INFERENCE (normative; no source) | stress answers (b25); PROMPT:49 |
| 13 | 85 | AUTHOR-INFERENCE (1b only; 2nd clause unsupported) | b16, b23, b26; PROMPT:51 |
| 14 | 95 | AUTHOR-INFERENCE (overstated) | humanists.md:45; disruptors.md:46; b22 |

## Web sources found (all for Michael's check; none accepted)

| ID | Source | Publisher, date | URL | ARS verdict (basis) | Quote matched in fetched text |
|---|---|---|---|---|---|
| W1 | Yuvaraj, "The Verification-Value Paradox: A Normative Critique of Gen AI in Legal Practice" | arXiv (also SSRN 10.2139/ssrn.5621550), October 23, 2025 | https://arxiv.org/abs/2510.20109 | verified (arxiv, crossref, openalex, semantic-scholar) | yes |
| W2 | Mata v. Avianca, Inc., Opinion and Order on Sanctions, No. 22-cv-1461 (PKC) | S.D.N.Y., June 22, 2023 (PDF hosted by D.N.H.) | https://www.nhd.uscourts.gov/sites/default/files/pdf/Mata-v-Avianca-sanctions-order.PDF | verified (link 200) | yes (PDF text; full sentence run also in Reason/Volokh copy) |
| W3 | "Understanding and counting tokens" | OpenAI Help Center, undated ("Updated: 9 days ago" on December 10, 2026) | https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them | verified (link 200) | yes |
| W4 | "Frontier Model Forum: A new partnership to promote responsible AI" | Google, The Keyword, July 26, 2023 | https://blog.google/outreach-initiatives/public-policy/google-microsoft-openai-anthropic-frontier-model-forum/ | verified (link 200) | yes |
| W5 | = S07 Thoughtworks (Mugrage), Jev | Thoughtworks, October 12, 2026 | (already in Citations) | verified (link 200) | yes ("confidence gate", coding agent) |
| W6 | Bassingthwaighte, "Insurance Coverage Issues for Lawyers in the Era of Generative AI" | Utah State Bar guest blog, February 14, 2026 | https://www.utahbar.org/insurance-coverage-issues-for-lawyers-in-the-era-of-generative-ai/ | verified (link 200) | yes |
| W7 | Langham, "Legal Malpractice in the Age of AI" | Maryland State Bar Association, November 3, 2026 | https://msba.org/site/content/News-and-Publications/News/General-News/Legal%20Malpractice%20in%20the%20Age%20of%20AI.aspx | verified (link 200) | yes |

Not used: the ABA Journal article "Does your professional liability insurance cover AI mistakes? Don't be so sure" (2025) returned HTTP 403 and was not read, so it is unverified and not proposed. The arXiv paper 2606.21155 ("Who Checks the Citations?") was fetched, but its abstract does not support a court-burden claim, so it is not proposed.

Method note: web queries contained only topic terms, with no personal or project details. The ARS receipt checks reachability and indexing only, so the content match above is my separate text check and still needs Michael's reading.
