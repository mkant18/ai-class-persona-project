# Audit C: source-content fidelity for S11-S15

Auditor note: access was partial. Publisher pages (Science, SAGE, ACM DL) returned HTTP 403 via WebFetch. I read the following instead:
- S11: Crossref API record and Semantic Scholar record (abstract/summary only, not the article body).
- S12: ACL Anthology page (abstract/summary only; the fetcher paraphrased the abstract and gave no figures).
- S13: arXiv abstract page (abstract only).
- S14: the full arXiv PDF 2311.16863 (read via text extraction). Same authors and title as the FAccT'24 paper; the ACM DOI page was 403.
- S15: Crossref record and a Semantic Scholar record (abstract only).
Verdicts are abstract-level except S14.

## S11 - Masanet et al., Recalibrating global data center energy-use estimates (Science, 2020)

| Claim | Verdict | Evidence quote | URL fetched |
|---|---|---|---|
| environmental-critics: Masanet and colleagues "recalibrated global data-center energy estimates" (cited for existence/title only) | SUPPORTED (abstract-level) | Title "Recalibrating global data center energy-use estimates"; "Growth in energy use has slowed owing to efficiency gains that smart policies can help maintain" | https://api.crossref.org/works/10.1126/science.aba3758 ; https://api.semanticscholar.org/graph/v1/paper/DOI:10.1126/science.aba3758 |
| geopolitical-hawks: Masanet "establishes that compute's physical scale is a measured policy object" | PARTIALLY SUPPORTED | Abstract: efficiency gains "that smart policies can help maintain"; the work revises prior extrapolations and argues for "more modest growth". Overstated: the paper is a modeled recalibration of data-center electricity use (about 1% of world use) and its slowed growth, not a demonstration that compute scale is "measured". It has no geopolitical content. "Establishes" and "measured" are too strong. Article body unread. | https://api.semanticscholar.org/graph/v1/paper/DOI:10.1126/science.aba3758?fields=title,abstract,authors,year,venue |

Overall: existence/title claim supported; the hawks' "establishes ... measured policy object" is stronger than an abstract-level reading allows (body unread, Science page 403).

## S12 - Strubell, Ganesh, McCallum, Energy and Policy Considerations for Deep Learning in NLP (ACL 2019)

| Claim | Verdict | Evidence quote | URL fetched |
|---|---|---|---|
| environmental-critics: Strubell and colleagues "examined the energy and policy costs of deep learning" (existence/title only) | SUPPORTED (abstract-level) | Abstract (as summarised by the fetcher): quantifies financial/environmental costs of training NLP models and proposes "actionable recommendations to reduce costs and improve equity in NLP research and practice" | https://aclanthology.org/P19-1355/ |

Overall: supported for the cautious existence/title use; scope is NLP models, not "deep learning" in general (matches the title's "in NLP"). Figures not checked.

## S13 - Li, Yang, Islam, Ren, Making AI Less "Thirsty" (arXiv 2023; CACM)

| Claim | Verdict | Evidence quote | URL fetched |
|---|---|---|---|
| environmental-critics: Li and colleagues "documented AI's water footprint" (existence/title only) | SUPPORTED | "we provide a principled methodology to estimate the water footprint of AI"; training GPT-3 "can directly evaporate 700,000 liters of clean freshwater" | https://arxiv.org/abs/2304.03271 |

Overall: supported. "Documented" is slightly generous (the paper estimates), but acceptable. Abstract read only.

## S14 - Luccioni, Jernite, Strubell, Power Hungry Processing (FAccT 2024)

| Claim | Verdict | Evidence quote | URL fetched |
|---|---|---|---|
| L1 "shows deployment costs are counted in watts, not assurances" | PARTIALLY SUPPORTED | Paper "measure[s] deployment cost as the amount of energy and carbon required to perform 1,000 inferences". It reports kWh and gCO2eq, not watts. The substance (deployment cost measured physically) holds; "not assurances" is rhetorical. | arXiv PDF https://arxiv.org/pdf/2311.16863 (abstract page: https://arxiv.org/abs/2311.16863) |
| L1's point "is that every deployment has a watt bill" | PARTIALLY SUPPORTED | "multi-purpose, generative architectures are orders of magnitude more expensive than task-specific systems"; paper stresses inference cost accrues over many uses. It does not say "every" deployment, and its units are energy, not watts. | same |
| L1's point includes "a siting decision made away from the user" | NOT SUPPORTED (as L1's point) | Only passing mention: all runs in one region (AWS us-west-2); "carbon emissions will vary depending on the source of energy used in the region". Region-dependent carbon is noted, but no argument about siting decisions made away from users. | same |
| The "tiny" model is treated as immaterial (map has no physical-units axis) vs L1's point | PARTIALLY SUPPORTED | Paper: "smaller models emitting less carbon and using less energy" (small task-specific models are cheaper), yet all models carry a nonzero per-1,000-inference cost (e.g. 0.32 g CO2eq for a BERT sentiment model). The paper never calls small models immaterial. The contrast with a "tiny" model is the memo's own inference. | same |

Overall: the core (physical deployment cost, generative vs task-specific) is supported; the "watt bill" and especially the "siting decision made away from the user" gloss go beyond the paper.

## S15 - Amoore, Cloud geographies: Computing, data, sovereignty (Progress in Human Geography 2016/2018)

| Claim | Verdict | Evidence quote | URL fetched |
|---|---|---|---|
| geopolitical-hawks: Amoore argues "cloud computing reorders sovereignty" | PARTIALLY SUPPORTED | Abstract: "The architecture of cloud computing is becoming ever more closely intertwined with geopolitics"; the cloud is "a bundle of experimental algorithmic techniques acting upon the threshold of perception itself". Title includes "sovereignty". The abstract does not say "reorders sovereignty"; its argument is about correlative cloud reasoning (condensing traces, discovering patterns, archiving the future) in intelligence, borders and military operations. Body unread (SAGE 403). | https://api.crossref.org/works/10.1177/0309132516662147 ; https://api.semanticscholar.org/graph/v1/paper/DOI:10.1177/0309132516662147?fields=title,abstract,authors,year,venue |
| Memo caution: reference is "unverified (no resolver match, no live link)" | NOT SUPPORTED by this check | The DOI resolves (doi.org 302 to journals.sagepub.com) and Crossref returns the record: *Progress in Human Geography*, 42(1), online 11 Aug 2016, print 2018. The memo's "unverified" status conflicts with this. I did not re-run the resolver step. | https://doi.org/10.1177/0309132516662147 ; Crossref URL above |

Overall: existence and general geopolitical relevance supported; "reorders sovereignty" is a paraphrase beyond the abstract. The memo's own "unverified" label is contradicted by the DOI resolving and by Crossref. Also note S15's year in refs.json is 2016; the print issue is 2018.

## Corrections the document needs

1. S11 / hawks memo: change "establishes that compute's physical scale is a measured policy object" to something like "provides a modeled estimate of data-center electricity use that policy debates rely on". Avoid "establishes" and "measured".
2. S14 / L1 gloss: replace "counted in watts" with "counted in energy (kWh) and carbon per 1,000 inferences". Drop or reattribute "a siting decision made away from the user"; the paper only notes carbon varies by compute region, and that is not its point.
3. S14 / "tiny" model: the paper does not say small models are immaterial or non-immaterial. State the contrast as the memo's inference.
4. S15 / hawks memo: soften "reorders sovereignty" to "ties cloud architecture to geopolitics and sovereignty". Reconsider the "unverified (no resolver match, no live link)" statement, because the DOI resolves.
5. S12, S13: no wording problems for the cautious existence/title use. Body figures not checked here.
