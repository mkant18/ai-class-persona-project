# Audit B: source-fidelity (content check) for S04, S05, S06, S08, S09, S10

Auditor method notes. Resolver step not redone. Access: S04 = NALP press-release PDF (downloaded, text via pdftotext, read in full first two pages). S05 = NALP press-release PDF (pdftotext) plus the NALP Bulletin+ May 2026 page nalp.org/0526research (WebFetch returned 403; page obtained with curl and read as stripped HTML). S09 and S10 = WebFetch returned 403; pages obtained with curl and read as stripped HTML (full article text). S06 = Thomson Reuters Institute report page, read through WebFetch's extraction tool (verbatim passages as returned by the extractor, not a raw full-page dump; the report PDF/figures were not inspected). S08 = WebFetch extraction of the press-release page (two fetches, consistent). Quotes are verbatim from the fetched text; where a quote comes from an extractor it is marked (extractor).

## S04 - NALP press release, 2025 law-student recruiting (26 Jan 2026)

URL fetched: https://www.nalp.org/uploads/PressReleases/NALP2026PerspectivesLawStudentRec_1.26.26.pdf (full two-page release read). Corroboration: https://www.abajournal.com/web/article/summer-program-recruiting-starts-early-moves-faster-stems-from-employer-nalp-study-shows

| Claim (persona/gen) | Verdict | Evidence quote | URL |
|---|---|---|---|
| About 80% of 2L-summer offers came via employer-sponsored recruiting (packet E4; builders, displaced, truth-defenders "about four in five") | SUPPORTED | "80% of offers resulted from employer sponsored recruiting, compared to just 20% through law school sponsored methods" | NALP PDF above |
| Average office had eight 2L summer associates in 2025 vs nine in 2024 (packet E4; builders supp, displaced, power-critics) | SUPPORTED (per office; memos usually say "average", builders supp omits "per office") | "the average number of 2L summer associates per individual office was eight in 2025, down from nine in 2024, and 10 in 2022 and 2023" | NALP PDF |
| Offers for summer 2026 nearly unchanged in total / "offers roughly flat" (packet; humanists, power-critics, truth-defenders, displaced "flat offers") | SUPPORTED | "total offer volume for summer 2026 2L programs was essentially flat, increasing by just 0.4%" | NALP PDF |
| Packet "Does not show: any AI cause, or future hiring" | SUPPORTED (release contains no AI statement and no forecast) | Release text: no mention of AI; key findings cover offer counts, timing, methods only | NALP PDF |
| "E4 shows flat-to-lateral hiring" (builders pass1) | NOT SUPPORTED | E4 is about 2L summer recruiting; no lateral-hiring figure appears in the release | NALP PDF |
| "2L offices already shrinking" / "2L office sizes flat-to-down" (environmental-critics, humanists) | PARTIALLY SUPPORTED: average 2L class per office fell 10, 10, 9, 8 (2022 to 2025), but total offers were flat (+0.4%); the release also says the median offers per office hit "an all-time low" of four. "Shrinking offices" is class size per office, not total offers; the two should not be conflated | "The median number of 2L 2026 summer program offers extended per office was four, an all-time low." | NALP PDF |
| "Employers still control the entry route, so tool access flows through firms" (displaced pass2/edited) | PARTIALLY SUPPORTED: source supports employer-sponsored recruiting dominating offers; "control the entry route" and "tool access flows through firms" are the persona's inference, not in source | "80% of offers resulted from employer sponsored recruiting" | NALP PDF |
| "no AI cause shown / AI causation not established" (all personas) | SUPPORTED (the source itself offers no AI cause) | see above | NALP PDF |
| Packet date "26 January 2026" and "2025 law-student recruiting" | SUPPORTED | "FOR IMMEDIATE RELEASE January 26, 2026 ... Perspectives on 2025 Law Student Recruiting" | NALP PDF |

Overall: well supported on every number; two wording problems (the "flat-to-lateral" slip, and "shrinking offices" blurring class size with offer totals). Note the memos label E4 "unverified"; the release is a primary NALP document and the figures check out.

## S05 - NALP research on lateral hiring (May 2026)

URLs fetched: https://www.nalp.org/0526research (NALP Bulletin+ May 2026, via curl) and https://www.nalp.org/uploads/PressReleases/2026NALPLateraland3LHiringPressRel_4_22_2026.pdf (22 Apr 2026 release). Secondary check: https://www.legalnews.com/Home/Articles?DataId=1606451

| Claim | Verdict | Evidence quote | URL |
|---|---|---|---|
| Lateral hiring rose about 16% from 2024 to 2025 among responding offices (packet E5; displaced, builders supp) | SUPPORTED | "Total lateral hiring volume increased 16.4% from 2024 at the 305 law offices/firms that reported lateral hiring data for both 2024 and 2025." | NALP press release PDF |
| "mostly larger firms" (packet E5) / "concentrated in larger firms" (builders supp) | CONTRADICTED as to where growth was. The strongest gains were at the smallest firms. (Larger firms do dominate the respondent pool, 56% of 305 respondents, and contribute most hires by count, but the source does not say growth was "mostly larger firms".) | "The strongest gains in lateral hiring were at smaller firms with 250 or fewer lawyers. Hiring was up 44% overall in firms of this size, compared to 20% ... 251-1,000 ... and 11% in firms of 1,001+" | NALP press release PDF; Bulletin: "lateral hiring was up across firms of all sizes in 2025" |
| "Lateral hires move existing lawyers; they do not create new ones" (packet E5; builders, displaced, environmental-critics, humanists) | NOT IN SOURCE (analyst inference). NALP counts hires, not net headcount; the release even frames laterals as capacity ("firms weren't just adding capacity"). Defensible market-wide as a logical point, but it is not something E5 shows | "this shift suggests firms weren't just adding capacity - they were also making strategic partner hires" | NALP press release PDF |
| Packet "Does not show: net job creation, AI substitution for entrants, or a future shortage" | SUPPORTED for net job creation, AI substitution and shortage (none addressed). Caveat: NALP's Gray comments that firms are moving to "more senior leverage models" with "significant implications for entry-level hiring"; the sheet does not mention this | "this evolution bears close watching, as it carries significant implications for entry-level hiring, talent development, and the long-term structure of the profession" | NALP press release PDF |
| Date "May 2026" | SUPPORTED (NALP Bulletin+ May 2026; underlying release 22 April 2026) | "NALP Bulletin+ May 2026 The U.S. law firm lateral market expanded for the second consecutive year" | https://www.nalp.org/0526research |

Overall: the 16% figure is exact; "mostly/concentrated in larger firms" is wrong in direction; "do not create new lawyers" is the project's gloss, not NALP's finding.

## S06 - Thomson Reuters Institute, Law Firm Financial Index Q3 2026

URL fetched: https://www.thomsonreuters.com/en/institute/reports/lffi-q3-2026-expense-pressure (two WebFetch extractions; quotes marked extractor). Published 3 Nov 2026.

| Claim | Verdict | Evidence quote | URL |
|---|---|---|---|
| Demand grew about 3.2% in Q3 2026 (packet E6; builders, environmental-critics) | SUPPORTED | "Weekday-adjusted demand grew 3.2% in Q3 2026, the best of the year so far." (extractor) | URL above |
| Expenses rose / "rising expenses" | SUPPORTED | "In Q3 2026, direct expenses grew 8.9%, overhead expenses 8.1% and worked rates 7.3%, while demand grew 3.2% and productivity 0.3%." (extractor) | URL above |
| Demand weakening in September (packet) | SUPPORTED | "September told a different story, however, as demand slowed meaningfully, resulting in 3.2% growth for the quarter." (extractor) | URL above |
| "expenses rising while demand growth (3.2%) weakens" (environmental-critics, quarter-level reading) | PARTIALLY SUPPORTED / overstated: Q3 was the strongest demand quarter of 2026; only September slowed | "Growth of 3.2% ... made Q3 the strongest quarter for demand so far in 2026." (extractor) | URL above |
| "price pressure lands on the expense line first" (environmental-critics) | NOT IN SOURCE (persona inference); report says worked rates rose 7.3%, above demand growth | "Combined with rate growth that's holding at above 7%" (extractor) | URL above |
| Packet "Does not show: any causal AI productivity or hiring effect"; builders "shows no causal AI effect" | SUPPORTED (no causal AI claim found). Nuance: the report attributes Q3 2025 demand partly to "AI frenzy" and says technology spending drove overhead growth | "In Q3 2025, extreme geoeconomic tension and AI frenzy fed law firm demand and pushed profits to record levels." (extractor) | URL above |
| "The publisher sells legal technology" (packet; builders) | NOT FOUND IN THE REPORT TEXT (publisher identity point; true as general knowledge but not evidenced by this document; not checked here) | no such statement in extracted text | URL above |
| "Expense pressure visible in firm finances" (disruptors) | SUPPORTED | "Overhead per lawyer climbed 5.8%, and technology spending accounted for much of that increase." (extractor) | URL above |

Overall: figures correct; the "weakening demand growth" phrasing in one memo is overstated for the quarter. Not read: the PDF figures themselves.

## S08 - Thomson Reuters press release "Law Firms Thrive as Demand and Worked Rates Increase" (Aug 2025)

URL fetched: https://www.thomsonreuters.com/en/press-releases/2025/august/law-firms-thrive-as-demand-and-worked-rates-increase (two WebFetch extractions, consistent; not a raw full-page read).

| Claim | Verdict | Evidence quote | URL |
|---|---|---|---|
| "link-verified Thomson Reuters press-release row for the same index" (builders edited) | PARTIALLY SUPPORTED: page exists and concerns the Law Firm Financial Index, but it reports Q2 2025, not the Q3 2026 index in E6, so it does not corroborate E6 numbers | "Q2 2025 Thomson Reuters Law Firm Financial Index" (dateline "TORONTO, August 11, 2025") (extractor) | URL above |
| "content beyond the recorded title was not read" | SUPPORTED as a limit; I read it and found: demand up 1.6%, worked rates up 7.4%, productivity down 1.3%, direct expenses up 7.9% | "demand and worked rates up 1.6% and 7.4%, respectively, while productivity slipped 1.3%" (extractor) | URL above |

Overall: the link is real; "same index" holds only at the series level (different quarter and year). The release is a TR corporate press release and contains promotional AI statements (Assie quote) but no AI-effect evidence.

## S09 - National Jurist, "NALP report: Law student recruiting moves earlier ..." (30 Jan 2026)

URL fetched (curl; WebFetch gave 403): https://nationaljurist.com/nalp-report-law-student-recruiting-moves-earlier-as-employer-sponsored-hiring-dominates/

| Claim | Verdict | Evidence quote | URL |
|---|---|---|---|
| Secondary coverage in N5 of E4's recruiting counts (displaced edited) | SUPPORTED: the article restates the 80/20 split, 8 vs 9 average 2L summer associates, flat offer volume | "80% of offers resulted from employer sponsored recruiting"; "Overall offer volume for summer 2026 2L programs was essentially flat, increasing just 0.4% year over year." | URL above |
| "link check only" caveat | Consistent with what is found; the page also contains no AI statement | n/a | URL above |

Overall: faithful secondary summary of the NALP release (dated 30 Jan 2026, four days after the release).

## S10 - National Jurist, "Entry-level associate hires exceed lateral hires at large law firms in 2024" (29 Apr 2025)

URL fetched (curl; WebFetch gave 403): https://nationaljurist.com/entry-level-associate-hires-exceed-lateral-hires-at-large-law-firms-in-2024-says-nalp-foundation/ (page headline reads "...at large firms...").

| Claim | Verdict | Evidence quote | URL |
|---|---|---|---|
| "secondary coverage in N6" of E5, i.e. NALP lateral-hiring research (May 2026) (displaced edited) | NOT SUPPORTED: the article covers a different dataset, the NALP Foundation "Update on Associate Attrition" for calendar 2024. It says nothing about the 2025 lateral rise (16%) or the NALP May 2026 report | "the total number of entry-level hires exceeding lateral hires, 55% versus 45%, driven primarily by the largest firms" | URL above |
| "E5 indicates lateral hiring creates no new lawyers" | NOT SUPPORTED by this article (no net-job or headcount statement) | the article reports shares of hires and attrition only; "119 participating firms ... 6,092 associate hires and 4,125 associate departures" | URL above |

Overall: real article, wrong target. It is not secondary coverage of E5 and should not be cited as such. It is relevant, if at all, as 2024 context (entry-level 55% vs lateral 45%).

## Corrections the document needs

1. E5 (packet) "mostly larger firms" and builders supp "concentrated in larger firms": wrong. NALP: strongest gains at firms of 250 or fewer (+44%) vs +11% at 1,001+. Suggested: "lateral hiring rose about 16% from 2024 to 2025 among 305 responding offices, with the largest gains at firms of 250 or fewer lawyers."
2. "Lateral hires move existing lawyers; they do not create new ones" is the project's inference, not an E5 finding; label it as an inference, not a "Shows" statement. Also consider noting NALP's own remark about senior-leverage models and entry-level implications.
3. Builders pass1 "E4 shows flat-to-lateral hiring": E4 contains no lateral data; delete or replace with "flat offer volume (+0.4%)".
4. "2L offices already shrinking / flat-to-down" (environmental-critics, humanists): say "average 2L summer class per office fell from nine to eight; total offers were flat (+0.4%)".
5. Displaced edited: N6 (S10) is not secondary coverage of E5; N6 covers 2024 NALP Foundation hiring and attrition data. Remove the "secondary coverage in N6" attribution or cite a real E5 secondary (e.g. the NALP release of 22 Apr 2026 or legalnews.com coverage).
6. N7 (S08) is a Q2 2025 LFFI press release, not the Q3 2026 index; say "an earlier-quarter release in the same index series".
7. Environmental-critics E6: "demand growth (3.2%) weakens" overstates; Q3 2026 was the strongest quarter of 2026, with a September slowdown. "Price pressure lands on the expense line first" is not in the source.
8. "Publisher sells legal technology" in E6 is not stated in the report; source it separately or mark as background knowledge.
9. "Employers still control the entry route, so tool access flows through firms": E4 supports only the employer-sponsored share of offers; mark the rest as inference.
