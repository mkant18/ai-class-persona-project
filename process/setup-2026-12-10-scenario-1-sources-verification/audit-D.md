# Audit D — source-content fidelity for S16–S20

Auditor method: WebFetch of each URL; the fetcher returns model-processed extracts, so quotes below are short excerpts the fetcher reproduced from the page. Resolver step not redone.

## S16 — LawNext: Thomson Reuters launches "Thomson" LLM
Fetched in full (news article, Bob Ambrogi, 24 Aug 2026).

| Claim (N7, geopolitical-hawks) | Verdict | Evidence | URL fetched |
|---|---|---|---|
| TR launched its own proprietary LLM | SUPPORTED | "TR fully owns and controls" the model; "Now it owns the model too." | https://www.lawnext.com/2026/08/thomson-reuters-launches-thomson-its-own-proprietary-llm-trained-on-westlaw-and-practical-law-content.html |
| Trained on Westlaw and Practical Law content | SUPPORTED (note: also Checkpoint and Reuters; base is open-source Qwen 3.5, <10% of TR content used so far) | "continuing to train it exclusively on TR's proprietary content from Westlaw, Practical Law, Checkpoint and Reuters." | same |
| "a major legal-information vendor now builds its own model layer" | PARTIALLY SUPPORTED | Supported that TR trains its own model; but it is a fine-tune of an open-source base ("started with an existing open-source model"), and CoCounsel "will remain multi-model". | same |
| "vendor infrastructure consolidating around a few holders of corpus and compute" | NOT SUPPORTED by the article | Article does not discuss market consolidation or concentration of corpus/compute (fetcher: "doesn't make this point"). It is the memo's own inference. Article reports ~USD 40M invested and USD 450k final training run, contrasting with "billions" for frontier models. | same |

Overall: the factual launch is supported; the "consolidation" framing is the memo's inference, not LawNext's, and the sentence says the coverage "establishes" it.

## S17 — LawNext: Study estimates 2% of federal opinions AI-assisted
Fetched in full (news article, Dec 2026). Underlying study: "The Invisible Clerk" (Liu, Liao, Saebo, Henderson), blog post only, paper forthcoming; not read here.

| Claim (N7, humanists) | Verdict | Evidence | URL fetched |
|---|---|---|---|
| LawNext covers a study estimating 2% of federal court opinions are AI-assisted | SUPPORTED | Headline: "Study Estimates 2% of Federal Court Opinions are Written with the Assistance of AI"; federal appellate 1.95%, district 2.02% (Jan–Sep 2026, ~4,700 opinions scanned with Pangram) | https://www.lawnext.com/2026/12/study-estimates-2-of-federal-court-opinions-are-written-with-the-assistance-of-ai.html |
| "establishes that AI-assisted judicial work is already a measured, reported phenomenon" | PARTIALLY SUPPORTED / overstated | Measured by a commercial detector; authors say "Pangram results do not definitively prove that a judge used AI in opinion-writing"; flags "could be wrong"; false-positive rate possibly up to 0.66%; Pangram funded the study; blog post, not peer reviewed (article: "published the study as a blog post"). "Measured" is true only as detector-flag rate; "AI-assisted judicial work is already" occurring is an estimate, not established. | same |
| "coverage of a finding, not the finding itself read here" | SUPPORTED (accurate disclosure) | Article is secondary coverage; the memo did not read the study. | same |

Overall: the existence and headline number are supported; the word "establishes" overstates a detector-based, sponsor-funded, non-peer-reviewed estimate.

## S18 — Daily Record: "It's no hallucination: AI-generated errors persist in court filings"
Fetched in full (news feature, 9 Nov 2026).

| Claim (N6; safety-community, truth-defenders) | Verdict | Evidence | URL fetched |
|---|---|---|---|
| Press coverage exists reporting AI errors persisting in court filings | SUPPORTED | "as hallucinations persist in court filings"; cites Oregon USD 110,000 sanctions, Nebraska suspension (57 of 63 citations faulty), Charlotin database 2,184 cases (1,492 US) as of 10 Oct 2026 | https://thedailyrecord.com/2026-11-09/its-no-hallucination-ai-generated-errors-persist-in-court-filings/ |
| Cited "as evidence that the failure mode is discussed, not as a finding" | SUPPORTED | News feature relying on interviews and secondary sources; opinions (e.g. "people are being lazy") are not study findings. | same |
| "their content was not read" (truth-defenders, N6 part) | Not a source claim; the source's content was readable and is now read. Note: article also contains an unrelated-looking ABA burnout survey and "about 17 percent" inaccurate-output figure for legal AI tools, which memos do not use. | "best performers still had about 17 percent of their outputs…" | same |

Overall: use as stated (link/discussion evidence) is accurate; no memo overreach.

## S19 — Weber-Wulff et al., "Testing of detection tools for AI-generated text" (Int J Educ Integrity, 2023)
Springer/BMC pages blocked (redirect to auth, tandfonline-style 403 equivalents); I read the arXiv abstract page (2306.15666) of the same paper, and the Springer record did not load. So: abstract only, via preprint.

| Claim (N8, truth-defenders) | Verdict | Evidence | URL fetched |
|---|---|---|---|
| A peer-reviewed test of AI-text detection tools exists | SUPPORTED on existence; peer-review status not checked on the publisher page (DOI 10.1007/s40979-023-00146-z is the journal version of the arXiv paper per title/abstract match) | "12 publicly available tools and two commercial systems (Turnitin and PlagiarismCheck)" | https://arxiv.org/abs/2306.15666 |
| Cited as evidence the failure mode (detection unreliability) is "publicly discussed", "not as findings" | SUPPORTED (and the paper does in fact report findings: tools "neither accurate nor reliable", bias towards classifying output as human-written, obfuscation "significantly worsen[s]" performance) | "the available detection tools are neither accurate nor reliable" | https://arxiv.org/abs/2306.15666 |

Overall: supported, with a caveat that this audit saw the abstract only and via the arXiv preprint, not the published version.

## S20 — Bellini et al., "Between human and AI: assessing the reliability of AI text detection tools" (Curr Med Res Opin 2024;40(3):353-358)
Publisher (tandfonline) returned 403; PubMed returned a cookie wall. Metadata and an abstract summary were obtained via Europe PMC (PMID 38265047); full text is subscription-only. Abstract-level only, and the fetcher paraphrased rather than quoted.

| Claim (N9, truth-defenders) | Verdict | Evidence | URL fetched |
|---|---|---|---|
| A peer-reviewed test of AI-text detection tools exists | SUPPORTED (journal record confirmed; peer-review process itself not independently checked) | Europe PMC record: Bellini V, Semeraro F, Montomoli J, Cascella M, Bignami E; Curr Med Res Opin 40(3):353-358 | https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:38265047%20AND%20SRC:MED&resultType=core&format=json ; https://api.crossref.org/works/10.1080/03007995.2024.2310086 |
| "failure modes publicly discussed", not findings | SUPPORTED, but note scale | Per the abstract summary: four tools (GPTZero, ZeroGPT, Writer ACD, Originality) tested on only two ChatGPT-4 texts and one human text; results inconsistent, "detection accuracy varies considerably". Very small sample, so unsuitable as a finding in any case. | same (Europe PMC) |

Overall: the cautious use in the memo is accurate; abstract-level read only.

## Corrections the document needs
1. S16 / geopolitical-hawks N7: remove or reattribute "vendor infrastructure consolidating around a few holders of corpus and compute" — not in the LawNext article. Also soften "builds its own model layer" (it is trained on an open-source Qwen base; CoCounsel stays multi-model).
2. S17 / humanists N7: replace "establishes that AI-assisted judicial work is already a measured ... phenomenon" with wording like "reports a detector-based estimate (Pangram, sponsor-funded blog post, not peer reviewed) that ~2% of federal opinions show AI-assisted text; the authors state this does not prove judicial AI use".
3. S18/S19/S20 / truth-defenders: "their content was not read" is accurate for the memo generation; no change needed to the claim, but if the document asserts the sources were reviewed, the Daily Record piece is a news feature, S19 is a 14-tool test, S20 is a very small study (three texts).
4. Evidence limits of this audit: S19 verified from arXiv abstract only; S20 from Europe PMC abstract summary only (publisher 403).
