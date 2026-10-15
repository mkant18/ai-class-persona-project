# setup-2026-10-15-secure-launch-session-prompt — Secure launch computer-setup session prompt

Date and timezone: 2026-10-15, America/New_York.
Kind: setup / execution handoff.
Status: frozen record; see independent destination receipt.
Notion parent: https://app.notion.com/p/3f9550ccf4a7813a8e4dc51ccc582f48
Repository and base commit: https://github.com/mkant18/ai-class-persona-project; afa9d8986b2eed6fa59c23a688f74aba9a610bc6.

## Request and scope

Michael requested a copy-ready prompt for a new session to operate his Windows computer and implement the approved isolation host, OAuth gateway, controlled worker IPC and enforcement verification. This task creates the prompt, not a new session or an infrastructure deployment.

Exact user request:

```text
Ok, can you give me a new prompt to have a new session drive my computer and set all of this up?
```

Exact selected prior-response context (annotation 1):

```text
Get a working isolation host. Start/repair Docker Desktop’s Linux engine or use a dedicated Linux VM. OAuth does not replace this requirement.
Build the trusted model gateway. Keep OAuth credentials and refresh handling outside workers. Require effective OAuth authentication and refuse API-key fallback or silent provider/model changes.
Connect isolated workers through controlled IPC. Give each worker only its frozen packet and broker connection—no repository/home mounts, credentials, network or peer access. Disable ambient tools, MCP, extensions, memories and context discovery; use fresh model contexts per stage.
Prove enforcement. Run hostile-worker access attempts, recovery/auth-expiry checks, then a complete synthetic model case. Only afterward enable secure mode.
```

## Decisions and constraints

Preserve MAIN_Chamber, the accepted nine v0.1 composites, chamber-panel/jury equivalence and Michael's sole authorship. The first-case task and writer exposures stay deferred. Reaffirm implementation-only Luna/Sol delegation from the original attached request; shared-workspace collaborators never qualify as secure participants. Authorize routine reversible computer setup and synthetic subscription calls in the reusable prompt, while preserving human login/UAC/terms handoffs and avoiding destructive resets, security weakening and secret capture.

Use ChatGPT OAuth as the first requested path; evaluate controlled Pi SDK if native Codex cannot meet restrictions. Claude and Grok adapters require independent proof. The first launch needs one verified requested OAuth route; other routes remain accurately pending. No API-key or silent provider/model fallback. Secure admission remains fail-closed and bound to actual enforcement evidence.

## Exact artifacts

- [Reusable setup prompt v0.1](setup-2026-10-15-secure-launch-session-prompt/prompt-v0.1.txt): exact text supplied for pasting into a fresh session; no dispatch occurred here.
- [Navigation v0.1](setup-2026-10-15-secure-launch-session-prompt/navigation-v0.1.json): exact before/after process/SUMMARY.md contents. Receipt metadata is frozen separately.
- [Destination receipt](setup-2026-10-15-secure-launch-session-prompt-receipt.md): independent Notion, repository and live-site results.

## Verification

Fetched origin and found HEAD equal to origin/main before task work. Read current workflow, OAuth plan and filing requirements. Working tree contained only unrelated untracked .skillopt-sleep/, preserved. Read Michael's original attached request and incorporated later roster adoption, MAIN_Chamber naming and task deferral.

Reviewed prompt against the four selected requirements and current docs/chamber-oauth-launch.md. Prompt requires actual host workload startup, effective OAuth verification, launch-bound identity, worker and gateway denial probes, failure/recovery checks and a complete isolated synthetic model case. It explicitly disallows using prior scripted success as secure proof.

No installer, system setting, service, authentication state or model worker was changed or launched during this prompt-writing task. No implementation test was required for this text artifact. Prior readiness/version observations are labeled inherited and require fresh checks. No credentials or tokens are included.

At 2026-10-15 18:56:07 UTC, a direct rendered OAuth-plan request through the web tool returned inaccessible. This does not establish rendered freshness or resolve the prior live-site pending receipt.

## Filing recovery

Exact artifact contents are mirrored to a matching stable-ID Notion child and published through the existing repository Git Sync route. Notion content comparison, remote publication/file checks and rendered GitBook checks are recorded separately in the linked receipt; unavailable checks remain pending.
