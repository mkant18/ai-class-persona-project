# Who Checks, Who Pays: an outline the personas fill in

Version 2.2, revised 8 Dec 2026, replacing version 2.1 (`persona-outline-2026-12-07-v2.1.md`). This builds on [what-to-submit v2.2](what-to-submit-2026-12-08-v2.2.md). Michael approved these changes on 8 Dec. No other repo files were changed.

## What changed in version 2.2

- **Three worlds, not four.** World D is folded into World C.
- **Round 2 is cut.** Asking each persona which objection "most affects" it gives nine picks from the same pool, and that is a tally whether or not anyone counts it.
- **A new closing question asks what the worlds leave out.** This lets the personas challenge the axes themselves, which is the input section 6 needs.
- **The order of the worlds rotates** across the nine chats. The prompt text stays identical.
- **Each world gets four headings, not seven.** Missing actors and juniors move to closing questions, and the cap rises to about 1,500 words.
- **Answers about juniors cannot count as support for section 5,** because the prompt itself raises juniors. They can be used only as objections.
- **The evidence sheet must include something for each rival explanation,** so the personas can reach the rivals on their own.
- **The appendix log is ordered by type of objection, not by persona,** so no one can rebuild a tally from it.

The version 2.1 changes still apply: no assigned critics, no per-persona grid, a "nothing countable" rule, one identical prompt, clean contexts, a quote rule written before reading, and persona text at about 10% of the paper.

## The rule this design follows

You write the frame and the judgment. The personas write reactions in one blind round. They never see each other's answers. They never vote, rank or compare the worlds, or give probabilities, and no persona is told what to attack or defend. You choose every quote under a rule you write down before reading, and you log every choice. This follows the supervisors' suggestion: "use them to stress-test and give their personal reactions to each world and keep the judgment about likelihood for yourself."

## Nothing countable

Personas don't vote, and the paper must not let a reader rebuild a vote from what it prints.

- No counts of personas ("seven of nine", "a majority", "most perspectives", "only two defended B").
- No per-persona tables, ticks, crosses, colours or scores.
- No sentence that sets the number of objections against a world as evidence about that world.
- Quote each perspective by name, for what its objection says, never for how many made it.
- In the appendix, order the quote log by type of objection, and state that it records selection, not frequency.

## Paper sections and who fills each one

| # | Section | Words | Who writes it | Persona input used |
|---|---|---|---|---|
| 1 | Introduction and thesis | 800 | You | None |
| 2 | Method, authorship and AI use | 700 | You | You describe this protocol |
| 3 | Two uncertainties, one fixed duty, and how they combine | 1,400 | You | None. Your sources only |
| 4 | The three worlds | 2,100 | You write each world in full (about 550 words). Add up to about 150 words of chosen persona quotes per world | Per-world answers |
| 5 | Mechanism: junior formation | 1,800 | You | Persona answers about juniors as objections only, never as support |
| 6 | Testing the thesis | 1,400 | You | Optionally, "what these worlds leave out" answers that name a force the axes miss |
| 7 | What the stress test showed | 700 | You, organized by type of objection | Objections that cut across worlds or attack the frame |
| 8 | Your judgment and signposts | 700 | You | None directly. Signposts come from section 6 |
| App. | AI-use and verification log | outside the page count | You | Every quote kept, revised or dropped, by type of objection |

Persona-written text comes to about 450 words in section 4 and at most about 400 in section 7. That is roughly 9% of about 9,600 words, and all of it is marked as perspective, not evidence.

## How you pick quotes (write this rule down before reading any memo)

For each world, quote at most one best case and one or two objections. Choose by this rule, and state it in section 2:

1. **Specificity:** it names a mechanism, an actor or a measurable signpost, not a general worry.
2. **Grounding:** it rests on the evidence sheet or the persona's card, or it says plainly "not established".
3. **New information:** it raises something your own world description doesn't already cover.

Spread doesn't matter. Don't choose quotes so that every persona appears, or so that each world gets equal criticism. Log every quote you considered and why you kept or dropped it.

## What each persona receives

Every persona gets the same packet, apart from its own card and the order of the worlds. Write the packet yourself before any persona sees it, and don't change it afterwards.

1. **Its own card**, `personas/nine-composites/<name>/card-v0.1.md`.
2. **The three world descriptions**, about 250 words each. Use the same neutral template, with no hint of likelihood. Each covers who does the work, who checks it, where the loss lands, and the signposts. State once, above the worlds, that the lawyer's professional duty stays with licensed lawyers in all of them.
3. **A short evidence sheet**, about 450 words, listing only sources you have read yourself: ABA Opinion 512, Dahl et al. 2024, the Crosby post (and the NYT piece once you have read it), NALP 2026 and Thomson Reuters LFFI Q3 2026. Include at least one source for each rival explanation. Thomson Reuters already covers cost and demand; add one on regulation and one on inertia. Give each source one line on what it shows and one line on what it does not show.

### World order rotation

The prompt text is identical for all nine. Only the order in which the worlds appear in the packet rotates:

| Order | Personas |
|---|---|
| A, B, C | Builders, Displaced, Disruptors |
| B, C, A | Environmental Critics, Geopolitical Hawks, Humanists |
| C, A, B | Power Critics, Safety Community, Truth Defenders |

The grouping is alphabetical, so you did not choose who sees which order. Record it in the appendix and mention it in section 2.

## What each persona returns (one memo of up to about 1,500 words)

**For each world, four headings.** You may write "Not applicable from my lens" under any of them:

1. **Best case from my lens:** what this world gets right.
2. **Harms and who bears them.**
3. **Strongest causal objection:** why this world might not arrive, or might not work as described.
4. **One signpost to watch by 2030, and what would change my view.**

**Then, once for the whole memo:**

5. **Missing actors and juniors:** who these worlds forget, and what happens to entry hiring and training, where your card bears on it.
6. **What these worlds leave out:** a force or actor that could decide the outcome and that neither condition captures.
7. **Methods:** sources used, assumptions made, and confirmation that you saw no other perspective's output.

Not allowed: likelihood words or numbers, rankings, votes, choosing a winner, comparing worlds against each other, inventing sources, and claiming to speak for real people.

## What stays yours alone

- The thesis, the axes and the wording of the worlds, all written before any persona sees them.
- The quote rule, written before you read any memo, and every quote chosen and edited under it, logged in the appendix.
- Checking every factual claim a persona makes against your evidence sheet. Anything that can't be checked comes out.
- The likelihood judgment in section 8, in plain words and without numbers.
- Choosing the 4 to 6 signposts the paper commits to.

## How to run it cheaply

1. **Use a clean context for every chat:** a new chat with memory turned off, and no project files, custom instructions or earlier conversation attached. Otherwise blindness fails without anyone noticing.
2. **Use the same model and settings for all nine,** and record them in the appendix.
3. **Paste in the frozen packet** in that persona's world order, followed by the prompt below. Save each output untouched to `writing/stress-test/round1/<persona>.md` before you edit anything.
4. **You don't need the existing harness.** Its stages still expect ballots and winning briefs.

**Disclosure for section 2:** all nine runs use the same model, the same evidence and one shared card frame. The persona README says "Shared sources are not independent corroboration." The memos are designed lenses for finding objections. They are not independent opinions, and agreement among them is not evidence.

Prompt template (identical for all nine, apart from the persona name):

```
You are the {PERSONA NAME} composite perspective described in the attached card. You are not a forecaster and you do not represent real people. Below are three possible worlds for U.S. corporate legal work in 2030 to 2035, and an evidence sheet. In every world the professional duty stays with licensed lawyers; the worlds differ in how costly checking is and where the financial loss lands when work fails. React to every world from your card's commitments. For each world, use these headings: Best case from my lens; Harms and who bears them; Strongest causal objection; One signpost to watch by 2030, and what would change my view. Then, once for the whole memo: Missing actors and juniors (who these worlds forget, and what happens to entry hiring and training, where your card bears on it); What these worlds leave out (a force or actor that could decide the outcome that neither condition captures). Under any heading where your card gives you nothing real to say, write "Not applicable from my lens" rather than inventing a view. Use only the evidence sheet and your card, and write "not established" where evidence is missing. Do not rank or compare the worlds, vote, estimate likelihood, or use probability words. Up to about 1,500 words. End with Methods: sources used, assumptions, and confirmation that you saw no other perspective's output.
```

## Order of work

1. Write the world descriptions, the evidence sheet and the quote rule. This is the critical step, because everything after it depends on them. About 4 hours.
2. Run the nine clean chats, using the rotated orders. About 1.5 hours.
3. Read all nine and mark quotes under the rule, logging every choice. About 2.5 hours.
4. Write your own sections, drawing on the memos.
