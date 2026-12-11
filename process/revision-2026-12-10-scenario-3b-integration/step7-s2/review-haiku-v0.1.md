# Review of Scenario 2 draft v0.1 (Haiku reviewer, read-only)

Reviewed: `writing/deliverable/scenario-2-draft-2026-12-10-v0.1.md` (line numbers refer to that file).
Read against: AGENTS.md; `writing/deliverable/shared-background-2026-12-10-v0.1.md`; `process/revision-2026-12-10-scenario-3b-integration/step6-s2-s3-sources/{receipt-s2.json, please-review.md, source-registry.json}`; `step7-s2/{changelog-v0.1.md, fidelity-v0.1.md, check-memo-v0.1.txt, word-counts-v0.1.txt}`; the nine `writing/deliverable/unified-beliefs/*.md` Shock 2 sections. No file other than this one was written or edited.

## Ranked findings

### BLOCKER

**B1. Unhedged forecast in the author's voice (AGENTS.md: forecasts never stated as established).**
- Location: line 11, opening of "Branch 2a".
- Quote: "Nothing here is gradual: Builders hold that loss-landing shifts onto vendors and insurers overnight even where checking stays expensive"; also "Loss lands first on firms and their malpractice cover, then turns contested between vendor indemnities and insurer exclusions".
- Problem: "Nothing here is gradual" is the author's categorical claim about timing. Only Builders (builders.md:39, "can shift ... overnight") and Disruptors (disruptors.md:66, "not gradually") say anything like it, and both hedge elsewhere. The sequence "lands first ... then turns contested" is a persona causal chain (builders.md:39) presented as a common fact. Builders' "can" is also dropped, so the sheet's conditional becomes a flat "shifts".
- Fix: delete "Nothing here is gradual:". Rewrite as "Builders hold that loss-landing can shift onto vendors and insurers overnight even where checking stays expensive; Disruptors hold that exclusion comes first and cover later, if ever." Prefix the sequence with "On the personas' common chain (assumed, not tested)".

**B2. Generalization that the sheets contradict.**
- Location: line 31, "Across the branches".
- Quote: "The duty arguments in these branches already run through contracts and pricing rather than professional rules."
- Problem: unsourced and not attributed. Environmental Critics (environmental-critics.md:71), Geopolitical Hawks (geopolitical-hawks.md:79), Humanists (humanists.md:73, 75) and Truth Defenders (truth-defenders.md:63) all build their 2b arguments on the professional duty (E1, unverified). Only Safety Community's "duty still attaches" line (safety-community.md:87) is close to the draft's claim. The fidelity file itself lists this sentence as "synthesis" (C8), and its cited support does not carry it.
- Fix: delete the sentence, or limit it to a named persona: "Safety Community treats the duty as still attaching to the signer, but with thinner access to provenance (safety-community.md:87)."

### SHOULD-FIX

**S1. Crosby coverage wording reads as a fact and goes past the ruling proposal (please-review §B items 2–3).**
- Location: line 17.
- Quote: "Crosby's $5 million policy for its paralegal agents, obtained through Testudo and described by trade press as Lloyd's-backed".
- Problems: (a) the possessive states the policy as fact; the company's claim only enters later in the sentence. (b) "for its paralegal agents" narrows S26, which says the cover applies to "agents under attorney supervision and agents doing paralegal work on their own". (c) "described by trade press" cites note 5, which the audit notes describe as "a paid press release" (Business Wire via Yahoo), not trade press. (d) please-review item 2 asks for "neither company disclosed premium, retention or wording" and "trade press repeats it"; neither appears.
- Fix: "Crosby says it holds a $5 million policy, obtained through Testudo, for agents under attorney supervision and agents doing paralegal work. Trade interviews and an insurer press release repeat the figure or the cover, but neither company has disclosed premium, retention or wording, and no paid claim is shown.[^3][^4][^5]"

**S2. A single persona's point is presented as shared.**
- Location: line 31.
- Quote: "The second shared theme is the small-client fault line: protection follows inspectability in 2a".
- Problem: "protection follows inspectability" is Disruptors only (disruptors.md:64). No other sheet makes it.
- Fix: "Disruptors hold that protection follows inspectability in 2a, and across the sheets clients without in-house capacity are left with whichever signature they can get in 2b."

**S3. Clients are called "new third parties", which contradicts the draft and the background.**
- Location: line 31; compare line 25 ("the map treats 'the parties' as a single block") and the background ("whether the loss stays with the parties or moves to new third parties").
- Quote: "New third parties — insurers in 2a, clients and in-house teams in 2b — take up loss-bearing".
- Fix: "New third parties — insurers in 2a — take up loss-bearing. In 2b the loss stays with the parties but moves to the client side of them, which the map does not separate (line 25)."

**S4. Displaced is grouped with the "left with whichever signature" camp, but its sheet says otherwise.**
- Location: line 25.
- Quote: "Displaced, Disruptors, Environmental Critics, Geopolitical Hawks, Humanists and Power Critics split the clients the same way".
- Problem: Displaced's 2b says that "for small clients with none, hourly practice persists — not established" (displaced.md:93). That is not the small-client signature gap. The sheet is internally unclear, and the draft drops the caveat.
- Fix: remove Displaced from the list and add "Displaced leaves the small-client outcome not established (displaced.md:93)."

**S5. "Shared" mechanism is one persona's.**
- Location: line 15.
- Quote: "Humanists give the shared mechanism: insurers price measurable tasks".
- Fix: "Humanists add a mechanism: insurers price measurable tasks".

**S6. A legal conclusion is attributed to a persona without flagging its unverified source.**
- Location: line 23.
- Quote: "Environmental Critics draw the consequence: sign-off is lawful only if the checker keeps real distance".
- Problem: "lawful only if" is a legal conclusion. The sheet's premise is E1, which is unverified (environmental-critics.md:71), and footnote 2 says the opinion does not address the question. The sentence is also the persona's own reading (environmental-critics.md:71).
- Fix: "Environmental Critics argue, from the unverified duty source, that sign-off is defensible only if the checker keeps real distance."

**S7. A conditional from the Geopolitical Hawks sheet is dropped (fidelity A14, flagged by the author but not fixed).**
- Location: line 15.
- Quote: "procurement or export-control authorities could set standards backed by contracting power".
- Problem: the sheet's sentence is conditional: "if correlated failure hits critical matters", and the power is "backed by contracting power rather than premium" (geopolitical-hawks.md:65).
- Fix: "if correlated failure hits critical matters, procurement or export-control authorities could set standards backed by contracting power rather than premium".

**S8. Terms the reader cannot follow without the author's working files.**
- Locations and quotes: line 11 "World B's assumption"; line 7 "the stress question receives its full panel treatment"; line 25 "the billable-hour inertia rival"; lines 17 and 27 "junior readings"; line 27 "the falsifiers differ" and "The signpost converges"; line 31 "Two mechanisms repeat from Scenario 1 ... (see Scenario 1, branch 1a)".
- Problem: the background defines the map and [SUPP], but not "World A/B/C" (it lists three unlabeled worlds), "stress question", "inertia rival", "signpost", "falsifier", or Scenario 1's branches. The Primer also adds "who works", which is not one of the background's two questions.
- Fix: in the background, label the worlds (A scaled, B delegated, C expert bottleneck) and add one-line glosses for "stress question", "inertia rival", "signpost" and "falsifier". In the draft, gloss "billable-hour inertia rival" on first use ("the view that billable hours protect the lawyer's bottleneck; not established on the sheets"). Make the Scenario 1 cross-reference self-contained or cut it.

### NIT

**N1.** Line 15: "Evidence posture converges on restraint." "Restraint" is undefined; say what the personas agree to restrain.

**N2.** Citations table (line 84 region, S29 row): the mark column says "verified" while the content column says "CONTENT NOT CONFIRMED", and the receipt's "verified" is link-only. Write "verified (link only)" in the mark column to match the receipt's basis.

**N3.** Appendix "About this draft" and the Methods paragraphs use internal codes the reader cannot decode ("M7", "M12", "M14", "D9", "E1", "E3", "N1", "outline v3", "run plan Stage 4", "receipt f76265ab"). Move the deferral list to the changelog, which already holds it.

**N4.** Footnote 8 supports the lateral-hiring rise (+16%) but is attached to the junior-reading sentence, which is about entry tiers and the absence of an AI signal. Keep it, but say which part it supports.

**N5.** Word count (see section 6) differs from the changelog's gate figure. Reconcile before anyone cites the +13.

## Checks that passed

1. **Forecast language.** No "likely", "probably", "odds", "inevitable", "will happen" or "will" in the reader layer. The only unhedged dynamics are B1 and the "lawful" sentence (S6).
2. **Citations and footnotes.** All 15 receipt IDs appear in the Citations table with the same URLs and the same marks as `receipt-s2.json` (S01 unverified; the other 14 verified; S15 verified via OpenAlex, no URL). Body and notes cite only S01, S03, S04, S05, S24, S25 and S26, all in the receipt. Notes 1–8 are defined in order of first use (line 7: 1; line 15: 2; line 17: 3–5; line 23: 6; line 27: 7–8), every definition is referenced, and "see note 2" points back. `check-memo-v0.1.txt` passed. The receipt hash prefix f76265ab matches. The "under current rules" phrase (S23) and "no lawyers needed" do not appear.
3. **Over-reading against please-review.** Crosby is hedged as a company claim and "insurer" is not applied to Testudo in the body (exceptions: S1, N1). The E7 gloss and the S29, S35 and S39 claims are kept out of the body.
4. **Persona coverage.** All nine personas are named in 2a and in 2b. Positions I checked against the sheets are supported: Power Critics' non-client appeal route, Truth Defenders' challenge-route condition, Safety Community's "published reasoning and appeal", Environmental Critics' "insurer prices only the loss it pays", Humanists' "what gets priced gets checked", Geopolitical Hawks' per-signature fee bridge, Disruptors' "real duty" conditions, Builders' two-tier market, and the junior and signpost readings.

## Word count

Analysis layer (Primer, 2a, 2b, Across the branches; headings excluded): **1,080 words** (Primer 187, 2a 387, 2b 347, Across 159). With headings: 1,099. Counted with `re` tokens containing letters or digits, footnote markers stripped. The changelog reports 1,093 (189/390/353/161) under the gate's convention. Both are within about 1% of the ~1,080 budget.

## Verdict

Not ready to hand to Michael: fix B1 and B2 (the unhedged timing claim and the duty generalization), then S1 (the Crosby wording) and S3 (the third-party contradiction); citations and footnotes are clean.
