# Advisor brief: Scenario 1 primer rewrite (v0.9 -> v0.10)

Advisor: Opus. Writer edits; advisor does not. Grounding: v0.9 body, outline v3, plan v0.5, persona outline v2.2, unified-beliefs sheets, style-economist-notes.md. ARS route run from repo root: `python3 -m scripts.ars_portable check` passed (pin 140a4d60ec04, clean); protocol bundle sha256 9fee21cf...203f. (`python` is not on PATH here; use `python3`.)

## 0. Ground rules
- Write a NEW file: `writing/deliverable/scenario-1-draft-2026-12-10-v0.10.md` (Michael may prefer v1.0; ask). v0.1-v0.9 untouched.
- Change only: the Primer (rewritten) and the body edits listed in section 2. Notes, Citations, Methods, commentary placeholder: byte-for-byte.
- Footnote markers keep their order of first appearance: [^1] (Jev sentence) before [^2] (Dahl sentence) before [^3]-[^8] (recheck sentence). So the branches paragraph must come before the evidence paragraph. No new markers, no reused markers.
- After writing: diff against v0.9 (only the listed lines may change) and run `python3 -m scripts.ars_portable check-memo --memo <v0.10> --receipt process/setup-2026-12-10-scenario-1-sources-verification/receipt.json`.

## 1. Shorthand inventory (body = outside Notes/Citations/Methods)

| Term | Where | Plain replacement, grounded | Body change? |
|---|---|---|---|
| Shock 1 | Primer; Status ("cited for Shock 1") | "this scenario" / "Scenario 1" (outline v3: Shock 1 = this scenario) | Status: swap to "Scenario 1" |
| first axis / second axis / two-axis framework | Primer | The two questions in plain words: how costly it is to check AI-assisted work to a professional standard; whether the loss from an error stays with the parties or passes to others | No (primer only) |
| "the checking axis" | 1a para 3 | "first over what dearer tokens do to the cost of checking" | Yes |
| "the map" (9 body lines) | 1a, 1b, 1c, Cross-cutting | Keep the word. It carries persona objections to the frame (Humanists, Power Critics, Displaced, Environmental Critics) and cannot be paraphrased away without losing content. Primer adds ONE forward-reference sentence (see P2) so the word is not undefined. | No, except "map's two axes" -> "map's two questions" (1b para 2) |
| World A | 1a para 3 (glossed in place), 1c para 2 | 1a: "the premise that checking is cheap and the loss stays with the parties fails rather than degrades"; 1c: "breaks the cooperative verification that cheap checking assumes". Flag for Michael: he may want "World A" kept to match his Process section. | Yes (2 edits) |
| "the map's own signpost" | 1a para 3 | "so the measure one would watch, review time per matter falling, could record rationing as efficiency" (safety-community.md line 27) | Yes |
| 1a / 1b / 1c | Primer, headings, cross-cutting, footnotes | Keep: headings pair each label with its title. Primer introduces them once ("labeled 1a, 1b and 1c below"). | No |
| E1-E7 | Primer; 1a para 2 ("E2, which is verified"); 1a last para ("took E1 as grounding") | Name the source: "ABA Formal Opinion 512", "the Dahl study", "a Thoughtworks article on Jev". The E column in Citations keeps the mapping, which is the justification. | Yes (2 edits): "The Dahl study, which is verified, shows..."; "some positions took ABA Formal Opinion 512 as grounding, others downgraded it to an assumption of their own card" |
| Jev | Primer; footnote 1 | "narrow decision models such as Jev" stays; gloss the gate in-line as v0.9 does. Do not add TypesafeAI or the launch date to prose (footnote has them). | No |
| [SUPP] / [COVERAGE SUPPLEMENT] | Primer; 12 body tags | Tags stay (plan v0.5 requires them inline). Primer explains in one sentence: positions written afterward, at the project's request, for branches a persona skipped at first; marked [SUPP]. | No |
| "the supplement positions of" | 1b para 1 | Clear once primer defines; keep | No |
| belief cards (glossed in body) | 1a last para | Primer defines "card" in P2; body gloss can shrink to "cards". Optional; list it if done. | Optional |
| L1 | 1b, Environmental Critics | Drop "(L1)"; footnote 23 carries it | Yes |
| "frozen sheet" | 1b, Environmental Critics | "disclosed as outside the shared evidence sheet" (environmental-critics.md: "not on the evidence sheet") | Yes |
| "in the edited framing" | 1a para 4 | "in a later rewrite of their argument" (sheets: "edited prose rewrite") | Yes |
| signpost | Primer, 7 body uses | Already glossed in primer; keep gloss | No |
| persona-run receipts | Primer | "when the personas wrote" | No |
| "original run", "coordinator's request" | Primer | "first round", "at the project's request" | No |
| frontier model | Primer, 1b, cross-cutting | Primer gloss once: "the most capable general-purpose models" | No |
| tokens | Primer, 1a heading | Primer: "the price of using AI models, which is charged by the token" | No |
| stress question / "the duty" | Cross-cutting | Self-defined in body, but needs the fixed-duty assumption stated in the primer (outline v3 prompt: duty stays with licensed lawyers except in the stress question) | No |

## 2. New primer: five paragraphs, about 450-550 words (v0.9 is 368)

P1 (the claim, the two questions, why). Open on a plain claim, e.g. "When AI drafts legal work, two questions decide what happens next: who checks it, and who pays when an error gets through." Then why, in concrete terms already in the body: throughout the exercise the professional duty stays with licensed lawyers, so the cost of checking decides how far AI use pays; an error that slips past costs someone, either the parties (firm margin, malpractice cover, the client's bill) or people outside the matter (courts, the public). No thesis, no forecast, no "will".

P2 (the exercise). A panel of nine composite viewpoints, called personas: each is a written card of priorities, not a real person, and endorses nothing. Each wrote on its own, without seeing the others, assumed the scenario rather than judging its odds, and argued who does the work, who checks it and where the loss lands. Their agreement is not evidence; this is material for the author's judgment, not a finding. One sentence: the personas were also given a simple frame built on the two questions, which they and this document call "the map"; the Process section sets it out. (This is the only lean on the map, and it is required because the body uses the word.)

P3 (the scenario and its branches). "Intelligence gets repriced": the price of machine reasoning moves sharply. Three branches, each assumed, none tested for likelihood, labeled 1a, 1b and 1c below. Keep v0.9's branch sentences nearly verbatim, including the gate gloss and the E7 sentence, reworded to drop "E7": "The Thoughtworks article on Jev was read in the 10 December check: ...extrapolation.[^1]" Concrete per branch; do not pad.

P4 (the common questions). Keep v0.9 paragraph almost verbatim; it is already plain. Keep the signpost gloss.

P5 (evidence and gaps). Personas shared a short evidence sheet. Dahl et al. is verified, with its sentence and [^2] as in v0.9. When the personas wrote, ABA Formal Opinion 512 and four other items (a company's account of insuring its legal agents, two NALP hiring reports, a Thomson Reuters law-firm index) were unverified; the 10 December recheck located them [^3]...[^8]. Move in one clause from Status: "verified" means only that the work was found or its link answers; what it supports is a separate check. Then gaps: keep v0.9's naming of who skipped which branch (name, never count), "first round", "at the project's request", and the [SUPP] tag. If P5 runs past six sentences, split gaps into its own paragraph and fold P4 into P2 to stay at five.

Must survive from v0.9: three branches as worded; the six common questions plus signpost; E2 verified, E1/E3-E6 unverified then located; the skipped-branch list; coverage supplements and their tag; "no branch is tested for likelihood".

## 3. Slop risks, ranked
1. Thesis or forecast drift in P1 ("AI will shift loss to..."). Breaks D1 and AGENTS.md. (humanizer "have opinions" pushes this way; reject.)
2. Defining-paragraph-as-list: nine names, six questions, five sources in one paragraph (quiron #6 lists of three, #25 uniformity; kill-ai-slop #14 copywriting rhythm).
3. More "not X but Y / rather than" contrasts; the body already has four (quiron #1; unslop #9; stop-slop 2).
4. Inflated framing: "pivotal", "at stake", "reshape the profession" (humanizer 1; quiron #12; unslop 7).
5. Announcing the structure: "This document examines..." (quiron #32; stop-slop meta-joiners).
6. AI-lean words: remains, meaningful, comprehensive, significantly, quietly, deliberate, preserve (quiron word list).
7. Synonym cycling: branch/variant/scenario/shock (unslop 11). Use "scenario" and "branch" only.
8. Stacked hedges: "could potentially" (quiron #9; unslop 24). One hedge per claim.
9. Punchy one-line closers and pull-quotes (quiron #2; stop-slop 8).

Rules for the writer
- Do open each paragraph with its point; 3-6 sentences each.
- Do define each term in one clause where it first appears, then use it unchanged.
- Do keep persona names as proper nouns; name, never count ("all nine" for the panel size only).
- Do use "is/are/has"; no "serves as" (unslop 8; quiron #17).
- Don't add any fact, source, analogy or example not in v0.9 or the sheets.
- Don't use "we" or "I"; Michael is sole author and the primer is neutral.
- Don't bold or italicize for emphasis (kill-ai-slop #13).
- Don't use -ing tails ("..., ensuring that") (unslop 3; quiron #14).
- Don't end on a slogan; end P5 on the [SUPP] explanation.

Conflicts and rulings
- Dash bans (unslop 13, stop-slop 6, quiron #8) vs Economist's free dashes: the doc's headings use spaced em dashes; leave them. In the primer use at most one dash; prefer commas and full stops.
- Passive bans (stop-slop 3) vs quiron #11 and Economist: passive is allowed where the actor is the exercise ("each branch is assumed").
- Humanizer "add soul, use I, let mess in": rejected (neutral, sole-author research text).
- stop-slop "restructure Wh- openings", "use you": rejected; the common questions are content.
- stop-slop "kill all adverbs": apply loosely; keep "nearly free", "severely dearer" (they are branch titles).
- Unslop colon rule: allow one colon per paragraph, before an explanation.
- deslop is a code-diff scanner; nothing applies. kill-ai-slop is mostly visual; only copy rules 13-14 and its "respect authorship, small diffs" guardrail apply. Quiron's aimeter/audit scripts: do not run (untrusted third-party code).

## 4. For Michael only (not shorthand; do not fix without his word)
1. Footnote 4 ends with the literal word "undefined" (a generation bug). Recommend deleting it as a listed fix.
2. Status header and title ("for Michael's spot-check", receipts, "v0.1-v0.8 merge", pass 1/pass 2) read as a lab notebook; strip before any outside reader sees it.
3. Methods opens with a lowercase stamp line ("followed the ARS deep-research protocol..."); presumably the check-memo gate needs it.
4. Heading "Cross-cutting themes and stress-question linkage": "linkage" is jargon.
5. "All nine positions share one chain", "all nine personas", "Here agreement is total": close to the nothing-countable rule.
6. Footnotes 3/25/26 and 2/22 repeat full Opinion 512 and Dahl entries word for word.
7. "(Displaced, Geopolitical Hawks)" as end-of-sentence attribution in 1c reads academic.
8. Commentary bullet "1a's axis-direction divergence" uses map shorthand; fine as a note to self, not for readers.
