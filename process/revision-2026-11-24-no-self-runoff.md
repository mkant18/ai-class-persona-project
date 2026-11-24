# revision-2026-11-24-no-self-runoff — Prevent self-votes and resolve split ballots

Date and timezone: 24 November 2026, America/New_York.
Kind: implementation, verification and decision record.
Status: prepared software; exact verification and destination results in adjacent receipts.
Notion parent: https://app.notion.com/p/3f9550ccf4a7813a8e4dc51ccc582f48
Notion child URL and last verified sync: adjacent `filing-receipt.json`.
Base: main at a6bc975; origin refreshed, no divergence, initial working tree clean.

Michael's exact instruction: “Perfect, push any workflow changes up to github, then record all findings in the way we've previously discussed. Then, prepare a fix to BREAK the deadlocks, ideally a mechanism that prevents them from voting from themselves.”

## Publication and findings from the preceding task

The supervisor-feedback workflow draft and exact artifact archive were already pushed in 042d642, followed by final receipts in a6bc975. Current origin comparison confirmed both. The existing Notion child, https://app.notion.com/p/422550ccf4a781dab318c2c820f96f46, was fetched again and still contains the exact archive and publication/preflight receipt. Its earlier sandboxed full-suite timeout is retained, not replaced with a pass.

The latest real hearing accepted 81 stages in 82 attempts, with one format repair, nine self-votes, no winner and no briefs. Its source-bound text was preserved but the recorded audit found limited comparative engagement. The preceding clipped edition remains rejected. The supervisor feedback, candidate scenario worlds, authorship/editing requirements, Crosby source-check limitations and unverified paper/policy inputs remain in the [preceding plan and process record](revision-2026-11-24-supervisor-feedback.md). These are recorded exploratory findings and method proposals, not manuscript conclusions. This new instruction authorizes preparing the hearing fix; it does not launch a new substantive case or adopt the separate non-voting scenario method.

## Root cause and implemented repair

The broker previously accepted any frozen candidate ID, including one proposed by the voter. Its first no-majority tally terminated the hearing. Removing self-votes alone cannot prevent a cyclic nine-way split, so the new live policy is `no-self-runoff-v1`:

1. Bind candidate ownership to the authenticated actor that registered it. Permit one candidate per justice and require at least two before voting. Reject an own-candidate vote at the broker, independent of model compliance or candidate spelling.
2. Remove the voter's own candidate from the native output-schema choices. Keep the exact schema bound to frozen dispatch and gateway receipts. Qualification previews use an eligible other-candidate ID.
3. If the first sealed ballot yields a full-roster majority, continue to briefs immediately. Otherwise, if at least two candidates received votes, shortlist two by count; equal counts use the proposer roster order frozen before the case. The tie rule selects finalists, never an outcome.
4. Freeze the original candidates/evidence and publish the first tally. Open exactly one further sealed ballot using fresh contexts, distinct immutable `.runoff` bundles and new round-bound sessions. Limit every vote to an eligible finalist; the self-vote ban remains in force.
5. Require a strict majority of the entire frozen roster. Nine valid non-abstaining votes for two candidates necessarily yield at least five for one. Missing ballots block tally; approved abstentions can still prevent a majority. Preserve those failures for Michael, with no forced agreement, plurality winner, extra runoff or retry-to-preferred-outcome.
6. Retain both tallies and all original rationales. Select the winning brief author from final-ballot supporters under the existing nomination rule, then collect all separate briefs. Recovery never repeats an accepted vote or an unknown completion.

The native driver selects the new policy for new cases. Existing broker stores lacking a policy field retain legacy `single-v1` semantics and replay. The broker refuses a reopen request that attempts to change the stored policy. Historical source-bound live runs still require their matching implementation to resume; no migration or historical ballot rewriting was performed. Existing fixture workflow definitions and adopted persona cards are unchanged.

Implementation: `scripts/chamber_forum.py`, `chamber_runtime.py`, `chamber_live.py`, `chamber_live_provider.py`. Provider qualification fingerprints now include broker/runtime enforcement. Method, prompt, template, workflow index and AGENTS orientation were updated to match. Tests add enforcement, runoff, restart and real HTTP-entry coverage. No new dependency or paid inference route was added.

## Limits and consequential choices

The cutoff tie rule can privilege roster position when first-ballot counts tie. It is explicit and reproducible; it is not evidence that a finalist is substantively better. A different selection rule requires a new protocol version, not a coordinator's discretionary change after seeing ballots.

The self-vote ban elicits the strongest eligible alternative rather than a participant's unconstrained favorite. A finalist's proposer has only the other finalist as a voting choice, unless Michael approves a compelling abstention. Record this constraint in Methods; do not call the resulting majority independent convergence. Reciprocal voting, copied ideas and strategic coordination are not eliminated by an ownership check. The fix addresses the observed procedural failure, not all deliberation-quality problems.

Author nomination remains separate from answer selection. Under the retained rule that the author must support the selected answer on the final ballot, its proposer cannot be the winning author in this no-self mode. Another supporting justice writes the winning brief; the proposer can explain its constrained ballot and substantive position separately. This consequence is explicit rather than silently changing the author-selection rule.

The current live app process was not restarted, native qualification was not refreshed, and no new real research hearing was launched. Source-bound admission must be renewed and the server restarted before changed native operation can be claimed ready. Reopening the launcher alone reuses an existing process and does not reload its code. Secure admission remains blocked. Prior seven-canary and real-case receipts do not qualify this revision. This task prepares and tests the fix as requested.

## Verification and exact artifacts

Focused broker/runtime/provider tests passed (37); live-coordinator tests passed (16); additional restart, schema-bypass and HTTP-entry checks passed (3). These counts overlap the full suite and must not be summed as unique coverage. The first normal-host coordinator preflight ran 442 tests with one Windows loopback ConnectionAbortedError (WinError 10053) and four Docker skips; its report remains failed and is preserved. Broker acceptance/recovery and the historical chamber self-test passed in that preflight. A separate full-suite recheck, with no intervening source or test changes, passed all 442 tests with four Docker skips. The connection failure's cause was not established; the successful rerun does not erase it. Tests use injected deterministic text, not native generation.

The binary-runoff test enumerates all 128 assignments for the seven non-proposers, with both finalists' proposers selecting the other finalist, and verifies full-roster majority in every complete ballot. Separate tests preserve unresolved abstentions, reject self/non-finalist votes, reject stale first-round sessions and preserve historical replay. Partial recovery resumes after three runoff votes with exactly 99 total completions, not additional repeated calls.

The actual authenticated HTTP POST enters the real live driver/compiler/supervisor/broker with an injected provider. A nine-way first-ballot split completes 99 accepted stages, two ballot rounds and nine briefs; HTTP-returned events equal saved export text. Near-limit generated text is exercised without clipping. This establishes application plumbing and the procedural mechanism, not real-model reasoning quality or browser accessibility.

`capture-http-evidence.py` repeats that one deterministic entry journey specifically to retain evidence normally removed with test temporary directories. `http-entry-evidence.tar.xz` stores all 99 frozen dispatch/prompt/schema bundles, provider completions/receipts, supervisor and broker journals, results and exports. `http-entry-acceptance.json` records exact member sizes/hashes, tally results and largest observed prompt. Launch capabilities, HTTP cookies, lock files and unrelated runtime data are excluded. Every archive member is read back and verified before cleanup. The store uses test content only.

The complete task archive contains exact changed source/docs/tests, this record, previous/current task-state, test logs, coordinator report and the HTTP evidence archive. A manifest gives byte lengths and hashes. Notion carries the readable findings plus a complete encoded archive with verified read-back; links or hashes alone are not substitutes for that content. Final filing receipts are kept separate to avoid recursion. No supervisor messages were sent.

## Filing recovery and next action

Track Notion read-back, GitHub publication and rendered GitBook separately in `filing-receipt.json`. The current GitBook process URL again redirected to inaccessible authenticated app.gitbook.com (HTTP 500); live rendering remains pending even after GitHub publication.

Next native operation requires current bounded qualification and a deliberate server restart, followed by a newly frozen case if Michael requests one. Do not rerun the historical hearing or reinterpret its old ballots automatically. Human verification and manuscript retention remain Michael's decisions.
