<!-- Mechanical word diff, original memo.md -> memo-v3.md, generated 10 Dec 2026 by 'git diff --no-index --word-diff=plain'. [-removed-] {+added+}. Not the SOP section 5 flagged-edit format (no per-edit reason); reasons are in fidelity-note.md, trim-note.md, sourcing-note.md. -->
@@ -1,47 +1,53 @@
# Displaced — Further input memo, Shock 3b: the privilege ruling

Persona: Displaced composite (card v0.1; proposed, not adopted). Branch 3b is [-taken as premise:-]{+assumed, not predicted:+} courts hold that third-party AI use waives privilege or work-product protection. [-Such rulings are unverified;-]{+Part 5 states what+} the [-ruling is assumed here,-]{+sourced record does and does+} not [-predicted.-]{+show.+} The duty stays with licensed lawyers.

## [-1. Work, checking, loss-]{+(1) Map placement+}

[-Supervised lawyers still do the work and sign off; the ruling changes where models may run, not who owes the duty.-]Confidential matters move onto private or [-locally hosted models, because sending them to a third party is what triggers waiver.-]{+local models.+} Checking cost stays [-task-dependent, and-]{+task-dependent;+} failure loss stays with[-the parties —-] firm,[-ordinary-] malpractice [-cover,-]{+cover+} or client. [-Nothing here moves loss to vendor indemnities; whether-]{+Whether+} vendors warrant confidentiality outcomes is not established.

## [-2.-]{+(2)+} Causal chain

[-Ruling-]{+Our inference, not a sourced finding: ruling+} stands → cloud AI unusable on privileged matters[-without waiver risk → in-house counsel and insurers demand demonstrable confidentiality controls-] → large firms {+build or+} contract private [-model instances or build local infrastructure,-]{+instances,+} while well-capitalised AI-native [-firms, launched under current rules (TechCrunch, Citations),-]{+firms+} amortise fixed costs [-across matters-]{+(our inference; TechCrunch calls Crosby, the sheet's example, "an actual law firm using AI to provide legal services" and says nothing about its rules)+} → small firms and solos[-face per-matter prices they cannot spread:-] pay a compliance premium or drop AI on client work →[-firms absorb the margin squeeze or pass costs through in rates, so small clients without in-house teams pay most per unit → matters shift toward firms that can evidence confidential handling →-] juniors [-inside-]{+in+} private enclaves[-increasingly-] supervise machine output, [-juniors outside-]{+others+} return to manual drafting.[-Who pays: firms first, clients through rates last, workers twice over — slower formation, weaker bargaining power.-]

## [-3.-]{+(3)+} Where the map is wrong

The map names vendors only as World B indemnitors. Branch 3b adds[-an unnamed third party:-] the model operator as custodian of confidential [-information. Checking-]{+information; checking+} cost[-stops being one variable — it-] splits by confidentiality class, so work[-that is-] cheap to check can [-remain unreachable because touching it waives protection.-]{+stay unreachable.+} On this card's terms,[-the decisive fact:-] transition cost lands on those least able to pay [-— small-]{+(small+} firms, solos, junior [-drafters — while capitalized buyers of compliance capture the gain.-]{+drafters).+}

## [-4.-]{+(4)+} Juniors

The empirical effect is not established. Our inference: formation splits by employer balance [-sheet rather than matter type, and the entry rung is rebuilt differently in each tier.-]{+sheet.+} The card's red lines apply: transparent task changes, protected training, negotiated transition [-funding before savings are captured at workers' expense.-]{+funding.+}

## [-5. Rules bearing on-]{+(5) Professional-responsibility and privilege rules via+} the [-branch-]{+resolver route+}

ABA Formal Opinion 512 {+(29 July 2024), read in a LawSites copy (ABA PDF returned 403),+} ties generative-AI use to existing [-duties, including competence and independent review-]{+duties: verification+} of[-AI-] output [-(unverified, Citations); whether it addresses third-party processing or waiver-]{+(Rule 1.1); "a client's informed consent+} is [-not in source. Court decisions on waiver-]{+required" before inputting client information into self-learning tools; and+} for [-third-party AI: not established on the evidence sheet. Model Rule text on-]{+outside providers, "These concepts also apply to GAI providers and tools," treating+} vendor-side [-processing:-]{+processing as a confidentiality and supervision duty (Rules 1.6, 5.3). It does+} not [-established here.-]{+address waiver.+}

[-## 6. Signpost by 2030-]{+Model Rule 1.6(c), reproduced on a third-party site (ABA page 403), requires "reasonable efforts to prevent the inadvertent or unauthorized disclosure" of client information. It names neither vendors, AI nor waiver; whether vendor-side processing is "unauthorized disclosure" is not established. Rule 1.1 text not read.+}

[-Watch for-]{+Two February 2026 consumer-AI decisions diverge. In United States v. Heppner (S.D.N.Y.), per+} the [-first reported decision or bar ethics opinion on whether vendor-side AI processing waives privilege, and whether any bar-sanctioned secure gateway or shared private-model arrangement reaches small firms. We would be wrong if compliant tooling became a cheap solo-practice commodity without-]{+Harvard Law Review blog,+} a [-two-tier split,-]{+defendant's Claude exchanges were "not protected" by privilege+} or [-if courts rejected-]{+work product; per Gibson Dunn+} the [-waiver theory and-]{+court said the result "may have been different" had counsel directed+} the [-migration never began.-]{+use. In Warner v. Gilbarco (E.D. Mich.), per Proskauer, ChatGPT use was protected work product, rejecting waiver because generative AI programs "are tools, not persons." Both read only through secondary summaries. Neither involved a lawyer's vendor-side tool. A ruling that a lawyer's third-party AI use waives privilege: not established.+}

## [-7. Difference from earlier memos-]{+(6) Signpost by 2030, and what would show us wrong+}

[-Our pass-2 memo-]{+Watch for the first decision or bar opinion on whether a lawyer's vendor-side AI processing waives privilege. We would be wrong if compliant tooling became a cheap solo-practice commodity without a two-tier split, or if courts rejected the waiver theory.+}

{+## (7) Difference from our earlier memos+}

{+Pass-2+} skipped this [-branch as mainly-]{+branch: "Skipped: **3b** — the privilege split matters to+} tool [-access-]{+access, but 3a and 3c bear directly on who forms and who bears loss." A later supplement covered it: "access follows privilege-risk tolerance and capital," small firms "pay premiums they cannot spread or drop AI leverage," formation paths "diverge by employer capital," loss falls on "clients' secrets+} and [-treated vendor warranties-]{+lawyers' competence exposure, not on any vendor." Pass-2 also said "the map treats checking cost+} as [-candidate loss-bearers. Here we add: 3b makes-]{+one variable." We add+} the model operator [-a-]{+as+} confidentiality counterparty before[-an-] indemnitor, and[-prices the-] split [-of formation-grade work-]{+checking cost+} by [-firm balance sheet — correcting-]{+confidentiality class; this extends+} the earlier [-single-variable-]{+price-axis point and corrects no prior+} reading [-of checking cost.-]{+by this persona.+}

## Citations

[-| Source | Link | Resolver status |-]{+|Source|Link|Status|+}
|---|---|---|
[-| Dahl-]{+|Dahl+} et al., [-'Large-]{+Large+} Legal [-Fictions', Journal of Legal Analysis 16(1), 2024 (sheet E2; cited for tested verification need only, no figures) | https://doi.org/10.1093/jla/laae003 | verified |-]
[-| ABA,-]{+Fictions, 2024|https://doi.org/10.1093/jla/laae003|verified|+}
{+|ABA+} Formal Opinion [-512 coverage (sheet E1) | https://www.americanbar.org/groups/business_law/resources/business-law-today/2024/07/aba-issues-first-formal-opinion-guiding-lawyers-use-ai/ | unverified |-]
[-| TechCrunch,-]{+512, LawSites copy|https://www.lawnext.com/wp-content/uploads/2024/07/aba-formal-opinion-512.pdf|verified|+}
{+|TechCrunch,+} Crosby [-launch, 17 June 2025 (sheet E8) | https://techcrunch.com/2025/06/17/sequoia-backed-crosby-launches-a-new-kind-of-ai-powered-law-firm | verified |-]{+launch|https://techcrunch.com/2025/06/17/sequoia-backed-crosby-launches-a-new-kind-of-ai-powered-law-firm|verified|+}
{+|ABA Model Rule 1.6, reproduction|https://federalstatelaw.com/library/aba-model-rules/1.6|verified|+}
{+|HLR blog, Heppner (secondary)|https://harvardlawreview.org/blog/2026/03/united-states-v-heppner/|verified|+}
{+|Gibson Dunn, Heppner (secondary)|https://www.gibsondunn.com/ai-privilege-waivers-sdny-rules-against-privilege-protection-for-consumer-ai-outputs/|verified|+}
{+|Proskauer, Warner (secondary)|https://www.proskauer.com/alert/michigan-federal-court-protects-ai-assisted-litigation-work-product|verified|+}

[-Marks copied from-]{+"Verified" means reachable or indexed, not that+} the [-receipt.-]{+source supports the memo.+}

## Methods

[-followed-]{+Followed+} the ARS deep-research protocol (quick mode) at 140a4d6 via ars_portable; receipt sha256 [-7b691db026ff77fc79dc02603a25b291daac4dfeb92534408ba167af15371415-]

[-Resolver steps: three intended sources listed in refs.json, then-]{+eb94cab915f6f04f64562667c028079cf318ecbe0899d81d830e842309d1a23a. Resolver:+} `python3 -m scripts.ars_portable verify` produced [-receipt.json-]{+receipt-v1.json+} (crossref, openalex, arxiv[-answered; semantic-scholar-] and [-part of openalex rate-limited, recorded in the receipt). No browsing beyond the resolver route. Assumptions: the ruling occurs as premise; duty stays with licensed lawyers. Gaps: privilege rulings, vendor-processing rule text and vendor confidentiality warranties are not established; sheet items E3–E7 unused.-]{+semantic-scholar answered; all seven verified).+} The[-pinned-] skill's Claude Code [-agents and-]{+agents,+} hooks[-are unavailable here; I performed the equivalent quick-mode scoping, source grading-] and [-citation-gate-]{+tools were unavailable;+} steps [-myself. Peer outputs seen: none.-]{+done by hand (recorded deviation).+} Disclosure: post-hoc[-further-input-] round[-on branch 3b-] written after the original run at the coordinator's [-request; continuity only from my own earlier displaced memos.-]{+request. On Michael's instruction, 10 Dec 2026: Claude Sonnet editors (sourcing audit, structure/trim), Claude Haiku editors (quiron, humanizer, unslop polish candidates), a Claude Opus editor (merge); persona argument unchanged.+} Card v0.1 proposed, not adopted; isolation designed, not enforced.
