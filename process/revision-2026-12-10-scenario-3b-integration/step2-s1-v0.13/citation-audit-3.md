# Citation audit 3: persona-added sources S15-S20 (v0.12)

Auditor: Sonnet 5.5 sub-agent 3 of 3, December 10, 2026. Scope: notes [^15], [^16], [^27]-[^30] and Citations rows S15-S20 in `writing/deliverable/scenario-1-draft-2026-12-10-v0.12.md`. Nothing outside the output and work folder was edited.

## Read level and receipt (per source)

Fresh resolver receipt: `work/audit3/receipt.json` (sha256 5ffc2b536cd2d053cbcbb5c3545fa3089d5f26c41f7a61c1762935cc2a9e4494; refs in `work/audit3/refs.json`). Resolvers answered: arxiv, crossref, openalex, semantic-scholar (S2 and OpenAlex partly rate-limited, recorded in the receipt). v0.12 cites the earlier receipt 637ee41f; this audit's receipt is separate.

| Ref | Receipt verdict | Basis | Link probe |
| --- | --- | --- | --- |
| S15 | verified | indexed by openalex | link 403 |
| S16 | verified | link answered 200 | link 200 |
| S17 | verified | link answered 200 | link 200 |
| S18 | verified | link answered 200 | link 200 |
| S19 | verified | indexed by arxiv, crossref, openalex, semantic-scholar | link 200 |
| S20 | verified | indexed by crossref, openalex, semantic-scholar | link 403 |

| Ref | Primary text read | Where |
| --- | --- | --- |
| S15 | Abstract only (full text blocked: Sage, Durham repository and DRO all HTTP 403 to automated fetch; a green open-access accepted manuscript exists at durham-repository.worktribe.com/output/1406665, which a human can open) | Crossref record and abstract, OpenAlex record; `work/audit3/s15_cr.json`, `s15_oa.json` |
| S16 | Full article | `work/audit3/s16.html`, `s16.html.txt` |
| S17 | Full article (the underlying Princeton study was not read; only LawNext's report of it) | `work/audit3/s17.html`, `s17.html.txt` |
| S18 | Full article body to the point the fetch returned (the page text was read through the "AI roulette" section; the author line and the rest of the page were checked in the HTML) | `work/audit3/s18.html`, `s18.html.txt` |
| S19 | UPGRADED to full text: arXiv preprint of the same paper (2306.15666v2, 86 KB text), plus the Springer published page abstract and author list. The published-version body was not read; the preprint may differ from the version of record in wording | `work/audit3/s19_arxiv.txt`, Springer fetch in `s19_springer_p2.txt` and Crossref `s19_cr.json` |
| S20 | Abstract only (Taylor & Francis returns 403 to automated fetch; abstract taken from Europe PMC/PubMed record, PMID 38265047, `s20_epmc.json`) | |

## Findings table

| Note / row | Field | v0.12 says | Primary text says (quote, locator) | Verdict | Proposed corrected text |
| --- | --- | --- | --- | --- | --- |
| [^15], S15 | Author | none given | Louise Amoore (Crossref `author`: "Louise Amoore") | error (omission) | "Amoore, L." |
| [^15], S15 | Title | "Cloud geographies: Computing, data, sovereignty" | Sage/OpenAlex: "Cloud geographies: Computing, data, sovereignty" (Crossref splits it: title "Cloud geographies", subtitle "Computing, data, sovereignty") | correct | no change |
| [^15], S15 | Venue, vol., issue, pages | *Progress in Human Geography* only | Crossref: vol. 42, issue 1, pp. 4-24; print issue February 2018 | error (omission) | "*Progress in Human Geography* 42(1): 4-24" |
| [^15], S15 | Year | 2016 | Crossref `published-online` 2016-08-11 (OnlineFirst); `published-print` 2018-02 | partly correct | "(2018; online August 11, 2016)" or cite 2016 with "online first" |
| [^15], S15 | DOI/URL | https://doi.org/10.1177/0309132516662147 | Crossref and OpenAlex resolve this DOI to the Amoore article | correct | no change (the publisher page itself returns 403 to automated fetches; the DOI is right) |
| [^15], S15 | Receipt mark | verified | Receipt: verified, basis "indexed by openalex" (Crossref returns the record directly; link 403 is publisher bot-blocking) | correct | no change |
| [^15], S15 | Content check | "the abstract ties cloud architecture to geopolitics and sovereignty; it does not say 'reorders sovereignty.'" | Abstract: "The architecture of cloud computing is becoming ever more closely intertwined with geopolitics – from the sharing of intelligence data, to border controls, immigration decisions, and drone strikes." The word "sovereignty" does not appear in the abstract; it is only in the subtitle. The abstract does not say "reorders sovereignty" | partly error | "Content check (abstract level; full text blocked): the abstract ties the architecture of cloud computing to geopolitics (intelligence sharing, border controls, drone strikes) and reads the cloud as a geography of data centers (\"Cloud I\") and of algorithmic analytics (\"Cloud II\"). \"Sovereignty\" appears only in the subtitle, not the abstract, and the abstract does not say the cloud \"reorders sovereignty.\" The Geopolitical Hawks memo recorded no resolver match, but the DOI resolves and OpenAlex and Crossref index it. Used as framing, not evidence." |
| Row S15 | Support column | "Partly supported (abstract); framing only" | as above | correct | no change |
| [^16], S16 | Author | none given | Byline "By: Robert Ambrogi" (page HTML; meta twitter:data1 "Bob Ambrogi") | error (omission) | "Robert Ambrogi" |
| [^16], S16 | Title | "Thomson Reuters Launches Thomson, Its Own Proprietary LLM Trained on Westlaw and Practical Law Content" | og:title identical; page title adds " \| LawSites" | correct | no change |
| [^16], S16 | Venue | LawNext | Site is LawSites (Robert Ambrogi's blog) on lawnext.com; og:site_name "LawSites" | minor error | "LawSites (LawNext.com)" or "LawNext" if the draft's convention is the domain name; be consistent |
| [^16], S16 | Date | "August 2026" | article:published_time 2026-08-24T09:00:39-04:00 | correct | "August 24, 2026" |
| [^16], S16 | URL | lawnext.com/2026/08/thomson-reuters-launches-thomson-... | Canonical link identical; HTTP 200 | correct | no change |
| [^16], S16 | Receipt mark | verified | Receipt: verified, basis "link answered 200" (no index match; basis is the link only) | correct | no change |
| [^16], S16 | Content check | "supports the launch of a Thomson Reuters model trained on Westlaw and Practical Law content (on an open-source base). It does not support 'vendor infrastructure consolidating around a few holders of corpus and compute.'" | "TR started with an existing open-source model and trained it to become a legal specialist. Although the models it used changed over the course of the project, the most recent was Qwen 3.5." Training "exclusively on TR's proprietary content from Westlaw, Practical Law, Checkpoint and Reuters." Also: "we built Thomson as infrastructure for Thomson Reuters ... it could also become infrastructure for others"; "TR has invested some $40 million"; final run "just $450,000." | correct (could add) | Optional addition: "The article is also mildly counter to a concentration reading: it stresses that TR built the model for roughly $40 million on an open-source base and that CoCounsel stays multi-model." |
| Row S16 | Support column | "Launch supported; consolidation claim not" | as above | correct | no change |
| [^27], S18 | Author | none given | Byline: "Legal Tech Correspondent" (no named reporter) | error (omission) | "Legal Tech Correspondent" (state that no named author is given) |
| [^27], S18 | Title | "It's no hallucination: AI-generated errors persist in court filings" | Page h1: "It’s no hallucination: AI-generated errors persist in court filings" (curly apostrophe) | correct | no change |
| [^27], S18 | Venue | "The Daily Record (Maryland)" | og:site_name and title suffix: "Maryland Daily Record"; section "Ethical Issues & Risks" | minor error | "Maryland Daily Record" |
| [^27], S18 | Date | November 9, 2026 | Page: "November 9, 2026"; article:published_time 2026-11-09T14:02:13+00:00 | correct | no change |
| [^27], S18 | URL | thedailyrecord.com/2026-11-09/its-no-hallucination-... (hyphenated date) | Canonical URL: thedailyrecord.com/2026/11/09/its-no-hallucination-ai-generated-errors-persist-in-court-filings/ (slashes). The hyphen form redirects (1 redirect) to the canonical form and returns 200 on GET; HEAD returned 403 | error (non-canonical URL; works via redirect) | Use https://thedailyrecord.com/2026/11/09/its-no-hallucination-ai-generated-errors-persist-in-court-filings/ |
| [^27], S18 | Receipt mark | verified | Receipt: verified, basis "link answered 200" | correct | no change |
| [^27], S18 | Content check | "a news feature on AI errors persisting in court filings; supports only that the failure mode is publicly discussed." | "So far in 2026 alone: Two Oregon attorneys were assessed $110,000 in fines and court fees ...; Sullivan & Cromwell ... acknowledged that a filing ... contained nonexistence case citations ...; The Nebraska Supreme Court suspended an attorney indefinitely ... 57 faulty or nonexistent citations out of the 63". Also quotes lawyers on why errors persist (time pressure) | correct but understated | Optional: "a news feature reporting named 2026 sanctions and admissions over hallucinated citations (Oregon fines, a Nebraska suspension, a Sullivan & Cromwell filing) and lawyers' explanations; supports that the failure mode is publicly discussed and sanctioned, not any rate." |
| Row S18 | Support column | "Supported as discussion, not finding" | as above | correct | no change |
| [^28], S17 | Author | none given | "By: Robert Ambrogi" (LawSites); underlying study authors Patty Liu, Michel Liao, Magnus Saebo, Peter Henderson | error (omission) | "Robert Ambrogi, reporting on a Princeton Polaris Lab study (Liu, Liao, Saebo and Henderson)" |
| [^28], S17 | Title | "Study Estimates 2% of Federal Court Opinions Are Written With the Assistance of AI" | og:title and page title: "Study Estimates 2% of Federal Court Opinions are Written with the Assistance of AI" | minor error (capitalization of "are", "with") | "Study Estimates 2% of Federal Court Opinions are Written with the Assistance of AI" |
| [^28], S17 | Venue | LawNext | LawSites (lawnext.com) | minor error | same as S16 |
| [^28], S17 | Date | "December 2026" | article:published_time 2026-12-08T08:10:14-05:00; the study was "published Dec. 3" | correct | "December 8, 2026" (study published December 3) |
| [^28], S17 | URL | lawnext.com/2026/12/study-estimates-2-of-... | Canonical link identical; HTTP 200 | correct | no change |
| [^28], S17 | Receipt mark | verified | Receipt: verified, basis "link answered 200" | correct | no change |
| [^28], S17 | Content check: "~2%" | "headline ~2% estimate" | "Some 2% of the opinions issued by federal courts in the first nine months of this year show signs of AI-assisted writing"; "1.95% of federal appellate opinions, 2.02% of federal district court opinions, 3.22% of state supreme court opinions and 1.22% of state appellate court opinions. It found none at the U.S. Supreme Court." | correct | no change (consider adding the four exact figures) |
| [^28], S17 | Content check: detector-based | "detector-based" | "The study relied on Pangram, a commercial AI-writing detector, and the authors say Pangram’s results do not definitively prove that a judge used AI in opinion-writing." Own check: 451 pre-2023 opinions all classed human; false positive rate "could be as high as 0.66%" | correct | add "(Pangram)" |
| [^28], S17 | Content check: sponsor-funded | "sponsor-funded" | "Pangram financially supported the study with a research grant, the authors disclosed." | correct | "funded by a research grant from the detector's vendor (Pangram)" is more precise |
| [^28], S17 | Content check: not peer reviewed | "not peer reviewed" | "The lab published the study as a blog post and the authors say a paper is forthcoming." (The article does not itself use the words "peer reviewed"; the inference is sound.) | correct | "published as a lab blog post; a paper is forthcoming" |
| [^28], S17 | Content check: authors say it does not prove judges used AI | as stated | Quote above ("do not definitively prove that a judge used AI") | correct | no change |
| Row S17 | Support column | "Figure supported; 'establishes' overstated" | as above | correct | no change |
| [^29], S19 | Authors | none given | Debora Weber-Wulff, Alla Anohina-Naumeca, Sonja Bjelobaba, Tomáš Foltýnek, Jean Guerrero-Dib, Olumide Popoola, Petr Šigut, Lorna Waddington (Crossref; Springer page author list; arXiv preprint title page) | error (omission) | "Weber-Wulff, D., et al." (first author plus et al.; eight authors) |
| [^29], S19 | Title | "Testing of detection tools for AI-generated text" | Same (Crossref, Springer page) | correct | no change |
| [^29], S19 | Venue, vol., issue, article no. | *Int'l J. for Educational Integrity* only | Crossref: *International Journal for Educational Integrity* 19(1), article 26 | error (omission) | "*International Journal for Educational Integrity* 19(1): art. 26" |
| [^29], S19 | Year/date | 2023 | Crossref published-online 2023-12-25 (article 19:26); the arXiv preprint dates from June 2023 | correct | "(2023)" or "(December 25, 2023)" |
| [^29], S19 | DOI/URL | https://doi.org/10.1007/s40979-023-00146-z | Crossref and the Springer page ("Testing of detection tools for AI-generated text \| International Journal for Educational Integrity") resolve | correct | no change |
| [^29], S19 | Receipt mark | verified | Receipt: verified (basis in `receipt.json`) | correct | no change |
| [^29], S19 | Content check "a test of 14 tools" | "a test of 14 AI-text detection tools" | Abstract: "The research covers 12 publicly available tools and two commercial systems (Turnitin and PlagiarismCheck)". Full text (arXiv preprint, section 3): "The following 14 detection tools were tested:". Discussion: "Detection tools for AI-generated text do fail, they are neither accurate nor reliable (all scored below 80% of accuracy and only 5 over 70%)." Results: "Six of the fourteen tools tested generated false positives" | correct, and now full-text level | "Content check (read in full via the authors' arXiv preprint 2306.15666v2; published abstract matches): 14 detection tools (12 public tools plus Turnitin and PlagiarismCheck) tested; the authors conclude the tools are 'neither accurate nor reliable' (all below 80% accuracy, only 5 above 70%). Supports that detector reliability is poor, not merely contested." |
| [^29], S19 | "abstract level only" | abstract level only | Full text of the preprint now read | upgraded | Replace "abstract level only" with "preprint full text read; published version not compared line by line" |
| Row S19 | Support column | "Supported (abstract only)" | as above | upgraded | "Supported (preprint full text)" |
| [^30], S20 | Authors | none given | Valentina Bellini, Federico Semeraro, Jonathan Montomoli, Marco Cascella, Elena Bignami (Crossref; Europe PMC "Bellini V, Semeraro F, Montomoli J, Cascella M, Bignami E.") | error (omission) | "Bellini, V., et al." (five authors) |
| [^30], S20 | Title | "Between human and AI: assessing the reliability of AI text detection tools" | Same (Crossref; PubMed) | correct | no change |
| [^30], S20 | Venue, vol., issue, pages | *Current Medical Research and Opinion* only | *Current Medical Research and Opinion* 40(3): 353-358; PMID 38265047 | error (omission) | "*Current Medical Research and Opinion* 40(3): 353-358" |
| [^30], S20 | Year/date | 2024 | Published online 2024-02-02 (Crossref, Europe PMC firstPublicationDate); issue year 2024 | correct | "(2024)" |
| [^30], S20 | DOI/URL | https://doi.org/10.1080/03007995.2024.2310086 | Crossref and Europe PMC (PMID 38265047) agree | correct | no change |
| [^30], S20 | Receipt mark | verified | Receipt: verified | correct | no change |
| [^30], S20 | Content check "three texts, four tools" | "a very small study (three texts, four tools)" | Abstract, Methods: "A two texts produced by ChatGPT-4 using differing prompts and one text created by a human author were analytically assessed using the following online detection tools: GPTZero, ZeroGPT, Writer ACD, and Originality." | correct | "a very small study: three texts (two ChatGPT-4, one human) run through four online tools (GPTZero, ZeroGPT, Writer ACD, Originality)" |
| [^30], S20 | Content check "supports only that detector reliability is contested" | as stated | Abstract Conclusion: "significant variability exists in their accuracy ... an urgent need for more refined detection methodologies" | correct | no change; read level stays "abstract only (publisher blocked fetch; abstract from PubMed/Europe PMC)" |
| Row S20 | Support column | "Supported (abstract only; tiny study)" | as above | correct | no change |

## Corrected note text (ready to paste, American spelling)

- [^15]: Cited in 1a by Geopolitical Hawks (edited). Louise Amoore, "Cloud geographies: Computing, data, sovereignty," *Progress in Human Geography* 42(1): 4-24 (2018; online August 11, 2016) [S15; Geo. Hawks N1], <https://doi.org/10.1177/0309132516662147> — verified (ARS resolver check). Content check (abstract level; full text blocked to automated fetch): the abstract says cloud-computing architecture is "ever more closely intertwined with geopolitics" (intelligence sharing, border controls, drone strikes); "sovereignty" appears only in the subtitle, and the abstract does not say the cloud "reorders sovereignty." Used as framing, not evidence.
- [^16]: ... Robert Ambrogi, "Thomson Reuters Launches Thomson, Its Own Proprietary LLM Trained on Westlaw and Practical Law Content," LawSites (LawNext.com), August 24, 2026 [S16; Geo. Hawks N7], <same URL> — verified. Content check: unchanged.
- [^27]: ... Legal Tech Correspondent (no named author), "It’s no hallucination: AI-generated errors persist in court filings," Maryland Daily Record, November 9, 2026 [S18; ...], <https://thedailyrecord.com/2026/11/09/its-no-hallucination-ai-generated-errors-persist-in-court-filings/> — verified. Content check: unchanged (optionally add the named 2026 sanctions it reports).
- [^28]: ... Robert Ambrogi, "Study Estimates 2% of Federal Court Opinions are Written with the Assistance of AI," LawSites (LawNext.com), December 8, 2026 [S17; Humanists N7], <same URL> — verified. Reports a Princeton Polaris Lab study (Liu, Liao, Saebo, Henderson; published December 3 as a blog post, paper forthcoming). Content check: ~2% (1.95% federal appellate, 2.02% federal district, 3.22% state supreme, 1.22% state appellate; none at the U.S. Supreme Court), detector-based (Pangram), funded by a Pangram research grant, not peer reviewed, and its authors say the results "do not definitively prove that a judge used AI."
- [^29]: ... Debora Weber-Wulff et al., "Testing of detection tools for AI-generated text," *International Journal for Educational Integrity* 19(1): art. 26 (2023), <same DOI> — verified. Content check (preprint full text read, arXiv 2306.15666v2): 14 tools tested (12 public plus Turnitin and PlagiarismCheck); authors conclude they are "neither accurate nor reliable."
- [^30]: ... Valentina Bellini et al., "Between human and AI: assessing the reliability of AI text detection tools," *Current Medical Research and Opinion* 40(3): 353-358 (2024), <same DOI> — verified. Content check (abstract only; publisher blocks fetch): three texts (two ChatGPT-4, one human), four tools (GPTZero, ZeroGPT, Writer ACD, Originality); supports only that detector reliability is contested.

## Could not verify

- S15: full text (publisher and repository return 403 to automated fetch). A human should open the Durham accepted manuscript (https://durham-repository.worktribe.com/output/1406665) if "framing only" is to be upgraded.
- S20: full text (Taylor & Francis 403). Abstract from PubMed record only.
- S19: the version of record was not read line by line; the preprint (arXiv 2306.15666v2) was. The abstract and author list match the published version.
- S17: the Princeton study itself was not read; every claim above is LawNext's report of it.
- S18: the part of the page after the "AI roulette" section was not read.
- The receipts' "verified" for S16, S17 and S18 rests on the link answering 200 (no index match); that is reachability, not content, which this audit supplied from the page text.
