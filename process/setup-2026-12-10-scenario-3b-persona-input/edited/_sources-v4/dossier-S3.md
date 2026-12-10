# Source dossier S3 (v4): NALP recruiting, NALP lateral, TechCrunch/Crosby, Crosby blog, Thomson Reuters LFFI

Prepared 2026-12-10 by the Group S3 research assistant. Read-only. No persona text read or written. Evidence-sheet lines checked are E3, E4, E5, E6, E8 in `/home/micha/dev/ai_ap_outcomes/process/setup-2026-12-08-shocks-exploratory/packet.json` (key `evidence_sheet`, a single string).

SRC root (all fetched copies and extracted text): `/tmp/claude-1000/-home-micha-dev-ai-ap-outcomes/59eb1f56-6fae-45bf-ab3e-064d1d84cf08/scratchpad/src/` (abbreviated `SRC/` below). All fetches 2026-12-10 with `curl` (user-agent "Mozilla/5.0 (research fetch)") unless noted. HTML text was extracted by stripping tags (script/style removed); PDF text with `pdftotext -layout`.

Labels used: PRIMARY = the document from its issuer. SECONDARY = a report of it. DERIVED = my arithmetic from a primary's numbers, not a published figure.

---

## Source 1. NALP press release, "Law Student Recruiting Moves Earlier as Employer-Sponsored Hiring Expands, New Report Finds" (26 January 2026) — evidence sheet E4

### 1. Identification
- Title: "Law Student Recruiting Moves Earlier as Employer-Sponsored Hiring Expands, New Report Finds" (headline wraps across lines in the PDF; hyphenation "Employer-Sponsored").
- Issuer: NALP (National Association for Law Placement). Contacts named: Nikia Gray (Executive Director), Danielle A. Taylor (Director of Research and Chief Data Strategist).
- Date: "January 26, 2026". It is a 3-page press release about NALP's annual report "Perspectives on 2025 Law Student Recruiting". The full report is members-only ("Read/purchase the full report at: www.nalp.org/perspectivesonrecruiting. Media interested in requesting a copy of this members-only report should contact media@nalp.org.").
- Canonical URL: https://www.nalp.org/uploads/PressReleases/NALP2026PerspectivesLawStudentRec_1.26.26.pdf
- Class: PRIMARY for the press release. The underlying full report was NOT read (members-only); anything not in the release is NOT FOUND here.
- Trivial metadata oddity: the PDF's embedded title is "Microsoft Word - 2024 Diversity Report Press Release Final" (template reuse); creation date 26 Jan 2026 08:53 EST. Not a content issue.

### 2. Access log
| URL | Status | Tool | Retrieved | Bytes | sha256 | Local path |
| --- | --- | --- | --- | --- | --- | --- |
| https://www.nalp.org/uploads/PressReleases/NALP2026PerspectivesLawStudentRec_1.26.26.pdf | 200 application/pdf | curl | 2026-12-10 | 235373 | a9ac3528708b636aa79d8214d5323689345afbe068b309eefba73067257840ca | SRC/nalp-recruiting/pr.pdf |
| (text layer of the above, `pdftotext -layout`, 3 pages) | n/a | pdftotext | 2026-12-10 | 8674 | 74969405a7c0a7baff84193e91bac4040266a1642b4497d0f1e7a63752d667cf | SRC/nalp-recruiting/pr.txt |
| https://www.nalp.org/2025_recruiting_survey (survey-population page) | 200 | curl | 2026-12-10 | 105425 | 166592f3a4eb10fade9a40f813f4ab757572405b210a8af46f1f96e9fdb62c2d | SRC/nalp-recruiting/nalp25.html |
| https://www.abajournal.com/web/article/summer-program-recruiting-starts-early-moves-faster-stems-from-employer-nalp-study-shows (SECONDARY) | 200 | curl | 2026-12-10 | 48044 | 4d618cacc3101244730579ecd7ccbbb1850a9997e85949d752edb2f261207b28 | SRC/nalp-recruiting/abaj.html |
| https://nationaljurist.com/?p=486789 (SECONDARY) | 200 | curl | 2026-12-10 | 270030 | 0224da04456abd9fae30e81ed85491d6185766ff29a31d04737569b7e2067517 | SRC/nalp-recruiting/natjur.html |

The PDF has a real text layer; no OCR or image reading was used. The pages https://www.nalp.org/perspectivesonrecruiting and /pressreleases returned navigation shells only (no report content, no numbers).

### 3. Verbatim quote bank (PDF `pr.txt`; page 1 unless stated)

The offer-channel split, opening paragraph:
- "During the 2025 recruiting cycle for 2026 2L summer programs, 80% of offers resulted from employer sponsored recruiting, compared to just 20% through law school sponsored methods such as on-campus interviewing (OCI)."
- "As alternative pathways have gained traction, timelines have fast-tracked, with most offers (85%) made before July. Acceptance rates also hit record levels, with 52% of all summer program offers accepted."
- "Recruiting is happening earlier, more rapidly, and increasingly outside traditional channels, according to NALP's annual Perspectives on 2025 Law Student Recruiting report released today."

Key Findings, "2025 Recruiting for Summer 2026 Programs":
- "Overall, 80% of the offers made for 2026 2L summer programs resulted from employer sponsored recruiting and 20% resulted from law school sponsored recruiting."
- "For the second year in a row, direct application was the most frequently cited method by law offices to recruit 2L students (93%), followed by law school recruitment programs (e.g., OCI) at 71%, and resume collects (64%)."
- "Overall, total offer volume for summer 2026 2L programs was essentially flat, increasing by just 0.4% as compared to the prior recruiting cycle."
- "The median number of 2L 2026 summer program offers extended per office was four, an all-time low."
- "In 2025, 47% of callback interviews resulted in offers for summer 2026 positions, a decrease of two percentage points from the previous recruiting cycle. Since 2023, offer rates have fallen below the historical range of 50-58% observed from 2014-2022."
- "By method, offer rates were higher for employer sponsored recruiting (49%) as compared to law school sponsored recruiting (39%). However, offer acceptance rates were higher for offers that resulted from law school sponsored methods (55%) as compared to employer sponsored (51%)."
- "In 2025, 85% of all offers were extended prior to July, compared to 34% of all offers in 2024. May 2025 was the most popular offer month (36%), followed by June (29%), and then April (15%)."
- "Offers that resulted from employer sponsored recruiting were commonly extended in May 2025 or earlier (65% of offers made via this method), while June was the most popular timeframe to extend offers that resulted from law school sponsored recruiting (42%)."

Key Findings, "Summer 2025 Programs and Outcomes" (2L summer associate averages per office):
- "Nationally, the average number of 2L summer associates per individual office was eight in 2025, down from nine in 2024, and 10 in 2022 and 2023. This is the smallest average 2L class size per office since 2020, when many firms canceled or scaled back their programs due to the pandemic."
- "By geographic market, New York City had the largest class sizes, with an average of 29 2L students per office during summer 2025."
- "The offer rate from 2L summer programs (to return post-graduation as an entry-level associate at the firm) held steady at 97%, unchanged from 2024."
- "For the fourth year in a row, the offer acceptance rate exceeded 89%. The 2025 rate was 89.4%, down just slightly from the record high of 89.6% in 2024."
- "The offer rate to 1L summer associates (to return for the 2L 2026 summer program) increased by 3.5 percentage points to 94.2%, an all-time high. The acceptance rate for those offers declined by three percentage points, dropping to 72.3%."
- "Overall, 75% of 1Ls who accepted a 2L summer return offer will spend the entire 2026 summer with their firm, down from 79% during the previous summer."
- "10% of offices with a 1L summer program made at least one jumbo offer." (jumbo offer = offer extended simultaneously to a first-year student for both 1L and 2L summers); "Of those offices that made jumbo offers, 87% offered a bonus or other financial incentive to encourage acceptance of the 2L portion of the offer."

Gray quotations (page 1):
- "The 2025 cycle not only reaffirmed the three-phase structure seen last year, but it also pulled the entire process materially forward."
- "It should give us pause that, in a period already defined by significant institutional change and disruption, one of the forces exerting the most pressure on the structure of the first-year curriculum is not pedagogical reform or accreditation standards, but employer recruiting activity."
- "For employers seeking exit ramps from this race to the bottom, widening pipelines may be the most effective lever available."

Definitions (page 1, "Updated Reporting Categories for 2025"):
- "Law Student Sponsored" is defined as: "Law School Sponsored Recruiting: Includes recruiting that takes place via law school sponsored recruitment programs (i.e., the law school set up and scheduled screening interviews on the law office's behalf). This includes any method for students to interview for 2L summer employment that is coordinated by a law school, group of law schools, or law student organizations, including OCI."
- "Employer Sponsored Recruiting: Includes recruiting that takes place via employer sponsored recruitment (i.e., the law firm/employer set up and scheduled student interviews). This includes any method for students to apply and interview for 2L summer employment that is coordinated by an employer."
- Category change: "In the 2024 report ... firms were asked to report recruiting outcomes separately for OCI, EIP, and all other recruiting ... this year's survey streamlines outcomes into two primary categories". So the 80/20 split is not directly comparable to earlier years' three-way split.
- Data caveat: "Firms provided office-level data to the extent possible within the survey, but in some instances, firms were only able to provide firm-wide or multi-office data."

AI: searched `pr.txt` for "AI", "artificial", "generative" (case-insensitive): NOT FOUND. (The only hits for "survey" etc. concern the survey instrument.)

Respondent base: NOT FOUND in the press release (no count of offices or firms, no response rate). The survey's intended population (from NALP's survey page, SECONDARY to the report but PRIMARY for the survey design): "This survey is intended to be completed by any U.S. offices that that recruited 2Ls in 2025 for summer 2026 programs and/or hosted a summer 2025 program for 1Ls or 2Ls." (the doubled "that that" is in the source; page said survey open "through Friday, October 17"). Summer-2025 data and summer-2026 recruiting data therefore have different respondent coverage, and the release does not say how many offices answered. I found no published response count for the 2025 cycle. (A search result said the 2024 report drew on 546 offices for summer 2025 program data; I did not locate that figure in a primary document and do not rely on it.)

2L summer associate averages per office (as stated): 2022: 10; 2023: 10; 2024: nine; 2025: eight. Summer 2026 offers: total volume +0.4% vs prior cycle; median four per office extended.

### 4. What the evidence sheet says (E4) and where it is wrong, incomplete or unsupported
E4 verbatim: "NALP press release on 2025 law-student recruiting (26 January 2026). Shows: about 80% of offers came through employer-sponsored recruiting; the average office had eight 2L summer associates in 2025 versus nine in 2024; offers for summer 2026 were nearly unchanged in total. Does not show: any AI cause, or future hiring. Bears on the cost-and-demand rival."

Check:
- "about 80%": source says exactly 80% (and 20% law school sponsored). Supported. Base is the offers made in the 2025 cycle for 2026 2L summer programs by respondent offices; respondent count not stated.
- "eight ... versus nine": supported ("Nationally, the average number of 2L summer associates per individual office was eight in 2025, down from nine in 2024"). Incomplete: the release adds "10 in 2022 and 2023" and "smallest ... since 2020", and the figure mixes office-level and firm-wide/multi-office submissions (see caveat above).
- "nearly unchanged in total": supported ("essentially flat, increasing by just 0.4%").
- "Does not show any AI cause": supported; the words AI, artificial, generative do not appear.
- Not on the sheet but material: offers extended earlier (85% before July vs 34% in 2024), record acceptance (52%), median offers per office an all-time low (four), offer rate to callbacks 47%. The release's own interpretation is about recruiting timing and "pressure on the structure of the first-year curriculum", not hiring volume.
- Discrepancies: none material for E4.

### 5. Problems found
- Reporting-category change (two categories in 2025 vs three in 2024) limits year-on-year comparison of the 80/20 split. NALP's wording "increasingly outside traditional channels" is a trend claim but the release gives no earlier-year employer-sponsored percentage in comparable terms.
- The sheet's "average office" per-office figures blend single-office and firm-wide submissions (release caveat).
- No respondent count: any memo stating "of N offices" cannot source N here.

### 6. Open items
- Full "Perspectives on 2025 Law Student Recruiting" report: members-only, not read. Respondent count, per-size breakdowns and any technology discussion are therefore unverified.

---

## Source 2. NALP lateral hiring: Bulletin+ "U.S. Law Firm Lateral Hiring Shows Broad Growth in 2025" (May 2026) and NALP press release of 22 April 2026 — evidence sheet E5

### 1. Identification
- (a) Title: "U.S. Law Firm Lateral Hiring Shows Broad Growth in 2025". Issuer: NALP, NALP Bulletin+, "May 2026". URL: https://www.nalp.org/0526research. Class: PRIMARY (NALP's own page; tables and chart captions as text, charts are graphics).
- (b) Title: "Lateral Hiring Across U.S. Law Firms Sees Robust Growth in 2025". Issuer: NALP press release, "April 22, 2026" (3 pages). URL: https://www.nalp.org/uploads/PressReleases/2026NALPLateraland3LHiringPressRel_4_22_2026.pdf. Class: PRIMARY. Found by search; the PDF header says "FOR IMMEDIATE RELEASE April 22, 2026" and the PDF creation date is 20 April 2026.
- Underlying data: "NALP 2025 Survey on Lateral and 3L Hiring" (press release calls it "2025 Survey of Law Firms on Lateral and 3L Hiring").

### 2. Access log
| URL | Status | Tool | Retrieved | Bytes | sha256 | Local path |
| --- | --- | --- | --- | --- | --- | --- |
| https://www.nalp.org/0526research | 200 text/html | curl | 2026-12-10 | 130679 | 6043597a3f7ef173159e31a8d273f4ad3c4ac3ec0dfed737480b097aac566632 | SRC/nalp-lateral/0526research.html |
| (article body text, from page title to end; tables as flattened text) | n/a | tag-strip | 2026-12-10 | 19308 | c86af0d20012fc2cc9617ab3ae606f6f2f51d9cab8ca0ad86b545458c19f1a09 | SRC/nalp-lateral/0526research-article-body.txt |
| https://www.nalp.org/uploads/PressReleases/2026NALPLateraland3LHiringPressRel_4_22_2026.pdf | 200 application/pdf | curl | 2026-12-10 | 128992 | b3ef32781372c0ed7c4e6c10f21d57cf8ebe0c0c639661e22c24eb10fe0aa728 | SRC/nalp-lateral/pr-2026-04-22.pdf |
| (text layer, 3 pages) | n/a | pdftotext -layout | 2026-12-10 | 7447 | 5fc86919982f57e50aac32d836cc9e053061ee960dfb429edc5de6f95da25b4e | SRC/nalp-lateral/pr-2026-04-22.txt |
| https://www.nalp.org/entry-lateral (index page listing the article) | 200 | curl | 2026-12-10 | 109430 | 805c2de14c0ac18b621e3f8e7e6ab7ef685f2508e91f03c044eedf6758b6e5e7 | SRC/nalp-lateral/entry-lateral.html |
| https://www.nalp.org/survey_on_2025_lateral_hiring | 200 | curl | 2026-12-10 | 92229 | ac0bc6efb24b35c6faf9e6ec98ed1ae81cd17f6964e97430c7237cac7e5778d6 | SRC/nalp-lateral/survey_on_2025_lateral_hiring.html |

The Bulletin+ page text includes Tables 1-5 as text. Charts 1-5 are graphics: their plotted values are NOT in the page text (captions only). The size-band percentages are, however, stated in prose and in the press release. Not gated.

### 3. Verbatim quote bank

Bulletin+ article (a), opening paragraphs:
- "The U.S. law firm lateral market expanded for the second consecutive year in 2025, with overall hiring up 16%. This marks a clear shift from the volatility of lateral hiring during the pandemic-era, characterized by large market swings from 2020-2023. Notably, 2025's increase was almost evenly split between increases in both partner and associate lateral hiring. This is in contrast to 2024, when growth was disproportionately driven by associate hiring. It suggests that firms were not only focused on adding capacity in 2025, but also on leveraging strategic partner hires to expand their market share and/or add practice area expertise."
- "Another important shift was in the market segments where lateral hiring growth was concentrated. Although lateral hiring was up across firms of all sizes in 2025, the segments with the most growth shifted compared to 2024. Smaller firms of 250 or fewer lawyers saw the largest gains in lateral hiring in 2025, with hiring up nearly 44% overall. This is quite a reversal from 2024, when lateral hiring declined by nearly 11% among firms of this size. This is in contrast to firms of more than 1,000 lawyers, which saw the smallest increase (+10.6%) in 2025. Consistent with prior years, there were also variations in hiring across regions and cities included in the analyses, with a few markets even reporting declines in lateral hiring."
- Respondent base: "NALP's lateral hiring analyses are based on data collected from U.S. law firms and reflect the respondent pool, which may fluctuate from year-to-year. For calendar year 2025, 305 law offices reported their lateral hiring figures for calendar years 2024 and 2025, of which 10% of respondents came from firms of 250 or fewer lawyers, 34% from firms of 251-1,000 lawyers, and 56% from firms of more than 1,000 lawyers. A slightly higher number of employers reported post-clerkship hiring figures (308 offices) and 3L hiring data (316 offices). Firms were asked to report as much individual office-level information as possible, but in some cases, firms were only reporting firm-wide or multi-office data; therefore, in some tables, firm-wide/multi-office and office-specific information are reported separately."

"Key Findings", "Lateral Hiring":
- "Based on aggregate hiring information for 3,535 lateral lawyers in 2025, total hiring volume increased 16.4% from 2024 in these 305 offices/firms. This marks the second consecutive year of growth in lateral hiring at U.S. law firms. The median number of lateral hires was 4.0 and the average was 11.6 per office/firm. Although the average increased from 9.9 in 2024, both the average and median number of lateral hires remain below historical levels observed from 2014-2022."
- "Lateral associate hiring accounted for 58.2% of all lateral hiring in 2025, while lateral partner hiring accounted for 22.3%. Other lateral hiring, which includes staff attorneys and counsel, comprised 19.5% of lateral hiring."
- "Both lateral partner and associate hiring contributed to this year's growth, increasing 17.8% and 17.1% from 2024, respectively. This is in contrast to 2024, when associate hiring fueled much of the lateral market growth."
- "As the market grew in 2025, smaller firms saw the most upward movement in overall lateral hiring. For example, lateral partner hiring experienced an 88.7% increase within firms of 250 or fewer lawyers; whereas, lateral hiring in firms of 1,001+ lawyers increased by only 10.1% in partner and 13.0% in associate hiring."
- "Regionally, the West/Rocky Mountain area had the largest increase in overall lateral hiring (20.8%), with a particularly large increase of 63% in San Francisco. In contrast, the Midwest area saw a 9.8% decrease in 2025."
- "Although there was an overall 16.4% increase in lateral hiring in 2025, outcomes were mixed across cities, regions, and firm sizes. About 47% (46.9%) of all offices experienced an increase of 16% or more in total lateral hiring, leaving about 53% with smaller increases, or even decreases, in lateral hiring."
- Closing: "This year's survey results depict the strongest lateral hiring market since 2022, driven by almost equal growth in both partner and associate hiring. However, firms did not limit the focus of their recruiting to mid-level and senior talent. They also expanded their post-clerkship and 3L hiring."
- 3L: "Overall, 22% of offices recruited 3L students during calendar year 2025, up from 14% in 2024." "Responding offices extended 180 entry-level associate offers to 3Ls and 161 of these offers were accepted (89.4% acceptance rate)." Possible cause stated: "the rescission of Honors Program and other agency offers by the federal government in early 2025."
- Post-clerkship: direct-to-clerkship +17% (209 hires), practice-then-clerkship +5% (130 hires) (Table 4 note; 308 offices).

Table 1 (all 305): total 3,535 hires, +16.4%; partners 787 (+17.8%); associates 2,059 (+17.1%); other lateral lawyers 689 (+13.0%).
Table 2 (as text) sub-counts: "Firm-wide/Multi-office Reports" 43 (by size: 250 or fewer 15; 251-1,000 17; 1,001+ 11). "Office-specific Reports" 262 (250 or fewer 14; 251-1,000 87; 1,001+ 161). Total-hiring % change 2024-2025 by band: firm-wide: 62.0% / 29.1% / 9.3%; office-specific: 13.7% / 7.8% / 12.2%. Averages per unit (total hires): firm-wide 17.1 / 42.8 / 101.3; office-specific 7.7 / 4.9 / 5.6.
Table 3: aggregate lateral hiring change by year: 2025 16.4%; 2024 13.9%; 2023 -35.0%; 2022 -11.5%; 2021 110.9%; 2020 -30.2%.

Press release (b) (PDF text), key lines:
- "The U.S. law firm lateral hiring market grew for the second year in a row in 2025, with hiring up 16%. Unlike the volatility seen during the pandemic years, this growth was steady, with similar increases in both partner and associate hiring."
- Gray: "Trends in the lateral hiring market are particularly notable and align with broader industry reporting indicating that many law firms are moving toward more senior leverage models, with a growing share of their talent concentrated at higher levels of experience. This evolution bears close watching, as it carries significant implications for entry-level hiring, talent development, and the long-term structure of the profession."
- "NALP's 2025 analyses include hiring data on 3,535 lateral lawyers, 339 post-clerkship associates, and 161 3L students."
- "Total lateral hiring volume increased 16.4% from 2024 at the 305 law offices/firms that reported lateral hiring data for both 2024 and 2025."
- "The strongest gains in lateral hiring were at smaller firms with 250 or fewer lawyers. Hiring was up 44% overall in firms of this size, compared to 20% in firms of 251-1,000 lawyers, and 11% in firms of 1,001+ lawyers."
- Gray on 3Ls: "While 3L recruiting increased to 22% of offices in 2025, that level remains consistent with recent historical norms and does not suggest a broad return to 3L hiring".

AI: searched both the Bulletin+ article body and the press-release text for "AI", "artificial", "generative", "automation", "technolog": NOT FOUND in either.

Associates vs partners: associates +17.1% (58.2% of hires), partners +17.8% (22.3% of hires), "other" +13.0% (19.5%). NALP: "almost evenly split between increases in both partner and associate lateral hiring."

DERIVED size-band check (my arithmetic; Table 2 averages x unit counts, 2024 base backed out of the published % change; rounding error possible):
| Band | Units (firm-wide + office-specific) | 2025 hires | 2024 hires | Change | Share of 2025 hires | Share of the added hires |
| --- | --- | --- | --- | --- | --- | --- |
| 250 or fewer | 29 (15+14) | about 364 | about 253 | +43.9% | 10% | 22% |
| 251-1,000 | 104 (17+87) | about 1,154 | about 959 | +20.3% | 33% | 39% |
| 1,001+ | 172 (11+161) | about 2,016 | about 1,823 | +10.6% | 57% | 39% |
| All | 305 | about 3,534 (published 3,535) | about 3,035 | +16.4% | 100% | about 499 added |
This reproduces NALP's published +43.9% ("nearly 44%"), +10.6%, 16.4% and 3,535 within rounding, so the reconstruction is credible; unit counts by band (29/104/172 = 9.5%/34.1%/56.4%) match NALP's stated 10%/34%/56%.

### 4. What the evidence sheet says (E5) and where it is wrong
E5 verbatim: "NALP research on lateral hiring (May 2026). Shows: lateral hiring rose about 16% from 2024 to 2025 among responding offices, mostly larger firms. Does not show: net job creation, AI substitution for entrants, or a future shortage. Lateral hires move existing lawyers; they do not create new ones."
- "about 16%" and "among responding offices": SUPPORTED (16.4%, 305 offices/firms).
- "mostly larger firms": NOT SUPPORTED, and contradicted on rates. NALP: "Smaller firms of 250 or fewer lawyers saw the largest gains ... up nearly 44%"; firms of more than 1,000 "saw the smallest increase (+10.6%)"; "lateral hiring was up across firms of all sizes". NALP never says "mostly larger firms". Under a count-based reading (DERIVED) larger firms dominate the sample (56% of respondents, about 57% of 2025 hires) but supplied under 40% of the added hires at the 1,001+ band (about 78% if "larger" is defined as above 250 lawyers). The sheet gives no definition. Separate errata written: `/home/micha/dev/ai_ap_outcomes/process/setup-2026-12-10-scenario-3b-persona-input/edited/_sources-v4/errata-E5.md`. The sheet is not edited.
- "Does not show: net job creation, AI substitution for entrants, or a future shortage": consistent (no AI text at all). The press release does contain Gray's remark that firms are moving "toward more senior leverage models" with "significant implications for entry-level hiring": an opinion on direction, not a result; the sheet omits it.
- Sheet attributes only "May 2026". The same figures were first published in NALP's 22 April 2026 press release; the Bulletin+ article is May 2026.

### 5. Problems found
- NALP's two documents round the band figures differently: Bulletin+ "nearly 44%", "10.6%"; press release "44%", "20%", "11%". 251-1,000 band: only the press release states it (20%); the Bulletin+ prose omits it (Chart 1 is a graphic).
- Small cells: the 250-or-fewer band is 29 units; firm-wide 250-or-fewer lateral partner hiring shows +153.3% on 15 firms (Table 2). NALP warns "reflect the respondent pool, which may fluctuate from year-to-year".
- Respondent pool differs year to year, so the +16.4% is a change among offices reporting complete 2024 and 2025 data ("This table includes offices/firms that reported at least one lateral hire in 2024 or 2025 and that also reported complete information for both years"), not a population estimate.
- Mixed units: 43 firm-wide/multi-office reports and 262 single-office reports are pooled in the 16.4%.

### 6. Open items
- Chart 1's plotted values (graphic) not read; band rates taken from prose and the press release.
- NALP's underlying survey instrument / full tables beyond the Bulletin+ page not obtained.
- A search summary referred to a 2024 lateral release (NALPLateralHiringPressRel_3_26_2025.pdf); not fetched, not needed.

---

## Source 3. TechCrunch, "Sequoia-backed Crosby launches a new kind of AI-powered law firm" (17 June 2025) — evidence sheet E8

### 1. Identification
- Title: "Sequoia-backed Crosby launches a new kind of AI-powered law firm". Outlet: TechCrunch. Author: Julie Bort (Venture Editor). Date line: "5:00 AM PDT · June 17, 2025" (JSON-LD `datePublished` 2025-06-17T12:00:00+00:00; `dateModified` 2025-06-17T18:26:36+00:00; `wordCount` 661).
- URL: https://techcrunch.com/2025/06/17/sequoia-backed-crosby-launches-a-new-kind-of-ai-powered-law-firm (server returned 301 to the same URL with trailing slash; final 200).
- Class: a news article (the outlet's own reporting incl. interviews with the founders and Sequoia's Josephine Chen). Not a primary source about Crosby's rules/regulation; it is a primary record of what TechCrunch reported on 17 June 2025 and of statements made to the reporter. Flag: Crosby-supplied figures are the company's.

### 2. Access log
| URL | Status | Tool | Retrieved | Bytes | sha256 | Local path |
| --- | --- | --- | --- | --- | --- | --- |
| https://techcrunch.com/2025/06/17/sequoia-backed-crosby-launches-a-new-kind-of-ai-powered-law-firm/ | 200 (after 301 slash-redirect) | curl | 2026-12-10 | 234508 | 987b6a0f6667be0024d3c8f51dabe722369567c552a43d0e0e5f05e5f7ec558b | SRC/techcrunch/tc.html |
| (article text extracted from `<article>`; about 645 words, matches the 661 in JSON-LD) | n/a | tag-strip | 2026-12-10 | 6566 | 6186246eb38d1abfa8a1252525fd5f39e9211a624fcbe376a02c5dff4e498c99 | SRC/techcrunch/tc.txt |

The page was not paywalled and the full body was returned. A Wayback snapshot of the same URL is listed (timestamp 20261205221519); not fetched.

### 3. Verbatim quote bank (article body; paragraph order as printed)
Model and who does the work:
- "Legal startup Crosby, which just came out of stealth with a $5.8 million seed round led by Sequoia, is perhaps the most extreme example of what's coming that we've seen to date."
- "Crosby isn't just making AI software for lawyers — although it is doing that. Crosby is an actual law firm using AI to provide legal services at a speed never before possible."
- "Rather than selling tech to lawyers, Crosby has hired lawyers who use its internally developed AI software. It sells contract-review legal services, largely to startups. The company is currently promising that its AI software, with human overseers, can review a new client contract in under an hour. And it hopes to get that down even faster — perhaps to just minutes, according to its co-founder CTO John Sarihan, who spoke with TechCrunch."
- "Ryan Daniels, Crosby's co-founder and CEO, is a lawyer himself and the son of two law professors. He cut his teeth at Cooley, one of the biggest firms that represents the tech industry. He then spent the better part of a decade doing general counsel work for startups."
- "Today, contract negotiation remains a human-to-human process, which can take weeks or months."
- "While there are a growing number of AI tools that help lawyers speed up parts of their work, Crosby's founders believed that the only way to use AI to really change the legal industry, was by 'building our own law firm in order to own the entire process, end to end,' said Daniels."
- "Today the startup employs about 19 people, including the founders."
- "The firm soft-launched in January, the co-founders said, and it has already reviewed over 1,000 customer contracts — like MSAs, data processing agreements, and non-disclosure agreements — for fast-growing startups like Cursor and the sales automation startups Clay and UnifyGTM."
Funding:
- "Sequoia's Josephine Chen and Alfred Lin led the seed round along with Bain Capital Ventures, with participation from a bunch of angels like Ramp co-founders Eric Glyman and Karim Atiyeh, Opendoor co-founder Eric Wu, Casetext co-founder Jake Heller, Instacart co-founder Max Mullen, and the co-founders of Flatiron Health, Zach Weinberg and Gil Shklarski."
- "When we think about seed investing, for us, it's probably 70% around the team and 30% around the market..." (Chen); "legal work is a $300 billion industry".
- Chen: "We had seen, even in our own portfolio [companies], how negotiating contracts can be a bottleneck for growth." Legal, in her view, is "a bull's-eye case for the use of LLMs."
Lawyers' role: only as above ("hired lawyers who use its internally developed AI software"; "with human overseers").
Pricing: NOT FOUND (no price, fee or billing model anywhere in the article; searched text for pric*, fee, flat, hourly).
"Under current rules" / regulation / ethics / unauthorized practice / bar / supervision / licensing: NOT FOUND (searched text for "current rules", "regulat", "ethic", "supervis", "licens", "rule": none in the article body; the single "regulat" hit in the page is a different article's headline in a sidebar).

### 4. What the evidence sheet says (E8) and where it is wrong
E8 verbatim: "TechCrunch, 17 June 2025 (https://techcrunch.com/2025/06/17/sequoia-backed-crosby-launches-a-new-kind-of-ai-powered-law-firm). Shows, per the outline: Crosby launched as a Sequoia-backed AI-powered law firm operating with lawyers under current rules. Does not show: any rule change, outcomes or quality. Not yet read for this sheet."
- "Sequoia-backed", "AI-powered law firm", "launched": SUPPORTED ("came out of stealth with a $5.8 million seed round led by Sequoia"; soft-launched in January 2025 per the founders).
- "operating with lawyers": SUPPORTED ("has hired lawyers who use its internally developed AI software"; "with human overseers").
- "under current rules": UNSUPPORTED BY THIS ARTICLE. The phrase and any discussion of rules, regulation or ethics are NOT FOUND. "Under current rules" appears to be the outline's gloss, not TechCrunch's words. (A later trade article, Nonbillable 16 Nov 2026, says "Similar restrictions apply in the US, where Crosby is betting that the rules will eventually change" about the US; that is a different source and date.)
- "Does not show any rule change, outcomes or quality": SUPPORTED. Note the one performance claim in the article is promissory: "currently promising that its AI software, with human overseers, can review a new client contract in under an hour" and "over 1,000 customer contracts" reviewed; no quality metric.
- The sheet itself says "Not yet read for this sheet"; it has now been read in full.

### 5. Problems found
- The article's "$5.8 million seed round" is the only funding figure; Crosby later raised more (trade press in November 2026 reports a $60 million Series B in March 2026; the Crosby site lists "Series A ... Oct 8, 2025" and "Series B ... Mar 31, 2026" as journal posts). Do not mix June 2025 headcount (about 19) with November 2026 claims (Nonbillable: "around 60 lawyers").
- "launches" in the headline vs the article's "just came out of stealth" and January soft launch: the launch/announcement date is 17 June 2025.

### 6. Open items
- No independent verification of the 1,000-contract and under-an-hour claims (company statements).

---

## Source 4. Crosby company blog, "Building safer lawyer agents" (Ryan Daniels) — evidence sheet E3

### 1. Identification
- Title on page: "Building safer lawyer agents" (HTML `<title>`: "AI Agent Insurance: Why Crosby Insured Its Legal Agents | Crosby | The AI-Powered Law Firm"; `og:title` "Building safer lawyer agents"). Author line: "Ryan Daniels·November 9, 2026".
- URL: https://crosby.ai/blog/ai-agent-insurance. Class: PRIMARY (the company's own post), and self-interested: it is the company's own claim.
- Page-level description meta: "Crosby has secured a $5 million insurance policy covering the work of our AI agents. We believe this is the first time a law firm has obtained liability coverage for its agents."
- No Wayback snapshot found (Wayback availability query for Nov 2026 returned none), so I cannot show whether the page text changed after posting.

### 2. Access log
| URL | Status | Tool | Retrieved | Bytes | sha256 | Local path |
| --- | --- | --- | --- | --- | --- | --- |
| https://crosby.ai/blog/ai-agent-insurance | 200 text/html | curl | 2026-12-10 | 333425 | 21feece81ed621ef4989beea0f509e17a72dad6052ddd4184762f5ee4769b8f7 | SRC/crosby/post.html |
| (page text, tag-stripped) | n/a | tag-strip | 2026-12-10 | 4787 | 58e3889bd14e8f108f7b071a1a3071cc85b0a975f6bac29604e91173bc635a89 | SRC/crosby/post.txt |

### 3. Verbatim quote bank (the entire post body, in order)
- "About nine months ago, we noticed that our agents could outperform our lawyers on certain tasks. Agents are faster, cheaper and sometimes smarter. For these cases, we have an obligation to our clients to remove lawyer review, and let the agents work for them directly1."
- Footnote 1: "Indeed, under ABA Model Rule 1.1, lawyers have an ethical obligation to incorporate technology into their practices that benefit their clients."
- "The only trustworthy way to do this is to guarantee quality. This is why our clients opt to work with us, as an insured, registered law firm, over using a software tool."
- "To that end, Crosby has secured a $5 million insurance policy covering the work of our agents. We believe this is the first time a law firm has obtained liability coverage for its agents, and it is an important step in building the agentic law firm."
- "Attorneys have malpractice insurance. If they make a mistake, their clients are covered. We needed an equivalent backstop for AI."
- "When the policy took effect at the start of November, we removed lawyer oversight from any task that doesn't legally require their involvement — what we call 'paralegal tasks.' This is about 20% of the work our lawyers used to do. Now they have more time to be great lawyers: to think, advise clients, and make hard judgment calls."
- "We worked with Testudo, which is backed by Lloyd's of London, to obtain the coverage. Testudo conducted a technical analysis of our systems, models, governance controls and logs of human review steps. It also reviewed internal company contracts and policies. We needed to show insurers that agents are safer than humans for certain tasks."
- "On any given day, we have an equal number of agents and attorneys reviewing contracts. By the end of this year, we expect that ratio to be 15-to-1."
- "Crosby is early to this. But a year from now, we believe that every serious law firm will carry insurance for its attorneys and its agents. Regulations will change so that agents can handle more substantive legal work without lawyer oversight. We welcome that future."

Date verification: the page shows "November 9, 2026". Corroboration: Law360 Pulse (Nov 10, 2026) says Crosby "announced Monday"; 9 November 2026 is a Monday. CONFIRMED.
Amount: "$5 million" CONFIRMED in the post. The post does not say per-claim vs aggregate limit, currency, premium, retention, deductible, policy period or insurer's name beyond Testudo.
Insurer name: "Testudo" appears in the post only as the party "we worked with ... to obtain the coverage", "backed by Lloyd's of London". The post does NOT call Testudo "the insurer". Trade press calls Testudo "specialist AI liability insurer and Lloyd's coverholder" (Reinsurance News, 27 Nov 2026; this repeats Testudo's press statement) and "a Lloyd's coverholder that specializes in AI liability" (Insurance Business, 4 Dec 2026). A coverholder writes policies on behalf of Lloyd's syndicates; the underwriting syndicate is not named for this policy.
Exact wording on removal of oversight: "we removed lawyer oversight from any task that doesn't legally require their involvement — what we call 'paralegal tasks.' This is about 20% of the work our lawyers used to do." The post does not use "do not need lawyers".
What the post does not say (searched the text): policy scope (which tasks/clients), exclusions, limits (per claim/aggregate), retention, premium, policy period, claims-made vs occurrence, whether any claim has been paid or made, what "paralegal tasks" include, which law or rule defines "legally require their involvement", jurisdiction(s), any quality or error-rate figure, who is the named insured, whether clients are insured parties. "Technical analysis" by Testudo is described but no result is given.

### 3b. Independent and secondary reports of the same story (only those I read)
| Report | Date | Read how | What it adds / limits |
| --- | --- | --- | --- |
| Reinsurance News, "Testudo provides AI agent insurance to AI-native law firm Crosby" https://www.reinsurancene.ws/testudo-provides-ai-agent-insurance-to-ai-native-law-firm-crosby/ | 27 Nov 2026 | full text read (SRC/crosby/ind2.html) | Reproduces Testudo's announcement: "Testudo, the specialist artificial intelligence (AI) liability insurer and Lloyd's coverholder, has insured the agents of Crosby, a New York-based AI-native law firm." No $5 million figure; no scope. Quotes Daniels: "We believe the rules will evolve as the technology demonstrates what agents can do, and we want to be able to say, 'Look, our agents can do this, and they're already insured.'" Insurer-side confirmation of the existence of cover, but from the insurer's own press release. |
| insurance-edge.net, "Testudo Insures AI Agents at Crosby Hybrid Law Firm" https://insurance-edge.net/2026/11/26/testudo-insures-ai-agents-at-crosby-hybrid-law-firm/ | 26 Nov 2026 | full text read (ind7) | Same press-release text. States "Crosby was founded in 2024". Not independent of Testudo. |
| Insurance Business (Stephen Owens), "Law firm gets Lloyd's-backed cover for AI agents that work independently" https://www.insurancebusinessmag.com/us/news/breaking-news/law-firm-gets-lloydsbacked-cover-for-ai-agents-that-work-independently-599950.aspx | 4 Dec 2026 | full text read (ind1) | "It now has a $5 million policy backed by Lloyd's of London capacity." "The cover started on November 3." "Neither company has disclosed the premium, the retention or the full policy wording." "Testudo's standard generative AI liability form is written on a claims-made basis." The firm's 94% figure "is Crosby's own figure and has not been independently audited." Notes that the Solicitors Regulation Authority's Garfield.Law approval kept human accountability, and "In most states, law firms still have to be owned by lawyers." Quotes Daniels (from LinkedIn, per the article). Trade press, partly commentary. |
| Nonbillable (Rachel Scepanovic), "Crosby takes lawyers out of the loop after securing $5m cover for AI agents" https://www.nonbillable.co.uk/news/crosby-ai-insurance-removes-lawyer-oversight | 16 Nov 2026 | full text read (ind4) | Says the covered tasks, "According to The New York Times, ... include answering questions about documents, reformatting documents and applying predefined legal rules." Reports Crosby has "around 60 lawyers". The New York Times article itself: NOT read, no URL found; cited here only second-hand. |
| Law360 Pulse (Matt Perez), "AI Law Firm Crosby Inks $5M Malpractice Insurance Policy" https://www.mlex.com/pulse/legal-tech/articles/2548170/ai-law-firm-crosby-inks-5m-malpractice-insurance-policy | 10 Nov 2026 | teaser only (gated) | "announced Monday the securing of a $5 million malpractice insurance policy with Lloyd's of London-backed startup..." Confirms the date and the $5M as announced; rest gated. |
| Bloomberg Law, "AI Agent Insurance Points to Future of Law Without Lawyers" https://news.bloomberglaw.com/legal-ops-and-tech/ai-agent-insurance-points-to-future-of-law-without-lawyers | undated in teaser | teaser only (gated) | Teaser says Crosby's "plans to buy liability insurance for its AI outputs" raise questions; per Insurance Business, a Bird & Bird partner told Bloomberg Law in August (2026) when Crosby first floated the idea. Body not read. |
All of these trace to Crosby's own statements or Testudo's press statement; none independently verifies the $5 million limit, scope, or that any claim has been paid. The 20% workload share and "paralegal tasks" classification are Crosby's.

### 4. What the evidence sheet says (E3) and where it is wrong, incomplete or unsupported
E3 verbatim: "Crosby company blog post, 'Building safer lawyer agents' (9 November 2026). Shows: an AI legal company reports obtaining $5 million of coverage for its AI agents from an insurer, Testudo, and says it removed lawyer oversight from tasks it says do not need lawyers. Does not show: the policy's scope, exclusions, limits, paid claims or independent confirmation. It is the company's own claim. A New York Times article on the same story was not read."
- Date 9 November 2026: CONFIRMED on the page; corroborated by Law360 Pulse ("announced Monday", 10 Nov).
- "$5 million": CONFIRMED in the post.
- "from an insurer, Testudo": PARTLY. The post says "We worked with Testudo, which is backed by Lloyd's of London, to obtain the coverage." It does not name Testudo as the insurer. Trade press (from Testudo's own release) describes Testudo as insurer and Lloyd's coverholder. Safer wording: "obtained through Testudo, which is backed by Lloyd's of London."
- "tasks it says do not need lawyers": MISCHARACTERISED. The post says tasks that do not "legally require their [lawyers'] involvement", called "paralegal tasks", "about 20% of the work our lawyers used to do". A legal-requirement test is different from "do not need lawyers" (a quality or necessity test). The post separately says agents "could outperform our lawyers on certain tasks. Agents are faster, cheaper and sometimes smarter."
- "Does not show: scope, exclusions, limits, paid claims or independent confirmation": SUPPORTED for the post itself (see "does not say" list). Update: independent confirmation of the existence of cover now exists only as Testudo's own press statement echoed by trade press; no independent verification of terms. The NYT article remains unread (second-hand mention in Nonbillable only).
- The sheet omits: the 20% share; "equal number of agents and attorneys ... 15-to-1" expectation by end of 2026; the claim that the firm is "an insured, registered law firm"; the forward claim "Regulations will change so that agents can handle more substantive legal work without lawyer oversight"; the footnote relying on ABA Model Rule 1.1 (the duty to "incorporate technology"; compare ABA Formal Opinion 512, E1).

### 5. Problems found
- Quote drift: Insurance Business and Nonbillable attribute these Daniels sentences to a "post"/LinkedIn post: "We needed to invent a safe way for our agents to do client-facing work without human oversight," "As soon as the policy went into effect on Nov 3, we removed lawyer oversight from any task that doesn't legally require licensed attorney oversight," and "This is just the beginning ... Once regulations change, we see no reason why our agents can't do excellent legal work too." None of those strings appears in the blog page as retrieved on 2026-12-10 (the blog says "When the policy took effect at the start of November, we removed lawyer oversight from any task that doesn't legally require their involvement"). They likely come from a LinkedIn post, a different version, or an edited blog. Do not attribute them to the blog post. I could not check LinkedIn.
- Date inconsistency of the effective date: blog "start of November"; Insurance Business and Nonbillable "Nov 3". Compatible, not contradictory.
- "$5 million" reported by trade press as "malpractice insurance" (Law360 Pulse) and "liability" (Crosby). The post says "liability coverage" and compares it to attorney malpractice insurance. Coverage type (professional liability vs technology E&O vs a bespoke AI liability form) is not in the post.
- The blog title in `<title>` ("AI Agent Insurance: Why Crosby Insured Its Legal Agents") differs from the displayed title ("Building safer lawyer agents"); cite the displayed title and URL.

### 6. Open items
- NYT article: not located or read.
- LinkedIn post by Daniels: not accessed.
- Bloomberg Law and Law360 Pulse bodies: gated.
- Policy wording, premium, retention, limits structure, claims history: unavailable anywhere I looked.

---

## Source 5. Thomson Reuters Institute, "Law Firm Financial Index Q3 2026: Expense pressure dampens law firms' hottest summer" — evidence sheet E6

### 1. Identification
- Title: "Law Firm Financial Index Q3 2026: Expense pressure dampens law firms' hottest summer". Issuer: Thomson Reuters Institute (the web page's own domain marker is institute.thomsonreuters.com). Date shown: "Legal Market · November 3, 2026 · 8 min" (read time). Report label in the URL: lffi-q3-2026-expense-pressure.
- URL: https://www.thomsonreuters.com/en/institute/reports/lffi-q3-2026-expense-pressure
- Class: PRIMARY (the issuer's own web report). Methodology note at foot: "The LFFI is a composite score, representing the quarter-over-quarter change in the key drivers of law firm profitability, including rates, demand, productivity, and expenses."
- Gated? No. The full report text, figure captions and methodology were returned without login. A "Get in touch with one of our experts" form and newsletter form exist, but nothing in the article was withheld. Figures are interactive charts with text alternatives (captions and "View data table"; the data tables are not in the text I extracted beyond the captions).

### 2. Access log
| URL | Status | Tool | Retrieved | Bytes | sha256 | Local path |
| --- | --- | --- | --- | --- | --- | --- |
| https://www.thomsonreuters.com/en/institute/reports/lffi-q3-2026-expense-pressure | 200 text/html | curl | 2026-12-10 | 437263 | b824e86bd53e9deca2c9b413599e7d93d53f4cfea8b228593164bc1ade880f21 | SRC/tr-lffi/lffi.html |
| (page text, tag-stripped) | n/a | tag-strip | 2026-12-10 | 20051 | 558f1578ba0a60b42c24ecbd7c9c0bc2261854826b5ef64605612cde360c608a | SRC/tr-lffi/lffi.txt |

The HTML carries the comment "Last Published: Wed Dec 09 2026" (a site-republish stamp, not the report date). No `datePublished` field found; the visible date "November 3, 2026" is the only publication date and matches E6.

### 3. Verbatim quote bank
Summary and key takeaways:
- Meta description / subtitle: "Law firms had a busy third quarter of 2026 with strong demand and widening margins, but rising expenses pulled the Thomson Reuters' Law Firm Financial Index (LFFI) down six points to 54."
- "Expenses drove the score down — Direct costs grew at their fastest pace in two years, largely because associate pay rose, and midsize firms sped up their raises sharply. Overhead per lawyer climbed 5.8%, and technology spending accounted for much of that increase."
- "Demand was strong but leaning defensive — Weekday-adjusted demand grew 3.2% in Q3 2026, the best of the year so far. Counter-cyclical practices like labor & employment, litigation, and bankruptcy outpaced transactional work, which could be read as a sign that firms are seeing economic uncertainty rather than confidence."
- "Momentum faded late in the quarter — Demand slowed in September after a strong July and August, and margin gains narrowed in every segment from Q2 to Q3, but the good news is that firms are still profitable."
- "Law firms enjoyed one of their busiest quarters ever in the third quarter of 2026, with rates holding at all-time highs and productivity in the black; however, multiple factors worked to either suppress performance or build to a warning. The Law Firm Financial Index (LFFI) fell six points in Q3 2026 to a score of 54, close to the index's historic average score."
- Figure 1 caption: "The latest score is 54 in Q3 2026, down from 60 in Q2 2026."
Demand:
- "Growth of 3.2% on a weekday-adjusted basis made Q3 the strongest quarter for demand so far in 2026. And that's despite measuring up against the heights of Q3 2025."
- September: "July and August were the strongest months of the third quarter, and for a time it appeared that the quarter might match or even surpass the 3.7% weekday-adjusted growth seen in Q3 2025. September told a different story, however, as demand slowed meaningfully, resulting in 3.2% growth for the quarter."
- "Between Q1 2023 and Q2 2025, weekday-adjusted demand growth never exceeded around 2.4%. Since Q3 2025, however, every quarter has come in at 2.8% or higher. ... a 3.2% finish after a September dip remains unusually strong even by recent standards. Combined with rate growth that's holding at above 7%, overall revenue growth remains extraordinarily strong and is outpacing expense growth, albeit by a declining degree, especially as hiring season kicks into gear."
- Practice mix: "Labor & employment was the fastest-growing practice in Q3, followed by corporate work, litigation, and bankruptcy. ... Labor & employment, litigation, and bankruptcy are all counter-cyclical practices, which posted a combined 3.4% weekday-adjusted growth in Q3. Transactional work was slightly more muted, growing by 2.8% ... Thus, firms are busy, but the balance of their work is tipping towards an economic environment of uncertainty rather than one of confidence."
Expenses:
- "Direct expenses ended the quarter growing at the fastest pace of any quarter in the past two years on a rolling 12-month basis."
- Figure 2 caption: "In Q3 2026, direct expenses grew 8.9%, overhead expenses 8.1% and worked rates 7.3%, while demand grew 3.2% and productivity 0.3%." (year over year, Q3 '26 vs Q3 '25).
- Figure 7 caption values: Q3 2026 "Total expenses 8.3%", "Total expenses per lawyer 5.5%", "PPEP 12.7%" (Q3 2025: 8.1%, 4.9%, 12.8%; Q3 2021: 4.2%, 3.7%, 15.5%).
- Associate pay: "The top 200 Am Law firms held to last year's growth pace or were even slightly lower, while midsize firms accelerated the pace of their associate pay significantly, nearly doubling 2025's pace and tripling that of 2024." Figure 5 caption: midsize 2.0% to 3.6% to 6.5%; Am Law 100 3.5%, 4.9%, 3.6%; Am Law Second Hundred 3.2%, 4.8%, 4.7%.
Technology / AI wording (all instances; searched the full text for AI, artificial, generative, technology):
- "Meanwhile, overhead expenses per lawyer grew 5.8% in Q3, with most of the push coming from a now familiar source. Higher technology spending accounted for 1.3 percentage points of firms' total growth in overhead per lawyer. Put more simply, if a firm spent $100 per lawyer on overhead a year ago, it now spends $105.80, and $1.30 of that additional $5.80 went to technology alone."
- Figure 6 caption: "Technology contributed +1.3, compensation and administration +1.0, taxes +0.5, marketing and business development +0.5, outside services +0.4, benefits +0.4, knowledge management +0.3 and support staff and other accounts +1.4, for total growth of 5.8%."
- "In Q3 2025, extreme geoeconomic tension and AI frenzy fed law firm demand and pushed profits to record levels." This is the only use of "AI" in the article text; it refers to Q3 2025, not Q3 2026. NOT FOUND: any statement that AI changed 2026 productivity, headcount or hiring. Productivity grew 0.3% (Figure 2 caption).
Margins: "All three law firm segments continued to widen their margins in Q3: the Am Law 100 by 3.6 percentage points, the Am Law Second Hundred by 1.8, and midsize firms by 1.4 year-over-year." "margin gains narrowed in every segment from Q2 to Q3." Closing: "Should that falter in the fourth quarter, the LFFI could fall far below the middling score at which it currently sits. In other words, the LFFI is doing as it did when it dropped 17 points following the industry's Q3 2021 heights: offering a warning."
Definitions: weekday-adjusted growth "control[s] for the impact of structural differences in year-over-year results, distinguishing it from our traditional nominal growth calculation."

### 4. What the evidence sheet says (E6) and where it is wrong
E6 verbatim: "Thomson Reuters Institute, Law Firm Financial Index Q3 2026 (3 November 2026). Shows: demand grew about 3.2% in Q3 2026 while expenses rose, with demand weakening in September. Does not show: any causal AI productivity or hiring effect. The publisher sells legal technology. Bears on the cost-and-demand rival."
- Date 3 November 2026: CONFIRMED ("November 3, 2026").
- "demand grew about 3.2%": SUPPORTED, but the source's qualifier is "weekday-adjusted" (and year-over-year, Q3 2026 vs Q3 2025). The sheet drops "weekday-adjusted".
- "expenses rose": SUPPORTED and understated: direct expenses +8.9%, overhead +8.1%, total expenses +8.3%; direct costs "fastest pace in two years"; overhead per lawyer +5.8%.
- "demand weakening in September": SUPPORTED as worded but needs care. The 3.2% already includes September. The report calls Q3 "the strongest quarter for demand so far in 2026" and "unusually strong even by recent standards"; September "slowed meaningfully" relative to July and August, which would have brought the quarter to or above Q3 2025's 3.7%. The sheet's order (growth, then weakening) could be read as a downturn in September; the source describes a slowdown from a high level.
- "Does not show any causal AI productivity or hiring effect": SUPPORTED. The report's AI/technology wording is: technology spending contributed 1.3 of the 5.8 points of overhead-per-lawyer growth, productivity +0.3%, and a backward reference to "AI frenzy" in Q3 2025.
- "The publisher sells legal technology": not stated anywhere on the report page text I extracted (outside the nav); this is the sheet's own statement and I did not verify it from the page. Not checked against any other source.
- Omitted but material: LFFI fell six points to 54 (60 in Q2); rates at "all-time highs" with worked rates +7.3%; revenue outpacing expenses; counter-cyclical practices ahead of transactional; midsize associate pay surge; margins widening in all segments but narrowing Q2 to Q3.

### 5. Problems found
- "about 3.2%" vs "weekday-adjusted 3.2%": a nominal-growth reader would not get the same number.
- The word "hiring" appears once in the report ("especially as hiring season kicks into gear"), as a cost pressure on expenses, not as evidence on staffing numbers. The report's topic tags include "Lawyer Staffing & Headcount", but no headcount figures appear in the text I extracted.

### 6. Open items
- Interactive "View data table" contents beyond figure captions are not in the extracted text.
- Whether a separate PDF/gated edition exists: not checked.
- Publisher business (E6's last claims): not verified here.

---

## Section 6. Evidence-sheet line-by-line discrepancy list (E3, E4, E5, E6, E8)

| Line | Sheet says | Source says (exact words) | Verdict |
| --- | --- | --- | --- |
| E3 date | "9 November 2026" | Page shows "Ryan Daniels·November 9, 2026"; Law360 Pulse (10 Nov): "announced Monday" | Confirmed |
| E3 amount | "$5 million of coverage" | "Crosby has secured a $5 million insurance policy covering the work of our agents." | Confirmed |
| E3 insurer | "from an insurer, Testudo" | "We worked with Testudo, which is backed by Lloyd's of London, to obtain the coverage." | Partly: post does not call Testudo the insurer; trade press (from Testudo release) calls it "specialist AI liability insurer and Lloyd's coverholder" |
| E3 scope of oversight removal | "tasks it says do not need lawyers" | "any task that doesn't legally require their involvement — what we call 'paralegal tasks.' This is about 20% of the work our lawyers used to do." | Mischaracterised ("legally require" is not "need"); 20% omitted |
| E3 "does not show" list | scope, exclusions, limits, paid claims, independent confirmation | None of these appear in the post | Confirmed; trade press adds only "Neither company has disclosed the premium, the retention or the full policy wording" (Insurance Business) |
| E3 NYT | "A New York Times article ... was not read." | Still not read; cited second-hand by Nonbillable | Unchanged |
| E4 offers share | "about 80% of offers ... employer-sponsored" | "80% of offers resulted from employer sponsored recruiting, compared to just 20%"; base: offers for 2026 2L summer programs; respondent count not stated | Confirmed (exact 80%) |
| E4 office size | "eight ... in 2025 versus nine in 2024" | "average number of 2L summer associates per individual office was eight in 2025, down from nine in 2024, and 10 in 2022 and 2023" | Confirmed; incomplete (2022-23 = 10; blended office/firm data) |
| E4 offers volume | "nearly unchanged in total" | "essentially flat, increasing by just 0.4%" | Confirmed |
| E4 AI | "Does not show: any AI cause" | AI/artificial/generative: NOT FOUND | Confirmed |
| E5 growth | "about 16% ... among responding offices" | "overall hiring up 16%"; "increased 16.4% from 2024 in these 305 offices/firms" | Confirmed |
| E5 who grew | "mostly larger firms" | "Smaller firms of 250 or fewer lawyers saw the largest gains ... up nearly 44%"; "firms of more than 1,000 lawyers ... saw the smallest increase (+10.6%)"; press release: 44% / 20% / 11% | WRONG on rates; see errata-E5.md |
| E5 base | not stated | 305 offices; 10% / 34% / 56% by size | Incomplete |
| E5 AI | "Does not show ... AI substitution" | AI: NOT FOUND in both NALP texts | Confirmed |
| E6 date | "3 November 2026" | "November 3, 2026" | Confirmed |
| E6 demand | "about 3.2%" | "Weekday-adjusted demand grew 3.2% in Q3 2026, the best of the year so far" | Confirmed but drops "weekday-adjusted" |
| E6 expenses | "expenses rose" | direct +8.9%, overhead +8.1%, total expenses +8.3% | Confirmed, understated |
| E6 September | "demand weakening in September" | "Demand slowed in September after a strong July and August"; "3.2% growth for the quarter" includes September | Confirmed; frame as slowdown from a high |
| E6 AI | "Does not show: any causal AI productivity or hiring effect" | only AI mention: "AI frenzy fed law firm demand" in Q3 2025; technology spending +1.3 pts of overhead growth; productivity +0.3% | Confirmed |
| E6 "publisher sells legal technology" | stated | not on the report page | Unverified here |
| E8 "under current rules" | "operating with lawyers under current rules" | phrase and any rules/regulation/ethics talk: NOT FOUND; article: "hired lawyers who use its internally developed AI software ... with human overseers" | Unsupported by the article; "operating with lawyers" supported |
| E8 funding/date | "Sequoia-backed", "17 June 2025" | "$5.8 million seed round led by Sequoia"; "5:00 AM PDT · June 17, 2025" | Confirmed |
| E8 "Not yet read" | | now read in full | Updated |

---

## Summary for the dispatcher (30 seconds)
All five sources reached PRIMARY text (NALP press release and Bulletin+/press release via PDF text layer and page text; TechCrunch full article; Crosby blog full post; Thomson Reuters page ungated and complete). Evidence-sheet E4 and E6 check out (E6 should carry "weekday-adjusted" and the September point is a slowdown within a strong 3.2% quarter). E5's "mostly larger firms" is wrong: NALP says firms of 250 or fewer lawyers grew about 44% against 10.6% for firms above 1,000 (305 offices; 16.4% overall); larger firms dominated the sample, not the growth rate, and supplied under 40% of the added hires in the 1,001+ band (my derivation). E3 overstates the insurer role of Testudo and paraphrases "doesn't legally require their involvement" as "do not need lawyers"; the post gives no scope, exclusions, limits or claims; trade press echoes Crosby/Testudo's own statements, and several Daniels quotes in the press are not in the blog text. E8's "under current rules" is not in the TechCrunch article. AI mentions: NOT FOUND in either NALP source; the TR report mentions only "AI frenzy" in Q3 2025 and technology spending (+1.3 pts of overhead growth).
