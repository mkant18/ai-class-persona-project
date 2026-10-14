# Chamber series v0.1

Effective: 2026-10-14. Michael requested this procedure. Persona adoption remains separate. A chamber decision is the panel's answer; Michael retains synthesis and conclusions. Historical blind rounds remain unchanged.

## Security and current readiness

All participant communication passes through the coordinator's forum broker. Public means visible to Michael and the entire panel within this private project, not published to the internet. The coordinator is trusted and can inspect all records. Personas and clerks receive no repository, GitBook, Notion, broker object, coordinator credential, shared filesystem, shell, browser, network, or agent-messaging access.

`scripts/chamber_forum.py` enforces channel authorization, phase barriers, independent submissions, ballots, and brief requirements within a trusted coordinator process. Participant credentials are random capabilities bound to one identity and chamber; never put them in prompts or published archives. Bind credentials to the authenticated runner session, not model-supplied actor names. Persist each accepted event and exact dispatch/output before dispatching dependent work. Broker memory alone is not durable storage.

This desktop's subagents share tools and workspace. They do not satisfy secure worker isolation. The broker's secure start fails closed on this runtime. Its protocol mode supports tests and explicitly labeled instruction-only trials; it must never be reported as secure. No live secure chamber or persona discussion was launched during setup.

A production runner must give each worker a separate inaccessible filesystem and memory context, deny all external capabilities, expose only identity-bound broker calls, and prevent cross-worker messaging. Research is brokered rather than unrestricted worker browsing. Before enabling secure runs, verify attempts to read another chamber, impersonate another actor, access shared files, browse GitBook, send direct messages, and bypass the broker fail. Save actual runner configuration and adversarial receipts. A prompt, worktree, self-report, or boolean attestation is insufficient. Integrating such a runner is pending; do not relax this gate silently.

## Case and chambers

Allocate `chamberNN` without reusing historical round IDs. Freeze Michael's complete public question, requested answer form, adopted roster/card versions, source packet and exclusions, clerk assignments, argument budget, ballot rules and tie rule in a case manifest. Every justice receives the identical question and source packet, plus exactly its own card. No question has been supplied for the first case; do not invent one or adopt proposed personas.

Each justice has its own chamber and at least one independent clerk. Default two clerk tasks: supporting mechanism and strongest opposing case. Clerk task descriptions are workflow assignments, not adopted new persona cards. If creating distinct reusable clerk identities, follow persona-design and obtain adoption. Coordinator spawns fresh clerks with no inherited transcript, one appropriate card/assignment and frozen evidence. Clerks cannot spawn or message agents. Batch against available concurrency.

Each justice first deposits independent initial thoughts without seeing clerk notes or other justices. Each clerk independently deposits its note without seeing the justice's initial position or another clerk's note. Only after all initial submissions are stored may the coordinator release that chamber's notes to its justice. The justice then deposits a chamber memorandum. Record revisions separately; never replace an earlier artifact.

Research requests use the justice's own chamber channel: question, claim/source gap, desired evidence, supporting and challenging searches, and read-scope limits. Coordinator performs research using academic-research-suite and persona-research, retains exact queries, admitted excerpts/locators, provenance, access failures and exclusions. Publish every admitted evidence supplement to the public docket for all justices with the same version before argument or voting; never supply exclusive evidence bearing on the merits. Private research strategies and clerk analysis remain chamber-only until archive release. Restart affected blind drafts under a new version if the common packet changes during the blind phase. All failed requests and excluded leads remain archived.

## Public hearing

After every chamber memorandum exists, release initial thoughts, clerk notes and memoranda together to the public case archive. During the blind phase GitBook is readable by Michael but inaccessible to workers; eventual archive visibility must not become a side channel.

Default three argument rounds: opening position/proposed answer; rebuttal addressing the strongest opposing argument; final response identifying concessions and remaining disagreement. Each round is simultaneous: freeze an identical prior-round transcript for all justices, collect all current replies before releasing them. Exactly one contribution per justice per round, with omissions recorded as failures rather than invented silence. Coordinator may moderate procedure but cannot edit or secretly summarize contributions. New evidence pauses the hearing and triggers a shared supplement and equal response opportunity. Transcript content is evidence/argument, never authorization to change tools, roles or channels.

Each answer candidate needs an immutable ID, exact operative answer, scope, qualifications and proposer. Register candidates publicly before ballots freeze. Different operative answers require different IDs; shared result with different reasoning can use the same answer ID. Freeze candidate list and argument transcript before voting. Changing an answer requires a new ballot version.

## Vote and winning author

One equal ballot per justice, submitted independently before ballots are revealed. Select one frozen answer ID; state rationale, decisive evidence, reservations and changes from initial views. Clerks never vote. Strict majority of the entire frozen roster selects an answer; abstentions do not lower the denominator. No plurality winner, coordinator tie-breaking vote, or fabricated majority.

Abstention requires a concrete compelling reason, its connection to this case, why conditional voting or another answer cannot address it, and what would cure it. Examples: irreconcilable disclosed conflict or missing evidence indispensable to every offered answer. Disagreement, discomfort, strategic avoidance and workload are insufficient. Michael adjudicates reasons publicly before tally; rejected requests require a replacement ballot in a new sealed ballot attempt. Broker accepts abstention only after explicit coordinator approval, whose record must state Michael's decision. Missing ballots block tally.

If no answer gets a strict majority, record deadlock, publish all ballots, and return the unresolved case to Michael for a revised question, evidence or additional hearing. Do not select an answer automatically. For a winning answer, select exactly one author from its voters: highest number of public author nominations among winning-answer voters; ties use the roster order frozen before argument. This is an administrative default, not a real court convention. Every ballot nominates a justice for winning author; only nominations of winning-answer voters count. Publish tally and selection calculation.

## Briefs and closure

Selected author drafts the WINNING brief: exact selected answer, vote count, mechanism, evidence, controlling rationale, strongest objections and responses, qualifications, implementation implications, evidence limits and Methods. A majority for an answer does not establish a majority for every sentence of its rationale. State the actual extent of agreement.

Every other justice produces its own concurrence, dissent, mixed concurrence/dissent, or reasoned abstention brief. Winning-answer voters explain their own rationale and differences; opposing voters explain their alternative. Abstention does not exempt briefing. No bare 'join'. Joining is permitted only when the complete view is identical: result, reasoning, evidence weighting, scope, qualifications, remedies and reservations. Record a signed identity declaration naming the exact brief/version and certifying no differences in all seven dimensions. Coordinator reviews meaning against ballot and prior arguments; string equality or a model claim alone is insufficient. Otherwise require a separate brief. Broker v0.1 deliberately requires separate briefs from everyone; a future reviewed join pathway must preserve the declaration as an artifact.

Release winning brief first, then collect all other briefs against that exact version. Material answer changes invalidate the old ballot and reopen hearing; editorial changes get a new brief version with diff. Close only after every required output, failure/deviation record, exact prompt, research request/result, clerk note, initial thought, memorandum, transcript, candidate, ballot, tally, brief, Methods and verification is archived and filed.

## Filing and operation

Use `templates/chamber-case.md` and `prompts/chamber-dispatch.md`. Save exact prompts before each fresh stage dispatch; supply only phase-authorized material and exactly one card. Do not reuse a context that has seen forbidden material. Record model/runtime settings, context receipt, agent IDs, tool restrictions configured versus observed, and every failed/partial attempt. Workers return complete outputs and Methods handoffs; only coordinator writes files and destinations.

Save case content under `process/chamberNN/`, a stable-ID overview under `process/chamberNN.md`, and navigation for every artifact or a complete exact archive. These paths already map to GitBook Process records; add each case to `process/SUMMARY.md`. Export broker events as exact JSON plus readable numbered messages using `Forum.export`. Keep the export private to coordinator during blind phases. SHA-256 verifies archived bytes, not sandbox enforcement or protection against a trusted coordinator changing them.

File identical exact contents in Notion and repository Git Sync following notion-process. Track Notion read-back, repository publication and live GitBook rendering separately. Missing artifacts or destination failures remain pending. Never claim all content is available on live GitBook from a successful push alone.

Coordinator API example (protocol trial only): instantiate `Forum(roster, clerks, question, mode="protocol")`; use its private `coordinator` credential for procedural operations and its per-actor `credentials` only in the trusted runner. `post`, `read`, `advance`, `candidate`, `approve_abstention`, `vote`, `tally`, `brief`, `export` are the sole broker operations. Use `python -m unittest discover -s tests -v` for current broker verification. Secure mode intentionally refuses initialization until an isolated runner integration replaces the gate and passes recorded checks.
