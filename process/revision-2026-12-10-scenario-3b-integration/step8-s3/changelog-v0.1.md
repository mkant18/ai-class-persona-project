# Scenario 3 v0.1 — changelog, decisions and deferred items

Date: 2026-12-11. Draft: `writing/deliverable/scenario-3-draft-2026-12-10-v0.1.md`.
Companions in this folder: `check-memo-v0.1.txt`, `gates-scenario-3-draft-2026-12-10-v0.1.md.txt`,
`sentdiff-scenario-3-draft-2026-12-10-v0.1.md.txt`, `fidelity-v0.1.md`,
`manual-checks-v0.1.txt` (word counts, footnote order, persona coverage, [SUPP] audit).

Inputs read: `AGENTS.md`; `process/revision-2026-12-10-scenario-1-economist-pass/run-plan-scenarios-2-3.md`;
`writing/plan/deliverable-plan-shock-document-2026-12-10-v0.5.md`;
`writing/plan/outline-three-shocks-2026-12-08-v3.md`;
`writing/deliverable/scenario-1-draft-2026-12-10-v0.14.md`;
`writing/deliverable/shared-background-2026-12-10-v0.1.md`;
the nine `writing/deliverable/unified-beliefs/*.md` sheets (Shock 3 sections and stress answers);
`process/revision-2026-12-10-scenario-3b-integration/step1/answers-2026-12-10.md` and
`answers-2026-12-10-q1-q5.md`;
`step3-s3-legal/trial-court-split-recheck.md`;
`step6-s2-s3-sources/` (`source-registry.json`, `refs-s3.json`, `receipt-s3.json`,
`claims-by-source-s3.json`, `audit-notes.md`, `please-review.md`);
`process/setup-2026-12-08-shocks-exploratory/supplement/README.md`;
`process/setup-2026-12-10-scenario-3b-persona-input/README.md` and
`edited/<persona>/memo-v4.md` for all nine personas;
`process/setup-2026-12-10-scenario-1-opus-pass/style-economist-notes.md`.

Nothing in the frozen set was written. Only the draft above and the files in this folder are new.

---

## 1. Structure decisions

| Decision | What was done | Why |
|---|---|---|
| Layout | Mirrors Scenario 1 v0.14: H1, standfirst, Primer, one section per branch, the stress-question section, "Across the branches", `---`, the commentary placeholder, `---`, then the appendix (Notes, Citations, Methods, About this draft) | The task names v0.14 as the style and layout template; cross-scenario consistency rules require one heading form and one appendix layout |
| H1 | "Scenario 3 — The rule-makers move" | M12 default. No stylistic title was invented; Michael picks the final title later |
| Standfirst | Written as the draft's own gloss on the three mechanisms, with no time reference that implies a forecast | v0.14 has one; the gloss is Michael's to replace or cut |
| Section order | 3a, 3b, 3c, then the stress question, then "Across the branches" | Outline v3 §5 order; plan v0.5 places the full stress treatment once, in Scenario 3 |
| Primer length and content | 182 words: the three branches assumed, the stress-test framing, the coverage note, one pointer to the shared background | Plan v0.5: primer carries shock-specific matter only. The panel, the map, the evidence marks and the meaning of [SUPP] stay on the shared background page and are not restated |
| Coverage note | Personas named, not counted: "Disruptors skipped 3a; Builders, Displaced, Environmental Critics, Geopolitical Hawks, Humanists and Safety Community skipped 3b; Power Critics and Truth Defenders skipped 3c" | Project rule against counting personas; naming is what a reader needs |
| b-notes | Given as a paragraph-keyed locator table under Methods, labelled (b1)–(b22) | M9 default. Inline `[^bN]` markers are impossible here: the draft gate rejects any footnote marker whose first character is not a digit. v0.14 resolved this the same way in v0.12 |
| Footnotes | 13 numeric notes in first-use order; one source block can carry several sources (note 10 carries S03, S25, S26, S28) | v0.14 pattern; keeps the note count small with a 42-source receipt |
| Commentary placeholder | `[MICHAEL COMMENTARY — Scenario 3 — target ~3 pages]` with four bullets drawn from this scenario's divergences | Plan v0.5 structure |

**Word counts (gate report, reader layer, non-prose tokens excluded).**

| Section | Words | Working target | Delta |
|---|---|---|---|
| Primer | 182 | ~180 | +2 |
| Branch 3a | 260 | ~210 | +50 |
| Branch 3b | 529 | ~210, not to be squeezed (Q4) | +319; kept by ruling |
| Branch 3c | 363 | ~210 | +153 |
| The stress question | 226 | ~200 | +26 |
| Across the branches | 82 | ~70 | +12 |
| Reader layer total | 1,717 | ~1,080 (D9) | +637 |

Why the overrun: every branch section names all nine personas with a position, and each divergence
carries a cause label. Nine attributions plus two or three divergence sentences do not fit in 210
words; Scenario 1's branch sections, with the same requirement, ran 374–422 words each. 3a and 3c
were compressed to 260 and 363 by dropping scene-setting and merging attributions, and 3b was left
long per Q4. This is the M11 decision (approve or reject cuts), not a drafting choice to be
silently absorbed.

**Post-audit fixes (same version).** Four attribution slips found in the fidelity self-audit were
corrected before the gates were rerun: access logs/retention/subpoena exposure moved from
Displaced's sentence to Power Critics' (it is their v4 claim); Truth Defenders' checking wording
changed from "software-mediated at best" (Power Critics' phrase) to their own "the firm's own
tooling or a bought warranty"; the 3c juniors sentence now gives each of the four personas its own
reading; and the stress section now attributes the "licensed duty-bearer" premise to Displaced
rather than to five personas jointly. The word counts in the table are after those fixes.

---

## 2. How the v4 (3b further-input) material was merged

**Rule applied.** The round is fresh 3b input from all nine personas. In the reader text each
persona's 3b position is the merged position of its sheet section and its `edited/<persona>/memo-v4.md`,
written as one position, with no "later round", "v4" or similar marker anywhere in the reader layer.
The round itself is recorded in Methods ("The third branch's further input round") with its folder,
model route, status and deviations, and every v4-derived sentence is located in the Methods locator
table as `edited/<persona>/memo-v4.md:<line>`.

**Positions that moved relative to the sheet** (recorded here, not in the text, as the sheets do):

| Persona | Sheet position | v4 move | What the draft says |
|---|---|---|---|
| Displaced | Model operator named only as a vendor selling private tiers; loss stays with the parties | v4 names the model operator as an unnamed third party, "custodian of confidential information", with access logs, retention and subpoena exposure set by negotiated contract (memo-v4.md:13) | Carried in the split paragraph ("adds an unnamed third party, the model operator as custodian") |
| Disruptors | Supplement: "the card supports a private-stack tier only where self-hosting remains real" | v4 restates the test as exit, not price: a stack that lets a firm leave with its work product, records and models intact passes (memo-v4.md:31) | Carried as "sets the test at exit rather than price" |
| Power Critics | Sheet 3b: loss stays with the parties; "the map's axes … have no infrastructure-access axis" | v4 adds that the loss axis "records a capability denial as no loss" and that hosting terms leave affected non-clients no appeal route (memo-v4.md:15, 31; part 7 says this is new to 3b) | Carried, both halves |
| Safety Community | Sheet 3b: two-tier capability gap; harm on firms that cannot fund private inference | v4 adds that a firm controlling its own infrastructure "may improve the control and correction properties" of the card, conditional and unsourced (memo-v4.md:33, part 7) | Carried as "may gain auditable, revocable handling, so the harm concentrates on firms that cannot fund it" |
| Humanists | Sheet 3b: training diverges by firm resources; which forms judgment better not established | v4 adds, as its own inference, that retained judgment becomes a function of employer wealth (memo-v4.md:17, part 7) | Carried in the juniors paragraph; the "not established" mark on which track is better is kept |
| Geopolitical Hawks | Sheet 3b: private inference as a capacity good; "hyperscale clouds", dependency node | v4 adds the sovereignty framing (export-control logic extends to the legal stack) and marks foreign-controlled providers not established (memo-v4.md:9, 13) | The foreign-control caveat is carried; the sovereignty extension is dropped for length |
| Builders | Sheet 3b already had "cheap checking becomes legally unusable exactly where the work matters" and the funded-infrastructure answer | No substantive move; v4 states both more sharply (memo-v4.md:13) | Same wording as the sheet |
| Environmental Critics | Sheet 3b (supplement): clients lose protection, firms pay migration, host communities carry material burdens | No substantive move; v4 separates the three bearers explicitly and marks land and grid load not established (memo-v4.md:11) | Three bearers carried; the community channel presented as the persona's reading, with no source |
| Truth Defenders | Sheet 3b: the feared harm is an evidentiary caste system; the record becomes less contestable | No substantive move; v4 adds the custody-rules juniors point (memo-v4.md:13, 17) | Both carried |

**v4 material deliberately not carried** (kept in the record, available if Michael wants it):
the Rule 1.6 and FRCP 26 negative claims and quotations (S52, S53 are in the receipt and in the
Citations table); the Heppner quotations and page cites; the "smallest adequate system" test for
the environmental branch; the E4/E5 hiring figures; the editor/provenance phrases ("the editor
read …") that several v4 memos carry; the disruptors "contract-level exit rights for the small
client" extension. All are compression cuts, not support findings.

---

## 3. The Q2 judgment (power-critics "in our terms")

**Rendered sentence:** "Power Critics, in their own terms, find that the loss axis books a
capability denial as no loss, and that hosting terms leave affected non-clients no appeal route."

**Judgment: add it, in third-person form.** Reasons:

1. **It is what the memo says.** The v4 memo's claim is not about the world but about what the
   map's measure records: "it states that the loss axis records a capability denial as no loss",
   with the memo's own part 7 recording this as its addition. Without a frame marker the sentence
   reads as the author's finding about the map, which nothing establishes.
2. **The document has no first person.** The reader layer must contain no "we", "our" or "I"
   (house rule, and enforced by the draft gate). The memo's "in our terms" therefore becomes "in
   their own terms", which preserves the point (this is the persona's framing) without the
   persona speaking for the document.
3. **It is faithful and cheap.** Four words; it does not upgrade the claim, add a source, or turn
   a persona position into a finding.
4. Option (a), leaving the phrase out, was rejected because the sentence then asserts a metric
   property on the author's authority. Option (c), restoring a disclaimer, was rejected as heavier
   than the point needs and as repeating the "not established" marks already in the section.

If Michael prefers the bare attribution, deleting ", in their own terms" leaves the sentence
grammatical and changes nothing else.

---

## 4. The trial-court split (Q3)

- Named once, in Scenario 3, in branch 3b, immediately after "No controlling or appellate ruling
  is established."
- The reader sentence and the footnote are copied **verbatim** from `please-review.md` §C, which
  is the recheck's recommended form (`trial-court-split-recheck.md` §4–§5). Verified by script
  against the §C text: sentence identical; footnote identical after one instructed deletion.
- **One instructed deletion:** the Shealy sentence, dropped per §C's own note ("Drop the Shealy
  sentence from the footnote if the reader sentence does not rely on it (as written, it does not)").
  The closing caveat is kept unchanged, so the reporter and Westlaw caveat and the "no appellate
  ruling … as of December 10, 2026" sentence survive.
- **"Differ", not "split"**, per the recheck's §3 and §B9. The word "split" appears in the draft
  only in its ordinary sense about markets ("the market splits on infrastructure access"), never
  about the rulings.
- **Caveats kept:** district-court and magistrate rulings, "none of these rulings is controlling
  elsewhere", Tate's minute entry "stated not to be final", Morgan's disclosure limited to
  Confidential-designated material, the reporter/Westlaw provenance sentence.
- **Not stated anywhere:** Heppner's arrest date (internally inconsistent in the memorandum);
  any sentencing date (not needed by the sentence); "sentencing to a date to be set" (wrong — it
  is set for January 11, 2027); "fishing expedition" as the court's phrase (it is the plaintiff's).

---

## 5. [SUPP] tags

- Tags come from the supplement matrix in `supplement/README.md`, never from sheet headings. One
  heading does not carry the label (`disruptors.md:92`; the body says so at line 94) and was not
  used as the source.
- Placement and count in the reader layer: **3a — Disruptors (1); 3b — Builders, Displaced,
  Environmental Critics, Geopolitical Hawks, Humanists, Safety Community (6 tags each time the
  persona is named, 10 occurrences); 3c — Power Critics, Truth Defenders (4 occurrences)**.
  15 occurrences in total; no [SUPP] on any other persona and no [SUPP] in the primer, the stress
  question or "Across the branches".
- **Form used:** the short inline `[SUPP]`, as in Scenario 1 v0.14, with the meaning defined once
  on the shared background page. The full form, with the verbatim skip reason per D7, is given in
  Methods for all nine supplement branches, because the reasons are clauses of 8–25 words each and
  the reader layer has no room for them (six of the nine are in 3b alone). Michael's M8 ruling is
  the place to overrule this; if he wants the long form inline, it adds roughly 110 words to the
  reader layer.
- Two further bracket mentions of `[SUPP]` appear in Methods, in the paragraph that explains the
  tagging. They are explanatory, not attributions.

---

## 6. Citation universe: what was not carried, and why

Only sources in `receipt-s3.json` are cited; no source was added; no mark was changed; S01 and S55
are the two rows the receipt marks unverified and they are marked so in the draft. Decisions where
a sheet or v4 sentence could not be carried as written:

| Item (sheet or memo wording) | Decision | Reason |
|---|---|---|
| "Crosby already operates with lawyers under current rules" (eight sheets; outline v3:83) | Not carried. The draft says "a Sequoia-backed firm that has hired lawyers and sells contract review, launched in June 2025" | S23 does not contain "under current rules"; it is the outline's gloss. please-review §B1, awaiting M7 |
| "Mostly larger firms" (NALP E5, older sheet wording) | Not used | The errata governs: largest gains at firms of 250 or fewer. §B5 |
| Displaced's "small-firm split is not established" and Env. Critics' "dedicated private clusters carry more infrastructure per task" | Not carried | L1 (S14) does not test private versus shared deployment; the second is flagged in the v4 folder's own defects list. §B-adjacent, and the draft keeps the community channel as the persona's reading |
| Truth Defenders' Rule 26 chain (S53, S52) | Dropped | Compression, not support: both are in the receipt and the Citations table |
| Power Critics' C105/C106 "state process" / public-sector hosting point | Not carried | No cited source; the memo itself marks it a card commitment. Recorded in the v4 defects list |
| Safety Community's E1 via the LawSites secondary (R2) | The draft cites S01/S22 directly and keeps "unverified" | The secondary link does not verify the opinion text; no upgrade |
| "A split" for the rulings | "Differ" | §B9 |
| Heppner arrest date; "sentencing to a date to be set" | Not used | §B10 and the recheck |
| Morgan: "the tool name must be disclosed" | The narrower §C wording: disclosure of the name of any AI tool used with Confidential-designated material | §B8 |
| "Fishing expedition" as the court's phrase | Not carried | It is the plaintiff's phrase (recheck W5) |
| Testudo "the insurer" | "a $5 million policy obtained with Testudo, described in trade coverage as Lloyd's-backed" | §B3. The blog says only "worked with Testudo" |
| Underwriters as the real regulators (S29) | Not carried | S29 could not be located; §A and §B6 |
| Heppner sentencing, verdict, Rule 29/33 history | Not carried | Not needed; the sentence rests on the four rulings and the "no appellate ruling" caveat |
| "Under current rules" in the Methods coverage-reason list | Kept verbatim as the Truth Defenders skip reason | It is a quotation of the supplement README's reason, inside a Methods quotation; it is not a claim of the draft's |

Everything else in the reader layer either carries a numbered note or is the sheet's or the v4
memo's own position, marked as a position (with the "not established" marks where the sheets carry
them).

---

## 7. Attribution locators

The Methods table gives, for each reader paragraph, the sheet and v4 locators that carry its
attributions (b1)–(b22), plus what those sources do and do not support. `fidelity-v0.1.md` in this
folder traces every persona attribution sentence by sentence and flags the ones that are only
partly supported.

Flagged as partly supported and left in place rather than silently smoothed (no fix changes the
position): Builders and Safety Community under the 3a "only where warranties pay" formula (Builders
say money moves toward the certifier with liability pulling it back; Safety Community say the loss
stays with the parties plus the certifier's E&O); Power Critics under the 3a "access rule" (their
point is entrenchment of the largest firms, not affordability for small clients); Truth Defenders
under "a verdict no losing party can contest" (they pose contestability as the due-process
question, not as a finding that it is impossible); Safety Community under "the protection itself"
(they name an evidentiary loss neither axis tracks, which is close but not the same phrase); and
the "no position establishes the net training effect" and "what replaces the duty is not
established" marks, which are on most sheets rather than on every one.

---

## 8. Gate results

| Gate | Command / file | Result |
|---|---|---|
| G1 check-memo | `python3 -m scripts.ars_portable check-memo --memo … --receipt receipt-s3.json` → `check-memo-v0.1.txt` | **passed: true**; receipt intact; pinned 140a4d60ec04; four resolvers answered; Citations and Methods present; 42 links, problems: none |
| G2 draft gates | `gates.py DRAFT DRAFT step8-s3 receipt-s3.json inputs-sha256.txt` → `gates-scenario-3-draft-2026-12-10-v0.1.md.txt` | **exit 0, HARD FAILS: none**. URLs 53 occurrences / 42 unique, all in the receipt; marks match; no tracking or fragment flags; footnotes 1–13 in first-use order, all defined, all used; no "see note N" forward references; no non-numeric markers; likelihood words 0; no we/I/our; no counting/ranking words; American spelling clean; history guard clean (frozen inputs unchanged) |

Two UK spellings ("programme", "supervised") were caught by the gate on the first run and fixed to
"program" and "overseen"; the gate was rerun to zero hard fails.

---

## 9. Manual checks (gate 3)

Recorded in `manual-checks-v0.1.txt`:

1. **Word counts** per section — table in §1 above.
2. **Footnote markers** 1–13 in first-use order, every marker defined, every definition used,
   short-form repeats: none used (no "see note N" in the draft). Verified by the gate and by hand.
3. **URLs:** every URL in the draft is in `receipt-s3.json` with the receipt's mark (42 unique;
   the gate lists none missing, none mis-marked). No URL in the reader layer.
4. **Persona names:** all nine appear in each of 3a, 3b and 3c, and in the stress section
   (script check in `manual-checks-v0.1.txt`).
5. **[SUPP] count:** matches the matrix exactly (1 / 10 / 4 by section, nine personas), and appears
   nowhere else in the reader layer.

---

## 10. Deferred to Michael

| Item | What is needed |
|---|---|
| M7, evidence approval | The over-reading rulings in please-review §B are pending. This draft already follows the *proposed* rulings on S23 ("with lawyers", not "under current rules"), the Crosby cover chain, Testudo's role, E5's firm sizes, Arizona/Utah coverage versus effects, Heppner (holdings only, no arrest date, sentencing not mentioned), Morgan's narrower disclosure, and "differ". If he rules otherwise, the affected sentences change |
| M9, locators | b-notes are a Methods table, not inline markers, because the gate forbids non-numeric footnote markers. Confirm this is accceptable or direct an inline form |
| M8, [SUPP] form | Short inline tag with reasons in Methods (§5). The long inline form adds about 110 words to the reader layer |
| M11, length | Reader layer 1,673 words against ~1,080. Ranked options: cut the stress section to one clause per persona (−90); cut 3c's mechanisms paragraph to a single sentence (−60); move the Arizona/Utah coverage sentence to a note (−35); cut 3a's juniors sentence (−25). None of these drops a persona, but each drops part of a position |
| M12, title | The H1 is the default form. A stylistic title is his |
| Note 8, Shealy | The Shealy sentence is out per please-review §C. If he wants it in, it returns with "June 16, 2026" and the Nixon Peabody caveat |
| The "About this draft" note | v0.12 cut that note from Scenario 1 to save appendix space. It is restored here because the task asks for it and M10 puts the appendix outside the cap. Say if it should go |
| Legal-source register (M15) | The new legal sources (S54, S57, S59, S60, S61, S52, S53, S56, S58) are flagged only, per the plan's default |
| M13, M14 | No uncited claims were researched and no claim has a disposition; v1.0 is gated on M14 |

---

## 11. What could not be sourced

- **Where the AI-native tier's loss lands.** No source states it; the draft says so.
- **Whether a certifier's warranty pays.** No source; marked "no warranty is established".
- **A third-party-AI privilege ruling as the branch assumes.** Not established; the four trial-level
  rulings differ and none is controlling.
- **The Arizona and Utah reform outcomes.** Coverage of the reforms and of a study exists; effects
  on entry, quality or loss are not established, and the study itself was not read.
- **The material burden of private inference on host communities.** S14 measures energy and carbon
  per 1,000 inferences and does not compare private with shared deployment; the draft presents the
  community channel as Environmental Critics' reading, with no citation.
- **Crosby's policy terms, premium, retention or paid claims.** Undisclosed in every source.
- **A docket-level account of Heppner's later history.** S55 is a November 18, 2026 snapshot and
  later entries were not audited, so the draft carries the recheck's "as of December 10, 2026"
  caveat rather than any docket fact.
- **Was any of this read by Michael?** No. Every retained claim and every citation still needs his
  disposition.
