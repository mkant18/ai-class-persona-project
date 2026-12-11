# Open items extraction: displaced (Step 1)

Source files (all under process/setup-2026-12-10-scenario-3b-persona-input/edited/): displaced/memo-v4.md (memo, "M"), displaced/fidelity-note-v4.md, displaced/build-v4-note.md, displaced/sourcing-v4-note.md, displaced/refs-v4.json, DECISIONS-2026-12-10.md. Line numbers are raw file line numbers. Nothing is decided here.

## A. Open items for Michael

### A1. Dahl row: keep or drop
- Category: [DAHL-ROWS]
- Note quote(s):
  - sourcing-v4-note.md:164: "Whether to keep Dahl in the Citations table (unverified mark; no body claim relies on it) or drop it as recommended."
  - build-v4-note.md:57: "Dahl row: kept (v1 scope, mark verified); no body claim cites Dahl. The sourcing note recommends cutting it."
  - sourcing-v4-note.md:64: "The body of the memo never cites Dahl."
  - sourcing-v4-note.md:123: "Delete the Dahl row from Citations (recommended; Michael may keep it, see (f))."
  - fidelity-note-v4.md:79: "whether to keep the Dahl row (no body claim cites it)"
- Memo text concerned:
  - memo-v4.md:41: | Dahl et al., 'Large Legal Fictions', Journal of Legal Analysis 16(1), 2024 (sheet E2; cited for tested verification need only, no figures) | https://doi.org/10.1093/jla/laae003 | verified |
- Default or recommendation given: Build note: kept, mark verified. Sourcing note: "CUT (recommended)" (src:64) and "Delete the Dahl row from Citations (recommended; Michael may keep it...)" (src:123). Coordinator addendum (src:181): "The Dahl row's mark is `verified`."

### A2. Gibson Dunn row (and HLR / Proskauer rows)
- Category: [OTHER (secondary-source rows; touches FURTHER-RULINGS only as Gibson Dunn comments on Heppner)]
- Note quote(s):
  - build-v4-note.md:58: "Gibson Dunn, HLR and Proskauer rows: removed per fix 13."
  - build-v4-note.md:58: "Restore the Gibson Dunn row (receipt-v4.json has it as verified) or leave as is."
  - build-v4-note.md:67: "The coordinator added one row after the Heppner row"
  - sourcing-v4-note.md:165: "Whether to keep Gibson Dunn, the HLR blog and Proskauer as optional secondary rows."
  - sourcing-v4-note.md:137: "Proskauer is not in refs-v4.json; if restored it needs a new resolver run."
- Memo text concerned:
  - memo-v4.md:27: ""may have been different" is Gibson Dunn's paraphrase, not the court's wording"
  - memo-v4.md:45: | Gibson Dunn, "AI Privilege Waivers: SDNY Rules Against Privilege Protection for Consumer AI Outputs", client alert, 20 February 2026 (secondary; cited only for its paraphrase "may have been different") | https://www.gibsondunn.com/ai-privilege-waivers-sdny-rules-against-privilege-protection-for-consumer-ai-outputs/ | verified |
- Default or recommendation given: Gibson Dunn row restored by coordinator (build note addendum); HLR and Proskauer rows stay removed ("because the primary opinions replace them", src:165). refs-v4.json still lists `hlr-heppner` (refs-v4.json:30-36) with no Citations row.

### A3. Heppner footnote 3 (waiver as alternative): say more or not
- Category: [OTHER (waiver; closest the record gets to the branch premise)]
- Note quote(s):
  - sourcing-v4-note.md:163: "How to treat Heppner footnote 3."
  - sourcing-v4-note.md:163: "so the v1 sentence "not on waiver" is no longer accurate"
  - sourcing-v4-note.md:163: "the decision is whether the memo should say more about footnote 3"
  - build-v4-note.md:60: "Whether to say more about Heppner footnote 3 (alternative waiver statement); the memo quotes it once, nothing added."
- Memo text concerned:
  - memo-v4.md:27: "waiver appears only as an alternative in footnote 3: "even if certain information that Heppner input into Claude was privileged, he waived the privilege by sharing that information with Claude and Anthropic, just as if he had shared it with any other third party""
- Default or recommendation given: Build note: "the memo quotes it once, nothing added." No further recommendation.

### A4. Warner closing sentence (court also repeats that voluntary disclosure to a third party can waive attorney-client privilege)
- Category: [FURTHER-RULINGS (Warner is the one non-Heppner ruling named in the memo)]
- Note quote(s):
  - build-v4-note.md:59: "Whether to keep the Warner closing sentence (court also repeats that voluntary disclosure to a third party can waive attorney-client privilege); kept."
  - sourcing-v4-note.md:110: "(The last sentence is supported by Warner pp. 11-12; delete it if the builder wants no Warner text beyond the memo's own.)"
  - fidelity-note-v4.md:79: "the Warner closing sentence"
- Memo text concerned:
  - memo-v4.md:27: "The holding is about work product; the court also repeats that voluntary disclosure to a third party can waive attorney-client privilege."
- Default or recommendation given: Build note: "kept". Sourcing note: optional deletion.

### A5. Whole court-decisions paragraph in part 5: keep in corrected form, shorten, or drop
- Category: [FURTHER-RULINGS]
- Note quote(s):
  - sourcing-v4-note.md:162: "Whether to keep the court-decisions paragraph in Part 5 in the corrected form (fix items 7 and 8), shorten it, or drop it. It is the part of the memo that moves most from the earlier version."
- Memo text concerned:
  - memo-v4.md:27: "Court decisions: two federal decisions of February 2026 address a party's own use of a publicly available AI platform and point in different directions; neither is the branch premise."
  - (the paragraph runs from "Court decisions:" to "A ruling that a lawyer's third-party AI use waives privilege: not established." on line 27)
- Default or recommendation given: None given. Build note applied fix items 7 and 8 verbatim (bld:12-13).

### A6. Other trial-level rulings (Morgan, Tate, Shealy, etc.) found by the dossier but not in the memo
- Category: [FURTHER-RULINGS]
- Note quote(s):
  - sourcing-v4-note.md:56: "Dossier-S2 §S2.6 surveyed other rulings (for example Morgan v. V2X, Tate, Assini, Tym, Shealy, Villanueva, Fry, Fontainebleau). No appellate decision was found, and none squarely addresses attorney-client privilege for a lawyer's own vendor-side AI use."
  - sourcing-v4-note.md:158: "Whether any later ruling addresses a lawyer's own vendor-side AI use: the dossier search found none; absence in a search is not proof of absence."
  - sourcing-v4-note.md:157: "Later history of Warner (the docket shows summary judgment for defendants on 19 Oct 2026, ECF 124) was not audited for appeal or review of ECF 94."
- Memo text concerned:
  - memo-v4.md:27: "A ruling that a lawyer's third-party AI use waives privilege: not established."
  - memo-v4.md:31: "(the two February 2026 rulings in part 5 involved non-lawyer users)"
- Default or recommendation given: Not framed as a Michael decision in the notes; no recommendation to add or name them. The memo names none of them. The note says only that the memo keeps the "not established" sentence ("SUPPORTED (epistemic claim; stays)", src:56).

### A7. Heppner nested quotation: keep or split
- Category: [OTHER (quotation form)]
- Note quote(s):
  - build-v4-note.md:62: "Heppner nested quotation: kept as the fix list wrote it; may be split into two quotations in a polish step if word-for-word."
  - sourcing-v4-note.md:103: "the builder may split it into two separate quotations to avoid nested marks, but each must stay word for word."
- Memo text concerned:
  - memo-v4.md:27: "whose privacy policy meant he "could have had no "reasonable expectation of confidentiality in his communications" with Claude""
- Default or recommendation given: Build note: kept. Fidelity note does not list it as changed.

### A8. Cite the Internet Archive capture of Op. 512 alongside the LawNext copy
- Category: [PROVENANCE (citation-level)]
- Note quote(s):
  - sourcing-v4-note.md:166: "Whether to cite the Internet Archive capture of the ABA 512 file alongside the LawNext copy."
  - build-v4-note.md:61: "Whether to cite the Internet Archive capture of Op. 512 alongside LawNext; not added."
  - fidelity-note-v4.md:79: "the Internet Archive capture of Op. 512"
- Memo text concerned:
  - memo-v4.md:23: "read in a copy hosted by LawNext, byte-identical to the ABA-hosted file as archived by the Internet Archive"
  - memo-v4.md:42: | ABA Formal Opinion 512, 29 July 2024 (sheet E1), copy hosted by LawNext, byte-identical to the ABA-hosted file as archived by the Internet Archive | https://www.lawnext.com/wp-content/uploads/2024/07/aba-formal-opinion-512.pdf | verified |
- Default or recommendation given: Build note: "not added."

### A9. C45: "The map names vendors only as World B indemnitors" (unchecked against the frozen map)
- Category: [OTHER (unverified claim about the map)]
- Note quote(s):
  - build-v4-note.md:63: "C45 ("The map names vendors only as World B indemnitors") could not be checked against the map; passes to Michael."
  - sourcing-v4-note.md:75: "Refers to the shared map, not an outside source; not checked here (not in this task's inputs). Passes to Michael."
  - fidelity-note-v4.md:79: "C45 ("The map names vendors only as World B indemnitors"), which is unchecked against the map"
- Memo text concerned:
  - memo-v4.md:15: "The map names vendors only as World B indemnitors."
- Default or recommendation given: None.

### A10. Header sentence wording "The duty stays with licensed lawyers."
- Category: [OTHER (standard-sentence wording)]
- Note quote(s):
  - fidelity-note-v4.md:80: "Decide whether the standard sentence is wanted."
  - fidelity-note-v4.md:80: "The header says "The duty stays with licensed lawyers." That is v1 wording and is kept as in the base."
- Memo text concerned:
  - memo-v4.md:3: "The duty stays with licensed lawyers."
- Default or recommendation given: Fidelity note: left unchanged (v1 wording kept).

### A11. Comma placement in "diverge by employer capital,"
- Category: [OTHER (quotation punctuation)]
- Note quote(s):
  - fidelity-note-v4.md:78: "if you want one consistent style, move this comma outside too. Either form is accurate."
- Memo text concerned:
  - memo-v4.md:35: ""diverge by employer capital,""
- Default or recommendation given: Fidelity note: keeps the comma inside because the source has a comma there; "Either form is accurate."

### A12. Nested parenthesis in part (2) is awkward (protected wording)
- Category: [OTHER (part 2 wording; Michael protected)]
- Note quote(s):
  - fidelity-note-v4.md:42: "The nested parenthesis in part (2) is awkward, but it is Michael's protected wording, so I left it."
- Memo text concerned:
  - memo-v4.md:11: "the one example on the sheet, Crosby, which TechCrunch reports raised a "$5.8 million seed round led by Sequoia" (whether that is well-capitalised is also our inference)"
- Default or recommendation given: Left as is.

### A13. Part (3) parentheses read as "slightly more of an aside" than dashes
- Category: [OTHER (editor judgment on meaning shift)]
- Note quote(s):
  - fidelity-note-v4.md:61: "Parentheses make the list read as slightly more of an aside than the dashes did."
  - fidelity-note-v4.md:61: "I judged that this does not weaken the claim"
- Memo text concerned:
  - memo-v4.md:15: "transition cost lands on those least able to pay (small firms, solos, junior drafters), while capitalized buyers of compliance capture the gain."
- Default or recommendation given: Editor: kept the parentheses; "None in substance" (fid:58).

### A14. Part (2) dangling-clause drafting flag (resolved by builder)
- Category: [OTHER (drafting; resolved)]
- Note quote(s):
  - sourcing-v4-note.md:139: "the builder or Michael may want to complete the sentence."
  - build-v4-note.md:30: ""amortise" is the main verb, which also completes the verbless clause flagged in fix 14."
- Memo text concerned:
  - memo-v4.md:11: "well-capitalised AI-native firms amortise fixed costs across matters (our inference;"
- Default or recommendation given: Build note: applied by the displaced rule. DECISIONS-2026-12-10.md:15 item 4 records Michael agreeing with "AI-native firms amortise fixed costs".

### A15. Heppner page 11 and Warner reporter citation not checked
- Category: [OTHER (verification gaps stated in memo)]
- Note quote(s):
  - sourcing-v4-note.md:153: "Reporter citation for Warner (820 F. Supp. 3d 629; 2026 WL 373043): not checked against a reporter."
  - sourcing-v4-note.md:154: "Heppner p. 11: OCR text only, not compared with the page image."
- Memo text concerned:
  - memo-v4.md:27: "(page 11 OCR only, no quotation taken from it)"
  - memo-v4.md:27: "The reporter citation for Warner was not checked."
- Default or recommendation given: Note: memo does not cite the reporter citation; "No quotation or characterisation here depends on it."

### A16. Every retained claim needs Michael's disposition
- Category: [OTHER (AGENTS.md rule)]
- Note quote(s):
  - fidelity-note-v4.md:81: "Every retained claim still needs your own disposition (retain, revise or reject)."
  - build-v4-note.md:64: "Every retained claim still needs Michael's own disposition."
  - sourcing-v4-note.md:167: "Every claim retained in the final memo still needs Michael's own disposition (retain, revise, reject)."
- Memo text concerned:
  - whole memo
- Default or recommendation given: None.

### Categories with no flagged note sentence
- [POWER-FRAMING]: none found. The words "power center" and "domination" do not occur in memo-v4.md; no note in the displaced folder mentions them (DECISIONS-2026-12-10.md:14 item 3 concerns another persona and was read only as shared context).
- [SIGNPOST]: none found. No note flags part (6); memo heading is memo-v4.md:29 "## (6) Signpost by 2030, and what would show us wrong".
- [PROVENANCE] in the body: no note sentence flags it as open for Michael. Occurrences are in Inventory 1 (B). The related citation-level item is A8.

## B. Inventory 1: provenance phrases in the body (lines 1-36, before "## Citations" at line 37)

Searched: editor, editor-added, page images, OCR, "The editor", checked against, compared.
- "editor", "editor-added", "The editor", "checked against": none found in the body.
- 27: "its text was read from an OCR copy and compared with page images (page 11 OCR only, no quotation taken from it)"
- 27: "Both opinions were read in their primary texts: the Heppner PDF is a scanned image with no text layer"

Related "read in/on" phrasing in the body (not the listed phrases, included for completeness):
- 23: "read in a copy hosted by LawNext, byte-identical to the ABA-hosted file as archived by the Internet Archive (the ABA's own PDF returned 403 to automated fetches)"
- 25: "read on the ABA page as archived by the Internet Archive on 30 December 2024"
- 25: "The text of Rule 1.1 was not read here."
- 27: "read in the opinion itself, the court held"
- 27: "read in the opinion itself, a magistrate judge"
- 27: "the Warner PDF has native text. The reporter citation for Warner was not checked."

Outside the body (after "Citations"), for reference only:
- 49: "each claim in parts 2, 5 and 7 was compared against the source text (see sourcing-v4-note.md)"
- 55: "Heppner read from an OCR copy of a scanned opinion"
- 55: "Sources were read for part 2 and part 5 in their primary texts where available (see sourcing-v4-note.md)"
- 55: "I performed the equivalent quick-mode scoping, source grading and citation-gate steps myself"

## C. Inventory 2: case names

| Name | Line | Section | Context |
|---|---|---|---|
| Heppner (x6) | 27 | Body (part 5) | "…either is the branch premise. In United States v. Heppner (S.D.N.Y., No. 25 Cr. 503, ECF No. 27, written op…" / "…is counsel conceded that counsel "did not direct [Heppner] to run Claude searches". The opinion adds that "…" / "…Had counsel directed Heppner to use Claude, Claude might arguably be said to h…" / "… in footnote 3: "even if certain information that Heppner input into Claude was privileged, he waived the p…" / "…33, ECF No. 94, 10 February 2026, the date of the Heppner bench ruling), read in the opinion itself, a magi…" / "…th opinions were read in their primary texts: the Heppner PDF is a scanned image with no text layer, so its…" |
| Warner (x3) | 27 | Body (part 5) | "…t-court decision and is not binding elsewhere. In Warner v. Gilbarco, Inc. (E.D. Mich., No. 2:24-cv-12333,…" / "…age 11 OCR only, no quotation taken from it); the Warner PDF has native text. The reporter citation for Wa…" |
| Gilbarco (x1) | 27 | Body (part 5) | "In Warner v. Gilbarco, Inc. (E.D. Mich., No. 2:24-cv-12333, ECF No. 94, 10 February 2026" |
| Heppner (x1) | 44 | Citations | United States v. Heppner, No. 25 Cr. 503 (JSR) (S.D.N.Y.), Memorandum, ECF No. 27, 17 Feb 2026 (CourtListener RECAP copy; the PDF is a scan, text read from an OCR copy) |
| Warner (x1), Gilbarco (x1) | 46 | Citations | Warner v. Gilbarco, Inc., No. 2:24-cv-12333 (E.D. Mich.), ECF No. 94, opinion and order of 10 Feb 2026 (PDF hosted by CourtListener) |
| Heppner (x1) | 55 | Methods | "Gaps: ... Heppner read from an OCR copy of a scanned opinion." |
| Morgan, Tate, Shealy | none | none found | none found |

## D. Inventory 3: Citations rows and body citation

- Row (memo-v4.md:41): | Dahl et al., 'Large Legal Fictions', Journal of Legal Analysis 16(1), 2024 (sheet E2; cited for tested verification need only, no figures) | https://doi.org/10.1093/jla/laae003 | verified |
  - Body: not cited in body (the string "Dahl" occurs only in the row itself, line 41)
- Row (memo-v4.md:42): | ABA Formal Opinion 512, 29 July 2024 (sheet E1), copy hosted by LawNext, byte-identical to the ABA-hosted file as archived by the Internet Archive | https://www.lawnext.com/wp-content/uploads/2024/07/aba-formal-opinion-512.pdf | verified |
  - Body: cited in body: 7: "ABA Formal Opinion 512 says the "appropriate amount of independent verification or review required to satisfy Rule 1.1 will necessarily depend on the GAI tool and the specific task"" ; also 23: "ABA Formal Opinion 512 (29 July 2024), read in a copy hosted by LawNext"
- Row (memo-v4.md:43): | ABA Model Rule 1.6, ABA page as archived by the Internet Archive (capture of 30 Dec 2024) | https://web.archive.org/web/20241230033746/https://www.americanbar.org/groups/professional_responsibility/publications/model_rules_of_professional_conduct/rule_1_6_confidentiality_of_information/ | verified |
  - Body: cited in body: 25: "Model Rule 1.6(c), read on the ABA page as archived by the Internet Archive on 30 December 2024, reads:"
- Row (memo-v4.md:44): | United States v. Heppner, No. 25 Cr. 503 (JSR) (S.D.N.Y.), Memorandum, ECF No. 27, 17 Feb 2026 (CourtListener RECAP copy; the PDF is a scan, text read from an OCR copy) | https://storage.courtlistener.com/recap/gov.uscourts.nysd.652138/gov.uscourts.nysd.652138.27.0.pdf | verified |
  - Body: cited in body: 27: "In United States v. Heppner (S.D.N.Y., No. 25 Cr. 503, ECF No. 27, written opinion 17 February 2026"
- Row (memo-v4.md:45): | Gibson Dunn, "AI Privilege Waivers: SDNY Rules Against Privilege Protection for Consumer AI Outputs", client alert, 20 February 2026 (secondary; cited only for its paraphrase "may have been different") | https://www.gibsondunn.com/ai-privilege-waivers-sdny-rules-against-privilege-protection-for-consumer-ai-outputs/ | verified |
  - Body: cited in body by name: 27: ""may have been different" is Gibson Dunn's paraphrase, not the court's wording"
- Row (memo-v4.md:46): | Warner v. Gilbarco, Inc., No. 2:24-cv-12333 (E.D. Mich.), ECF No. 94, opinion and order of 10 Feb 2026 (PDF hosted by CourtListener) | https://storage.courtlistener.com/recap/gov.uscourts.mied.379552/gov.uscourts.mied.379552.94.0.pdf | verified |
  - Body: cited in body: 27: "In Warner v. Gilbarco, Inc. (E.D. Mich., No. 2:24-cv-12333, ECF No. 94, 10 February 2026"
- Row (memo-v4.md:47): | TechCrunch, Crosby launch, 17 June 2025 (sheet E8; secondary; company claims are the company's own) | https://techcrunch.com/2025/06/17/sequoia-backed-crosby-launches-a-new-kind-of-ai-powered-law-firm | verified |
  - Body: cited in body: 11: "is described by TechCrunch, see Citations, as "an actual law firm using AI to provide legal services""
- Observation (fact only): refs-v4.json has 8 entries; entry `hlr-heppner` (refs-v4.json:30-36) has no Citations row. Methods line 55 says "all eight sources are marked verified"; Citations has 7 rows.

## E. Inventory 4: NALP/E5, ABA Op. 512 and privilege/waiver, Dahl 58/88

### (i) NALP / E5 / "larger firms"
- NALP: none found. "E5": none found. "larger firms": none found.
- Nearest text (sheet-item references and "large firms"):
- 11: "large firms contract private model instances or build local infrastructure"
- 41: Dahl et al., 'Large Legal Fictions', Journal of Legal Analysis 16(1), 2024 (sheet E2; cited for tested verification need only, no figures)
- 43: ABA Model Rule 1.6, ABA page as archived by the Internet Archive (capture of 30 Dec 2024)
- 47: TechCrunch, Crosby launch, 17 June 2025 (sheet E8; secondary; company claims are the company's own)
- 55: "sheet items E3–E7 unused"
- Note pointer (not memo): sourcing-v4-note.md:76 (C46): "E5 (NALP) is not repeated in the memo, so `errata-E5.md` needs no memo change."

### (ii) ABA Op. 512 and privilege/waiver (every memo line mentioning Opinion 512, waive/waiver, privilege, work product)
- memo-v4.md:1: # Displaced — Further input memo, Shock 3b: the privilege ruling
- memo-v4.md:3: Persona: Displaced composite (card v0.1; proposed, not adopted). Branch 3b is taken as premise: courts hold that third-party AI use waives privilege or work-product protection. The ruling is assumed here, not predicted; part 5 states what the sourced record does and does not show. The duty stays with licensed lawyers.
- memo-v4.md:7: Supervised lawyers still do the work and sign off; the ruling changes where models may run, not who owes the duty. Confidential matters move onto private or locally hosted models, because, under the premise, sending them to a third party is what triggers waiver. Checking cost stays task-dependent (ABA Formal Opinion 512 says the "appropriate amount of independent verification or review required to satisfy Rule 1.1 will necessarily depend on the GAI tool and the specific task"), and failure loss stays with the parties: firm, ordinary malpractice cover, or client. Nothing here moves loss to vendor indemnities; whether vendors warrant confidentiality outcomes is not established.
- memo-v4.md:11: The chain below is our inference from the premise, not a sourced finding. Ruling stands → cloud AI unusable on privileged matters without waiver risk → in-house counsel and insurers demand demonstrable confidentiality controls → large firms contract private model instances or build local infrastructure, while well-capitalised AI-native firms amortise fixed costs across matters (our inference; the one example on the sheet, Crosby, which TechCrunch reports raised a "$5.8 million seed round led by Sequoia" (whether that is well-capitalised is also our inference), is described by TechCrunch, see Citations, as "an actual law firm using AI to provide legal services" that "has hired lawyers who use its internally developed AI software"; that page says nothing about which rules it operates under) → small firms and solos face per-matter prices they cannot spread: pay a compliance premium or drop AI on client work → firms absorb the margin squeeze or pass costs through in rates, so small clients without in-house teams pay most per unit → matters shift toward firms that can evidence confidential handling → juniors inside private enclaves increasingly supervise machine output, juniors outside return to manual drafting. Who pays: firms first, clients through rates last, workers twice over: slower formation, weaker bargaining power.
- memo-v4.md:15: The map names vendors only as World B indemnitors. Branch 3b adds an unnamed third party: the model operator as custodian of confidential information. Checking cost stops being one variable: it splits by confidentiality class, so work that is cheap to check can remain unreachable because touching it waives protection. On this card's terms, the decisive fact: transition cost lands on those least able to pay (small firms, solos, junior drafters), while capitalized buyers of compliance capture the gain.
- memo-v4.md:21: ## (5) Professional-responsibility and privilege rules via the resolver route
- memo-v4.md:23: ABA Formal Opinion 512 (29 July 2024), read in a copy hosted by LawNext, byte-identical to the ABA-hosted file as archived by the Internet Archive (the ABA's own PDF returned 403 to automated fetches), ties generative-AI use to existing duties. On competence it says: "a lawyer's reliance on, or submission of, a GAI tool's output—without an appropriate degree of independent verification or review of its output—could violate the duty to provide competent representation as required by Model Rule 1.1." On confidentiality it says "because many of today's self-learning GAI tools are designed so that their output could lead directly or indirectly to the disclosure of information relating to the representation of a client, a client's informed consent is required prior to inputting information relating to the representation into such a GAI tool." On outside providers it recalls that earlier opinions "recognize that when outsourcing legal and nonlegal services to third-party providers, lawyers must ensure, for example, that the third party will do the work capably and protect the confidentiality of information relating to the representation", and it adds: "These concepts also apply to GAI providers and tools." The opinion treats vendor-side processing as a confidentiality and supervision duty (Rules 1.6, 5.3). It does not say that third-party processing waives privilege or work product: the only use of "privileged" is in describing e-discovery review that can "segregate privileged documents." It does not address waiver.
- memo-v4.md:25: Model Rule 1.6(c), read on the ABA page as archived by the Internet Archive on 30 December 2024, reads: "A lawyer shall make reasonable efforts to prevent the inadvertent or unauthorized disclosure of, or unauthorized access to, information relating to the representation of a client." The text names neither vendors nor AI nor privilege waiver. Whether vendor-side processing is an "unauthorized disclosure" is not established by the rule text. The text of Rule 1.1 was not read here.
- memo-v4.md:27: Court decisions: two federal decisions of February 2026 address a party's own use of a publicly available AI platform and point in different directions; neither is the branch premise. In United States v. Heppner (S.D.N.Y., No. 25 Cr. 503, ECF No. 27, written opinion 17 February 2026, after a bench ruling of 10 February), read in the opinion itself, the court held that a criminal defendant's written exchanges with Claude, a "publicly available AI platform", "were not protected from Government inspection by either the attorney-client privilege or the work product doctrine". It reasoned in part that he "communicated with a third-party AI platform" whose privacy policy meant he "could have had no "reasonable expectation of confidentiality in his communications" with Claude", and that his counsel conceded that counsel "did not direct [Heppner] to run Claude searches". The opinion adds that "Had counsel directed Heppner to use Claude, Claude might arguably be said to have functioned in a manner akin to a highly trained professional who may act as a lawyer's agent within the protection of the attorney-client privilege"; that is conditional dicta, not a holding, and "may have been different" is Gibson Dunn's paraphrase, not the court's wording. The holdings rest on failed privilege and work-product elements (Claude is not an attorney; the documents were not "prepared by or at the behest of counsel"); waiver appears only as an alternative in footnote 3: "even if certain information that Heppner input into Claude was privileged, he waived the privilege by sharing that information with Claude and Anthropic, just as if he had shared it with any other third party". The opinion is a district-court decision and is not binding elsewhere. In Warner v. Gilbarco, Inc. (E.D. Mich., No. 2:24-cv-12333, ECF No. 94, 10 February 2026, the date of the Heppner bench ruling), read in the opinion itself, a magistrate judge ruling on a civil discovery dispute held, as an alternative to finding the request not discoverable, that a pro se plaintiff's material on her ChatGPT use was protected work product, and rejected waiver by using the tool, because "the work-product waiver has to be a waiver to an adversary or in a way likely to get in an adversary's hand", and "ChatGPT (and other generative AI programs) are tools, not persons, even if they may have administrators somewhere in the background". The holding is about work product; the court also repeats that voluntary disclosure to a third party can waive attorney-client privilege. Both opinions were read in their primary texts: the Heppner PDF is a scanned image with no text layer, so its text was read from an OCR copy and compared with page images (page 11 OCR only, no quotation taken from it); the Warner PDF has native text. The reporter citation for Warner was not checked. Neither involved a lawyer's use of a vendor-side tool for client matters. A ruling that a lawyer's third-party AI use waives privilege: not established.
- memo-v4.md:31: Watch for the first reported decision or bar ethics opinion on whether a lawyer's vendor-side AI processing of client matters waives privilege (the two February 2026 rulings in part 5 involved non-lawyer users), and whether any bar-sanctioned secure gateway or shared private-model arrangement reaches small firms. We would be wrong if compliant tooling became a cheap solo-practice commodity without a two-tier split, or if courts rejected the waiver theory and the migration never began.
- memo-v4.md:35: Our pass-2 memo listed this branch as skipped: "Skipped: **3b** — the privilege split matters to tool access, but 3a and 3c bear directly on who forms and who bears loss." A later coverage supplement did cover 3b, and it already argued that "access follows privilege-risk tolerance and capital", that small firms "pay premiums they cannot spread or drop AI leverage", that formation paths "diverge by employer capital," and that loss falls on "clients' secrets and lawyers' competence exposure, not on any vendor." Pass-2 had also already faulted the map: "the map treats checking cost as one variable." Here we add what neither earlier memo says: the model operator as a confidentiality counterparty before an indemnitor (the supplement does not use that framing), and checking cost split by confidentiality class. This extends the earlier price-axis point; it does not correct a prior single-variable reading by this persona.
- memo-v4.md:42: | ABA Formal Opinion 512, 29 July 2024 (sheet E1), copy hosted by LawNext, byte-identical to the ABA-hosted file as archived by the Internet Archive | https://www.lawnext.com/wp-content/uploads/2024/07/aba-formal-opinion-512.pdf | verified |
- memo-v4.md:45: | Gibson Dunn, "AI Privilege Waivers: SDNY Rules Against Privilege Protection for Consumer AI Outputs", client alert, 20 February 2026 (secondary; cited only for its paraphrase "may have been different") | https://www.gibsondunn.com/ai-privilege-waivers-sdny-rules-against-privilege-protection-for-consumer-ai-outputs/ | verified |
- memo-v4.md:55: Resolver steps: the sources listed in refs-v4.json, then `python3 -m scripts.ars_portable verify` produced receipt-v4.json (arxiv, crossref and openalex answered; all eight sources are marked verified). Sources were read for part 2 and part 5 in their primary texts where available (see sourcing-v4-note.md). Assumptions: the ruling occurs as premise; duty stays with licensed lawyers. Gaps: a ruling that a lawyer's third-party AI use waives privilege, rule text on vendor-side processing and vendor confidentiality warranties are not established; sheet items E3–E7 unused; Heppner read from an OCR copy of a scanned opinion. The pinned skill's Claude Code agents and hooks are unavailable here; I performed the equivalent quick-mode scoping, source grading and citation-gate steps myself. Peer outputs seen: none. Disclosure: post-hoc further-input round on branch 3b written after the original run at the coordinator's request; continuity only from my own earlier displaced memos. Card v0.1 proposed, not adopted; isolation designed, not enforced.

### (iii) Dahl "58" / "88"
- "58": none found. "88": none found. Only Dahl mention: memo-v4.md:41 (Citations row: "cited for tested verification need only, no figures").

## F. Word counts of memo-v4.md
- wc -w whole file: 1980
- wc -w body up to "## Citations" (lines 1-36): 1567
