#!/usr/bin/env python3
"""Build the Stage 2 source registry and the two scenario refs files.

Registry IDs S01-S21 are reused unchanged from the Scenario 1 sources registry
(process/setup-2026-12-10-scenario-1-sources-verification/refs.json). New
sources start at S22 in first-citation order and are never reused or
re-numbered. Titles, years and URLs come from the frozen memo refs/receipts and
from the legal-source recheck; nothing here was invented.

Run from the repo root. Writes source-registry.json, refs-s2.json and
refs-s3.json next to this script's parent directory.
"""

import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)

# id: (title, year, doi, url, scenarios, note)
SOURCES = {
    "S01": ("ABA Formal Opinion 512, Generative AI Tools (official ABA page)", 2024, None,
            "https://www.americanbar.org/groups/professional_responsibility/resources/ethics/faq/formal_opinions/formal-opinion-512/",
            ["S1", "S2", "S3"],
            "Reused from the Scenario 1 registry. ABA live page returns 403 to automated fetch; content checked from the hosted copies (S21 for Scenario 1, S22 for Scenarios 2 and 3)."),
    "S02": ("Dahl, Magesh, Suzgun and Ho, Large Legal Fictions: Profiling Legal Hallucinations in Large Language Models (Journal of Legal Analysis 16(1))", 2024,
            "10.1093/jla/laae003", "https://doi.org/10.1093/jla/laae003",
            ["S1", "S3"], "Reused from the Scenario 1 registry; content-check wording carried verbatim."),
    "S03": ("Crosby company blog, Building safer lawyer agents (displayed title; page title: AI Agent Insurance: Why Crosby Insured Its Legal Agents)", 2026, None,
            "https://crosby.ai/blog/ai-agent-insurance",
            ["S1", "S2", "S3"],
            "Reused from the Scenario 1 registry. crosbylegal.com 301-redirects to crosby.ai. Company's own claim."),
    "S04": ("NALP press release, Perspectives on 2025 Law Student Recruiting (26 January 2026)", 2026, None,
            "https://www.nalp.org/uploads/PressReleases/NALP2026PerspectivesLawStudentRec_1.26.26.pdf",
            ["S1", "S2", "S3"], "Reused from the Scenario 1 registry; content-check wording carried verbatim."),
    "S05": ("NALP research on lateral hiring, NALP Bulletin+ May 2026", 2026, None,
            "https://www.nalp.org/0526research",
            ["S1", "S2", "S3"], "Reused from the Scenario 1 registry; content-check wording carried verbatim, including the errata on firm size."),
    "S06": ("Thomson Reuters Institute, Law Firm Financial Index Q3 2026: Expense pressure dampens law firms' hottest summer", 2026, None,
            "https://www.thomsonreuters.com/en/institute/reports/lffi-q3-2026-expense-pressure",
            ["S1", "S3"], "Reused from the Scenario 1 registry. In Scenario 3 the safety-community card lists it as background only."),
    "S07": ("Thoughtworks, Jev and the rise of decision models: what you need to know and why they matter (Ken Mugrage, 12 October 2026)", 2026, None,
            "https://www.thoughtworks.com/insights/blog/generative-ai/jev-decision-models-what-need-know-why",
            ["S1", "S2", "S3"], "Reused from the Scenario 1 registry; content-check wording carried verbatim."),
    "S08": ("Thomson Reuters press release, Law Firms Thrive as Demand and Worked Rates Increase (11 August 2025)", 2025, None,
            "https://www.thomsonreuters.com/en/press-releases/2025/august/law-firms-thrive-as-demand-and-worked-rates-increase",
            ["S1"], "Reused from the Scenario 1 registry. Not cited in the Shock 2 or Shock 3 sections of any sheet, card or memo (builders N7 cites it in Shock 1 only)."),
    "S09": ("National Jurist, NALP report: Law student recruiting moves earlier as employer-sponsored hiring dominates (30 January 2026)", 2026, None,
            "https://nationaljurist.com/nalp-report-law-student-recruiting-moves-earlier-as-employer-sponsored-hiring-dominates/",
            ["S1"], "Reused from the Scenario 1 registry. Not cited in the Shock 2 or Shock 3 sections (displaced N5, Shock 1)."),
    "S10": ("National Jurist, Entry-level associate hires exceed lateral hires at large law firms in 2024, says NALP Foundation (29 April 2025)", 2025, None,
            "https://nationaljurist.com/entry-level-associate-hires-exceed-lateral-hires-at-large-law-firms-in-2024-says-nalp-foundation/",
            ["S1"], "Reused from the Scenario 1 registry. Not cited in the Shock 2 or Shock 3 sections (displaced N6, Shock 1)."),
    "S11": ("Masanet et al., Recalibrating global data center energy-use estimates (Science)", 2020,
            "10.1126/science.aba3758", None,
            ["S1", "S3"], "Reused from the Scenario 1 registry. Abstract-level read only (publisher 403)."),
    "S12": ("Strubell, Ganesh and McCallum, Energy and Policy Considerations for Deep Learning in NLP (ACL 2019)", 2019, None,
            "https://aclanthology.org/P19-1355/",
            ["S1"], "Reused from the Scenario 1 registry. Not cited in the Shock 2 or Shock 3 sections."),
    "S13": ("Li, Yang, Islam and Ren, Making AI Less Thirsty: Uncovering and Addressing the Secret Water Footprint of AI Models (arXiv 2023)", 2023, None,
            "https://arxiv.org/abs/2304.03271",
            ["S1"], "Reused from the Scenario 1 registry. Not cited in the Shock 2 or Shock 3 sections."),
    "S14": ("Luccioni, Jernite and Strubell, Power Hungry Processing: Watts Driving the Cost of AI Deployment? (FAccT 2024)", 2024,
            "10.1145/3630106.3658542", None,
            ["S1", "S3"], "Reused from the Scenario 1 registry. Content checked from the arXiv preprint."),
    "S15": ("Amoore, Cloud geographies: Computing, data, sovereignty (Progress in Human Geography)", 2016,
            "10.1177/0309132516662147", None,
            ["S1", "S2", "S3"], "Reused from the Scenario 1 registry. Abstract-level read only; 2016 article, print issue 2018."),
    "S16": ("LawNext/LawSites, Thomson Reuters Launches Thomson, Its Own Proprietary LLM Trained on Westlaw and Practical Law Content (24 August 2026)", 2026, None,
            "https://www.lawnext.com/2026/08/thomson-reuters-launches-thomson-its-own-proprietary-llm-trained-on-westlaw-and-practical-law-content.html",
            ["S1"], "Reused from the Scenario 1 registry. Not cited in the Shock 2 or Shock 3 sections (humanists N7, Shock 1)."),
    "S17": ("LawNext/LawSites, Study Estimates 2% of Federal Court Opinions Are Written With the Assistance of AI (December 2026)", 2026, None,
            "https://www.lawnext.com/2026/12/study-estimates-2-of-federal-court-opinions-are-written-with-the-assistance-of-ai.html",
            ["S1"], "Reused from the Scenario 1 registry. Not cited in the Shock 2 or Shock 3 sections."),
    "S18": ("The Daily Record, It's no hallucination: AI-generated errors persist in court filings (9 November 2026)", 2026, None,
            "https://thedailyrecord.com/2026-11-09/its-no-hallucination-ai-generated-errors-persist-in-court-filings/",
            ["S1"], "Reused from the Scenario 1 registry. Not cited in the Shock 2 or Shock 3 sections."),
    "S19": ("Weber-Wulff et al., Testing of detection tools for AI-generated text (International Journal for Educational Integrity)", 2023,
            "10.1007/s40979-023-00146-z", "https://doi.org/10.1007/s40979-023-00146-z",
            ["S1"], "Reused from the Scenario 1 registry. Not cited in the Shock 2 or Shock 3 sections. Abstract-level read via the arXiv preprint."),
    "S20": ("Bellini et al., Between human and AI: assessing the reliability of AI text detection tools (Current Medical Research and Opinion 40(3))", 2024,
            "10.1080/03007995.2024.2310086", "https://doi.org/10.1080/03007995.2024.2310086",
            ["S1"], "Reused from the Scenario 1 registry. Not cited in the Shock 2 or Shock 3 sections. Abstract-level read via Europe PMC."),
    "S21": ("ABA Formal Opinion 512 (ACC-hosted PDF copy of S01, used for the Scenario 1 content check)", 2024, None,
            "https://www.acc.com/sites/default/files/2024-08/2024.07.29-ABA-formal-opinion-512.pdf",
            ["S1"], "Reused from the Scenario 1 registry. Mirror row for S01; not cited in Scenarios 2 or 3."),
    "S22": ("ABA Formal Opinion 512 (LawNext-hosted PDF copy of S01, used for the Scenario 2 and 3 content check)", 2024, None,
            "https://www.lawnext.com/wp-content/uploads/2024/07/aba-formal-opinion-512.pdf",
            ["S2", "S3"],
            "Mirror row for S01, created because the v4 sourcing round read the opinion from this copy and the dossier records it as byte-identical to the archived ABA file. Same source as S01; content-check wording for the opinion is the S01 wording."),
    "S23": ("TechCrunch, Sequoia-backed Crosby launches a new kind of AI-powered law firm (Julie Bort, 17 June 2025)", 2025, None,
            "https://techcrunch.com/2025/06/17/sequoia-backed-crosby-launches-a-new-kind-of-ai-powered-law-firm/",
            ["S3"], "Packet E8. The phrase 'under current rules' is not in the article; see audit-notes S23."),
    "S24": ("Robert Ambrogi (LawSites/LawNext), In First Ethics Ruling on Gen AI, ABA Says Lawyers Must Have Reasonable Understanding of the Technology, But Need Not Become Experts (30 July 2024)", 2024, None,
            "https://www.lawnext.com/2024/07/in-first-ethics-ruling-on-gen-ai-aba-says-lawyers-must-have-reasonable-understanding-of-the-technology-but-need-not-become-experts.html",
            ["S2", "S3"],
            "Secondary reporting of S01. lawsitesblog.com/2024/07/... 301-redirects to this lawnext.com URL, so the memo rows labelled 'LawSites' and 'LawNext' are one article and one ID."),
    "S25": ("Business Wire (via Yahoo Finance), Testudo Provides AI Agent Insurance to Crosby as Legal AI Adoption Accelerates (25 November 2026)", 2026, None,
            "https://finance.yahoo.com/technology/ai/articles/testudo-provides-ai-agent-insurance-140000363.html",
            ["S2", "S3"], "Testudo's own release, carried as a paid press release. Names Testudo as insurer and Lloyd's coverholder; states no dollar limit."),
    "S26": ("Artificial Lawyer, Crosby Insures Paralegal Agents - Interview (10 November 2026)", 2026, None,
            "https://www.artificiallawyer.com/2026/11/10/crosby-insures-paralegal-agents-interview/",
            ["S2", "S3"], "Trade interview; company statements, including the $5 million figure and a 94% accuracy claim."),
    "S27": ("Reinsurance News, Testudo provides AI agent insurance to AI-native law firm Crosby (27 November 2026)", 2026, None,
            "https://www.reinsurancene.ws/testudo-provides-ai-agent-insurance-to-ai-native-law-firm-crosby/",
            ["S3"], "Reproduces Testudo's announcement; no dollar limit."),
    "S28": ("Insurance Business, Law firm gets Lloyd's-backed cover for AI agents that work independently (Stephen Owens, 4 December 2026)", 2026, None,
            "https://www.insurancebusinessmag.com/uk/news/breaking-news/law-firm-gets-lloydsbacked-cover-for-ai-agents-that-work-independently-599951.aspx",
            ["S3"], "Trade report; a /us/ URL with item id 599950 carries the same article."),
    "S29": ("TMCnet blog (Rich Tehrani), An AI law firm insured its agents. Underwriters may become AI's real regulators", 2026, None,
            "https://blog.tmcnet.com/rich-tehrani/ai/an-ai-law-firm-insured-its-agents-underwriters-may-become-ais-real-regulators.html",
            ["S2"], "Not located: the URL now redirects to the TMCnet blogs index and no copy of the post was recovered. See please-review."),
    "S30": ("Cimplifi (via JD Supra), Stepping Up to the Plate: Lawyer Duties in the Age of Generative AI", 2026, None,
            "https://www.jdsupra.com/legalnews/stepping-up-to-the-plate-lawyer-duties-1693734/",
            ["S2"], "Practitioner commentary listing six duty themes; treats ABA Formal Opinion 512 as mandating them."),
    "S31": ("EDRM (via JD Supra), Malpractice Insurance for AI Errors?", 2025, None,
            "https://www.jdsupra.com/legalnews/malpractice-insurance-for-ai-errors-3517803/",
            [], "New ID. Cited in the Shock 1 sections only (power-critics N6); it is not in the Scenario 1 registry and not cited in Scenarios 2 or 3."),
    "S32": ("JD Journal, NALP Reports More Summer Offers, but Counts Have Changed (5 December 2026)", 2026, None,
            "https://www.jdjournal.com/2026/12/05/nalp-summer-associate-offers-rise-41-percent/",
            [], "New ID. Cited in the Shock 1 sections only (power-critics N10, safety-community N7); not in the Scenario 1 registry and not cited in Scenarios 2 or 3."),
    "S33": ("JD Journal, Q3 2026 Legal Market Shows Strong Demand and Rising Costs (30 November 2026)", 2026, None,
            "https://www.jdjournal.com/2026/11/30/q3-2026-law-firm-demand-rising-expenses/",
            [], "New ID. Cited in the Shock 1 sections only (power-critics N11, safety-community N8); not in the Scenario 1 registry and not cited in Scenarios 2 or 3."),
    "S34": ("TechTimes, Harvey Closes $550M for Legal AI Model That Keeps Client Documents in Firm Control (9 September 2026)", 2026, None,
            "https://www.techtimes.com/articles/327111/20260909/harvey-closes-550m-legal-ai-model-that-keeps-client-documents-firm-control.htm",
            ["S3"], "Listed in the power-critics edited receipt (N12) with no body citation."),
    "S35": ("Digital Insurance (DIG-IN), Insurers using AI agents face audit, access, cyber concerns (Michael Shashoua, 2 December 2026)", 2026, None,
            "https://www.dig-in.com/news/insurers-using-ai-agents-face-audit-access-cyber-concerns",
            ["S2"], "Body behind a login wall; only the headline, standfirst and key-insight lines were readable."),
    "S36": ("Arizona Judicial Branch, Alternative Business Structure page", 2026, None,
            "https://www.azcourts.gov/cld/Alternative-Business-Structure",
            ["S3"], "Program page for Arizona's ABS licensing scheme; no date on the page."),
    "S37": ("Above the Law, The Heppner And Warner Rulings: Hobgoblin Consistency Or An Application Of Principle? (March 2026)", 2026, None,
            "https://abovethelaw.com/2026/03/the-heppner-and-warner-rulings-hobgoblin-consistency-or-an-application-of-principle/",
            ["S3"], "Commentary on S54 and S57; secondary."),
    "S38": ("Above the Law, Does Asking ChatGPT A Legal Question Make It Discoverable? It Depends! (February 2026)", 2026, None,
            "https://abovethelaw.com/2026/02/does-asking-chatgpt-a-legal-question-make-it-discoverable-it-depends/",
            ["S3"], "Commentary; secondary."),
    "S39": ("Robert Ambrogi (LawSites/LawNext), A Compendium of Legal Ethics Opinions on Gen AI, as Compiled by - You Guessed It - Gen AI (February 2025)", 2025, None,
            "https://www.lawnext.com/2025/02/a-compendium-of-legal-ethics-opinions-on-gen-ai-as-compiled-by-you-guessed-it-gen-ai.html",
            ["S2"], "Compilation of state ethics opinions assembled with an AI research tool."),
    "S40": ("Robert Ambrogi (LawSites/LawNext), Arizona Is First State To Eliminate Ban On Nonlawyer Ownership Of Law Firms (August 2020)", 2020, None,
            "https://www.lawnext.com/2020/08/arizona-is-first-state-to-eliminate-ban-on-nonlawyer-ownership-of-law-firms.html",
            ["S3"], "Reports an Arizona Supreme Court order; the order itself was not read."),
    "S41": ("Robert Ambrogi (LawSites/LawNext), Five Years After Reform: Stanford Study Offers Comprehensive Look at Legal Innovation in Arizona and Utah (June 2025)", 2025, None,
            "https://www.lawnext.com/2025/06/five-years-after-reform-stanford-study-offers-comprehensive-look-at-legal-innovation-in-arizona-and-utah.html",
            ["S3"], "Reports a Stanford Rhode Center study; the study itself was not read."),
    "S42": ("Robert Ambrogi (LawSites/LawNext), Utah Sandbox OKs Two Programs Enabling Non-Lawyers To Give Legal Advice On Medical Debt (May 2021)", 2021, None,
            "https://www.lawnext.com/2021/05/utah-sandbox-oks-two-programs-enabling-non-lawyers-to-give-legal-advice-on-medical-debt.html",
            ["S3"], "Reports the Utah sandbox approvals."),
    "S43": ("Robert Ambrogi (LawSites/LawNext), Norm Ai Raises $50 Million from Blackstone, Launches AI-Native Law Firm (November 2025)", 2025, None,
            "https://www.lawnext.com/2025/11/norm-ai-raises-50-million-from-blackstone-launches-ai-native-law-firm.html",
            ["S3"], "Funding fact and firm launch as reported."),
    "S44": ("Robert Ambrogi (LawSites/LawNext), From Product to Practice - Why Casetext's Former CTO Founded General Legal, An AI Native Law Firm (July 2026)", 2026, None,
            "https://www.lawnext.com/2026/07/lawnext-from-product-to-practice-why-casetexts-former-cto-founded-general-legal-an-ai-native-law-firm.html",
            ["S3"], "Interview; company statements."),
    "S45": ("Robert Ambrogi (LawSites/LawNext), Report From Thomson Reuters and Georgetown Law Says 2024 Was the Beginning of the End for the Traditional Law Firm Business Model (January 2025)", 2025, None,
            "https://www.lawnext.com/2025/01/report-from-thomson-reuters-and-georgetown-law-says-2024-was-the-beginning-of-the-end-for-the-traditional-law-firm-business-model.html",
            ["S2", "S3"], "Coverage of a forecast in a vendor-sponsored report, not the report itself."),
    "S46": ("Above the Law, The 10th Circuit's New AI Rules: Rules For Rules' Sake? (December 2026)", 2026, None,
            "https://abovethelaw.com/2026/12/the-10th-circuits-new-ai-rules-rules-for-rules-sake/",
            ["S3"], "Listed in the truth-defenders edited receipt (N4); no body citation in the card or sheet."),
    "S47": ("Above the Law, Content And Context Matter When Your Clients Use AI (October 2026)", 2026, None,
            "https://abovethelaw.com/2026/10/content-and-context-matter-when-your-clients-use-ai/",
            ["S3"], "Commentary on client-side AI use; secondary."),
    "S48": ("JD Supra, AI Conversations Are Becoming Discoverable Evidence: What a New Federal Court Ruling Means", 2026, None,
            "https://www.jdsupra.com/legalnews/ai-conversations-are-becoming-5582306/",
            ["S3"], "Practitioner commentary on a federal court ruling; secondary."),
    "S49": ("JD Supra, Texas Courts Strengthen Filing Verification Requirements: What the New Rules Mean", 2026, None,
            "https://www.jdsupra.com/legalnews/texas-courts-strengthen-filing-6721014/",
            ["S3"], "Listed in the truth-defenders edited receipt (N5); no body citation in the card or sheet."),
    "S50": ("Generative AI at Work", 2025,
            "10.1093/qje/qjae044", "https://doi.org/10.1093/qje/qjae044",
            ["S3"], "Brynjolfsson, Li and Raymond, Quarterly Journal of Economics 140(2). Listed in the safety-community edited receipt (N11) with no body citation. Journal page returns 403 to automated fetch; metadata checked at Crossref."),
    "S51": ("Reviewing Legal Privilege and Confidentiality Challenges in Enterprise Deployment of Large Language Models (Journal of Law, Globalisation and Policy 10(3))", 2025,
            "10.56201/jlgp.vol.10.no3.2025.pg150.176", "https://doi.org/10.56201/jlgp.vol.10.no3.2025.pg150.176",
            ["S3"], "Abstract page only (IIARD); full text not obtained."),
    "S52": ("ABA Model Rule 1.6, Confidentiality of Information (ABA page as archived 30 December 2024)", 2023, None,
            "https://web.archive.org/web/20241230033746/https://www.americanbar.org/groups/professional_responsibility/publications/model_rules_of_professional_conduct/rule_1_6_confidentiality_of_information/",
            ["S3"], "Read in the dossier round; live ABA page returns 403 to automated fetch."),
    "S53": ("Federal Rule of Civil Procedure 26, Duty to Disclose; General Provisions Governing Discovery (Cornell LII)", 2026, None,
            "https://www.law.cornell.edu/rules/frcp/rule_26",
            ["S3"], "Read in the dossier round; rule text, not a ruling."),
    "S54": ("United States v. Heppner, No. 25 Cr. 503 (JSR), ECF No. 27 (S.D.N.Y. Feb. 17, 2026) (memorandum stating reasons for a Feb. 10, 2026 bench ruling)", 2026, None,
            "https://storage.courtlistener.com/recap/gov.uscourts.nysd.652138/gov.uscourts.nysd.652138.27.0.pdf",
            ["S3"], "Image-only scan; read via OCR (Akin Gump copy) checked against page images."),
    "S55": ("United States v. Heppner, CourtListener docket (S.D.N.Y. 1:25-cr-00503)", 2026, None,
            "https://www.courtlistener.com/docket/71872024/united-states-v-heppner/",
            ["S3"], "Docket snapshot used for later history; not a source of the holding."),
    "S56": ("United States v. Heppner, CourtListener opinion page resolved from 820 F. Supp. 3d 292 (reporter-cite confirmation only)", 2026, None,
            "https://www.courtlistener.com/opinion/11085399/united-states-v-bradley-heppner/",
            ["S3"], "Cite-confirmation page; body does not render to scripted fetches (HTTP 202)."),
    "S57": ("Warner v. Gilbarco, Inc., No. 2:24-cv-12333, ECF No. 94 (E.D. Mich. Feb. 10, 2026) (Patti, M.J.)", 2026, None,
            "https://storage.courtlistener.com/recap/gov.uscourts.mied.379552/gov.uscourts.mied.379552.94.0.pdf",
            ["S3"], "Native text; read in full in the dossier round and re-read in the legal recheck."),
    "S58": ("Warner v. Gilbarco, Inc., CourtListener opinion page resolved from 820 F. Supp. 3d 629 (reporter-cite confirmation only)", 2026, None,
            "https://www.courtlistener.com/opinion/11096752/sohyon-warner-v-gilbarco-inc/",
            ["S3"], "Cite-confirmation page; body does not render to scripted fetches (HTTP 202)."),
    "S59": ("Morgan v. V2X, Inc., No. 1:25-cv-01991-SKC-MDB, Doc. 65 (D. Colo. Mar. 30, 2026) (Dominguez Braswell, M.J.)", 2026, None,
            "https://websitedc.s3.amazonaws.com/documents/Morgan_v._V2X_USA_30_March_2026.pdf",
            ["S3"], "Native text; read in the dossier round."),
    "S60": ("Tate Group Automotive, LLC v. Legacy Automotive Capital, LLC, No. 25-BC11B-0020 (Tex. Bus. Ct., 11th Div. June 3, 2026) (Dorfman, J.) (minute entry, stated not to be final)", 2026, None,
            "https://websitedc.s3.amazonaws.com/documents/Tate_Group_v._LEgacy_USA_3_June_2026.pdf",
            ["S3"], "Native text; read in the dossier round and the legal recheck."),
    "S61": ("Shealy v. Seaside Investments, LLC, No. 2684CV00799-BLS2 (Mass. Super. Ct. June 2026) (Squires-Lee, J.) (hosted copy, date line blank)", 2026, None,
            "https://masslawyersweekly.com/files/2026/07/09-070-26.pdf",
            ["S3"], "Hosted copy via Massachusetts Lawyers Weekly; no court-site copy; decision date unresolved on the order."),
    "S62": ("Nixon Peabody, Lessons from Shealy v. Seaside: When Client AI Use Can Sink Work-Product Protection (29 July 2026)", 2026, None,
            "https://www.nixonpeabody.com/insights/alerts/2026/07/29/lessons-from-shealy-v-seaside-when-client-ai-use-can-sink-work-product-protection",
            ["S3"], "Law-firm alert used only for the Shealy decision date (June 16, 2026). Automated fetch returned HTTP 429."),
    "S63": ("Harvard Law Review blog, United States v. Heppner (23 March 2026)", 2026, None,
            "https://harvardlawreview.org/blog/2026/03/united-states-v-heppner/",
            ["S3"], "Listed in the displaced v4 refs only; no body citation in any memo or card."),
    "S64": ("Gibson Dunn client alert, AI Privilege Waivers: SDNY Rules Against Privilege Protection for Consumer AI Outputs (20 February 2026)", 2026, None,
            "https://www.gibsondunn.com/ai-privilege-waivers-sdny-rules-against-privilege-protection-for-consumer-ai-outputs/",
            ["S3"], "Secondary; cited in the displaced v4 memo only for its paraphrase 'may have been different'."),
    "S65": ("Bloomberg Law Legal Exchange Insights, D'Ambra, Blanchard and Elder, Courts Reject AI Waiver Rule. Chat Use Doesn't Kill Privilege (13 November 2026, updated 18 November 2026)", 2026, None,
            "https://news.bloomberglaw.com/legal-exchange-insights-and-commentary/courts-reject-ai-waiver-rule-chat-use-doesnt-kill-privilege",
            ["S3"], "Secondary commentary added by the editor in the disruptors v4 round."),
}

S2_ORDER = ["S01", "S03", "S04", "S05", "S07", "S15", "S22", "S24", "S25", "S26", "S29", "S30", "S35", "S39", "S45"]
S3_ORDER = [
    "S01", "S02", "S03", "S04", "S05", "S06", "S07", "S11", "S14", "S15",
    "S22", "S23", "S24", "S25", "S26", "S27", "S28", "S36", "S37", "S38",
    "S40", "S41", "S42", "S43", "S44", "S45", "S47", "S48", "S51", "S52",
    "S53", "S54", "S55", "S56", "S57", "S58", "S59", "S60", "S61", "S62",
    "S64", "S65",
]


def ref(entry):
    sid, (title, year, doi, url, scenarios, note) = entry
    row = {"id": sid, "title": title, "year": year}
    if doi:
        row["doi"] = doi
    if url:
        row["url"] = url
    return row


def main():
    claims_path = os.path.join(OUT, "memo-claims-raw.json")
    claims = []
    if os.path.exists(claims_path):
        claims = json.load(open(claims_path, encoding="utf-8"))
    first = {}
    for row in claims:
        key = (row["source"], row["scenario"])
        if key not in first:
            first[key] = f"{row['file']}:{row['line']} ({row['persona']}/{row['gen']})"

    LISTED_ONLY = {"S34", "S46", "S49", "S50", "S63"}
    registry = []
    for sid in sorted(SOURCES):
        title, year, doi, url, scenarios, note = SOURCES[sid]
        entry = {
            "id": sid,
            "title": title,
            "year": year,
            "doi": doi,
            "url": url,
            "cited_by": [],
            "notes": note,
        }
        if "S1" in scenarios:
            entry["cited_by"].append({"scenario": "Scenario 1", "id_scope": "Scenario 1 registry (unchanged)"})
        if "S2" in scenarios:
            entry["cited_by"].append({"scenario": "Scenario 2", "first_locator": first.get((sid, "S2"))})
        if "S3" in scenarios:
            row = {"scenario": "Scenario 3", "first_locator": first.get((sid, "S3")) or first.get((sid, "S3-stress"))}
            if sid in LISTED_ONLY:
                row = {"scenario": "Scenario 3", "listed_only": True,
                       "first_locator": None}
            entry["cited_by"].append(row)
        registry.append(entry)

    with open(os.path.join(OUT, "source-registry.json"), "w", encoding="utf-8") as handle:
        json.dump(registry, handle, indent=1, ensure_ascii=False)
        handle.write("\n")

    refs2 = [ref((sid, SOURCES[sid])) for sid in S2_ORDER]
    refs3 = [ref((sid, SOURCES[sid])) for sid in S3_ORDER]
    for name, rows in (("refs-s2-initial.json", refs2), ("refs-s3-initial.json", refs3), ("refs-s2.json", refs2), ("refs-s3.json", refs3)):
        with open(os.path.join(OUT, name), "w", encoding="utf-8") as handle:
            json.dump(rows, handle, indent=1, ensure_ascii=False)
            handle.write("\n")
    print("registry rows", len(registry), "refs-s2", len(refs2), "refs-s3", len(refs3))


if __name__ == "__main__":
    main()
