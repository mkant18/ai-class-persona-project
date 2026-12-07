# Who Checks, Who Pays: an outline the personas fill in

Version 2.1, revised 7 Dec 2026. This builds on [what-to-submit.md](what-to-submit-2026-12-07-v2.1.md) version 2.1. No other repo files were changed.

**Changed in 2.1:** axis 2 is settled as "who bears the financial loss", with professional duty held fixed with licensed lawyers in every world. World descriptions and the evidence sheet must say so. Only World D is still open.

## What changed in version 2

- **Lead-critic and steelman assignments are removed.** Telling a persona to attack a particular world produced criticism because the prompt asked for it, not because the card led there. All nine now get one identical prompt.
- **The 9 by 4 persona grid is removed.** One line per persona per world invited readers to count objections, which works like a vote. Section 7 is now organized by type of objection.
- **There is a "nothing countable" rule** for the paper's text. See below.
- **Every memo field is optional.** No card mentions juniors, liability, insurance or verification cost, so a required field would invite invented content.
- **Persona-written text is capped at about 10% of the paper** (about 150 words per world, plus section 7), down from about 24%.
- **Clean chat contexts and a non-independence disclosure** are now required.
- **Round 2 no longer asks which objection is "strongest"**, and it is optional.
- **The packet's world descriptions wait for the one remaining open decision** in what-to-submit.md: whether World D stays.
- **The "six of nine personas oppose World B" claim is dropped.** The cards support four or five, and none of them ranks intensity.

## The rule this design follows

You write the frame and the judgment. The personas write reactions. They never see each other's first-round answers. They never vote, rank the worlds or give probabilities, and no persona is told what to attack or defend. You choose every quote, by the rule below, and log every choice. This follows the supervisors' suggestion: "use them to stress-test and give their personal reactions to each world and keep the judgment about likelihood for yourself."

## Nothing countable

Personas don't vote, and the paper must not let a reader rebuild a vote from what it prints.

- No counts of personas ("seven of nine", "a majority", "most perspectives", "only two defended B").
- No per-persona tables, ticks, crosses, colours or scores.
- No sentence that sets the number of objections against a world as evidence about that world.
- Quote perspectives by name, for what the objection says, never for how many made it.

## Paper sections and who fills each one

| # | Section | Words | Who writes it | Persona input used |
|---|---|---|---|---|
| 1 | Introduction and thesis | 800 | You | None |
| 2 | Method, authorship and AI use | 700 | You | You describe this protocol |
| 3 | Two uncertainties, one fixed duty, and whether they combine | 1,400 | You | None. Your sources only |
| 4 | The worlds | 2,800 | You write each world in full (about 550 words). You add up to about 150 words of chosen persona quotes per world | Round 1 memos |
| 5 | Mechanism: junior formation and future checking capacity | 1,500 | You | Any Juniors fields you find useful, plus the hearings' editorial notes (checked against sources) |
| 6 | Testing the thesis: rival explanations | 1,000 | You | None. Your sources only |
| 7 | What the stress test showed | 700 | You, organized by type of objection | Quotes from Round 1, and from Round 2 if you run it |
| 8 | Your judgment and signposts | 700 | You | Persona signposts are candidates only. You choose them and the likelihood judgment is yours alone |
| App. | AI-use and verification log | outside the page count | You | Every persona quote kept, revised or dropped, plus the prompt |

Persona-written text comes to about 600 words in section 4 and at most about 400 in section 7, roughly 10% of about 9,600 words. All of it is marked as perspective, not evidence.

## How you pick quotes (write this rule down before reading any memo)

For each world, quote at most one best case and one or two objections. Choose by this rule, stated in section 2:

1. **Specificity:** it names a mechanism, an actor or a measurable signpost, not a general worry.
2. **Grounding:** it rests on the evidence sheet or the persona's card, or it says plainly that it is "not established".
3. **New information:** it raises something your own world description doesn't already cover.

Spread doesn't matter. Don't choose quotes so that every persona appears, or so that each world gets equal criticism. Log every quote you considered and why you kept or dropped it.

## What each persona receives (Round 1)

Every persona gets the same packet, apart from its own card. Write the packet yourself before any persona sees it, and don't change it afterwards.

1. **Its own card**, `personas/nine-composites/<name>/card-v0.1.md`.
2. **The world descriptions**, about 250 words each: three or four, depending on the World D decision. Write them in the same neutral template and order, with no hint of likelihood. Each covers who does the work, who checks it, who pays when it fails, and the signposts. State once, above the worlds, that the lawyer's professional duty stays with licensed lawyers in all of them, so personas don't treat duty as moving.
3. **A short evidence sheet**, about 400 words. Include only sources you have read yourself: ABA Opinion 512, Dahl et al. 2024, the Crosby post (and the NYT piece once read), NALP 2026, and Thomson Reuters LFFI Q3 2026. Give each source one line on what it shows and one line on what it does not show.

There is no assignment line. Every persona gets the same instructions.

## What each persona returns (Round 1, one memo of up to about 1,200 words)

For each world, answer the following headings. You may write "Not applicable from my lens" under any of them:

- **Best case from my lens:** what this world gets right.
- **Harms and who bears them.**
- **Missing actors:** who this world forgets.
- **Strongest causal objection:** why this world might not arrive, or might not work as described.
- **Juniors:** what happens to entry hiring and training.
- **One signpost to watch by 2030**, with what you would measure.
- **What would change my view.**

Spend words where your card has something to say. Close with **Methods**: the sources used, the assumptions made, and confirmation that no peer output was seen.

Not allowed: likelihood words or numbers, rankings, votes, choosing a winner, comparing worlds against each other, inventing sources, and claiming to speak for real people.

## Round 2 (optional, one reply of about 300 words each)

Each persona sees all nine Round 1 memos and answers one question: "Which objection from another perspective most affects your own analysis, and does it change your view? Explain why or why not." No consensus is needed, and nobody counts the replies. Use Round 2 only for quotes in section 7. Skip it if time runs short, since the paper stands on Round 1 alone.

## What stays yours alone

- The thesis, the axes and the wording of the worlds, written before any persona sees them.
- The quote-selection rule, written before you read any memo, and every quote chosen and edited under it, logged in the appendix.
- Checking every factual claim a persona makes against your evidence sheet. Anything that can't be checked comes out.
- The likelihood judgment in section 8, in plain words and without numbers.
- Choosing the 4 to 6 signposts the paper commits to.

## How to run it cheaply

1. **Use a clean context for every chat.** Open a new chat with memory turned off and no project files, custom instructions or earlier conversation attached. Otherwise blindness fails without anyone noticing.
2. **Use the same model and settings for all nine,** and record them in the appendix.
3. Paste the frozen packet and the prompt below. Save each output untouched to `writing/stress-test/round1/<persona>.md` before you edit anything.
4. The existing harness isn't needed. Its stages still expect ballots and winning briefs.

**Disclosure for section 2:** all nine runs use the same model, the same evidence and one shared card frame. The persona README itself says "Shared sources are not independent corroboration." The memos are designed lenses for finding objections. They are not independent opinions, and agreement among them is not evidence.

Prompt template (identical for all nine, apart from the persona name):

```
You are the {PERSONA NAME} composite perspective described in the attached card. You are not a forecaster and you do not represent real people. Below are possible worlds for U.S. corporate legal work in 2030 to 2035, and an evidence sheet. In every world the professional duty stays with licensed lawyers; the worlds differ in how costly checking is and who bears the financial loss when work fails. React to every world from your card's commitments. For each world, use these headings: Best case from my lens; Harms and who bears them; Missing actors; Strongest causal objection; Juniors (what happens to entry hiring and training); One signpost to watch by 2030 and what to measure; What would change my view. Under any heading where your card gives you nothing real to say, write "Not applicable from my lens" rather than inventing a view. Use only the evidence sheet and your card, and write "not established" where evidence is missing. Do not rank or compare the worlds, vote, estimate likelihood, or use probability words. Up to about 1,200 words. End with Methods: sources used, assumptions, and confirmation that you saw no other perspective's output.
```

## Order of work

1. Settle the remaining open decision in what-to-submit.md (World D).
2. Write the world descriptions, the evidence sheet and the quote-selection rule. This is the critical step, since everything after it depends on them. About 4 hours.
3. Run the nine clean chats for Round 1. About 1.5 hours.
4. Read all nine and mark quotes under the rule, logging every choice. About 2.5 hours.
5. Optionally, run Round 2. About 1 hour.
6. Write your own sections, drawing on the memos.
