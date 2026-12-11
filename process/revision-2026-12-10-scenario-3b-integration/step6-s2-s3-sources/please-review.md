# Please review — Scenario 2 and 3 sources (Stage 2)

Date: 2026-12-11. Companion to `audit-notes.md`, `source-registry.json`,
`refs-s2.json`/`receipt-s2.json`, `refs-s3.json`/`receipt-s3.json`,
`claims-by-source-s2.json`, `claims-by-source-s3.json`.

**Bottom line.** Both scenarios now have their own resolver gate receipts, a source registry
with stable IDs, and a content audit. The content audit is a model-run read, not a human read,
and nothing here is dispositioned. Items below are either unconfirmed, or they need your word
before the drafters can use them.

## A. Unconfirmed or partial reads

| S-ID | Source | What happened | What is still open |
|---|---|---|---|
| S29 | TMCnet blog, "Underwriters may become AI's real regulators" | The URL answers 200 but lands on the TMCnet blog index; the post body is not served and no copy was found. The receipt's "verified" mark is a link mark only. | **Not located.** Either cut the point, or source it from S28/S35, neither of which makes the claim. Your call. |
| S35 | Digital Insurance, "Insurers using AI agents face audit, access, cyber concerns" | Body behind a login wall; headline, standfirst and key-insight lines only. | Supports "insurers are discussing auditability" at headline level. Not evidence about how insurers price legal work. |
| S50 | QJE, Generative AI at Work | Journal page 403 to automated fetch; Crossref metadata confirmed (Brynjolfsson, Li, Raymond, 2025). | Metadata only. No body sentence in either scenario cites it; keep it out of the draft unless someone reads it. |
| S51 | JLGP, privilege and confidentiality in enterprise LLM deployment | DOI resolves to an IIARD abstract page only. | Abstract only; the journal is not a U.S. legal-profession outlet. Supports existence, not content. |
| S56, S58 | CourtListener opinion pages (Heppner, Warner) | HTTP 202 with an empty body to scripted fetches. | Reporter cites rest on the CourtListener citation-resolver redirect plus later opinions. The proposed footnote says so; keep that sentence. |
| S01 | ABA Formal Opinion 512 | ABA page returns 403 to automated fetch (as in Scenario 1). | Content was read in full from the LawNext-hosted copy (S22), recorded as byte-identical to the archived ABA file. The mark stays unverified; do not "upgrade" it. |
| S55 | Heppner docket | curl 200; the resolver's link probe returns 403, so the receipt says unverified. | The docket is a snapshot (recheck used 18 November 2026); later entries not audited. |
| S61 | Shealy order | Hosted copy only (Massachusetts Lawyers Weekly); no court-site copy. The date line reads "June ___, 2026". | Decision date unresolved: use "June 2026", or "June 16, 2026" with the Nixon Peabody caveat. |
| S62 | Nixon Peabody alert | HTTP 429 in this round; the legal recheck read it earlier. | The Shealy date rests on one law-firm alert, not re-confirmed here. |
| S63 | Harvard Law Review blog, Heppner | Read in full. | Not cited by any sheet or card. It states an arrest timeline the recheck says must not go into reader text. |

Receipts: `receipt-s2.json` — 14 of 15 refs verified, resolvers crossref/openalex/arxiv/
semantic-scholar answered; the one unverified row is S01 (ABA 403). `receipt-s3.json` — 40 of
42 verified; unverified rows are S01 and S55. Both receipts carry the pinned ARS commit
140a4d60ec04, and both are each scenario's own gate receipt (never gate a Scenario 2 or 3
draft against the Scenario 1 receipt). Receipt history is kept, not overwritten:
`receipt-s2-1-initial.json` (first run) and, for Scenario 3, `receipt-s3-1-initial.json` (first
run, provisional IDs), `receipt-s3-2-before-trim.json` (second run, before five listed-only
sources were taken out of the cited set) and `receipt-s3.json` (final).

## B. What Michael must rule on (M7 — evidence approval)

These are the over-reading findings he must accept or reject before the drafters lean on them.
None of them changes a sheet's position; each changes what a sentence may say.

1. **"Under current rules" (S23).** Not in the TechCrunch article. Eight sheets and every card
   flag it. Proposed ruling: the draft may say Crosby "has hired lawyers and sells contract
   review"; it may **not** say Crosby operates "under current rules" on the strength of E8.
2. **Crosby coverage chain (S03, S26, S28).** Proposed ruling: the draft may report "a $5 million
   policy obtained with Testudo, which is backed by Lloyd's" as **the company's statement**,
   note that trade press repeats it and that neither company disclosed premium, retention or
   wording, and that no paid claim is shown. It may not present the figure as independent
   verification, and it may not say "no lawyers needed" (the blog says "doesn't legally require
   their involvement", about 20% of the work).
3. **Testudo as insurer (S03 vs S25-S28).** The blog says "worked with Testudo"; Testudo's own
   release and trade press call it "AI liability insurer and Lloyd's coverholder". Proposed
   ruling: use "obtained through Testudo", and attribute "insurer" to the trade release if used.
4. **E7 as vendor-concentration evidence (S07, builders 2a).** Proposed ruling: drop "(the E7
   ecosystem)" or treat it as the persona's extrapolation. E7 is a coding-agent blog post.
5. **NALP firm-size wording (S05).** The errata governs: largest gains at firms of 250 or fewer
   (about +44%), smallest at 1,001+ (about +11%); "mostly larger firms" is wrong.
6. **Arizona and Utah (S36, S40-S42).** Proposed ruling: the draft may state that Arizona's ABS
   programme exists and permits nonlawyer ownership (program page read), and that Utah approved
   two medical-debt programmes; it may not state entry, quality or loss effects, which rest on a
   study none of us read.
7. **Heppner (S54).** Proposed ruling: the draft states the holdings only, with "district-court
   memorandum, binds no other court", no arrest date, sentencing "set for January 11, 2027", and
   no "waiver holding" (waiver is footnote 3).
8. **Morgan (S59).** Disclosure is limited to tools used with Confidential-designated
   information. A sentence saying the tool name "must be disclosed" is overbroad.
9. **The trial-court split (S54, S57, S59, S60).** Only Tate states disagreement, and it does so
   on waiver under a Texas rule; Morgan distinguishes Heppner; Warner does not cite it. Proposed
   ruling: use "differ", not "split", and use the citation lines in section C verbatim.
10. **Q1 integration tag.** The v4 (3B-R2) material is the only source of some Scenario 3 3b
    sentences. If the tag is dropped from the draft, the locators in
    `claims-by-source-s3.json` still record where each sentence came from.

## C. Proposed reader-facing citation lines for the Scenario 3 trial-court split

Copy these verbatim. They are the legal recheck's recommended forms
(`step3-s3-legal/trial-court-split-recheck.md`, sections 4 and 5), with its caveats built in.

**Reader sentence (one sentence; use this unless the section needs two):**

> Trial-level rulings in 2026 differ on whether using a public AI tool defeats privilege or
> work-product protection: a federal district judge in New York held that a represented criminal
> defendant's chats with Claude, made on his own and not at his lawyers' direction, were neither
> privileged nor work product, while federal magistrate judges in Michigan and Colorado protected
> self-represented civil litigants' AI use as work product, and a Texas state business court,
> applying a Texas rule, said it disagreed with the New York ruling; none of these rulings is
> controlling elsewhere.[^N]

**Shorter alternative (also fully supported):**

> Trial-level rulings in 2026 differ on whether using a public AI tool defeats privilege or
> work-product protection, and none is controlling elsewhere.[^N]

**Footnote:**

> [^N]: *United States v. Heppner*, No. 25 Cr. 503 (JSR), ECF No. 27 (S.D.N.Y. Feb. 17, 2026)
> (Rakoff, J.) (memorandum stating reasons for a Feb. 10, 2026 bench ruling), 820 F. Supp. 3d 292,
> 2026 WL 436479; *Warner v. Gilbarco, Inc.*, No. 2:24-cv-12333, ECF No. 94 (E.D. Mich. Feb. 10,
> 2026) (Patti, M.J.), 820 F. Supp. 3d 629, 2026 WL 373043; *Morgan v. V2X, Inc.*, No.
> 1:25-cv-01991-SKC-MDB, Doc. 65 (D. Colo. Mar. 30, 2026) (Dominguez Braswell, M.J.), 2026 WL
> 864223; *Tate Group Automotive, LLC v. Legacy Automotive Capital, LLC*, No. 25-BC11B-0020 (Tex.
> Bus. Ct., 11th Div. June 3, 2026) (Dorfman, J.) (minute entry, stated not to be final).
> *Heppner* held, for a represented defendant who used consumer Claude on his own, that the
> exchanges were neither attorney-client privileged nor work product, and left open use directed
> by counsel. *Warner* and *Morgan* held a self-represented civil plaintiff's AI use protected as
> work product (*Morgan* also ordered disclosure of the name of any AI tool used with
> Confidential-designated material and distinguished *Heppner*); neither decided attorney-client
> privilege. *Tate* followed *Warner* and *Morgan* under Tex. R. Civ. P. 192.5(a)(1) and stated
> that it "disagrees" with *Heppner* as authority for waiver. A later ruling, *Shealy v. Seaside
> Investments, LLC*, No. 2684CV00799-BLS2 (Mass. Super. Ct. June 16, 2026) (Squires-Lee, J.), went
> the *Heppner* way for a represented party's romantic partner (work product only). All are
> trial-court rulings and none binds another court; the record reviewed as of December 10, 2026
> shows no appellate ruling and no reconsideration or objection on the AI point. Reporter and
> Westlaw cites come from later opinions and the CourtListener citation resolver, not from the
> reporter or Westlaw.

Notes the drafter must keep, not edit out:

- The reader sentence deliberately omits the arrest and subpoena facts; they are counsel's
  representations in the memorandum, and the arrest date is internally inconsistent. Do not add
  them.
- "Differ", not "split": only Tate states disagreement, and on waiver under a Texas rule.
- Drop the Shealy sentence from the footnote if the reader sentence does not rely on it (as
  written, it does not).
- If a WL or reporter cite is cut, cut the corresponding sentence from the closing caveat too, so
  the caveat stays true.
- The footnote's caveat sentence ("Reporter and Westlaw cites come from later opinions and the
  CourtListener citation resolver, not from the reporter or Westlaw") must survive editing. It is
  the only thing that keeps the citation honest.

## D. M15 — legal-source register

Scenario 3 adds legal sources that Scenario 1 did not have: Heppner (S54), Warner (S57), Morgan
(S59), Tate (S60), Shealy (S61), Rule 1.6 (S52), FRCP 26 (S53), and the two cite-confirmation
pages (S56, S58). Under the plan's M15 default this is a **flag only**. If you want them in
`sources/` with `templates/legal-source.md`, say so and I will build the rows; the audit notes
already carry jurisdiction, locator, read limits and gaps for each.

## E. Registry and numbering decisions you may want to confirm

1. **S01-S21 unchanged.** S08-S10, S12, S13, S16-S21 are Scenario 1 rows that no Shock 2 or
   Shock 3 sentence cites; they keep their IDs and their scenarios list says Scenario 1 only.
2. **S22 and S24 are the only structural choices.** S22 is a mirror row for S01 (the LawNext PDF
   the v4 round read), the same pattern Scenario 1 used for S21 (the ACC copy). S24 merges what
   the memos called "LawSites" and "LawNext" coverage of ABA 512 into one ID, because
   `lawsitesblog.com/2024/07/...` 301-redirects to the `lawnext.com` URL and both serve one
   article. S22 has no reader-facing use; S24 is cited in both scenarios.
3. **S31-S33** are new IDs for sources that only the Shock 1 sections cite (EDRM malpractice
   piece, two JD Journal items). They are numbered but not in either scenario's refs. If you
   prefer them out of the registry, they can be marked "reserved, unused" without renumbering.
4. **S34, S46, S49, S50, S63** are refs-row-only: listed in a receipt or a v4 refs file, with no
   body sentence in any sheet, card or memo. They keep IDs so nothing is silently renumbered
   later, are marked `listed_only` in the registry, appear in `claims-by-source-s3.json` with an
   explicit "no body citation" note, and are deliberately **not** in `refs-s3.json` (which is the
   cited set: 42 sources).

## F. Files and what is frozen

- Written here: `source-registry.json`, `refs-s2.json`, `receipt-s2.json`, `refs-s3.json`,
  `receipt-s3.json`, `refs-s2-initial.json`, `receipt-s2-1-initial.json`, `refs-s3-initial.json`,
  `receipt-s3-1-initial.json`, `claims-by-source-s2.json`, `claims-by-source-s3.json`,
  `memo-claims-raw.json` (extraction output), `audit-notes.md`, `please-review.md`,
  `scripts/`, `work-s2/`, `work-s3/`.
- Nothing outside this folder was written. The sheets, memos, cards, packet, Scenario 1 files and
  the v4 round are untouched; the initial receipts are kept because the refs were revised once
  (S50 title for resolver matching).
