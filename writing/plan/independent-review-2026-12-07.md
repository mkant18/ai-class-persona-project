# Independent review: "Who Checks, Who Pays" concept and persona outline

7 Dec 2026. Read-only review of `what-to-submit.md` and `persona-outline.md`, checked against the repo (supervisor feedback, feedback plan v0.1, project brief, all nine persona cards, the hiring-cycle findings and editorial reviews, and the evidence register). Neither reviewed document was changed.

Note added when filed to the repo: this review covers version 1 of both plan documents. Version 2.1 ([what-to-submit](what-to-submit-2026-12-07-v2.1.md), [persona outline](persona-outline-2026-12-07-v2.1.md)) applies its fixes.

## Verdict

The concept is sound and answers the supervisors directly: three or four worlds, two uncertainties built on your own verification and responsibility claim, personas used to stress-test rather than vote, and the likelihood judgment kept for you. Keep it.

It has two real weaknesses. First, the thesis says the future "depends less on what AI can do" than on the two axes, but no section actually tests that against the rivals (capability, cost and demand, regulation, inertia). As written, the paper asserts its thesis rather than defends it. Second, the responsibility axis mixes up who pays for a loss with who holds the professional duty. That makes World D shaky and World B vague.

The outline is workable, but three design choices bring back the problems the supervisors raised. Assigning lead critics in the prompt builds your own bias into the personas. The 9 by 4 grid invites readers to count objections, which is a vote in disguise. And persona-written text takes up too much of the core section. All three are cheap to fix.

## Fixes, ranked by impact

1. **Add a section on rival explanations and the axis check (about 700 words).** Take the words from section 4's persona share and from section 6. For each rival, name one case where it rather than your axes would explain an adoption difference, and say why your axes still add something. Capability: better models make checking cheaper, so verification cost is partly an outcome of capability, and you need to say so. Cost and demand: the hiring work already shows that entry classes can shrink with no AI savings at all (Q1 editorial review: "cuts can be justified without AI savings"). Regulation: ABA Opinion 512 and unauthorized-practice rules. Inertia: billable-hour incentives. The feedback plan asked for exactly this ("test the central hypothesis directly"), and the concept dropped it. Without this section, a careful reader's first objection goes unanswered.

2. **Redefine axis 2 as "who bears the financial loss", and keep professional duty fixed.** Your own feedback plan says it: "Insurance pays specified losses; it does not by itself move professional duties." Lawyers' duties under ABA 512 stay with the lawyer in every world, so "responsibility spreads to vendors and insurers" overstates what can move. "Who pays" in your title is the right variable, so make the axis match the title. Then name the actual route to World B: corporate legal departments buying covered AI work directly from vendors, where firm unauthorized-practice limits bite less. That mechanism is my inference. It is not in the repo, so check it before relying on it.

3. **Test World D before you write it, and be ready to keep three worlds.** The obvious objection is that insurers will not underwrite risk they cannot measure, so D falls back into C. There is a real defence: lawyers' professional liability insurance already prices risk from claims history without checking each piece of work, so D can be "AI risk priced like malpractice risk". Write D on that basis, or drop it and say why. The supervisors explicitly allow "three or four", and the feedback plan says not to force symmetry. Either choice is stronger than four tidy cells you haven't checked.

4. **Make junior formation the link between the axes.** Today, section 5 reads as a separate case study. The stronger argument is that verification cost is not fixed. It depends on how many trained checkers exist in 2032 to 2035, and that depends on entry hiring now (Q4: "Transfers do not create lawyers"). That turns the hiring work into the paper's mechanism, which is its most original contribution. It also answers the obvious question of why a paper about AI has a section on hiring.

5. **Drop the lead-critic assignments from the prompt.** Telling a persona to "lead your criticism on World X" produces criticism because you asked for it, not because its card leads there. That puts your design choice into the evidence. Use one identical prompt for all nine. Every persona already has to give a best case for every world, which handles the balance problem. Then pick each world's lead critic and steelman after reading, using a rule you state in advance (for example, the most specific causal objection tied to the evidence sheet), and log the choice. If you do keep assignments, fix them. The claim that "six of nine would push hardest against B" is not supported: the cards give four or five, and none of them ranks intensity. Truth Defenders is the weakest choice to lead against B, because its card is about synthetic media and evidence, not about who carries accountability. Power Critics fits B better ("couple public choices to private providers"), and Safety Community fits better as a critic of D than as its steelman, since its "demonstrable control" commitment cuts against pricing risk without verification.

6. **Replace the 9 by 4 persona grid with a grid of worlds against types of objection.** Use columns such as causal mechanism, distribution of harm, formation of juniors, and who can contest a decision, and name the perspectives inside each cell. With one line per persona per world, readers will tally them ("seven of nine objected to B"), and that is a vote in all but name. Use no ticks, colours or counts anywhere.

7. **Cut persona-written text in section 4 to about 150 words per world, as short attributed quotes.** At 350 of 750 words, nearly half of each world section is AI-voiced. The supervisors' warnings about authorship and editing point the other way. Keep the analysis of each world in your own voice, and keep persona-written text under about 10% of the paper.

8. **Make every memo field optional ("not applicable from my lens").** No card mentions juniors, associates, hiring, liability, insurance or verification cost. Only Displaced and Humanists touch on formation. If you force all nine to fill the Juniors field, Environmental Critics and Geopolitical Hawks will make something up. Filler that sounds plausible costs you editing time and is a fabrication risk.

9. **Use clean chat contexts and disclose that they are not independent.** Run each chat with memory off and with no project files or custom instructions attached, or blindness fails silently. All nine run on the same model, read the same evidence and share one card frame. The persona README itself says "Shared sources are not independent corroboration." Say this in section 2.

10. **Fix the numbers.** The section words add up to 8,400, not the 8,000 the concept states. The outline's persona step takes about 8.5 hours (4 for the packet, 1.5 for Round 1, 2 for reading, 1 for Round 2), not the concept's 2 hours, which puts the total near 35 hours. Make Round 2 opt-in only. Plan sections 2 and 3 so they do not depend on the supervisors' verification paper arriving before 18 Dec.

## Part 1: the concept

**Does it answer the supervisors?** Yes, on every point they raised. That covers the number of worlds ("Three or four, organised around your verification and responsibility axis"), two uncertainties, no voting ("having them vote turns perspectives into probabilities"), keeping likelihood yourself, and authorship with editing. The "what to drop" list is right, especially dropping every vote count. The hiring findings still record "Truth Defenders' answer selected 6-3", so a mechanical search for counts before you submit is worth doing.

**Are the axes independent?** Not fully, and the concept should say so rather than implying a clean 2 by 2. The repo already points at the coupling. The source check asks "whether firms already capable of safe deployment are simply more insurable", and the Q3 hearing question joins cost to accountability: "Who performs review, who pays for it and who remains accountable?" Coupled axes are normal in scenario work, as long as each cell has a coherent mechanism. B and C clearly do. A is coherent but may only be a stage on the way to B. D needs the defence in fix 3. The feedback plan's instruction to "test all four combinations for causal coherence ... If the evidence makes them inseparable, revise the axes" was dropped from the concept. Put it back, as a paragraph in the new section from fix 1.

**Are they truly uncertain?** Verification cost is, clearly. Who pays is uncertain at the level of financial loss, as the Crosby coverage shows. It is much less uncertain at the level of professional duty, which is why fix 2 matters.

**Can the thesis be defended?** Only as a conditional, comparative claim, and only once the rivals are engaged. "Depends less on what AI can do" invites the reply that verification cost is itself a capability variable. A safer wording: holding capability roughly fixed, the institutional cost of checking work to a stated standard, and who bears the loss when it fails, separate the plausible futures better than capability alone. This is close to your brief's own hypothesis.

**Is the scope right for the time?** The length is right if the limit really is around 8,000 words. That limit is the biggest unknown. Nothing in the repo states a length, and the 18 Dec date appears only as "Expected final deadline 18 Dec 2026, subject to Canvas confirmation" (in `process/revision-2026-10-14-persona-intake.md` and two other process files). The source workload is the real risk. ABA 512 and Dahl have been read only in part. The NYT piece has not been read at all: the source check says "Original article not read; do not attribute detailed claims or quotations to it." NALP and Thomson Reuters exist only in the hiring folder's `sources.json`, with partial reads. The concept is right to schedule those reads before writing.

**Smaller accuracy notes on the concept.** "Planning document v0.2" does exist (`writing/planning-document-2026-10-15-v0.2.md`). The 18 Dec reference is accurate as quoted. The NYT date (7 Nov) comes before the Crosby post (9 Nov), so cite the Crosby post for facts and the NYT only once you have read it.

## Part 2: the outline, section by section

**1. Introduction (700, you).** Fine. Reword the thesis as in Part 1.

**2. Method and authorship (700, you).** Fine, but add three things: a one-line citation to a standard scenario-planning method source for the 2 by 2 approach (I have not checked which source, if any, is already in the repo); the non-independence disclosure from fix 9; and the selection rule from fix 5.

**3. Two uncertainties (1,000, you).** Right place, wrong definition of axis 2 (fix 2). Add the coherence check for the cells here, or in the new rivals section.

**4. Four worlds (3,000).** The five-part template works (who does the work, who checks, who pays, signposts, what would defeat it). The split of 400 words yours and 350 persona is the problem (fix 7). Each signpost needs a measure and a baseline, or should be named as a gap, as the feedback plan requires.

**5. Juniors case (1,500, you).** The strongest material you have, but currently disconnected from the axes (fix 4). The four editorial points hold up against the repo: Q5 says "Define net savings after review and rework to avoid subtracting verification twice", Q3 says "Protected exercises might consume scarce supervisor hours without teaching judgment on live matters", Q4 has the 2032 to 2034 inference, and Q1 is about cuts without AI savings. All four are AI editorial notes from runs that used voting, so cite the underlying sources, not the hearings. The findings say "Every retained factual claim and recommendation still requires Michael's source check." The Juniors field in the memos will add little beyond Displaced and Humanists (fix 8).

**6. What each world misses (900).** Hidden-voting risk (fix 6). Reading 200 words of grid is fine. Round 2's question ("which other perspective's objection ... is strongest") is a ranking within one persona, which is acceptable, but keep any comparison across personas out of the text.

**7. Your judgment (600, you).** Good. Signposts should come from your evidence, with persona suggestions only as candidates, and each needs a measure.

**Missing from the outline:** the rivals section (fix 1); the cell coherence check; a sentence narrowing the brief's access-to-justice and courts scope to corporate work; and the positioning against the supervisors' verification paper and Anthea's narratives work, which needs the exact source and locator, as the feedback plan notes.

**Round 1 packet and memo.** The frozen packet, the evidence sheet limited to sources you have read, and the "what it does not show" lines are all good design. Twenty-eight fields in 1,200 words gives about 43 words each, which is shallow. Optional fields fix that by letting personas spend their words where their card has something to say. The 8,192-byte cap reasoning doesn't matter if you're using plain chats. Consider rotating the order of the worlds across the nine chats so that A does not always get read first. This matters less than the fixes above.

**Word budget.** 8,400 as tabled. With the rivals section added and persona text cut, a realistic split is: introduction 600, method 700, uncertainties and coherence 1,000, rivals 700, worlds 2,800, juniors 1,300, what each world misses 700, judgment 600. That is about 8,400 words, roughly 10% of it persona-voiced. Scale sections 4 and 5 once you know the real limit.

## What I checked, and what I couldn't

Read in full: both reviewed documents, `docs/supervisor-feedback-workflow-plan-v0.1.md`, `docs/project-brief.md` and the supervisors' feedback text. Summarised by reading subagents, with quotes spot-checked: all nine persona cards, the hiring folder's findings and editorial reviews, and `sources/legal-evidence-v0.1.md`. No course syllabus is in the repo. The source register calls it "proposal-reported and unverified", so I could not check the length, the AI-disclosure rule or the grading criteria. The unauthorized-practice route to World B and the malpractice-insurance defence of World D are my own reasoning, not sourced. Verify both before using them.
