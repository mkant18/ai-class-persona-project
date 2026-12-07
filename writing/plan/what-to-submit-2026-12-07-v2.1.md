# What to actually write and submit

Version 2.1, revised 7 Dec 2026. No other repo files were changed.

**Reading applied in 2.1 (Michael, switch it if wrong):** money and duty are two separate things. Axis 2 is now only "who bears the financial loss". Professional duty is a separate, explicit variable, held fixed with licensed lawyers through 2035 in every world, with a short subsection on what would have to happen for it to move. Duty is not a third axis. World D is still open.

## What changed in version 2.1

- Axis 2 settled as financial loss only; professional duty added as a fixed, named variable (section 3).
- Section 3 grows to 1,400 words to hold the duty subsection; section 4 drops to 2,800 (700 per world). Total unchanged at about 9,600.
- World D stays flagged as open.

## What changed in version 2

- **Length:** the limit is 18 to 22 pages, not a word count. The budget below assumes about 500 words per double-spaced page and aims for about 19 pages of body text plus 1 to 2 pages of references, roughly 20 to 21 pages in all. If the required spacing or font differs, rescale using the rule at the end of the structure section.
- **New section 6, "Testing the thesis":** the paper now checks its own claim against four rival explanations: capability, cost and demand, regulation, and inertia. Version 1 stated the thesis but never tested it.
- **Junior hiring is now the paper's mechanism, not a stand-alone case:** entry hiring today sets how many trained checkers exist in 2032 to 2035, and so it shapes verification cost.
- **Axis 2 and World D were flagged as open decisions.** Axis 2 is now settled (see 2.1 above). World D is still open.
- **Personas:** no votes, no assigned critics, no per-persona grid and nothing countable. The full design is in [persona-outline.md](persona-outline-2026-12-07-v2.1.md).
- **Fixes:** the version 1 section words added up to 8,400, not the stated 8,000, and the hours left out part of the persona step. Both are corrected below.

## Facts to confirm

1. **Deadline.** The repo records it only as "Expected final deadline 18 Dec 2026, subject to Canvas confirmation". Check it on Canvas while you are there.
2. **Page format.** Confirm the spacing, font size and whether references and appendices count toward the 22 pages. The budget assumes double spacing, 12-point type, and references inside the count but the appendix outside it.
3. **Proposal version.** The supervisors quote "merely orchestrated by a human", "eight to twelve worlds" and a footnote about voting. None of these appear in the repo's proposal text, so they read a different draft. Don't claim in the paper that the proposal said otherwise.

## Open decisions (Michael)

**Axis 2 (decided 7 Dec): money and duty are separate.** Axis 2 asks only who bears the financial loss when AI-assisted work fails: the firm, or vendors and insurers through contracts and coverage. The lawyer's professional duty (competence, supervision, ABA Opinion 512) is a different thing. It is held fixed with licensed lawyers in every world through 2035, and section 3 says what would have to happen for it to move. The feedback plan already draws this line: "Insurance pays specified losses; it does not by itself move professional duties." **Decided, but switch it if this reading is wrong.**

**World D: keep it, or drop to three worlds.** D (insurers take on risk although checking stays expensive) faces the objection that insurers won't cover what they can't measure, which would collapse D into C. One possible defence is that professional liability insurance already prices lawyers' risk from claims history without checking each piece of work. That defence is my reasoning, not a sourced claim. The supervisors allow "three or four" worlds, so dropping D with a stated reason is acceptable. **Not yet decided.**

## The paper in one sentence

**Holding AI capability roughly fixed, and with professional duty staying with licensed lawyers, which future arrives for U.S. corporate legal work by 2030 and 2035 depends on two things: whether checking AI-assisted work to a professional standard becomes cheap, and who bears the cost when that work fails.**

This is your original hypothesis, worded as a conditional claim so it can be tested. The supervisors said it matches their own verification paper. Section 6 tests it against rival explanations, and the paper says plainly where those rivals explain more.

## Working title

*Who Checks, Who Pays: Four Futures for Corporate Legal Work, 2030 to 2035* (change "Four" to "Three" if World D is dropped)

## Structure (about 9,600 words, about 19 pages, plus references)

1. **Introduction and thesis (800 words, about 1.5 pages).** The question, the thesis in its conditional form, and why capability alone does not settle the outcome. Preview the mechanism: junior formation.

2. **Method and authorship (700 words, about 1.5 pages).** Use the authorship sentence from the feedback plan almost as written. Name the approach (two uncertainties crossed into scenarios) and cite one standard scenario-planning source. That source is not yet in the repo, so find one. Explain the stress test in a few sentences: nine composite perspectives, adapted from Anthea's AI-narratives work, react to every world. They do not vote, rank or give probabilities, and you choose and edit every quote. Disclose that all nine run on the same model with the same evidence, so they are designed lenses, not independent views.

3. **Two uncertainties, one fixed duty, and whether they combine (1,400 words, about 3 pages).**
   - **Verification cost:** can AI-assisted legal work be checked to a professional standard at sustainable cost, through task-specific methods, or does it still need expensive expert review? Count total review, escalation and rework, not the cost of running the model.
   - **Who pays:** when AI-assisted work fails, does the firm absorb the loss, or do vendors and insurers carry part of it through warranties, indemnities and coverage? Record separately who funds losses and who controls deployment.
   - **Professional duty, held fixed (about 300 words):** in every world the licensed lawyer still owes competence and supervision and can be disciplined. Say why you hold it fixed: the professional rules, ABA Opinion 512 and unauthorized-practice limits. Then name what would have to happen for duty itself to move by 2035, for example state rule changes that license non-lawyer providers or regulatory sandboxes. Treat any such change as a signpost that would break the frame, not as a third axis. The examples are my suggestions and are unverified, so check what actually exists before citing it.
   - **Coherence check:** the axes are not fully independent, because insurers may cover only what can be measured. Test each of the four combinations for a workable mechanism, and say which cell is weakest and why. This is where the World D decision gets argued.

   Evidence: ABA Formal Opinion 512, Dahl et al. 2024 on legal hallucinations, and the Crosby coverage post. Read the 7 Nov NYT piece before citing it. So far only the Crosby blog post (9 Nov) has been read.

4. **The worlds (2,800 words, about 5.5 pages, about 700 each).** Use the worlds drafted in `docs/supervisor-feedback-workflow-plan-v0.1.md`:
   (World names come from the feedback plan. Where a name says "accountability", read it as who bears the loss; duty stays with the lawyer throughout.)
   - **A. Scaled work, firm accountability:** checking is cheap, and the firm bears the cost.
   - **B. Delegated work, distributed accountability:** checking is cheap, and vendors and insurers share the cost.
   - **C. Expert review stays the bottleneck:** checking is expensive, and the firm bears the cost.
   - **D. Risk transfer without cheap verification:** checking is expensive, but insurers price the risk anyway. (Open decision.)

   Each world gets the same parts, in your voice: who does the work, who checks it, who pays when it fails, what happens to entry hiring, 2 or 3 signposts for 2030 (each with what to measure and a starting baseline, or the gap named), and one condition that would defeat it. Add up to about 150 words of attributed persona quotes per world, from objections and best cases you chose.

5. **The mechanism: junior formation and future checking capacity (1,500 words, about 3 pages).** The argument here is that verification cost is not fixed. It depends on how many lawyers can check work competently in 2032 to 2035, and those lawyers are today's entry hires. Trace what each world does to entry classes, and how that feeds back into its own verification cost. World C can hollow itself out if firms cut juniors while still relying on expert review. World A can drift toward C if cheap checking needs senior judgment that no one is training. Use these points from the hiring hearings' editorial reviews. Cite the underlying sources, not the hearings, and check each one yourself:
   - Net time savings have to be counted after review and rework, or verification gets subtracted twice (Q5).
   - Protected "verification exercises" can use up supervisor time without building judgment on live matters (Q3).
   - Lateral hires do not create lawyers. A 2029 entrant reaches 3 to 5 years' experience only around 2032 to 2034 (Q4).
   - Entry classes can shrink with no AI savings at all, from weaker demand or earlier overhiring (Q1). This leads into section 6.

   Sources: NALP (Jan and May 2026) and Thomson Reuters LFFI Q3 2026. Read the originals. The repo has only partial reads and paraphrases.

6. **Testing the thesis: rival explanations (1,000 words, about 2 pages).** For each rival, give one concrete case where it, rather than your two axes, would explain a difference in AI adoption, then say what your axes still add, or concede that they add nothing.
   - **Capability:** better models make checking cheaper, so verification cost is partly a capability outcome. Say so, and show why the institutional cost of checking still varies at a given capability.
   - **Cost and demand:** the Q1 point and the Thomson Reuters expense data. Hiring and adoption can move for reasons unrelated to AI.
   - **Regulation:** ABA Opinion 512 and state rules on supervision and unauthorized practice. Could these fix the outcome on their own?
   - **Inertia:** billable-hour incentives and partnership structures. Could firms stay put even when checking is cheap and the cost is shared?

   End with a plain verdict on where the thesis holds and where it is weaker.

7. **What the stress test showed (700 words, about 1.5 pages).** Organize by type of objection, not by persona: causal mechanism, who bears the harm, junior formation, and who can contest a decision. For each, give the sharpest objection you found, which world it hits, and whether it changed your description of that world. Use no counts, ticks or tallies, and no phrases like "most perspectives" or "X of nine".

8. **Your judgment and what to watch (700 words, about 1.5 pages).** Say which world you find most plausible by 2030 and why, in plain words and without numbers. List 4 to 6 signposts, with what would change your mind.

**References (about 1 to 2 pages).**

**Appendix (outside the page count if allowed):** the AI-use and verification log. List each source and whether you read it, every persona quote you kept, revised or dropped, and the stress-test prompt.

**Rescaling rule:** if the page format gives more or fewer words, change sections 4 and 5 first, then section 3. Keep section 6 at no less than 800 words, because it is where the thesis is tested.

## What to reuse

- The hypothesis and scope from `docs/project-brief.md`.
- The axes, the four worlds and the coherence-check instruction from `docs/supervisor-feedback-workflow-plan-v0.1.md`.
- The persona cards, from `personas/nine-composites/*/card-v0.1.md`.
- The qualifications in the hiring editorial reviews: `process/setup-2026-11-25-hiring-cycle/q1-q5-editorial-review.md` and `findings.md`.
- The verified source list in `sources/legal-evidence-v0.1.md` and the hiring folder's `sources.json`.
- The literature material in `writing/planning-document-2026-10-15-v0.2.md`.

## What to drop

- Every vote count, runoff and winner. The hiring findings still record "Truth Defenders' answer selected 6-3". Before you submit, search the draft for digits next to persona names.
- Eight to twelve worlds, writer personas, the controlled exchange, the single-writer baseline and the jury design.
- Any description of the software, GitBook, Notion or the receipt pipeline. One sentence in the method section covers it.
- The Goldman, Pew and other unverified figures from the Roberts matrix.
- Any coauthor framing.
- The scope of the brief beyond corporate work (access to justice, courts). Mention it once, in section 1, as outside the paper.

## Do not build anything new

Skip the 18-stage harness in the feedback plan. Run the stress test as nine plain chats, following [persona-outline.md](persona-outline-2026-12-07-v2.1.md).

## Order of work (assuming 18 Dec)

1. **Today (about 1 hour):** check the deadline and page format on Canvas. Decide World D (axis 2 is settled). Email Anthea and David for their verification paper, but write sections 2 and 3 so they do not depend on it arriving.
2. **8 and 9 Dec (about 6 hours):** read and verify the core sources yourself: NYT/Crosby, ABA 512, Dahl et al., NALP and Thomson Reuters. Add sources for section 6: regulation, inertia and a scenario-method reference. Start the verification log as you go.
3. **10 Dec (about 4 hours):** write the frozen world descriptions and the evidence sheet for the persona packet.
4. **11 Dec (about 4 hours):** run the nine chats (about 1.5 hours), then read them and mark quotes (about 2.5 hours).
5. **12 and 13 Dec (about 8 hours):** write sections 3, 4 and 5.
6. **14 and 15 Dec (about 7 hours):** write sections 6, 7, 8, then 2, then 1.
7. **16 and 17 Dec (about 5 hours):** do a full read-through by hand. Remove every bracket, placeholder and AI-sounding phrase, which the supervisors flagged. Read the draft aloud once. Check the page count and formatting.
8. **18 Dec:** submit.

Total: about 35 hours over 11 days. If time runs short, cut the second persona round first (see the outline), then trim section 7 to 400 words.
