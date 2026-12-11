# Read-only review: Scenario 3 draft v0.1

Reviewed: `writing/deliverable/scenario-3-draft-2026-12-10-v0.1.md` (line numbers below are that file's).
Read: AGENTS.md; shared-background-2026-12-10-v0.1.md; step8-s3 changelog, fidelity and manual-checks; step3-s3-legal/trial-court-split-recheck.md; step6-s2-s3-sources source-registry.json, receipt-s3.json, please-review.md; the nine unified-beliefs sheets (Shock 3 sections); edited/power-critics/memo-v4.md (spot check).
Nothing else was edited. The draft was not rewritten.

## Counts at a glance

- Citations: 42 rows; 42 of 42 URL and mark pairs match receipt-s3.json. Only S01 and S55 are unverified, as in the receipt.
- Notes: 13 markers, in order, each defined once and used once.
- Reader-layer prose (headings, epigraph and commentary block excluded): 1,642 words. The draft says 1,717.
- [SUPP] tags: 15. All required persona-branch positions are tagged except one (finding 3).
- Trial-court sentence and footnote 8: match please-review section C and the recheck, except the caveat gaps in finding 8.

## Ranked findings

### BLOCKER

**1. Line 53, a finding stated as fact.**
Quote: "The branches share one finding about the rule-maker rather than the machine: ... and each branch moves the loss to a payer the map does not price, a certificate, a private stack, a warranty, or nobody."
Problem: AGENTS.md forbids stating findings. Methods line 159 says "Nothing in this draft is a finding." "Or nobody" also contradicts 3b, where the sheets keep loss with the parties (builders.md:59; power-critics.md 3b; humanists.md 3b).
Fix: Drop "one finding" and "or nobody". Write it as a question the branches put to the rule-maker, for example: "The branches put one question to the rule-maker rather than the machine: whether the rule that sets the cost of checking also decides where the loss lands. The positions answer it differently, and no source settles it." Cite the sheet locators.

**2. Footnote 9, line 88, wrong author.**
Quote: "Robert Ambrogi, "Sequoia-backed Crosby launches a new kind of AI-powered law firm," TechCrunch (June 17, 2025; byline Julie Bort) [S23; E8]".
Problem: source-registry.json (S23) and the Citations table row S23 (line 115) both give Julie Bort as the author. Ambrogi is not the author.
Fix: "Julie Bort, "Sequoia-backed Crosby launches a new kind of AI-powered law firm," TechCrunch (June 17, 2025) [S23; E8]".

### SHOULD-FIX

**3. Line 15, missing [SUPP] tag.**
Quote: "Disruptors trace the demand to documented failures".
Problem: Disruptors' 3a position is supplement-only (disruptors.md:94). The only tag in 3a is at line 17. The manual-checks [SUPP] audit (section 5) counts one 3a occurrence and misses this one.
Fix: "Disruptors [SUPP] trace the demand to documented failures".

**4. Line 15, Builders and Safety Community are grouped under a warranty reading they do not state.**
Quote: "Builders, Displaced, Humanists, Power Critics, Safety Community and Truth Defenders hold that loss moves to a certifier only where its warranties pay".
Problem: builders.md:51 says liability "follows the certificate and pulls the loss back to the parties". safety-community.md:103 puts loss "with the parties plus the certifier's E&O", and capital or insurance requirements as the condition for externalizing part of it. The fidelity file (row 2) already rates this "partly supported", and please-review section 6 calls both readings looser. The draft did not apply that.
Fix: Remove Builders from the warranty list. Give Builders its own clause: "Builders see liability pulling the loss back to the parties." Give Safety Community its capital-or-insurance wording.

**5. Line 23, "Every position" overgeneralises.**
Quote: "Every position keeps the duty and the checking with the licensed lawyer, sends sensitive work onto private or local models, and leaves monetary loss with the parties."
Problem: truth-defenders.md 3b (lines 82-90) states no duty, checking or loss position. environmental-critics.md 3b (lines 93-105) states no duty or checking position, and places loss on host communities as well as the parties. The fidelity file (row 12) rates this "partly supported".
Fix: "The positions that address it keep the duty and the checking with the licensed lawyer and send sensitive work onto private or local models." Name Environmental Critics' three bearers in the next sentence, or cut "monetary loss".

**6. Line 27, an unsourced inference presented as a position.**
Quote: "Power Critics hold that a vendor cannot underwrite work it may not see, so no third-party payer grows and the market splits on infrastructure access."
Problem: edited/power-critics/memo-v4.md:7 labels this "Our inference, not sourced: a vendor cannot underwrite work it may not see". The reader text drops the label.
Fix: "Power Critics hold, as their own unsourced inference, that a vendor cannot underwrite work it may not see, so no third-party payer grows."

**7. Line 47, convergence presented as a result.**
Quote: "The test case is asked once, and the answers converge before they divide."
Problem: Methods line 159 says agreement among personas is not evidence. "Converge" reads as a finding about the panel.
Fix: "The test case is asked once; the answers share a premise before they diverge. That sharing is not evidence."

**8. Footnote 8, line 86, the review date overstates what was checked.**
Quote: "the record reviewed as of December 10, 2026 shows no appellate ruling and no reconsideration or objection on the AI point."
Problem: The recheck (sections 2 and 6) relies on docket snapshots dated Nov. 18, 2026 (Heppner) and Nov. 29, 2026 (Warner). Morgan, Tate and Shealy dockets were not audited. No Westlaw or Lexis citator check was run, and an unindexed appellate order cannot be excluded. The draft drops all of this.
Fix: "Searches to December 10, 2026 found no appellate ruling. Docket snapshots (Heppner, Nov. 18, 2026; Warner, Nov. 29, 2026) show no reconsideration or objection on the AI point. No citator check was run, so an unindexed appellate order cannot be excluded."

**9. Word count does not reconcile.**
Quote (line 196): "The reader layer is 1,717 words".
Problem: The draft's own section figures sum to 1,642 (182 + 260 + 529 + 363 + 226 + 82). My count of the prose, excluding headings, the epigraph and the commentary block, is also 1,642. The overrun against the ~1,080 working figure is about 562 words (52%), not 637. manual-checks section 1 repeats the 1,717 total.
Fix: Correct the figure to 1,642 in line 196 and in manual-checks section 1. If 1,717 includes the commentary block, say so and give its count.

**10. Limits paragraph refers to a ruling the draft does not mention.**
Quote (line 190): "S62 ... is the sole source for the Shealy date, which is why that ruling carries no date here."
Problem: Shealy appears nowhere in the reader layer or footnote 8. Footnote 8 omits it, as please-review section C allows. S61 and S62 still sit in the Citations table, which line 100 describes as the scenario's cited set.
Fix: Either add the Shealy sentence per please-review section C with the June 16, 2026 caveat, or change line 190 to "S61 and S62 are in the receipt but not cited in the reader layer" and drop them from the cited set.

**11. [SUPP] is used before it is defined.**
Quote (line 11): "Their positions on those branches were written afterward, at the project's request."
Problem: The tag first appears at line 17. Its meaning is defined only on the shared-background page (line 11 there), which the reader may not open.
Fix: "Positions tagged [SUPP] (short for COVERAGE SUPPLEMENT) were written afterward, at the project's request."

**12. Process word in the reader layer.**
Quote (line 11): "In the first round Disruptors skipped 3a".
Problem: The rule is no "round" markers outside Methods and the locator appendix. This is not a v4 marker, but it is the process word the rule names.
Fix: "In the blind first run Disruptors skipped 3a" (or "in the first, blind consultation").

### NIT

**13. Line 37, launch date and "sells contract review".**
Quote: "launched in June 2025" and "sells contract review".
Problem: Footnote 9 says the company soft-launched in January 2025. "Sells contract review" is not in the S23 content check. please-review B1 has this as an open ruling for Michael.
Fix: "publicly launched in June 2025 (soft-launched January 2025)". Hold "sells contract review" until the ruling.

**14. Line 15, the Disruptors study is undated in the reader text.**
Quote: "tested public models produced legal hallucinations on federal case-law questions".
Problem: Footnote 5 says the study tested four 2023-era, general-purpose models.
Fix: "a 2024 study of four 2023-era public models found hallucinated answers to federal case-law questions".

**15. Line 31, "in their own terms" is artifact phrasing.**
Quote: "Power Critics, in their own terms, find that".
Problem: Please-review b13 says the phrase renders the memo's own framing. A reader cannot use it.
Fix: "Power Critics find that".

**16. Persona composite status is not stated in the reader layer.**
Problem: The composite and not-a-real-person statement appears only on the shared-background page. No real person is named in the draft, so this is a clarity point.
Fix: Add to line 9 or line 11: "Positions come from nine composite persona cards, not real people."

**17. Dating and receipt date.**
Problem: The draft is dated 2026-12-10. Methods line 151 gives the receipt check time as 2026-12-11T01:59:41Z, and footnote 8 says "as of December 10". Harmless, but the dates should be consistent.

**18. Optional omission.**
Problem: The recheck (F1) found Fontainebleau Florida Hotel (S.D. Fla., Oct. 21, 2026), which finds Heppner persuasive only in part. It is not needed for the reader sentence. If "differ" is meant to reflect later rulings, a footnote mention would help.

## Checks that passed

- **1. Forecast language.** No "likely", "probably", "will", "%" or dated forecasts in the reader layer. The "expect" and "would" forms (lines 15, 19, 43, 49) are attributed to personas. Only line 53 (finding 1) is a problem.
- **2. Citations.** All 42 table rows match receipt-s3.json on URL and mark. Footnoted S-IDs (S01, S02, S03, S23, S25, S26, S28, S36, S40-S42) are all in the receipt with matching marks. Footnote 6 correctly calls S01 unverified. Receipt hash a8ad50b5... and file hash 3fe986bb... match Methods line 151. Footnote markers 1-13 are in order, each defined and used once. The Crosby, Testudo and Arizona/Utah footnotes match the receipt marks; the only wrong bibliographic field found is footnote 9's author (finding 2). I did not check author fields beyond S23 against the registry, except where noted.
- **3. Trial-court sentence.** Line 25 matches please-review section C word for word. Footnote 8 matches section C except the omitted Shealy sentence, which section C allows. The reporter and Westlaw caveat is present. No arrest date is stated. No controlling or appellate ruling is claimed. Heppner, Warner, Morgan and Tate are named in the reader layer only in footnote 8. Their names appear again only in the appendix table and the limits paragraph.
- **4. v4 leakage.** Grep found no "v4", "memo-v4", "3B-R2" or "merged" in the reader layer. The only leak candidate is "round" on line 11 (finding 12). The v4-sourced positions (Displaced custodian, Power Critics inference, Disruptors exit test, Humanists "employer wealth") appear with no marker.
- **5. [SUPP] tags.** 15 tags. Every required persona-branch position is tagged at least once, and no tag appears on a position that was not in the supplement. The only miss is line 15 (finding 3).
- **6. Persona attributions.** I checked about 45 attributions against the sheets and the v4 memo locators. Most are supported. Exceptions: findings 4, 5, 6 and 7. Also, the "in their own terms" wording (finding 15) is artifact phrasing, not a misattribution. The stress-question attributions for Builders, Humanists, Environmental Critics, Geopolitical Hawks, Truth Defenders, Safety Community, Displaced, Disruptors and Power Critics all match their sheets. I spot-checked one v4 memo line only (power-critics memo-v4.md:7). I did not check the other v4 locators.
- **7. Word count.** See finding 9.

## Optional ranked cuts (not required)

Author's ruling is to leave 3b unsqueezed, so cuts are in other sections. Paragraph counts are from the draft.

1. Line 39 (116 words). The Crosby cover sentence repeats footnote 10. Keep the first clause only: "Crosby's own $5 million Testudo cover is undisclosed in terms (note 10)." Saves about 40 words.
2. Line 47 (132 words). Trim the five-persona list in the stress paragraph to two or three, or merge into one sentence. Saves about 40 words.
3. Line 15 (116 words) and line 17 (96 words). Shorten the 3a lists of who holds what. Saves about 30 words in each.
4. Line 53 (82 words). Once finding 1 is fixed, this can be about 40 words. Saves about 40 words.
5. Line 31 (120 words). The "in their own terms" clause is about 45 words. Keep one sentence. Saves about 30 words.
6. Line 11 (52 words). The list of skipped personas duplicates the Methods line 157 and the supplement matrix. Shorten it, keeping the [SUPP] definition (finding 11). Saves about 25 words.

Cuts 1 to 6 together save roughly 200 words, which would bring prose to about 1,440. That is still above 1,080.

## Verdict

Not ready for Michael's disposition: fix the line 53 finding and the footnote 9 author before anything else. The trial-court paragraph and the citation marks already match the receipt and the recheck.
