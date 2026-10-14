# setup-2026-10-14-chamber-series — chamber protocol and forum broker

Date/timezone: 2026-10-14, America/New_York.
Kind: setup and protocol revision.
Status: setup implemented; secure runner blocked; filing receipts tracked separately.
Notion parent: https://app.notion.com/p/3f9550ccf4a7813a8e4dc51ccc582f48
Repository: M:\Coding_Projects\ai_ap_outcomes.
Initial base: 1d68913601a1b2bbb3c0a2181f51ae9b8e23911c.
Refreshed base before publication: c81fffde53b26efc8264f7e7146760834c94f810.

## Purpose and scope

Michael requested public presentation of a question, private justice/clerk preparation and research, public argument, vote, one winning author, independent concurrences/dissents, compelling abstention only, and GitBook access to every created artifact. Exact request and changed artifacts are in the [exact archive](setup-2026-10-14-chamber-series/artifacts-v0.1.md).

## Process and changes

Chamber series is now the default for new discussions, with historical blind rounds preserved on explicit request. Added phase dispatch and case templates, broker, tests, workflow/research/filing instructions and navigation. No persona cards were adopted or revised. No case topic was invented and no agents were dispatched.

The coordinator-only Python broker authorizes identity-bound channels, seals independent initial/clerk outputs and same-round arguments, denies phase jumps and duplicate submissions, freezes answer candidates before voting, seals ballots until tally, keeps abstentions in the denominator, chooses one winning author and requires separate briefs. Exports retain exact events and omit generated capabilities. Participant use requires a trusted runner binding sessions to capabilities; broker object and archive paths are never worker-accessible.

Administrative defaults designed here: two clerk specialties, three simultaneous argument rounds, strict majority of entire roster, winner-side author nominations and frozen roster order for author ties. Michael's user request establishes the chamber procedure; these defaults are implementation choices and remain revisable. No bare joins are accepted in v0.1: every justice writes separately, satisfying the restriction without pretending semantic equivalence can be mechanically proved.

## Verification and limitations

Current verification: five Python unittest tests passed, covering forged credentials, forbidden cross-chamber writes, clerk restrictions, blind initial/notes, missing submissions, duplicate submissions, same-round transcript sealing, sealed ballots, majority/author selection, compelling-abstention approval gate, deadlock, brief order/type, bare-join denial, complete export and credential omission. Exact final test output is archived. First test run had one incorrect expected argument count; test was corrected to exercise the actual same-round barrier. No sandbox pass claimed.

Secure mode intentionally fails closed because current Codex subagents share workspace and tools. Instructions and in-process channel checks do not provide OS isolation. An actual isolated worker runner and adversarial verification are pending. Protocol mode is an explicit instruction-only trial, never automatic fallback. Research is coordinator-brokered with common admitted evidence supplements, preserving the no-tools drafting contract. No research was performed during setup; future retrieval requires academic-research-suite.

Semantic quality, truthfulness, evidence sufficiency, abstention merits and agreement in rationale require review; the broker enforces procedural structure, not those judgments. Broker events are in memory; coordinator must save exact prompts/outputs/events before dependent dispatch. Durable automated orchestration and live forum service are not implemented. This record describes a procedure and tested broker, not a deployed secure multi-agent court.

Fresh origin/main introduced GitBook-generated navigation and persona grouping changes while this task ran. Safely fast-forwarded after removing only this task's local process-navigation addition, then reapplied it to refreshed navigation. Existing placeholder edits, pending round03, intake and adoption files remain untouched. Relevant GitBook mapping and prompt/template navigation were reread; updated rendered prompt README as well as source coordinator prompt. Unrelated pending filing remains pending; accessible Notion connection does not itself reconcile old failed records.

## Exact source and artifacts

The exact artifact archive includes request, task-owned files and verification log. SHA-256 manifest records LF-normalized text. Original existing source baselines remain in the listed Git commits; historical persona/round records are preserved. Secrets and ephemeral broker credentials are never published. Unit-test synthetic names/outputs are not adopted personas, Michael's substantive answers, or external evidence.

## Filing recovery

Notion read-back and GitBook repository publication: see [receipt](setup-2026-10-14-chamber-series-receipt.md).
Live GitBook verification: unavailable; no rendered site URL/access in current metadata. Incoming GitBook-generated commits prove transport changes, not rendered freshness of this setup.
Secure worker isolation: blocked; integrate and verify isolated runner before first secure case.
Case intake: Michael supplies question and adopted roster; no trial substituted.
