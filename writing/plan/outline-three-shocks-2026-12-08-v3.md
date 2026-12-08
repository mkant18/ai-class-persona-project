# Outline v3 (draft): three shocks drive the scenarios

Draft of 8 Dec 2026 for Michael to edit. This replaces the section list in persona outline v2.2 and plan v2.2 only if you approve it. Nothing is committed to the repo. Items marked **unverified** have not been checked against a source or tested.

Working title: **Who Checks, Who Pays: Three Shocks to U.S. Legal Work, 2030 to 2035**

## What carries over from v2.2, and what changes

Kept: two axes (how costly checking is; whether the loss stays with the parties or moves to new third parties), professional duty fixed with licensed lawyers, no voting, no persona counts, quote rule written before reading, thesis "at any given level of capability" plus a falsifier, 18 to 22 pages.

Changed:
- The three worlds are no longer the section spine. They become the map the shocks move firms across (World A scaled work, World B delegated work, World C expert bottleneck).
- The persona round now asks for **argued pieces, one per shock**, not reactions per world. Personas argue conditionally ("if this happens by 2030, here is what follows and why"). They never say whether a shock will happen, so the likelihood judgment stays yours.
- You edit over the top with flagged edits and judge the most compelling argument per branch.
- Every persona run must go through the Academic Research Skills repo (Section 3 below).
- Rivals and junior formation are no longer their own sections. Each shock section carries a short rival-explanation block and a juniors block, and the conclusion pulls them together.

## Paper structure (about 9,500 words, about 19 pages at 500 words a page)

| # | Section | Words | Who writes it |
|---|---|---|---|
| 1 | Introduction and thesis | 700 | You |
| 2 | Background and method | 1,600 | You |
| 3 | Shock 1: Intelligence gets repriced | 2,100 | You, with persona arguments quoted |
| 4 | Shock 2: The money and the buyers move | 2,100 | You, with persona arguments quoted |
| 5 | Shock 3: The rule-makers move | 2,100 | You, with persona arguments quoted |
| 6 | Conclusion: judgment, signposts, limits | 900 | You |
| App. | AI-use, skill-run and verification log | outside page count | You |

### 1. Introduction and thesis (700)
- The question: how AI changes who checks legal work and who pays when it fails, to 2035 with a 2030 checkpoint.
- Thesis, at any given level of capability: where checking costs more than doing, expert review stays the bottleneck; where checking is cheap, the loss moves to whoever can price and hold it. State the falsifier here.
- Why shocks: capability alone does not settle the outcome, so the paper tests which outside forces would move legal work across the map.
- Roadmap. No persona material.

### 2. Background and method (1,600)
1. **The map (500).** The two axes, the fixed duty and the three worlds, each in a short paragraph. Sources you have read: ABA Opinion 512, Dahl et al. 2024, NALP 2026, Thomson Reuters LFFI Q3 2026, the Crosby post.
2. **Why these three shocks (250).** Shock 1 drives axis 1, shock 2 drives axis 2, shock 3 tests the fixed duty. State that they were chosen to differ in mechanism, and that no probabilities are attached.
3. **Persona protocol (500).** Nine composite perspectives, one blind round, rotated shock order, identical prompt, no persona sees another's output, conditional arguments only. Memos are lenses for finding objections, not independent opinions, and agreement is not evidence. Name the model and settings.
4. **Research skill and verification (200).** Each persona run used the Academic Research Skills repo, pinned to a commit, with a pass or fail gate on every run (Section 3 below). Disclose the failed runs.
5. **Your editing and judging rule (150).** Flagged edits, the four criteria for "most compelling", the quote rule, the nothing-countable rule.

### 3. Shock 1: Intelligence gets repriced (2,100)
Drives axis 1, the cost of checking.

**Branches (each persona argues the two that fit its card best and names the one it skipped):**
- **1a. Tokens get severely dearer.** Frontier model prices rise sharply (end of subsidised pricing, compute or energy limits, export controls).
- **1b. Tiny specialist models become trusted.** Narrow decision models such as Jev, a TypesafeAI decision model launched September 2026 per [Thoughtworks](https://www.thoughtworks.com/insights/blog/generative-ai/jev-decision-models-what-need-know-why), act as cheap confidence gates. Size and accuracy figures are not in that source.
- **1c. Generation gets nearly free while checking stays costly.** Filing, demand-letter and discovery volume explodes on both sides, so a lawyer's real task becomes checking the other side's machine-made work.

**Sub-questions:**
1. 1a: Which tasks stay worth doing with AI at the higher price, and which go back to people? Does checking become dearer than doing?
2. 1a: Do large firms absorb the cost while small firms and individuals are priced out? Do firms move to cheaper local models, and who bears the risk then?
3. 1b: What does "trusted" mean in legal work: audited accuracy, insurer acceptance, court acceptance or habit? Which decisions get handed to a decision model, and which never should?
4. 1b: If a cheap gate passes an error from a frontier model, who is responsible?
5. 1c: Who funds the checking when most of the volume is adversarial? Do courts and agencies adopt automated triage?
6. All branches: effect on junior hiring and training; one signpost by 2030.

**Section layout:** mechanism and how it comes to pass (you, 400); first-order effect on the axes (300); persona arguments (about 450, chosen by the quote rule, attributed by name, never counted); your edits and the most compelling argument with reasons (500); rival explanations: inertia, regulation, demand (250); juniors (200); signposts (150).

### 4. Shock 2: The money and the buyers move (2,100)
Drives axis 2, who bears the loss.

**Branches:**
- **2a. A shared vendor failure reprices risk.** Many firms run the same few vendor models. A silent update or shared flaw causes the same error across many matters at once. Insurers exclude AI losses, or start setting verification standards by pricing them.
- **2b. Clients bypass the billable hour.** Corporate legal departments refuse hourly billing for AI-assisted work, run the work in-house and buy only a lawyer's sign-off, so the loss lands on the client.

**Sub-questions:**
1. 2a: After one correlated failure, who stops using AI first, and who is forced to? Do vendors take the loss, insurers, or firms?
2. 2a: Does an insurer become the real regulator, and is its standard better or worse than a bar rule?
3. 2b: What does outside counsel sell when the client does the work? Does the lawyer's sign-off become rubber-stamping?
4. 2b: Does this break the inertia rival (billable hours protect the bottleneck), or confirm it for smaller clients?
5. Both: where does the loss fall on small clients with no in-house team? Effect on juniors; one signpost by 2030 (for example AI exclusions in malpractice policies, or large clients announcing fixed-fee-only panels).

Same section layout as Section 3.

### 5. Shock 3: The rule-makers move (2,100)
Tests the fixed duty. This is the frame's own stress test, and the section where the thesis is most likely to meet its falsifier.

**Branches:**
- **3a. Courts require certified verification** of AI-assisted filings (a Rule 11 for AI). Creates a certification industry.
- **3b. A privilege ruling.** Courts hold that using a third-party AI waives privilege or work product protection (status unverified), pushing sensitive work onto private or local models.
- **3c. AI-native firms are allowed.** Crosby, a Sequoia-backed AI law firm launched June 2025 ([TechCrunch](https://techcrunch.com/2025/06/17/sequoia-backed-crosby-launches-a-new-kind-of-ai-powered-law-firm)), already operates with lawyers under current rules. The shock is a further rule change, such as non-lawyer ownership (a Model Rule 5.4 change) or a state sandbox. State precedents (Arizona, Utah) are from memory and **unverified**.

**Sub-questions:**
1. 3a: Who becomes the certified checker, and does certification create a new third party that bears loss?
2. 3b: Does a privilege rule split the market into private-model firms and everyone else?
3. 3c: What exact rule change creates the AI-native tier, in how many states? Who bears the loss there: firm capital, a warranty, an insurer or the client?
4. 3c: Does the traditional tier become a premium human-judgment product, or shrink?
5. All: if duty were no longer fixed with licensed lawyers, what would change? (Ask this once per memo, as a stress question, not as the prompt's assumption.)
6. Effect on juniors; one signpost by 2030 (a rule amendment naming a verification duty, a reported privilege decision, or a state adopting the AI-native change).

Same section layout as Section 3.

### 6. Conclusion (900)
- Your judgment per shock, in plain words with no numbers: which argument you found most compelling and why, under criteria written before reading (specific causal chain with named actors; sources that survive your check; a falsifiable signpost; something your own text does not already say).
- Where the evidence cuts against your thesis, and what that means for the falsifier.
- 4 to 6 signposts the paper commits to.
- Limits: composite lenses on one model, unverified citations removed, shocks chosen by you, mapping to worlds is loose where branches point opposite ways.
- Junior formation, drawn together from the three shock sections.

### Appendix
AI-use and skill-run log: model and settings, repo commit, every run with gate pass or fail, every citation checked and result, every quote kept or dropped (ordered by type of objection, stating it records selection, not frequency), shock order rotation, your flagged edits.

## 3. Persona memo and prompt

Each persona returns one memo of about 1,500 words: three argued pieces of about 450 words (two branches each), plus a short methods block.

Prompt (identical for all nine apart from the name and shock order; draft):

```
You are the {PERSONA NAME} composite perspective described in the attached card. You do not represent real people. Below are three shocks that could hit U.S. corporate legal work by 2030, each with branches, plus a map of three worlds. Assume each shock happens. Do not say whether it will. In every case except the stress question the professional duty stays with licensed lawyers.

First load and follow the deep-research skill in quick mode. Do not write any argument before the skill has run.

For each shock, choose the two branches that your card bears on most and name the branch you skipped. For each chosen branch write about 200 words: (1) who does the work, who checks it, and where the loss lands; (2) why, as a step by step causal chain naming actors and incentives; (3) where the map's predicted direction is wrong, if it is; (4) effect on junior hiring and training; (5) one signpost to watch by 2030, and what would show you were wrong.

Cite every outside source with a link and write "not established" where evidence is missing. Do not invent sources or figures. Do not estimate likelihood, use probability words, rank the shocks or worlds, or say which world is closest to your card.

Stress question, once: if the duty did not stay with licensed lawyers, what would change?

End with Methods: skill steps run, sources used with links, assumptions, and confirmation that you saw no other perspective's output. Under about 1,500 words.
```

This fixes the run-001 problems (comparing worlds, likelihood words, stretched evidence, length, missing Methods).

## Making the research skill mandatory, including on local Qwen

**Source and pin.** Repo: [imbad0202/academic-research-skills](https://github.com/imbad0202/academic-research-skills). I cloned it on 8 Dec 2026 at commit `140a4d6`. It has five skills and 35 modes. Use `deep-research`, `quick` mode (research question, bibliography, verification, report; 500 to 1,500 words). The repo's license is CC BY-NC 4.0, so credit the author in your disclosure. The skill copies synced into my own session are a different version, so the persona runs must use the pinned clone, not those.

**What the skill does and needs.** It checks citations against Semantic Scholar, OpenAlex, Crossref and arXiv through documented protocols and scripts, so it needs outbound internet and shell access on the PC. Only reference titles, DOIs and author names leave the machine, not client material. This corrects my earlier note that it needs Claude Code's built-in web search: the repo's own resolvers cover most of it. Whether Qwen can follow them is **untested**.

**Why a prompt alone cannot make it mandatory.** A local model can ignore a skill. So the rule is enforced by the harness and a gate, not by trust:
1. **Install per persona in a clean config.** Each persona runs in its own empty working folder and its own Claude Code config folder, with the pinned repo installed as a plugin if possible (the plugin channel runs the repo's hooks, including a SessionStart announce and a write-scope guard; a plain skills copy runs none of them, per the repo's CONTROL_AVAILABILITY page). The plugin install flag for a local folder is **unverified**.
2. **Run headless with a full log.** Use Claude Code's print mode with streamed JSON output, pointed at Ollama (`ANTHROPIC_BASE_URL=http://localhost:11434`, `ANTHROPIC_AUTH_TOKEN=ollama`, per the [Ollama docs](https://docs.ollama.com/integrations/claude-code)) with the Qwen model, and tools restricted to skill, read, write and shell.
3. **Gate every run after it finishes.** A small script on the PC rejects the memo unless the log shows (a) a skill invocation of `deep-research` before any final text, (b) at least one successful call to each of the resolvers the skill names, and (c) the memo contains a citation table where every link is marked verified or unverified. A rejected run is logged as failed and rerun; failed runs go in the appendix.
4. **You still check every kept quote and citation.** A passed gate shows the skill ran, not that the content is right.

**Known risks, all untested:**
- Claude Code's skill tool and subagent spawning may not work when the model behind it is Qwen. The quick mode needs a few subagents.
- An abliterated iq4 quant may call tools unreliably.
- If skill invocation fails but the protocol can be pasted in, I'd do that as a fallback, but then the paper must say the persona "followed the skill's protocol" and not that it "invoked the skill". That is a disclosure decision for you.
- Claude Code's background and small-model calls may need to be redirected to Qwen too (exact setting **unverified**).

## Test run (needs your explicit approval for PC work)

1. Start Ollama on the PC, install or check Claude Code and the pinned repo in a scratch folder (not the repo).
2. One persona (Builders), shock 1 only, branch 1b, quick mode.
3. Read the log against the gate. Did the skill load before any text? Did resolvers return real hits? Did Qwen obey the no-likelihood and length rules?
4. If it passes, run all nine on all three shocks, marked exploratory until you freeze the packet. If it fails, report exactly where, before changing anything.

## One flagged decision

I folded the rivals section and the junior-formation section into each shock section and the conclusion, to stay near 19 pages. Say the word and I'll restore them as separate sections (the page count would go up by about two).
