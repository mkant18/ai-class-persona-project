# Academic Research Suite bridge v0.1

For this inquiry, [legal-profession research method](legal-research-method.md) adds jurisdiction, authority/currency checks, observed/pathway/speculation labels, counterevidence, human claim/recommendation dispositions, 2030/2035 scenarios and exploratory baseline limits. Start with the legal evidence register, not a generic AI narrative. Existing source records retain their original read limits; approved persona membership is not evidence of legal expertise or claim verification.

Chamber research uses the same provenance and evidence rules through coordinator-brokered requests (see chambers.md). Justices and clerks identify gaps and independently analyze returned common packet versions. Only coordinator performs external retrieval. Shared evidence supplements are public before argument or voting; changed blind packets require fresh drafts. Preserve private request strategies and all research records for eventual case publication.

Skill: `academic-research-suite`; installed entry: `C:/Users/micha/.codex/skills/academic-research-suite/SKILL.md` (adapter 3.23.0 inspected for this design). Resolve from the active skill catalog on other machines. Read its router and chosen WORKFLOW.md before each new research workflow; do not vendor the suite or assume hooks are installed.

## Research preparation

Frame one bounded question per contested empirical or theoretical claim, rather than asking literature to impersonate a speaker. Example query template: `[mechanism] AND [outcome] AND [context]`, with a second search for failures, null results, rival explanations and distributional effects. Set period, geography, language, source types, inclusion/exclusion criteria and available access before searching. Distinguish exploratory search from systematic review; no PRISMA/completeness claim without the corresponding protocol and execution.

For topic literature select ARS `ars/deep-research/WORKFLOW.md`, `lit-review` mode; for individual factual claims select `fact-check`. Load the relevant `agents/bibliography_agent.md` and `agents/source_verification_agent.md` contracts and required references for that phase. Respect phase boundaries: discovery and verification roles return evidence reports, not persona drafts. If citation-format auditing is requested, read `ars/academic-paper/agents/citation_compliance_agent.md` through the router. This bridge configures future work; it does not claim those workflows have already run.

Default Codex route uses browsing and authoritative metadata pages. Do not automatically launch optional resolver APIs, cross-model uploads, live model calls, hooks, or monitoring. Preserve ARS consent requirements for those optional features. If the skill or a required supporting file is unavailable, report the unavailable ARS workflow; do not claim ARS completion from ordinary browsing.

## Search and evidence record

Use templates/persona-sources.md. Log exact queries, engine/index, date, displayed result coverage, exclusions and rationale, deduplication, access failures and scope limits. Search for supportive and challenging evidence. Fetch primary papers, publisher/DOI pages, official repositories and author manuscripts when possible; snippets and generated summaries are discovery leads. Identify peer-reviewed papers, preprints, theory, empirical studies, reviews and opinion accurately. Use discipline-appropriate assessment rather than assuming every topic needs an RCT.

Verify each admitted reference's title, authors, year, venue, DOI or stable official URL. Check corrections/retractions within available authoritative coverage and record the check and date; absence of a notice in checked sources is not proof of absence. A source with unverified existence stays quarantined in discovery leads and out of the reference list. A real source may still fail to support a claim. Record bibliographic verification and claim-support verification separately.

For each claim record exact supporting locator, what was read, design/population/context, result or argument, uncertainty, transfer limits and counterevidence. Do not infer methods from an abstract or assess unread full text. Mark author-acknowledged limitations with anchors; mark reader-inferred limitations as untested. A source about one task/population does not establish performance everywhere. A normative preference needs explicit reasoning and attribution, not a citation that pretends to prove values.

## Citation contract

During drafting cite frozen source IDs and locators: `[speaker-A001, section 3]`. Coordinator maps them to verified APA 7 references and direct source links. Quotes need verified verbatim text and locator; paraphrases must preserve scope and strength. Never invent page numbers, quotes, DOIs, references or speaker endorsements. Keep unpublished/preprint status visible. Report unsupported empirical claims as `not in source`; label inferences and hypotheticals explicitly.

The compact card points to persona claim IDs; the frozen packet includes the underlying claim map, relevant source text/excerpts, limits, locators and bibliography. IDs alone are insufficient evidence for a no-tools drafter. If packet size prevents sufficient evidence, stop and design restricted retrieval before making isolation claims.

## Handoff and gate

Research handoff: question/scope; search log; verified bibliography; source cards; claim-support rows; counterevidence; excluded/unverified leads; access/read limits; actual tool and runtime details. Coordinator checks the handoff before building a dossier or freezing a round. Unverified central attribution stays unknown; unsupported empirical certainty is revised or excluded. No invented verification pass, human-read attestation, or independence claim.

Research and drafting are separate phases. Drafting personas do not load ARS or browse mid-round. A persona can request a research gap in Methods; coordinator resolves it after collection and creates a new packet version. Disclose AI assistance and archive exact inputs, outputs and limitations in both the Notion process record and the GitBook process archive using docs/notion-process.md.
