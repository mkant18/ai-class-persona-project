# Audit A — content-fidelity check, sources S01, S02, S03, S07

Auditor note: WebFetch returns model-processed extracts, not raw HTML. Quotes below come from those extracts (S01 from the opinion PDF text via pdftotext). Date of audit 2026-12-10. Resolver results in receipt.json were not re-done.

## S01 — ABA Formal Opinion 512 (29 July 2024)

Read: full text of the opinion PDF (ACC-hosted copy, https://www.acc.com/sites/default/files/2024-08/2024.07.29-ABA-formal-opinion-512.pdf; extracted locally, 56,844 chars). The americanbar.org URL in refs.json and the ABA-hosted PDF returned HTTP 403 to WebFetch, so the ABA page itself was not read; the ACC copy is a hosted copy of the same opinion (header: "Formal Opinion 512 / July 29, 2024 / Generative Artificial Intelligence Tools"). Whether the ACC copy is byte-identical to the ABA original was not checked.

| Claim | Verdict | Evidence quote | URL fetched |
|---|---|---|---|
| E1 packet: opinion dated 29 July 2024, titled Generative Artificial Intelligence Tools | SUPPORTED | "Formal Opinion 512 / July 29, 2024 / Generative Artificial Intelligence Tools" | ACC PDF above |
| E1 Shows: ties lawyers' GAI use to existing duties, including competence | SUPPORTED | "reliance on, or submission of a GAI tool's output—without an appropriate degree of independent verification or review of its output—could violate the duty to provide competent representation as required by Model Rule 1.1" | ACC PDF |
| E1 Shows: "independent review of AI output" | SUPPORTED (with nuance) | "The appropriate amount of independent verification or review required to satisfy Rule 1.1 will necessarily depend on the GAI tool and the specific task" | ACC PDF |
| E1 Does not show: binding state law in every jurisdiction | SUPPORTED | Opinion is "based on the ABA Model Rules of Professional Conduct as amended by the ABA House of Delegates through August 2023"; it cites state opinions (Fla., Pa., Va.) separately | ACC PDF |
| E1 Does not show: later amendments / compliance rates | SUPPORTED (absence) | Nothing on later amendments or compliance frequency found in text; it is a July 2024 opinion | ACC PDF |
| Memos (builders pass1/pass2, truth-defenders, power-critics, displaced, env-critics): supervising/supervised lawyer holds/owns the duty; "lawyer answers, the gate is not a duty-bearer" | SUPPORTED | "Model Rules 5.1 and 5.3 address the ethical duties of lawyers charged with managerial and supervisory responsibilities"; "lawyers may not abdicate their responsibilities by relying solely on a GAI tool" | ACC PDF |
| Builders supp: checking stays lawyer-led "regardless of price" | NOT SUPPORTED (as attributed to E1) | Opinion does not say duty is price-independent; the verification amount "will necessarily depend on the GAI tool and the specific task" | ACC PDF |
| Builders supp: "Supervised lawyers and in-house teams keep the duty" | PARTIALLY SUPPORTED | Opinion addresses lawyers generally and supervisory lawyers; in-house teams not specifically searched or confirmed | ACC PDF |
| Displaced/env-critics: review "delegated to the gate"; gate thresholds compress reviewer judgment | NOT A SOURCE CLAIM | Opinion says lawyers may not leave judgment-requiring tasks "to GAI tools alone"; chain steps are memo speculation. Only the final duty clause is attributable to E1 | ACC PDF |
| Truth-defenders: "loss stays with the parties because Opinion 512 ties..." | PARTIALLY SUPPORTED | Opinion addresses professional-responsibility duties, not allocation of financial loss between parties | ACC PDF |
| Memos' "unverified" labels on E1 | Accurate as a status, but content is now checked | — | ACC PDF |

Overall: the core attribution (competence plus independent verification/review, supervisory responsibility remaining with lawyers, task-dependent review level) is SUPPORTED by the primary text; "regardless of price" and "loss allocation" glosses go beyond it.

## S02 — Dahl, Magesh, Suzgun, Ho, "Large Legal Fictions", Journal of Legal Analysis 16(1) (2024)

Read: OUP article page (abstract and the extractable body), https://academic.oup.com/jla/article/16/1/64/7699227 (reached via doi.org 302). The extract was model-processed; author list and volume/issue formatting were not separately confirmed beyond the URL path (/jla/article/16/1/).

| Claim | Verdict | Evidence quote | URL fetched |
|---|---|---|---|
| E2 Shows: tested public models produced legal hallucinations on U.S. case-law questions | SUPPORTED | "LLMs hallucinate between 58% (ChatGPT 4) and 88% (Llama 2) of the time" when asked "a direct, verifiable question about a randomly selected federal court case" | academic.oup.com URL |
| "verification needs depend on task and jurisdiction" | PARTIALLY SUPPORTED | Rates vary by task complexity (14 tasks) and court: "hallucinations are lowest in the highest levels of the judiciary, and vice-versa"; circuit variation reported. "Verification needs" is the memo's inference from rates | same |
| Source tested "public models" | SUPPORTED | ChatGPT 4, ChatGPT 3.5, PaLM 2, Llama 2; "first systematic evidence of these hallucinations in public-facing LLMs" | same |
| E2 Does not show: 2026 legal products / corporate legal work / future error rates | SUPPORTED | Tested models are the 2023-era models above; no corporate-work or forecast content seen | same |
| "2026 performance not in source" (hawks, builders supp) | SUPPORTED | same | same |
| Builders: "published audit of gate accuracy on a legal task with a known error base rate (an E2-type test)" | PARTIALLY SUPPORTED | E2 is a hallucination profile of LLMs, partly "reference-free" with estimates described as lower bounds; it is not a gate-accuracy audit and uses no known base rate in the sense claimed. The memo uses it as an analogy | same |
| Environmental-critics edited: errors "multiply with volume rather than disappearing into it" | NOT SUPPORTED | Study reports rates per query, not volume effects | same |
| Displaced edited: "which is why reviewer attention — not generation — is the binding input" | NOT SUPPORTED as attributed | Inference; not stated in source | same |
| Builders supp: "checking does not get cheaper with tokens"; truth-defenders: "verification demand does not fall with token prices" | NOT SUPPORTED as attributed | Paper has no cost or token-price analysis | same |
| Hawks: "a gated error inherits the frontier model's error profile" | NOT SUPPORTED as attributed | Paper does not study gates or error inheritance | same |
| Safety-community supp cites it as "S1" | Token mismatch only; same content as E2 | — | — |
| Power-critics/truth-defenders "(E2, verified)" | Accurate for existence; content of "task and jurisdiction" is partial as above | — | — |

Overall: the core finding (public LLMs hallucinated on U.S. federal case-law questions at 58-88%, varying by task and court) is SUPPORTED; several memos stretch it to cost, volume and gate-related inferences it does not contain.

## S03 — Crosby blog, "Building safer lawyer agents" (page title "AI Agent Insurance: Why Crosby Insured Its Legal Agents")

Read: https://crosby.ai/blog/ai-agent-insurance (the crosbylegal.com URL in refs.json returns a 301 to crosby.ai; the crosby.ai page returned 200). Extract was model-processed. NYT article not read.

| Claim | Verdict | Evidence quote | URL fetched |
|---|---|---|---|
| Date 9 November 2026; heading "Building safer lawyer agents" | SUPPORTED | Extract reports date "November 9, 2026" and the headline "Building safer lawyer agents" | crosby.ai URL |
| Crosby reports a $5 million insurance policy for its agents | SUPPORTED | "Crosby has secured a $5 million insurance policy covering the work of our agents." | crosby.ai |
| Obtained "from an insurer, Testudo" / "$5M from Testudo" | PARTIALLY SUPPORTED | Page says "We worked with Testudo, which is backed by Lloyd's of London, to obtain the coverage." Testudo's role (insurer vs broker/MGA) and the underwriter are not named | crosby.ai |
| Removed lawyer oversight from tasks that do not need lawyers | SUPPORTED | "we removed lawyer oversight from any task that doesn't legally require their involvement"; "about 20% of the work our lawyers used to do" | crosby.ai |
| Does not show scope, exclusions, limits, paid claims, independent confirmation; company's own claim | SUPPORTED, with a caveat | No exclusions, claims process or per-claim limit found. Minimal scope ("covering the work of our agents") and one limit figure ($5M) are given. The page says "Testudo conducted a technical analysis of our systems", which is the company reporting an insurer review, not independent confirmation | crosby.ai |
| Memos: "the only insurer-acceptance evidence is the company's own claim" | SUPPORTED | Same; also page says the policy took effect at the start of November | crosby.ai |
| Memos: "scope ... not in source" | MOSTLY SUPPORTED | Limit and one-line scope are given; fuller scope/exclusions not | crosby.ai |
| Humanists edited: "blog link now resolves (verified, link answered 200)" | PARTIALLY SUPPORTED | The refs.json URL answers 301, then 200 at crosby.ai | both |
| Memo chains: "insurers price against the gate's record"; a gate "becomes the template" | NOT A SOURCE CLAIM | Crosby describes insuring a law-firm's agents, not decision-model gates; memo extrapolation | crosby.ai |

Overall: SUPPORTED as a company's own claim of $5M coverage and reduced lawyer oversight; the stated limits (no exclusions, no paid claims, no independence) hold, and the insurer wording ("insurer, Testudo") is slightly stronger than the page.

## S07 — Thoughtworks, "Jev and the rise of decision models: what you need to know and why they matter"

Read: https://www.thoughtworks.com/insights/blog/generative-ai/jev-decision-models-what-need-know-why (HTTP 200; model-processed extract, run three times with different prompts). Author reported as Ken Mugrage, dated October 12, 2026. Packet says "Not yet read for this sheet": the content is now read.

| Claim | Verdict | Evidence quote | URL fetched |
|---|---|---|---|
| TypesafeAI launched/created Jev | SUPPORTED | "TypesafeAI, Jev's creators"; extract states creators named, not a separate "launch announcement" | thoughtworks URL |
| Launched September 2026 | SUPPORTED | "Jev was launched in the middle of September 2026" | same |
| Jev is a narrow decision model | PARTIALLY SUPPORTED | Article calls it a "decision model" and "highly constrained, probabilistic and evaluative", "smaller"; the word "narrow" does not appear (paraphrase) | same |
| Size and accuracy figures not in the source | SUPPORTED | No parameter count or accuracy/benchmark figures; only qualitative size ("smaller and more lightweight"). Article does give a cost comparison (about $1 vs $1,000 a day) | same |
| Acts as a "confidence gate" | SUPPORTED | "it's an effective 'confidence gate'" in the harness around a coding agent | same |
| "Cheap" confidence gate | SUPPORTED | Cost argument: "we're burning a dollar a day" vs "a thousand dollars of tokens a day" | same |
| Memos: gates cut checking cost per matter; lawyers review what the gate flags; vendors market gates as "audited" | NOT SUPPORTED as attributed | Article concerns coding-agent workflows and human-in-the-loop, not legal matters ("The article does not mention legal matters") | same |
| Humanists/power-critics: E7 "verifies that Thoughtworks published on Jev" / "verified as link check" | SUPPORTED | Page exists and addresses Jev | same |
| Hawks: "unverified vendor claim" | PARTIALLY SUPPORTED | Thoughtworks reports vendor-described and demo results; some claims are attributed to TypesafeAI/Thoughtworks staff | same |

Overall: SUPPORTED for Jev's creator, September 2026 launch and confidence-gate/cheapness framing, and for the absence of size/accuracy figures; the legal "gate" use is the memos' extrapolation, not in the source.

## Corrections the document needs

1. S01 builders (supp): delete "regardless of price"; E1 does not address price. Qualify "in-house teams".
2. S01 truth-defenders: Opinion 512 allocates professional duties, not "loss"; reword "loss stays with the parties because Opinion 512...".
3. S02: attach only the finding (58-88% hallucination on federal case-law questions, varying by task and court). Remove or flag as inference: "verification needs depend...", "checking does not get cheaper with tokens", "errors multiply with volume", "reviewer attention is the binding input", and "(an E2-type test)" for gate accuracy.
4. S03: say "reports a $5M policy obtained 'with Testudo, backed by Lloyd's'" rather than "from an insurer, Testudo"; keep "company's own claim"; note a technical review by Testudo is reported but not independently confirmed. Note the link 301-redirects to crosby.ai.
5. S07: refs.json title should be "Jev and the rise of decision models: what you need to know and why they matter" (Ken Mugrage, 12 October 2026). The packet's "Not yet read" is outdated. Replace "narrow" with "constrained/smaller", and treat "cheap confidence gate" in legal review as extrapolation from a coding-agent context.
6. S01 URL: americanbar.org returned 403 to automated fetch; record that content was checked from an ACC-hosted copy.
