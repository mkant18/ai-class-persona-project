# revision-2026-10-16-official-cursor-pstack — Correct pstack provenance

Date and timezone: 2026-10-16, America/New_York.
Kind: revision / setup / verification.
Status: implementation and review complete; destination receipts separate.
Notion parent: https://app.notion.com/p/3f9550ccf4a7813a8e4dc51ccc582f48
Repository base: dab773bab4194a48684c67d909bd2e55698cb88c.

## Request and correction

Exact user correction:

> No so I want cursors pstack skills

User wanted Cursor's official pstack. Prior task installed backnotprop/pstack, a third-party standalone mirror; that choice did not satisfy the source preference. This revision replaces it with unmodified official skills from https://github.com/cursor/plugins/tree/main/pstack at f713f14203cd6420cec13cd7c55c32d598dbab68, pstack version 0.15.25, Lauren Tan. Historical mirror installation and audit records remain preserved.

This installs official skill files into Codex's existing user skill directory, C:/Users/micha/.codex/skills. It does not install the Cursor application or claim its plugin/Task/cloud infrastructure runs inside Codex. No persistent model rule or setup-pstack configuration was written.

## Changes and verification

Used official skill-installer helper with --repo cursor/plugins --ref f713f14203cd6420cec13cd7c55c32d598dbab68, --dest C:/Users/micha/.codex/tmp/cursor-pstack-staged-20261016, and all 54 pstack/skills/<name> paths. All prior 54 active directories were checked against the previously installed mirror before replacement; no local skill modifications detected. Moved them into C:/Users/micha/.codex/tmp/pstack-mirror-backup-20261016 without deletion. Copied staged official directories into active location.

All 132 installed files byte-match official helper staging, zero mismatches. Official skills differ in 29 files from mirror after newline normalization, including removal of cross-harness rewrites. Exact official installed contents are archived in five official-skills-*.json parts, including per-file SHA-256; license is included separately. Files are available for normal discovery next turn and were explicitly read this turn.

No plugin helper scripts, dependency bootstrap, model setup, transcript search, privileged installer, cleanup, automated shipping or external messaging executed.

## Security review and correction of earlier scan wording

Applied skill-installer and skill-inspector. SkillSpector 2.12.0 static --no-llm scan produced 22 findings, aggregate 100/100 CRITICAL posture, maximum individual HIGH. Analysis coverage is explicitly partial: 122 of 132 files fully inspected, 10 partial, 92.4%; bounded-parser limits are retained in skillspector.json.

The earlier mirror record said its scan produced a complete report. Correction: a report file was produced, but analysis coverage was also partial, 91.0%, 121 fully inspected and 12 partial files. Do not interpret that record's wording as complete analysis.

Coordinator compared official changed workflow files and the changed worktree-audit script against reviewed mirror source. Executable differences inspected describe narrower Cursor transcript paths, not hidden execution. Prior reviewed bundled executables otherwise match after newline normalization. HIGH findings concern navigation/append-only records, documented Tailscale remote privileged installer, destructive Git workflows, and read-only transcript-scoped MCP lookups. These documented capabilities are unnecessary here. Higher-priority explicit-message authorization and file-preservation rules prevail over broad autonomy text. Semantic verdict remains CAUTION for explicitly invoked, bounded use; no runtime safety certification. Scanner HIGH posture is not dismissed merely because source is official.

## Official-skill audit rerun

Applied official swarm Frame, Fan out, Aggregate, Report phases and official interrogate rubric, reviewer references and lead judgment, with ponytail full/audit. Intent: reproducible chamber execution and archives for one local operator. Two fresh subagents independently reviewed partitioned runtime and boundary scopes at dab773bab4194a48684c67d909bd2e55698cb88c. Exact assignments frozen before dispatch. Exact prompts, spawn wrappers, reports, source archives and static evidence are linked in the archive index.

Adaptation: official skills specify Cursor Task/cloud workers and Claude/Grok defaults unavailable in this tool harness. Used local collaboration.spawn_agent and inherited model/history, documented in both assignments. This is official instruction use with explicit runtime adaptation, not Cursor-native plugin execution, model-diverse review or secure persona isolation. No task made these agents research participants. All writes and filing stayed with coordinator. Reviewers did not modify source.

## Lead synthesis

Accepted four distinct reproduced code findings:

1. Null post kind matches missing phase mapping and admits an own-channel post during ballot/briefs/closed phases. Location scripts/chamber_forum.py:71–73. Require non-null expected kind and test rejection.
2. Malformed ballot array/object answer raises TypeError outside ValueError format-retry route. Location scripts/chamber_launch.py:85/:172. Validate field type before membership and test retries.
3. Supervisor compact packet encoding and worker spaced encoding disagree. Locations scripts/chamber_isolation.py:60 and runtime/chamber-worker/worker.py:100. A reproduced 468,891-byte accepted packet becomes 548,890 bytes against 500,000-byte limit. Use matching compact serialization and test boundary.
4. Broker sends entire transcript while client caps response read at 1,000,001 bytes. Locations scripts/chamber_worker.py:18 and scripts/chamber_runtime.py:305. Six permitted 200,000-character notices reproduce failure. Establish a matching bounded response contract and bounded pages where larger complete transcripts are required.

Transcript mismatch was independently raised by both reviewers, using live loopback and mocked-connection paths respectively. Remaining findings each belong to a distinct review scope; same-model agreement is not cross-model evidence. Ballot issue remains actionable but coordinator retains prior relative prioritization behind phase admission; no evidence of data destruction. Stale current first-task metadata remains a fifth issue from prior audit, noted but excluded from three-finding runtime cap. No justified lean/dependency removal finding, no source fixes.

Reviewers report 21 and 15 passing overlapping test sets plus targeted reproductions. Counts are not additive and not a fresh all-suite run. Exact reports separate attributed worker evidence from coordinator's installation/content checks.

## Exact artifacts and filing

[Archive index](revision-2026-10-16-official-cursor-pstack/README.md) links exact assignments, dispatch wrappers, final reports, scanner output and five complete source archives. [Manifest](revision-2026-10-16-official-cursor-pstack/manifest.json) covers local archive bytes. JSON preserves escaped installed content; display/text transport can normalize CRLF/LF elsewhere.

Matching stable-ID record and complete exact-content attachments are filed under established Notion process parent. Separate receipt tracks read-back, repository publication through origin/main Git Sync, and live GitBook verification. Historical mirror record is superseded for active installed source, not erased. Unrelated chamber recovery work remains untouched.

Not checked: live providers, credentials, Docker isolation, live chambers, actual Cursor plugin runtime, or live rendered GitBook. Earlier rendered fetch attempts failed; no live synchronization claim. Michael remains sole author; no persona adoption or research conclusions changed.
