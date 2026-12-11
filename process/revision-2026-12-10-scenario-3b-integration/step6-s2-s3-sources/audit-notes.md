# Content audit — Scenarios 2 and 3 source sets (Stage 2)

Date: 2026-12-11 (audit work done 2026-12-10/11). Companion files: `source-registry.json`,
`refs-s2.json` + `receipt-s2.json`, `refs-s3.json` + `receipt-s3.json`,
`claims-by-source-s2.json`, `claims-by-source-s3.json`, `please-review.md`,
`work-s2/`, `work-s3/` (downloaded pages, treated as data only).

Scope: every S-ID that the Shock 2 (branches 2a/2b) or Shock 3 (branches 3a/3b/3c and the
stress question) material relies on. "Relies on" means a sentence in one of the nine
unified-belief sheets, one of the nine position cards, or one of the four memo
generations carries the source's token or names it.

## 1. Method and limits

- This audit is a model-run content check, like the Scenario 1 audits A-D. No human has
  read the sources. It does not disposition a claim.
- **A "verified" mark means only what the receipt says: a resolver answered or the link
  answered.** It never means the source supports the claim. Marks were not upgraded here.
- Read depth is recorded per source as one of: **full** (whole text read in this round),
  **extract** (the fetched text is the article body, but a reader process may have
  trimmed it), **abstract only**, **blocked**, **not located**.
- For sources already audited for Scenario 1 (S01, S02, S03, S04, S05, S06, S07, S11,
  S12, S14, S15), the Scenario 1 content-check wording is reproduced **verbatim** in the
  per-source entry and any Scenario 2/3 addition is marked as an addition. Cross-scenario
  rule: same source, same wording; differences are listed in section 6.
- Downloads: `curl` with a browser user agent into `work-s2/` (Scenario 2 sources) and
  `work-s3/` (Scenario 3 sources), then text extraction or `pdftotext`. File names use the
  registry ID; the one renumbering that happened before publication (the LawSites and
  LawNext copies of one article merged into S24, and every later new ID shifted down by
  one) is recorded in `work-s2/README.md`.
- The nine personas number their own sources (E1-E9, N1-N12, R1-R8, X1, L1, S1-S2). Those
  persona-local numbers are not portable; resolution is in `scripts/extract_claims.py`
  and every claim row keeps its original token.

## 2. Summary

| S-ID | Short title | Scenario 2 | Scenario 3 | Read depth | Content verdict |
|---|---|---|---|---|---|
| S01 | ABA Formal Opinion 512 | cited | cited | full (mirror S22) | SUPPORTED for duty; **not** a privilege source |
| S02 | Dahl et al., Large Legal Fictions | – | cited | extract (journal) | SUPPORTED for the finding; cost/volume inferences not in source |
| S03 | Crosby blog, Building safer lawyer agents | cited | cited | full | SUPPORTED as company's own claim |
| S04 | NALP 2025 recruiting release | cited | cited | full | SUPPORTED on figures; no AI cause |
| S05 | NALP lateral hiring | cited | cited | full | SUPPORTED on 16.4%; firm-size phrasing wrong |
| S06 | TRI LFFI Q3 2026 | – | cited (background) | extract | figures correct; no causal AI effect |
| S07 | Thoughtworks, Jev | cited | cited | extract | SUPPORTED for Jev; legal use is extrapolation |
| S11 | Masanet et al., data-center energy | – | cited (mark only) | abstract only | existence only |
| S14 | Luccioni et al., Power Hungry | – | cited (mark only) | full (arXiv) | core supported; "siting" gloss not in paper |
| S15 | Amoore, Cloud geographies | cited | cited | abstract only | existence only |
| S22 | ABA 512 LawNext mirror | cited | cited | full | same text as S01 |
| S23 | TechCrunch, Crosby launch | – | cited | full | "with lawyers" supported; **"under current rules" not in source** |
| S24 | Ambrogi, first ABA ethics ruling | cited | cited | full | SUPPORTED as secondary reporting |
| S25 | Business Wire/Testudo release | cited | cited | full | existence of cover; **no dollar limit** |
| S26 | Artificial Lawyer, Crosby interview | cited | cited | full | $5m and Testudo/Lloyd's as company statements |
| S27 | Reinsurance News, Testudo/Crosby | – | cited | full | existence, insurer-side; no dollar limit |
| S28 | Insurance Business, Lloyd's-backed cover | – | cited | full | $5m reported; terms undisclosed |
| S29 | TMCnet blog, underwriters as regulators | cited | – | **not located** | redirect to blog index; content unconfirmed |
| S30 | Cimplifi, Stepping Up to the Plate | cited | – | full | duty themes; not about insurers |
| S31 | EDRM, Malpractice Insurance for AI Errors | – | – | full | Shock 1 only; not cited here |
| S32 | JD Journal, NALP summer offers | – | – | full | Shock 1 only; not cited here |
| S33 | JD Journal, Q3 2026 market | – | – | full | Shock 1 only; not cited here |
| S34 | TechTimes, Harvey $550M | – | listed only | full | not cited in any body sentence |
| S35 | DIG-IN, insurers using AI agents | cited | – | **blocked** (teaser) | headline/standfirst only |
| S36 | Arizona Judicial Branch ABS | – | cited | full | ABS program described; not the court order |
| S37 | Above the Law, Heppner/Warner | – | cited | full | commentary; imprecise on Warner's judge |
| S38 | Above the Law, ChatGPT discoverable | – | cited | full | commentary; accurate case description |
| S39 | Ambrogi, gen-AI ethics compendium | cited | – | full | compilation compiled with an AI tool |
| S40 | Ambrogi, Arizona 2020 | – | cited | full | reports the order eliminating Rule 5.4 ban |
| S41 | Ambrogi, Stanford five-year study | – | cited | full | study's existence and findings as reported |
| S42 | Ambrogi, Utah sandbox | – | cited | full | two medical-debt programs approved |
| S43 | Ambrogi, Norm Ai $50M | – | cited | full | funding and firm launch as reported |
| S44 | Ambrogi, General Legal | – | cited | full | founding as reported |
| S45 | Ambrogi, TR/Georgetown report | cited | cited | full | coverage of a forecast, not a finding |
| S46 | ATL, 10th Circuit AI rules | – | listed only | full | no body citation |
| S47 | ATL, Content and Context | – | cited | full | client-side AI use in litigation |
| S48 | JD Supra, AI Conversations Discoverable | – | cited | full | commentary on discoverability |
| S49 | JD Supra, Texas filing verification | – | listed only | full | no body citation |
| S50 | QJE, Generative AI at Work | – | listed only | **blocked** | metadata confirmed at Crossref only |
| S51 | JLGP, privilege in enterprise LLM use | – | cited | **abstract only** | framing only; full text not obtained |
| S52 | ABA Model Rule 1.6 (archive) | – | cited | full (dossier) | rule is not about AI or waiver |
| S53 | FRCP 26 (Cornell LII) | – | cited | full (dossier) | discovery rule; says nothing about waiver |
| S54 | Heppner, ECF 27 | – | cited | OCR + page images | holdings confirmed; caveats below |
| S55 | Heppner docket | – | cited (mark) | full (snapshot) | later history only |
| S56 | CourtListener Heppner page | – | cite support | **blocked** (202) | reporter cite confirmed via redirect |
| S57 | Warner, ECF 94 | – | cited | full | holding confirmed with caveats |
| S58 | CourtListener Warner page | – | cite support | **blocked** (202) | reporter cite confirmed via redirect |
| S59 | Morgan, Doc 65 | – | cited | full | holding confirmed; **disclosure is narrower than the card says** |
| S60 | Tate minute entry | – | cited | full | confirmed; expressly not final |
| S61 | Shealy order | – | cited (optional) | full (hosted copy) | confirmed; date unresolved |
| S62 | Nixon Peabody alert on Shealy | – | cited (date) | not re-fetched (429) | date source only |
| S63 | Harvard Law Review blog, Heppner | – | listed only | full | no body citation; states an arrest date the recheck says not to repeat |
| S64 | Gibson Dunn alert, Heppner | – | cited | full | supports only its own paraphrase |
| S65 | Bloomberg Law commentary | – | cited | full | supports "later rulings protect chat use" |

## 3. Scenario 2 sources

### S01 — ABA Formal Opinion 512 (2024)

**Claimed by the sheets/cards.** The duty anchor: ABA guidance ties AI use to competence and
independent verification or review; the sign-off is lawful only if the checker keeps real
distance; the duty stays with the lawyer. Every occurrence carries **unverified**.

**Scenario 1 wording (verbatim, audit-A).** "Overall: the core attribution (competence plus
independent verification/review, supervisory responsibility remaining with lawyers,
task-dependent review level) is SUPPORTED by the primary text; 'regardless of price' and
'loss allocation' glosses go beyond it."

**Scenario 2/3 addition.** The v4 round read the opinion in full from the LawNext mirror
(S22); the dossier records that copy as byte-identical to the archived ABA file. The opinion
does **not** discuss privilege, waiver or work product: its single use of "privileg" is an
e-discovery sentence (dossier-S1 1.3, cross-checked in `work-s3/S22.pdf`). It also carries a
conditional informed-consent passage (fn. 34) that the sheets omit; a claim that it "requires
client consent for any AI use" overstates it.

**Verdict.** Duty attribution SUPPORTED. Do not cite S01 in either scenario for any
privilege or waiver point. The mark stays unverified because the ABA URL returns 403.

### S03 — Crosby blog, "Building safer lawyer agents" (9 November 2026)

**Claimed.** A $5 million policy for Crosby's agents; the company's own claim; scope,
exclusions, limits and paid claims not established; Testudo "backed by Lloyd's of London".

**Scenario 1 wording (verbatim, audit-A).** "Overall: SUPPORTED as a company's own claim of
$5M coverage and reduced lawyer oversight; the stated limits (no exclusions, no paid claims,
no independence) hold, and the insurer wording ('insurer, Testudo') is slightly stronger than
the page."

**Scenario 2/3 addition.** The post's test is tasks that do not "legally require their
involvement" (about 20% of the work its lawyers used to do), not "do not need lawyers". Three
Daniels sentences circulating in trade press ("without human oversight", "as soon as the
policy went into effect on Nov 3...", "once regulations change...") are **not in the blog text
as retrieved**; do not attribute them to it. The blog says the policy took effect "at the
start of November".

**Verdict.** SUPPORTED as above. For Scenario 2 the sentence "E3's claimed $5M of AI-agent
coverage... is the company's own claim" is accurate and is now corroborated in kind (not in
independence) by S25/S26/S27/S28.

### S04 — NALP 2025 recruiting release (26 January 2026)

**Claimed.** Flat 2L offer volume (+0.4%), employer-sponsored share about 80%, average 2L
summer class per office 8 vs 9; no AI cause.

**Scenario 1 wording (verbatim, audit-B).** "Overall: well supported on every number; two
wording problems (the 'flat-to-lateral' slip, and 'shrinking offices' blurring class size
with offer totals). Note the memos label E4 'unverified'; the release is a primary NALP
document and the figures check out."

**Scenario 2/3 addition (dossier-S3 Source 1).** Figures confirmed; "AI" not found in the
text; the release blends office and firm data (the office figure is per individual office);
the median offers per office is given as an all-time low of four, which the sheets do not
use. Scenario 3 uses E4 only for junior-hiring context.

### S05 — NALP lateral hiring (May 2026)

**Claimed.** Lateral hiring up about 16% from 2024 to 2025; laterals move existing lawyers,
do not create new ones; no AI cause.

**Scenario 1 wording (verbatim, audit-B).** "Overall: the 16% figure is exact;
'mostly/concentrated in larger firms' is wrong in direction; 'do not create new lawyers' is
the project's gloss, not NALP's finding."

**Scenario 2/3 addition (errata-E5).** NALP: firms of 250 or fewer lawyers saw the largest
gains (about +44%) against about +11% at firms of 1,001 or more, on 305 responding offices.
The evidence sheet's "mostly larger firms" is wrong and the v4 memos already carry the
correction. NALP does not define "lateral", so "laterals move existing lawyers" is the
persona's inference (sourcing-v4-note C15).

### S07 — Thoughtworks, Jev (12 October 2026)

**Claimed.** Jev's existence as a cheap "confidence gate" in a coding-agent workflow; no size
or accuracy figures.

**Scenario 1 wording (verbatim, audit-A).** "Overall: SUPPORTED for Jev's creator, September
2026 launch and confidence-gate/cheapness framing, and for the absence of size/accuracy
figures; the legal 'gate' use is the memos' extrapolation, not in the source."

**Scenario 2 addition.** Builders 2a opens "Supervised lawyers use widely deployed vendor
models (the E7 ecosystem)". That is an extrapolation: E7 is a blog post about a coding-agent
harness, not evidence about law-firm vendor concentration. Flagged as an over-reading risk.

### S15 — Amoore, Cloud geographies

**Claimed (environmental critics 2a).** "EDITED cites Amoore, N4, verified via index,
existence only" for the point that shared infrastructure concentrates costs, water and siting
away from users.

**Scenario 1 wording (verbatim, audit-C).** "Overall: existence and general geopolitical
relevance supported; 'reorders sovereignty' is a paraphrase beyond the abstract. The memo's
own 'unverified' label is contradicted by the DOI resolving and by Crossref. Also note S15's
year in refs.json is 2016; the print issue is 2018."

**Verdict.** The citation is honest at "existence only". The specific claim (costs, water and
siting concentrate away from users) is not in the abstract and is the persona's own argument.

### S22 — ABA Formal Opinion 512, LawNext-hosted PDF copy

Mirror row for S01, created because the v4 round reads this copy and the live ABA page returns
403 to automated fetch. Read: full text, 59,439 characters via `pdftotext`. The dossier records
it as byte-identical to the archived ABA file (`dossier-S1` 1.1-1.2). Registry note: same
source as S01; content-check wording is the S01 wording.

### S24 — Ambrogi, "In First Ethics Ruling on Gen AI..." (30 July 2024)

**Claimed.** Builders and displaced cite it as "LawSites' reporting on the opinion"; power
critics list it among secondary accounts "verified as links only, content not read";
environmental critics and hawks cite "LawNext coverage" of the same ruling.

**Read.** Full article (`work-s2/S24.txt`). The `lawsitesblog.com` URL 301-redirects to the
`lawnext.com` URL, which serves a page titled "LawSites" — one article, one ID.

**Source says.** "lawyers need not become experts in the technology, but must have a
reasonable understanding of the capabilities and limitations of the specific generative AI
technology the lawyer might use"; quotes the opinion: "lawyers should never rely on or submit
AI-generated output 'without an appropriate degree of independent verification or review of
its output'"; and "What that appropriate level of review is will depend on the tool being used
and the task being performed."

**Verdict.** SUPPORTED as secondary reporting of S01's competence and independent-review
content. It does not add anything the opinion does not say, and it is not a source for the
"insurer as regulator" chain. Over-reading risk: the two hostnames and the "LawSites" /
"LawNext" labels in the memos made one article look like two corroborating accounts.

### S25 — Business Wire / Yahoo Finance, Testudo release (25 November 2026)

**Claimed.** Displaced cites it as a link-verified row "in the same coverage story",
establishing none of the open facts.

**Read.** Full release (`work-s2/S25.txt`, carried as a paid press release).

**Source says.** "Testudo, the specialist AI liability insurer and Lloyd's coverholder, has
insured the agents of Crosby, a New York-based AI-native law firm." Lloyd's of London backed
coverage. **No dollar figure appears**; the only million figure is Crosby's "$60 million
Series B funding round in March 2026".

**Verdict.** SUPPORTED as an insurer-side statement that cover exists. It is **not** a source
for the $5 million figure, the scope or paid claims, and it is Testudo's own release, not an
independent check. Dated 25 November 2026; it precedes the Reinsurance News (27 November) and
Insurance Business (4 December) reports.

### S26 — Artificial Lawyer, Crosby interview (10 November 2026)

**Claimed.** Artificial Lawyer interview as a link-only row in the coverage story.

**Read.** Full article (`work-s2/S26.txt`).

**Source says.** "Crosby has secured a $5m insurance policy covering the work of its paralegal
agents." "The policy is with Testudo and underwritten by Lloyd's of London." "The policy took
effect at the start of November. It covers agents handling legal tasks under the supervision of
an attorney, and agents doing paralegal work on their own." Also a 94% escalation-accuracy
claim and the statement that human review time "has already fallen to 0 for 20% of our preexisting
legal tasks", both company figures.

**Verdict.** SUPPORTED for the $5m, the insurer relationship and the effective date, as a trade
interview reporting company statements. It goes further than the blog on coverage scope; it is
still not independent verification of policy terms, and it gives no exclusions, limits or
claims history. This is the most useful Scenario 2 source after S03 for the coverage chain, and
the drafter may use it instead of the broken S29 link.

### S29 — TMCnet blog, "Underwriters may become AI's real regulators"

**Claimed.** Safety community 2a: trade commentary on underwriters becoming AI's real
regulators, link-check only, "direction of discussion, not findings".

**Read.** **Not located.** The URL returns HTTP 200 but lands on
`https://www.tmcnet.com/tmcnet/blogs.aspx`, the blog index; the post body is not served and no
copy was recovered (`work-s2/S29.html` is the index page). The receipt marks the row verified
on the link; that mark is now misleading.

**Verdict.** CONTENT NOT CONFIRMED. Treat as "not located" (the memo's own caution, "link-check
only", is the correct fallback). If Scenario 2 wants the "underwriters as regulators" point, cite
S28 or S35 instead, or cut it. Recorded in `please-review.md`.

### S30 — Cimplifi via JD Supra, "Stepping Up to the Plate"

**Claimed.** Power critics list it among secondary accounts, content not read.

**Read.** Full post (`work-s2/S30.txt`).

**Source says.** A practitioner post organised around "six common duty themes" from ABA, state
bar and court guidance, with "ABA Formal Opinion 512 ... mandates these same six duty themes".
No insurer, pricing or loss-allocation content.

**Verdict.** SUPPORTED as duty-theme commentary. It does not support any claim about insurers,
malpractice pricing or claim payment; if the draft needs that, S28/S35 are the sources.

### S35 — Digital Insurance (DIG-IN), "Insurers using AI agents face audit, access, cyber concerns"

**Claimed.** Safety community 2a: trade commentary on insurer audit/access/cyber exposure,
"direction of discussion, not findings".

**Read.** **Blocked at the body.** Headline, standfirst, byline and the key-insight lines are
readable (`work-s2/S35.txt`); the article body sits behind a login wall. Readable text: "Key
insight: Insurers need greater awareness of what their AI agents are doing"; "Forward look:
Insurers should look at transparency, auditability"; and the standfirst linking the piece to
Crosby's purchase.

**Verdict.** PARTIALLY READ. Supports "insurers are discussing auditability of their own AI
agents" at headline level only. It does not support any statement about how insurers price
legal work, and it is not evidence for the insurer-as-regulator mechanism.

### S39 — Ambrogi, "A Compendium of Legal Ethics Opinions on Gen AI"

**Claimed.** Humanists 2a: "the gen-AI ethics compendium" used "only at the reporting level".

**Read.** Full article (`work-s2/S39.txt`, served from the lawnext.com URL).

**Source says.** A compilation of state ethics opinions on generative AI, assembled with an AI
research agent (the article says so in its own framing), presented as a reading list, not as
analysis.

**Verdict.** SUPPORTED as a secondary compilation. Over-reading risks: it is AI-assembled, it
summarises opinions rather than quoting them in full, and it is not a source for what any
particular state requires.

### S45 — Ambrogi, Thomson Reuters / Georgetown report coverage (January 2025)

**Claimed.** Humanists 2b: "the business-model pressure is reported, not proven, by verified
LawNext coverage (N8) of the Thomson Reuters/Georgetown report framing 2024 as the beginning
of the end for the traditional law-firm business model — coverage of a forecast, not a forecast
verified."

**Read.** Full article (`work-s3/S45.txt`).

**Source says.** "2024 was a pivotal year for law firms, marking the beginning of the end for
the traditional law firm business model and perhaps also of the billable hour"; quotes the
report: "the genie is out of the bottle ... set to only accelerate".

**Verdict.** SUPPORTED as coverage of a forecast in a vendor-sponsored report. The forecast is
not a finding; the sheet's wording is already correct. Do not let the draft import the forecast
as evidence of what happened.

## 4. Scenario 3 sources

### S02 — Dahl, Magesh, Suzgun and Ho, "Large Legal Fictions" (2024)

**Claimed.** Truth defenders 3b ("legal hallucinations are documented") and builders/safety cards
use it for the persistence of verification pressure; the sheets also say the paper is not about
privilege or cost.

**Scenario 1 wording (verbatim, audit-A).** "Overall: the core finding (public LLMs hallucinated
on U.S. federal case-law questions at 58-88%, varying by task and court) is SUPPORTED; several
memos stretch it to cost, volume and gate-related inferences it does not contain."

**Scenario 3 addition (dossier-S1 section 4).** The v4 round read the journal text: the
"between 58% (ChatGPT 4) and 88% (Llama 2)" line is in section 1; the tested models are 2023-era
general models, closed-book, federal case law only. The paper says nothing about privilege,
waiver, enterprise deployment or inference cost. Contrast to keep separate: ABA Formal Opinion
512 fn. 14 cites a **different** study (17%-33% for legal-research products); the Dahl figures
must not be attributed to the ABA.

**Verdict.** SUPPORTED for "legal hallucinations are documented" and for the rate range. Not a
source for private-model accuracy, privilege risk, cost, or volume effects.

### S06, S11, S14 — evidence-sheet and Shock 1 sources used only as marks in Scenario 3

Three reused IDs appear in Scenario 3 material only as verification marks or background, never
as the basis of a substantive sentence. Their Scenario 1 content-check wording is carried
verbatim and needs no Scenario 3 addition:

- **S06 — Thomson Reuters Institute, LFFI Q3 2026.** Scenario 1 wording (audit-B): "Overall:
  figures correct; the 'weakening demand growth' phrasing in one memo is overstated for the
  quarter. Not read: the PDF figures themselves." Scenario 3 use: the safety-community card lists
  it as background only (R8), "not used in 3b argument".
- **S11 — Masanet et al., data-center energy.** Scenario 1 wording (audit-C): "Overall:
  existence/title claim supported; the hawks' 'establishes ... measured policy object' is stronger
  than an abstract-level reading allows (body unread, Science page 403)." Scenario 3 use: a marks
  line only.
- **S14 — Luccioni, Jernite and Strubell, Power Hungry Processing.** Scenario 1 wording (audit-C):
  "Overall: the core (physical deployment cost, generative vs task-specific) is supported; the
  'watt bill' and especially the 'siting decision made away from the user' gloss go beyond the
  paper." Scenario 3 use: the environmental-critics card and v4 memo cite it for "energy and
  carbon per 1,000 inferences" and mark the wider channel as their own inference — which matches
  the paper.

### S23 — TechCrunch, Crosby launch (17 June 2025)

**Claimed by eight sheets and cards.** "Crosby operates with lawyers under current rules."

**Read.** Full article (`work-s2/S23.txt`, 6,489 characters of body; dossier-S3 Source 3 also
read it in full).

**Source says.** "Crosby is an actual law firm using AI to provide legal services"; "Crosby has
hired lawyers who use its internally developed AI software"; "with human overseers"; "$5.8
million seed round led by Sequoia"; soft-launched in January 2025. Searched the text for
"current rules", "regulat", "ethic", "supervis", "licens", "rule": **not found**.

**Verdict.** "Operating with lawyers" SUPPORTED; **"under current rules" NOT IN SOURCE** — it
is the outline's gloss. This is the single largest over-reading in the Scenario 3 set, and every
sheet repeats it. Recommended wording for the draft: "Crosby, a Sequoia-backed firm that has
hired lawyers and sells contract review, launched in June 2025" — no "under current rules".
Also: the article shows no rule change, no outcomes and no quality measure, and the under-an-hour
claim is the company's promise.

### S27 — Reinsurance News, Testudo / Crosby (27 November 2026)

**Claimed.** Safety community 3c: trade coverage of the same arrangement, "link only", not
confirmation of the figure.

**Read.** Full article (`work-s2/S27.txt`).

**Source says.** "Testudo, the specialist artificial intelligence (AI) liability insurer and
Lloyd's coverholder, has insured the agents of Crosby"; "considered the biggest specialist
insurer of standalone AI liability insurance for US companies, according to the firm, has
issued policy protection for Crosby backed by Lloyd's of London". No dollar figure.

**Verdict.** SUPPORTED for existence, insurer-side and repeated by trade press; no figure, no
terms. Confirms that "Testudo as insurer" is a trade-press description, while the blog itself
says only "worked with Testudo".

### S28 — Insurance Business, "Law firm gets Lloyd's-backed cover..." (4 December 2026)

**Claimed.** Safety community 3c lists it among trade coverage, not confirmation.

**Read.** Full article (`work-s2/S28a.txt`; the `/us/` URL with item 599950 serves an article
with the same headline and was saved as `S28b`).

**Source says.** "It now has a $5 million policy backed by Lloyd's of London capacity." "It
worked with Testudo, a Lloyd's coverholder that specializes in AI liability, to insure the
output of its 'paralegal agents.'" "The cover started on November 3." "Neither company has
disclosed the premium, the retention or the full policy wording." "Testudo's standard
generative AI liability form is written on a claims-made basis." The 94% figure "is Crosby's
own figure and has not been independently audited."

**Verdict.** SUPPORTED for what trade press reports, including the explicit statement that terms
are undisclosed. Still traces to Crosby and Testudo statements. Note the date discrepancy with
the blog ("start of November" vs 3 November) is compatible.

### S34 — TechTimes, Harvey $550M (9 September 2026)

**Claimed.** Power critics edited receipt row N12 only; no body sentence.

**Read.** Full article (`work-s2/S34.txt`): Harvey closed a $550 million round, valued at
$15.6 billion, "bets that the only way to responsibly handle privileged client communications
at scale is to own the model stack end to end".

**Verdict.** Read; not cited. If a Scenario 3 draft wants the "vendor owns the model stack for
privileged data" point, this piece supports it as reported company positioning, not as fact.

### S36 — Arizona Judicial Branch, Alternative Business Structure page

**Claimed.** Builders/displaced/disruptors 3c: "link-verified anchor" only; Arizona/Utah
reform claims remain not established.

**Read.** Full page (`work-s3/S36.txt`).

**Source says.** "An alternative business structure, or ABS, is a business entity that includes
nonlawyers who have an economic interest or decision-making authority in a firm and provides
legal services in accord with Supreme Court Rules 31 and 31.1(c)." "Nonlawyers may partner with
lawyers. Nonlawyers may own, have an economic interest in, manage, or make decisions in, an
Alternative Business Structure ... Lawyers will be permitted to split fees." Only lawyers and
individuals licensed or certified by the Arizona Supreme Court may provide legal services.

**Verdict.** SUPPORTED for the existence and shape of Arizona's ABS programme. Limits: it is an
undated court program page, not the rule text or the order; it says nothing about AI-native
firms, outcomes, entry effects or loss allocation. The sheets' caution is correct and can now be
narrowed: the programme itself is documented; its effects are not.

### S37 — Above the Law, "The Heppner And Warner Rulings..." (March 2026)

**Claimed.** Builders, displaced, disruptors 3b: "coverage of adjacent Heppner and Warner
rulings", links only.

**Read.** Full article (`work-s3/S37.txt`).

**Source says.** "a ruling on the same day of the Heppner decision by a federal district court
judge in Michigan appeared to reach a contrary result. But did it?" It then argues the Warner
denial rests first on relevance and proportionality, so the AI point is alternative reasoning.

**Verdict.** SUPPORTED as commentary, with two imprecisions: Warner was decided by a **magistrate
judge** (Patti, M.J.), not a district judge; and the motion was "DENIED AS UNTIMELY, except as
specified below", not simply denied. Scenario 3 should not copy ATL's characterisation; use S57.

### S38 — Above the Law, "Does Asking ChatGPT A Legal Question Make It Discoverable?"

**Claimed.** Builders, displaced, disruptors 3b: "discoverability of ChatGPT legal questions",
link only.

**Read.** Full article (`work-s3/S38.txt`).

**Source says.** Describes Heppner (Rakoff, S.D.N.Y.; 31 documents; consumer Claude) and Warner
("Magistrate Judge Anthony P. Patti of the Eastern District of Michigan") and the pro se versus
represented distinction.

**Verdict.** SUPPORTED as commentary; accurate on the judge titles. Secondary only.

### S39 — Ambrogi gen-AI ethics compendium — see S39 in section 3 (cited in Scenario 2).

### S40 — Ambrogi, "Arizona Is First State To Eliminate Ban On Nonlawyer Ownership" (2020)

**Claimed.** Environmental critics and hawks cite it (with S41-S43) as coverage that "the
reforms happened and were studied", outcomes open.

**Read.** Full article (`work-s3/S40.txt`).

**Source says.** Reports an Arizona Supreme Court order "eliminating professional conduct rule
5.4, the rule that bars nonlawyers from sharing in legal fees or having an economic interest in
a law firm. It creates a new class of authorized practitioners, 'alternative business
structures,' that would have to be licensed by the court", plus licensing of legal
paraprofessionals.

**Verdict.** SUPPORTED as coverage of the order. The order itself was not read; the page is
dated 2020, and later rule amendments are outside it.

### S41 — Ambrogi, "Five Years After Reform: Stanford Study..." (June 2025)

**Claimed.** "The reforms happened and were studied"; outcomes not established.

**Read.** Full article (`work-s3/S41.txt`).

**Source says.** Reports the Stanford Rhode Center report "Legal Innovation After Reform: Five
Years of Data on Regulatory Change"; "liberalization has spurred innovation and benefitted
consumers and small businesses"; "Arizona experiencing explosive growth while Utah has undergone
substantial contraction".

**Verdict.** SUPPORTED as coverage of a study. Outcome claims rest on the study, which was not
read; the article itself says the report finds both promise and complexity. Do not turn "explosive
growth" into an entry or quality finding.

### S42 — Ambrogi, "Utah Sandbox OKs Two Programs..." (2021)

**Claimed.** Coverage that Utah's sandbox exists.

**Read.** Full article (`work-s3/S42.txt`).

**Source says.** Two non-profit programmes approved; "the first in the nation to empower
non-lawyers to give limited-scope legal advice about medical debt"; one is a community health
worker pilot at Holy Cross Ministries.

**Verdict.** SUPPORTED for the approvals; scope is medical-debt advice, not AI-native firms.

### S43 — Ambrogi, "Norm Ai Raises $50 Million from Blackstone..." (November 2025)

**Claimed.** Environmental critics 3c: "a funding fact as reported", not an outcome.

**Read.** Full article (`work-s3/S43.txt`).

**Source says.** "Norm Ai ... has secured an additional $50 million investment from asset
management firm Blackstone and is launching Norm Law LLP, which it describes as an AI-native law
firm initially focused on financial services clients."

**Verdict.** SUPPORTED as reported funding and launch. Company's own description; no quality or
outcome evidence.

### S44 — Ambrogi, "From Product to Practice ... General Legal" (July 2026)

**Claimed.** Humanists 3c: verified coverage of another entrant, "as reported coverage".

**Read.** Full article (`work-s3/S44.txt`).

**Source says.** General Legal is "an AI-native law firm he cofounded and leads as CEO", founded
by Casetext's former CTO, on the premise of rebuilding the firm rather than retrofitting AI.

**Verdict.** SUPPORTED as reported founding. Interview, company statements.

### S45 — Ambrogi, TR/Georgetown coverage — see section 3 (cited in both scenarios).

### S47 — Above the Law, "Content And Context Matter When Your Clients Use AI" (October 2026)

**Claimed.** Truth defenders 3b: "client-side AI use", link only.

**Read.** Full article (`work-s3/S47.txt`).

**Source says.** Warns that clients use AI without telling counsel; "the applicability of
work-product protection depends on the stage of litigation and the status of the AI user";
discusses Morgan and the represented/pro se distinction.

**Verdict.** SUPPORTED as commentary; secondary.

### S48 — JD Supra, "AI Conversations Are Becoming Discoverable Evidence"

**Claimed.** Truth defenders 3b: discussion of AI conversations becoming discoverable evidence,
link only.

**Read.** Full post (`work-s3/S48.txt`).

**Source says.** Practitioner commentary on a federal ruling; frames discoverability as turning
on user status and stage of litigation.

**Verdict.** SUPPORTED as commentary; secondary. Note it is practitioner commentary on a ruling,
not the ruling.

### S50 — QJE, "Generative AI at Work"

**Claimed.** Safety community edited receipt row N11 only; no body citation; the sheet itself
records that the resolver did not confirm it.

**Read.** **Blocked.** The journal page returns 403 to automated fetch. Crossref returns the DOI
record: "Generative AI at Work", *Quarterly Journal of Economics*, Brynjolfsson, Li and Raymond,
2025. Title in the registry is the article title alone (an author-prefixed title defeated the
resolver's title match; after the correction the DOI resolves as verified).

**Verdict.** Metadata confirmed; content not read. Not cited in any body sentence in either
scenario. If the draft wants a workplace-productivity source, it needs a read first.

### S51 — JLGP, "Reviewing Legal Privilege and Confidentiality Challenges in Enterprise Deployment of LLMs"

**Claimed.** Truth defenders 3b: "privilege and confidentiality in enterprise LLM deployment",
link only.

**Read.** **Abstract only.** The DOI resolves to an IIARD abstract page; the full text is not
served. Abstract says the paper "reviews the doctrinal, regulatory, and practical challenges
that had emerged through 2025 as courts, bar associations, regulators, and insurers confronted
the collision between generative AI tools and traditional confidentiality" frameworks.

**Verdict.** ABSTRACT ONLY. Supports only that such a review exists. Not a source for any
specific holding, and its journal is not a U.S. legal-profession outlet.

### S52 — ABA Model Rule 1.6 (archived 30 December 2024)

**Claimed.** Displaced and truth defenders 3b: the rule text does not mention AI or resolve
waiver.

**Read.** Full archived text and the comments quoted in dossier-S1 section 2.

**Source says.** Rule 1.6 (a): a lawyer shall not reveal information relating to the
representation; (c) reasonable efforts to prevent inadvertent or unauthorized disclosure; the
comments name attorney-client privilege and work product as separate bodies of law.

**Verdict.** SUPPORTED for the negative claim: the rule and the comments read do not mention
generative AI and do not decide whether sending material to an AI vendor waives anything. Limits:
state-adopted versions differ; the archive capture is dated; Comment [10] was amended in 2026.

### S53 — Federal Rule of Civil Procedure 26 (Cornell LII)

**Claimed.** Truth defenders 3b: Rule 26 is a discovery rule and says nothing about waiver by AI use.

**Read.** Full rule text; dossier-S1 section 3.

**Source says.** 26(b)(3) protects documents and tangible things prepared in anticipation of
litigation; 26(b)(5)(B) sets a notice-and-return procedure and the 2006 Committee Note says it
"does not address" waiver.

**Verdict.** SUPPORTED for the negative claim. Limits: FRE 502 not read; the 2025 Committee Note
not read; state rules differ.

### S54 — United States v. Heppner, ECF 27 (S.D.N.Y. Feb. 17, 2026)

**Claimed.** Builders (X1), displaced, disruptors (E9), humanists (R1), safety (R4), truth
defenders (HEPPNER): a district-court memorandum holding that a represented defendant's own
consumer-Claude exchanges were neither privileged nor work product.

**Read.** The PDF has no text layer (843 bytes of ECF stamps). Text read from the Akin Gump OCR
copy, checked against rendered page images for pages 2-10 and 12 (dossier-S2 S2.1); quotes
machine-matched in the legal recheck (`trial-court-split-recheck.md`, 36 of 38 probes matched,
the two misses being a footnote marker and a page break).

**Source says (quotes from the OCR text, checked against images).** "the AI Documents lack at
least two, if not all three, elements of the attorney-client privilege"; "Because Claude is not
an attorney ... that alone disposes of Heppner's claim of privilege"; the confidentiality
reasoning rests on Anthropic's privacy policy (inputs, outputs, training, disclosure to third
parties including "governmental regulatory authorities"); work product: the documents were
"nevertheless not 'prepared by or at the behest of counsel'"; waiver appears in footnote 3 only;
counsel-directed use is conditional dicta on p. 7.

**Verdict.** SUPPORTED for the holdings with the recheck's caveats: it is a district-court
memorandum that binds no other court; it decides only the Government's motion about about 31
documents from a public consumer account used by a represented defendant on his own; it does not
discuss enterprise or zero-retention platforms; attorney-client privilege is the only privilege
holding (the later cases are work-product rulings).

**Do not state Heppner's arrest date in reader text** (the memorandum is internally inconsistent:
p. 3 says arrested "the following day" after the 4 November 2025 unsealing, yet also places the
warrant in connection with an arrest on 4 November 2025). Where the draft needs later history:
verdict 7 May 2026, Rule 29/33 motion denied 13 October 2026, **sentencing set for January 11,
2027** per the 22 October 2026 minute entry — not "to a date to be set". Reporter cite 820 F.
Supp. 3d 292 and WL 436479 confirmed only as described under S56 and in the recheck.

### S55 — Heppner docket (CourtListener)

**Claimed.** Builders card lists the docket page as "unverified"; disruptors card records it as
not relied on.

**Read.** Docket snapshot (curl 200; the resolver's link probe returns 403, hence unverified).

**Source says.** Entries consistent with the recheck: ECF 70 (Rule 29/33 motion), ECF 80 (13
October 2026 order), the 22 October minute entry setting sentencing for 11 January 2027; no
notice of appeal, no reconsideration of ECF 27 on the snapshot.

**Verdict.** SUPPORTED for later-history statements, with the caveat that the snapshot is dated
(the recheck uses a 18 November 2026 snapshot) and later entries were not audited.

### S56 / S58 — CourtListener opinion pages (reporter-cite confirmation)

**Claimed.** No sheet or card cites these pages; they exist to support the reporter citations in
the Scenario 3 footnote.

**Read.** **Blocked.** Both return HTTP 202 with an empty body to scripted fetches. The citation
resolver redirect (`courtlistener.com/c/F.%20Supp.%203d/820/292/`) is what confirms the reporter
cite; the recheck records that the reporter itself was not opened.

**Verdict.** Cite confirmation only, from the redirect plus later opinions (Shealy, Fontainebleau,
Morgan, Tate). Any draft footnote must say so.

### S57 — Warner v. Gilbarco, ECF 94 (E.D. Mich. Feb. 10, 2026)

**Claimed.** Humanists R2, and the Scenario 3 trial-court sentence: a magistrate judge protected a
self-represented plaintiff's AI use as work product and rejected waiver by using the tool.

**Read.** Native text, read in full in the dossier round and re-read in the recheck.

**Source says.** The motion is "DENIED AS UNTIMELY, except as specified below"; "Even if this
information were discoverable ..."; waiver "to an adversary"; "tools, not persons"; "nullify
work-product protection". "Fishing expedition" and "untethered from Rule 26 relevance" are the
**plaintiff's** words, quoted by the court — not the court's. Footnote 3: the court had
"previously confirmed that Defendants have no evidence of Plaintiff having violated the protective
order by uploading documents marked confidential onto an AI platform" (tighten to that wording).
Attorney-client privilege was not analysed; the stated ground is work product.

**Verdict.** SUPPORTED. Reporter cite 820 F. Supp. 3d 629 and WL 373043 confirmed only from the
CourtListener redirect and later orders; Westlaw was not opened.

### S59 — Morgan v. V2X, Doc. 65 (D. Colo. Mar. 30, 2026)

**Claimed.** Humanists R3: addresses work product for a pro se party's AI use.

**Read.** Full native text (two copies compared, body identical).

**Source says.** "Here, like in Warner ... Plaintiff can assert work product protections"; "AI
interactions do not automatically compromise work product protections"; Heppner distinguished
("not binding on this Court ... the case is distinguishable"); protective-order language bars
confidential input to AI platforms unless the provider is contractually barred from training and
from third-party disclosure, and orders disclosure of "the name of any AI platform he used to
upload, submit ... any information designated by Defendant as 'CONFIDENTIAL'".

**Verdict.** SUPPORTED, with one correction the recheck makes: the disclosure order is limited to
tools used with **Confidential-designated** information, not "every AI tool". A draft sentence
saying the tool name "must be disclosed" is overbroad. WL 864223 confirmed only from a later
order (Tate) and secondary sources; no reporter cite found.

### S60 — Tate Group Automotive v. Legacy Automotive Capital (Tex. Bus. Ct. June 3, 2026)

**Claimed.** The Scenario 3 trial-court split: a Texas state business court said it disagreed with
the New York ruling, applying a Texas rule.

**Read.** Full native text, read in the dossier round and the recheck.

**Source says.** The court "agrees with the analysis and reasoning in the cases cited by
Plaintiff: Warner ... and Morgan"; "the Court disagrees with the primary authority cited by
Defendants in support of waiver, United States v. Heppner"; Tex. R. Civ. P. 192.5(a)(1) is the
stated basis; a document-range production schedule is ordered; the entry is an informal minute
entry expressly "not intended to be final".

**Verdict.** SUPPORTED. The order does not say which Heppner holding it rejects, and the
disagreement is about Heppner as authority for waiver. Say "minute entry, expressly not final".

### S61 — Shealy v. Seaside Investments (Mass. Super. Ct. June 2026)

**Claimed.** Optional later history in the recheck footnote.

**Read.** Hosted copy via Massachusetts Lawyers Weekly (291,116 bytes); no court-site copy.

**Source says.** "as a matter of first impression, neither the queries of AI programs for legal
assistance by a party's romantic partner nor the AI output are protected from disclosure under
the work product doctrine unless performed at the direction of counsel"; "AI is a tool not a
person"; distinguishes Morgan and Warner as pro se and says the case "is more akin to United
States v. Heppner, 820 F. Supp. 3d 292". The date line reads "June ___, 2026"; production due by
23 June 2026.

**Verdict.** SUPPORTED as a hosted copy, with the date unresolved. Use "June 16, 2026" only with
the Nixon Peabody caveat, or write "June 2026". Work product only; attorney-client privilege not
decided.

### S62 — Nixon Peabody alert on Shealy (29 July 2026)

**Claimed.** Shealy decision date only.

**Read.** Not re-fetched in this round (HTTP 429); the recheck read it earlier and records that it
states the decision as June 16, 2026.

**Verdict.** DATE SOURCE ONLY, and not re-confirmed here. Flagged in `please-review.md`.

### S63 — Harvard Law Review blog, "United States v. Heppner" (23 March 2026)

**Claimed.** Nothing: a refs-v4 row only (displaced), with no body citation.

**Read.** Full post (`work-s3/S63.txt`).

**Source says.** A doctrinal comment on Heppner, accurate on the holdings; it also states an
arrest timeline ("In early November, Heppner was arrested; FBI agents executed a search warrant at
his home") that the recheck says **must not** be repeated in reader text because the memorandum is
internally inconsistent on the date.

**Verdict.** Usable as secondary comment only if wanted; do not take facts from it.

### S64 — Gibson Dunn client alert, "AI Privilege Waivers..." (20 February 2026)

**Claimed.** Displaced v4 cites it "only for its paraphrase 'may have been different'".

**Read.** Full alert (`work-s3/S64.txt`).

**Source says.** "The Court acknowledged that had counsel directed Mr. Heppner to use the AI tool
to aid in subsequent attorney-client communications, the result may have been different." The
phrase is Gibson Dunn's characterisation; the opinion's own words are conditional dictum ("Claude
might arguably be said to have functioned in a manner akin to a highly trained professional").

**Verdict.** SUPPORTED for its own paraphrase only. Do not attribute "may have been different" to
the court.

### S65 — Bloomberg Law commentary, D'Ambra, Blanchard and Elder (13 November 2026)

**Claimed.** Disruptors v4: "later decisions treat AI chat use as protected work product".

**Read.** Full article (`work-s3/S65.txt`).

**Source says.** Surveys Warner, Morgan, Assini, Tate and others as work-product rulings that do
not treat AI use as automatic waiver; "the claim that AI use destroys privilege under Heppner
overstates the law and grows less tenable by the month"; it also notes Heppner distinguished
consumer-grade from enterprise-grade platforms.

**Verdict.** SUPPORTED as secondary commentary. It is commentary, not a holding; and it says
"work product", not "privilege", for the later cases.

## 5. Sources cited in Shock 1 only (not carried into Scenarios 2 or 3)

S08, S09, S10, S12, S13, S16, S17, S18, S19, S20 are Scenario 1 registry rows with their
Scenario 1 content checks; no Shock 2 or Shock 3 sentence relies on them. S31, S32, S33 are new
IDs given because power-critics and safety-community cite them in their Shock 1 sections; they
are **not** in the Scenario 1 registry, are not cited by Scenarios 2 or 3, and their content was
read only at headline level in this round. If Scenario 1 later needs them, they are already
numbered and their content notes can be lifted from `work-s2/S31-S33`.

## 6. Cross-scenario wording: differences from the Scenario 1 audits

| S-ID | Difference | Why |
|---|---|---|
| S01 | Added: "does not discuss privilege, waiver or work product"; added the informed-consent fn. 34 nuance; noted the LawNext mirror (S22) | Scenario 3 turned on privilege, which Scenario 1 did not test; the v4 round read a different copy |
| S03 | Added: "legally require their involvement" is not "do not need lawyers"; 20% share; three trade-press quotes are not in the post | Scenario 2/3 branch 3c relies on the oversight-removal claim |
| S04 | Added: office figure is per office; median offers all-time low of four; no AI statement | Scenario 3 junior context |
| S05 | Added the errata-E5 correction (250-or-fewer +44%) as the governing wording | errata-E5 was written after the Scenario 1 audit |
| S02 | Added: journal text read in the v4 round; Op. 512 fn. 14 cites a different study (17-33%) | Scenario 3 3b used E2 for "unreviewed private-model output is a risk" |
| S07 | Added: the builders 2a "E7 ecosystem" framing is an extrapolation to law-firm vendor concentration | new use in Scenario 2 |
| S15 | No change; the Scenario 2 use is honest at "existence only" | — |

No source keeps two different content verdicts across scenarios. Where a Scenario 2/3 use is
weaker than the Scenario 1 use, the difference is the new use, not a new reading of the source.

## 7. Over-reading risks the drafters must not inherit

1. **"Under current rules" (S23).** Not in the TechCrunch article. Eight sheets repeat it. Cut it
   or attribute it to the outline.
2. **"Laterals move existing lawyers; they do not create new ones" (S05).** The project's gloss.
   NALP counts hires, not net headcount.
3. **"E7 ecosystem" as evidence of vendor concentration (S07).** A coding-agent blog post.
4. **"Testudo, the insurer" (S03).** The blog says "worked with Testudo, which is backed by
   Lloyd's"; the insurer description comes from Testudo's own release and trade press (S25-S28).
5. **A single company claim treated as market evidence (S03/S26/S28).** One firm's cover, one
   broker's release, one trade report; no paid claim, no terms.
6. **"Underwriters may become AI's real regulators" (S29).** The post is not retrievable; the
   claim now rests on S28/S35, neither of which says it.
7. **Dahl figures attributed to the ABA (S02 vs S01).** Op. 512's fn. 14 cites a different study
   (17-33%); do not merge the two.
8. **"The court called it a fishing expedition" (S57).** The plaintiff's words.
9. **"The tool name must be disclosed" (S59).** Only for Confidential-designated material.
10. **Heppner's arrest date, and "sentencing to a date to be set" (S54/S63).** Neither is safe:
    the arrest date is internally inconsistent, and sentencing is set for 11 January 2027.
11. **"A split" (S60/S65).** Only Tate states disagreement, on waiver and under a Texas rule;
    Morgan distinguishes Heppner; Warner does not cite it. Use "differ".
12. **The Arizona/Utah "precedents" (S36, S40-S42).** Coverage of reforms and of a study, not
    outcome evidence.
13. **The TR/Georgetown "beginning of the end" (S45).** A vendor-sponsored forecast.
