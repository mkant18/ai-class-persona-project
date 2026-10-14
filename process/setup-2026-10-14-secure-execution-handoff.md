# setup-2026-10-14-secure-execution-handoff — new-session implementation prompt

Date/timezone: 2026-10-14, America/New_York.
Request: push chamber setup to GitHub and supply a new-session prompt using Luna and Terra subagents to implement secure execution.
Verification: git fetch origin and ls-remote confirm main at 139c000fcd7dae15119c7217b96e8edcc481da0e; git push origin main returned Everything up-to-date. Unrelated ongoing edits remain untouched. No implementation agents launched in this task.
Model limitation: current subagent roster exposes gpt-6-luna but not gpt-5.6-terra. App chat model availability does not establish subagent availability. Prompt requires explicit capability check and no silent substitution.
Filing: destination receipts tracked separately. Live GitBook rendering unavailable; site URL/access still pending.

## Exact prompt

```text
Work in M:\Coding_Projects\ai_ap_outcomes. Implement secure execution for the chamber series; finish working code and verification, not only a design or documentation update.

Follow AGENTS.md and docs/gitbook-metadata.md. Refresh origin/main safely, preserve unrelated working changes, and read docs/chambers.md, scripts/chamber_forum.py, tests/test_chamber_forum.py, prompts/chamber-dispatch.md, templates/chamber-case.md, docs/persona-research.md and docs/notion-process.md. Review the existing setup record and receipts. Recheck current requirements before dispatch and publication.

I explicitly authorize implementation subagents using Luna and Terra. Check actual subagent model availability first: use gpt-6-luna and gpt-5.6-terra if supported. Do not equate app chat availability with subagent support, silently substitute models, or create separate user-owned chats as a workaround. If Terra is unavailable, report that constraint and ask for a supported substitute while continuing independent discovery and implementation that does not depend on that choice.

Use fresh subagents with fork_turns="none" and explicit ownership. Luna owns adversarial tests and verification fixtures; Terra owns isolated worker execution and its broker transport. Coordinator owns integration, protocol fixes, documentation and filing. Tell each worker they share the development checkout, must preserve others' edits, and must stay within assigned files. These coding workers are implementation collaborators, not chamber personas; chamber no-tools rules apply to the resulting runtime's personas and clerks.

Build the smallest enforceable runtime supported by this host. Inspect installed isolation mechanisms and model invocation capabilities before selecting the implementation. Separate participant filesystem, process privileges and context; deny host repository, GitBook, Notion, shell, arbitrary network and direct agent messaging. Coordinator alone performs external research and filing. Expose only authenticated identity-bound forum operations, with least-privilege channel/phase access. Never trust a model-supplied actor name. Keep coordinator credentials, other chamber contents and broker internals inaccessible. Restrict network egress to the necessary model gateway/transport; prevent that gateway from becoming arbitrary network access. Do not change global agent approvals or weaken existing protections.

Integrate the runner with the existing forum broker. Add durable accepted/rejected operation records and crash recovery without losing or duplicating submissions. Preserve independent initial thoughts and clerk notes, simultaneous argument barriers, sealed ballots, compelling-abstention approval, strict roster majority, deadlock, one winning author and separate briefs. Save exact phase inputs/outputs and research handoffs for GitBook and Notion; never put credentials in archives.

Replace the secure-mode refusal only after real capability enforcement exists and passes adversarial tests. Demonstrate denied cross-chamber reads/writes, impersonation, shared-file access, archive browsing, arbitrary network access, direct peer messaging, phase bypass and secret exposure. Run an end-to-end synthetic case with actual isolated justice/clerk workers, public arguments, voting and all required briefs. Label fixtures as synthetic, preserve adopted-persona status, and do not invent Michael's substantive question or conclusion. Record observable enforcement separately from instructions and self-reports. Unit tests alone are insufficient proof of isolation.

Document installation, invocation, restart/recovery and remaining limits. Use project-scoped changes and existing dependencies where practical. If a necessary credential, host feature or sandbox capability is unavailable, preserve completed work and name the exact prerequisite; leave secure execution blocked rather than claiming success or falling back to instruction-only mode.

Archive exact dispatch prompts before delegation and outputs afterward, including failures, model IDs and runtime receipts. File every created artifact and verification under one stable-ID process record, mirror it to Notion with read-back, update GitBook navigation, commit only this task's changes, and push through existing origin/main Git Sync. Verify remote publication separately from live GitBook rendering. Finish with what runs, the command to run it, adversarial test evidence, publication commit and any remaining blockers.
```
