# Displaced — Further input memo, Shock 3b: the privilege ruling

Persona: Displaced composite (card v0.1; proposed, not adopted). Branch 3b is taken as premise: courts hold that third-party AI use waives privilege or work-product protection. The ruling is assumed here, not predicted; part 5 states what the sourced record does and does not show. The duty stays with licensed lawyers.

## 1. Work, checking, loss

Supervised lawyers still do the work and sign off; the ruling changes where models may run, not who owes the duty. Confidential matters move onto private or locally hosted models, because, under the premise, sending them to a third party is what triggers waiver. Checking cost stays task-dependent, and failure loss stays with the parties — firm, ordinary malpractice cover, or client. Nothing here moves loss to vendor indemnities; whether vendors warrant confidentiality outcomes is not established.

## 2. Causal chain

The chain below is our inference from the premise, not a sourced finding. Ruling stands → cloud AI unusable on privileged matters without waiver risk → in-house counsel and insurers demand demonstrable confidentiality controls → large firms contract private model instances or build local infrastructure, while well-capitalised AI-native firms (our inference that capital lets them amortise fixed costs across matters; the one example on the sheet, Crosby, is described by TechCrunch, see Citations, as "an actual law firm using AI to provide legal services" that "has hired lawyers who use its internally developed AI software"; that page says nothing about which rules it operates under) → small firms and solos face per-matter prices they cannot spread: pay a compliance premium or drop AI on client work → firms absorb the margin squeeze or pass costs through in rates, so small clients without in-house teams pay most per unit → matters shift toward firms that can evidence confidential handling → juniors inside private enclaves increasingly supervise machine output, juniors outside return to manual drafting. Who pays: firms first, clients through rates last, workers twice over — slower formation, weaker bargaining power.

## 3. Where the map is wrong

The map names vendors only as World B indemnitors. Branch 3b adds an unnamed third party: the model operator as custodian of confidential information. Checking cost stops being one variable — it splits by confidentiality class, so work that is cheap to check can remain unreachable because touching it waives protection. On this card's terms, the decisive fact: transition cost lands on those least able to pay — small firms, solos, junior drafters — while capitalized buyers of compliance capture the gain.

## 4. Juniors

The empirical effect is not established. Our inference: formation splits by employer balance sheet rather than matter type, and the entry rung is rebuilt differently in each tier. The card's red lines apply: transparent task changes, protected training, negotiated transition funding before savings are captured at workers' expense.

## 5. Rules bearing on the branch

ABA Formal Opinion 512 (29 July 2024), read in a copy hosted by LawSites (the ABA's own PDF returned 403), ties generative-AI use to existing duties. On competence it says: "a lawyer's reliance on, or submission of, a GAI tool's output—without an appropriate degree of independent verification or review of its output—could violate the duty to provide competent representation as required by Model Rule 1.1." On confidentiality it says "because many of today's self-learning GAI tools are designed so that their output could lead directly or indirectly to the disclosure of information relating to the representation of a client, a client's informed consent is required prior to inputting information relating to the representation into such a GAI tool." On outside providers it says "when outsourcing legal and nonlegal services to third-party providers, lawyers must ensure, for example, that the third party will do the work capably and protect the confidentiality of information relating to the representation," and "These concepts also apply to GAI providers and tools." The opinion treats vendor-side processing as a confidentiality and supervision duty (Rules 1.6, 5.3). It does not say that third-party processing waives privilege or work product: the only use of "privileged" is in describing e-discovery review that can "segregate privileged documents." It does not address waiver.

Model Rule 1.6(c), as reproduced on a third-party site (not the ABA page, which returned 403), reads: "A lawyer shall make reasonable efforts to prevent the inadvertent or unauthorized disclosure of, or unauthorized access to, information relating to the representation of a client." The text names neither vendors nor AI nor privilege waiver. Whether vendor-side processing is an "unauthorized disclosure" is not established by the rule text. The text of Rule 1.1 was not read here.

Court decisions: two federal decisions of February 2026 address consumer AI use and point in different directions; neither is the branch premise. In United States v. Heppner (S.D.N.Y., written opinion 17 February 2026), per the Harvard Law Review blog, the court held that a criminal defendant's exchanges with Claude were "not protected" by attorney-client privilege or the work product doctrine, reasoning in part that he "communicated with a third-party AI platform" whose privacy policy left no reasonable expectation of confidentiality, and that he acted without counsel's direction. Gibson Dunn reports that the court acknowledged the result "may have been different" had counsel directed the use. The ruling turned on whether privilege attached at all, not on waiver of an existing privilege. In Warner v. Gilbarco (E.D. Mich., same day), per Proskauer, a magistrate judge held that a pro se plaintiff's ChatGPT use was protected work product and rejected waiver by using the tool, because waiver requires disclosure "to an adversary or in a way likely to get in an adversary's hand," and "ChatGPT (and other generative AI programs) are tools, not persons." Both were read through secondary summaries: the Heppner opinion PDF is a scanned image with no text layer, and the Warner opinion was not opened. Neither involved a lawyer's use of a vendor-side tool for client matters. A ruling that a lawyer's third-party AI use waives privilege: not established.

## 6. Signpost by 2030

Watch for the first reported decision or bar ethics opinion on whether a lawyer's vendor-side AI processing of client matters waives privilege (the two February 2026 rulings in part 5 involved non-lawyer users), and whether any bar-sanctioned secure gateway or shared private-model arrangement reaches small firms. We would be wrong if compliant tooling became a cheap solo-practice commodity without a two-tier split, or if courts rejected the waiver theory and the migration never began.

## 7. Difference from earlier memos

Our pass-2 memo listed this branch as skipped: "Skipped: **3b** — the privilege split matters to tool access, but 3a and 3c bear directly on who forms and who bears loss." A later coverage supplement did cover 3b, and it already argued that "access follows privilege-risk tolerance and capital," that small firms "pay premiums they cannot spread or drop AI leverage," that formation paths "diverge by employer capital," and that loss falls on "clients' secrets and lawyers' competence exposure, not on any vendor." Pass-2 had also already faulted the map: "the map treats checking cost as one variable." Here we add what neither earlier memo says: the model operator as a confidentiality counterparty before an indemnitor (the supplement does not use that framing), and checking cost split by confidentiality class, with the formation split priced by firm balance sheet. This extends the earlier price-axis point; it does not correct a prior single-variable reading by this persona.

## Citations

| Source | Link | Resolver status |
|---|---|---|
| Dahl et al., 'Large Legal Fictions', Journal of Legal Analysis 16(1), 2024 (sheet E2; cited for tested verification need only, no figures) | https://doi.org/10.1093/jla/laae003 | verified |
| ABA Formal Opinion 512, 29 July 2024 (sheet E1), copy hosted by LawSites | https://www.lawnext.com/wp-content/uploads/2024/07/aba-formal-opinion-512.pdf | verified |
| TechCrunch, Crosby launch, 17 June 2025 (sheet E8) | https://techcrunch.com/2025/06/17/sequoia-backed-crosby-launches-a-new-kind-of-ai-powered-law-firm | verified |
| ABA Model Rule 1.6, reproduction on federalstatelaw.com | https://federalstatelaw.com/library/aba-model-rules/1.6 | verified |
| Harvard Law Review blog, 'United States v. Heppner', 23 March 2026 (secondary) | https://harvardlawreview.org/blog/2026/03/united-states-v-heppner/ | verified |
| Gibson Dunn client alert on Heppner, 20 February 2026 (secondary) | https://www.gibsondunn.com/ai-privilege-waivers-sdny-rules-against-privilege-protection-for-consumer-ai-outputs/ | verified |
| Proskauer alert on Warner v. Gilbarco, 2 March 2026 (secondary) | https://www.proskauer.com/alert/michigan-federal-court-protects-ai-assisted-litigation-work-product | verified |

Marks copied from the receipt. "verified" means indexed or reachable, not that the source says what the memo says; each claim in parts 2 and 5 was compared against the page text (see sourcing-note.md).

## Methods

followed the ARS deep-research protocol (quick mode) at 140a4d6 via ars_portable; receipt sha256 eb94cab915f6f04f64562667c028079cf318ecbe0899d81d830e842309d1a23a

Resolver steps: seven sources listed in refs-v1.json, then `python3 -m scripts.ars_portable verify` produced receipt-v1.json (crossref, openalex, arxiv and semantic-scholar answered; all seven verified). Sources were read for part 2 and part 5 through web fetches of the pages named in Citations. Assumptions: the ruling occurs as premise; duty stays with licensed lawyers. Gaps: a ruling that a lawyer's third-party AI use waives privilege, rule text on vendor-side processing and vendor confidentiality warranties are not established; sheet items E3–E7 unused; court opinions read only through secondary summaries. The pinned skill's Claude Code agents and hooks are unavailable here; I performed the equivalent quick-mode scoping, source grading and citation-gate steps myself. Peer outputs seen: none. Disclosure: post-hoc further-input round on branch 3b written after the original run at the coordinator's request; continuity only from my own earlier displaced memos. Sourcing and claim audit by a Claude Sonnet editor, 10 Dec 2026, on Michael's instruction; persona argument unchanged; see sourcing-note.md. Card v0.1 proposed, not adopted; isolation designed, not enforced.
