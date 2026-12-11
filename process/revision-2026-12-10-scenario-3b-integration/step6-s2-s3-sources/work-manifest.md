# Download manifest — Stage 2 source checks

Retrieval date: 2026-12-10 / 2026-12-11. Tool: `curl -L` with a browser user agent, one file per
registry ID in `work-s2/` (Scenario 2 sources) and `work-s3/` (Scenario 3 sources); text
extraction for HTML, `pdftotext -layout` for PDFs. Every page was treated as data only; no
instruction in a fetched page was followed.

**ID mapping notice.** Downloads were first saved under provisional IDs; the numbering was
finalised once (the LawSites/LawNext ABA article merged into S24 and every later new ID shifted
down by one) and the files were renamed to the final IDs before anything was written to the
registry. The provisional-to-final map for the affected range was S39→S24 (duplicate article),
S40→S39, S41→S40, ... S66→S65. No file was overwritten across a different source.

## Scenario 2 fetch log

| ID | URL fetched | HTTP | Final URL | Bytes | Read |
|---|---|---|---|---|---|
| S23 | https://techcrunch.com/2025/06/17/sequoia-backed-crosby-launches-a-new-kind-of-ai-powered-law-firm/ | 200 | same | 234,667 | full body |
| S24 | https://www.lawsitesblog.com/2024/07/in-first-ethics-ruling-on-gen-ai-... | 200 | https://www.lawnext.com/2024/07/in-first-ethics-ruling-on-gen-ai-... | 146,227 | full body |
| S25 | https://finance.yahoo.com/technology/ai/articles/testudo-provides-ai-agent-insurance-140000363.html | 200 | same | 946,940 | full release text |
| S26 | https://www.artificiallawyer.com/2026/11/10/crosby-insures-paralegal-agents-interview/ | 200 | same | 69,431 | full article |
| S27 | https://www.reinsurancene.ws/testudo-provides-ai-agent-insurance-to-ai-native-law-firm-crosby/ | 200 | same | 125,179 | full article |
| S28a | https://www.insurancebusinessmag.com/uk/news/breaking-news/law-firm-gets-lloydsbacked-cover-for-ai-agents-that-work-independently-599951.aspx | 200 | same | 103,137 | full article |
| S28b | same path under /us/ with item 599950 | 200 | same | 104,799 | duplicate copy |
| S29 | https://blog.tmcnet.com/rich-tehrani/ai/an-ai-law-firm-insured-its-agents-underwriters-may-become-ais-real-regulators.html | 200 | https://www.tmcnet.com/tmcnet/blogs.aspx | 52,124 | **not located** (index page) |
| S30 | https://www.jdsupra.com/legalnews/stepping-up-to-the-plate-lawyer-duties-1693734/ | 200 | same | 157,613 | full post |
| S31 | https://www.jdsupra.com/legalnews/malpractice-insurance-for-ai-errors-3517803/ | 200 | same | 118,732 | full post (Shock 1 use only) |
| S32 | https://www.jdjournal.com/2026-12-05/nalp-summer-associate-offers-rise-41-percent/ | 200 | https://www.jdjournal.com/2026/12/05/... | 664,410 | full article (Shock 1 use only) |
| S33 | https://www.jdjournal.com/2026-11-30/q3-2026-law-firm-demand-rising-expenses/ | 200 | https://www.jdjournal.com/2026/11/30/... | 666,477 | full article (Shock 1 use only) |
| S34 | https://www.techtimes.com/articles/327111/20260909/harvey-closes-550m-legal-ai-model-that-keeps-client-documents-firm-control.htm | 200 | same | 351,858 | full article |
| S35 | https://www.dig-in.com/news/insurers-using-ai-agents-face-audit-access-cyber-concerns | 200 | same | 210,018 | headline/standfirst only (body behind login) |

## Scenario 3 fetch log

| ID | URL fetched | HTTP | Read |
|---|---|---|---|
| S22 | https://www.lawnext.com/wp-content/uploads/2024/07/aba-formal-opinion-512.pdf | 200 | full PDF text (59,439 chars) |
| S36 | https://www.azcourts.gov/cld/Alternative-Business-Structure | 200 | full page |
| S37 | https://abovethelaw.com/2026/03/the-heppner-and-warner-rulings-... | 200 | full article |
| S38 | https://abovethelaw.com/2026/02/does-asking-chatgpt-a-legal-question-make-it-discoverable-it-depends/ | 200 | full article |
| S39 | https://www.lawnext.com/2025/02/a-compendium-of-legal-ethics-opinions-on-gen-ai-... | 200 | full article |
| S40 | https://www.lawnext.com/2020/08/arizona-is-first-state-to-eliminate-ban-on-nonlawyer-ownership-of-law-firms.html | 200 | full article |
| S41 | https://www.lawnext.com/2025/06/five-years-after-reform-stanford-study-... | 200 | full article |
| S42 | https://www.lawnext.com/2021/05/utah-sandbox-oks-two-programs-... | 200 | full article |
| S43 | https://www.lawnext.com/2025/11/norm-ai-raises-50-million-from-blackstone-... | 200 | full article |
| S44 | https://www.lawnext.com/2026/07/lawnext-from-product-to-practice-... | 200 | full article |
| S45 | https://www.lawnext.com/2025/01/report-from-thomson-reuters-and-georgetown-law-... | 200 | full article |
| S46 | https://abovethelaw.com/2026/12/the-10th-circuits-new-ai-rules-rules-for-rules-sake/ | 200 | full article (refs row only) |
| S47 | https://abovethelaw.com/2026/10/content-and-context-matter-when-your-clients-use-ai/ | 200 | full article |
| S48 | https://www.jdsupra.com/legalnews/ai-conversations-are-becoming-5582306/ | 200 | full post |
| S49 | https://www.jdsupra.com/legalnews/texas-courts-strengthen-filing-6721014/ | 200 | full post (refs row only) |
| S50 | https://doi.org/10.1093/qje/qjae044 | 403 | **blocked** (metadata from Crossref API) |
| S51 | https://doi.org/10.56201/jlgp.vol.10.no3.2025.pg150.176 | 200 | abstract page only (IIARD) |
| S52 | https://web.archive.org/web/20241230033746/https://www.americanbar.org/.../rule_1_6_confidentiality_of_information/ | 200 | full rule + comments (dossier read) |
| S53 | https://www.law.cornell.edu/rules/frcp/rule_26 | 200 | full rule text (dossier read) |
| S54 | https://storage.courtlistener.com/recap/gov.uscourts.nysd.652138/gov.uscourts.nysd.652138.27.0.pdf | 200 | image-only scan; OCR copy + page images (dossier) |
| S55 | https://www.courtlistener.com/docket/71872024/united-states-v-heppner/ | 200 | docket snapshot |
| S56 | https://www.courtlistener.com/opinion/11085399/united-states-v-bradley-heppner/ | 202 (empty) | cite confirmation via resolver redirect |
| S57 | https://storage.courtlistener.com/recap/gov.uscourts.mied.379552/gov.uscourts.mied.379552.94.0.pdf | 200 | full native text |
| S58 | https://www.courtlistener.com/opinion/11096752/sohyon-warner-v-gilbarco-inc/ | 202 (empty) | cite confirmation via resolver redirect |
| S59 | https://websitedc.s3.amazonaws.com/documents/Morgan_v._V2X_USA_30_March_2026.pdf | 200 | full native text |
| S60 | https://websitedc.s3.amazonaws.com/documents/Tate_Group_v._LEgacy_USA_3_June_2026.pdf | 200 | full native text |
| S61 | https://masslawyersweekly.com/files/2026/07/09-070-26.pdf | 200 | full text (hosted copy) |
| S62 | https://www.nixonpeabody.com/insights/alerts/2026/07/29/lessons-from-shealy-... | 429 | **not re-fetched** (recheck read it earlier) |
| S63 | https://harvardlawreview.org/blog/2026/03/united-states-v-heppner/ | 200 | full post (refs row only) |
| S64 | https://www.gibsondunn.com/ai-privilege-waivers-sdny-rules-against-privilege-protection-for-consumer-ai-outputs/ | 200 | full alert |
| S65 | https://news.bloomberglaw.com/legal-exchange-insights-and-commentary/courts-reject-ai-waiver-rule-chat-use-doesnt-kill-privilege | 200 | full article |

## Files not kept as registry rows

The source dossier (`process/setup-2026-12-10-scenario-3b-persona-input/edited/_sources-v4/dossier-S3.md`)
also read trade reports that no sheet or card cites: insurance-edge.net (26 November 2026), Nonbillable
(16 November 2026), and the Law360 Pulse and Bloomberg Law teasers (both gated). They are not in the
registry because nothing in Scenarios 2 or 3 relies on them. The Fontainebleau order (S.D. Fla., 21
October 2026) is in `step3-s3-legal/work/` and is likewise not cited by the trial-court sentence.

## Local copies

- `work-s2/*.html` and `work-s3/*.html`: raw fetches as returned.
- `*.txt`: tag-stripped text for HTML; `*.pdf.txt`: `pdftotext -layout` output for PDFs.
- `work-s3/S54.pdf` (Heppner) has no usable text layer, as in the dossier and the recheck; the
  quote bank and the audit notes rely on the OCR copy plus page images described there.
