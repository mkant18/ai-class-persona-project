# setup-2026-10-15-oauth-chamber-launch — authentication and launch plan

2026-10-15, America/New_York. Kind: implementation planning / current capability checks. Michael remains sole author. This task answers how to make the chamber launchable with subscription OAuth; it does not enable secure execution or launch personas. No first-case task invented. MAIN_Chamber and nine adopted v0.1 jurors preserved; writer/exposure decisions remain unresolved.

## Request and result

Michael supplied a successful scripted broker/recovery result with secure blocked and isolated_end_to_end not run, then requested ChatGPT OAuth, Pi, Claude Code OAuth or Grok Build OAuth. [Exact request](setup-2026-10-15-oauth-chamber-launch/user-request-v0.1.txt).

Proposed first implementation: native Codex app-server with ChatGPT-managed OAuth, behind a coordinator-owned model gateway, plus actual isolated workers using launch-bound IPC to the broker. Add official Claude and Grok adapters under the same acceptance requirements. Pi is optional multi-provider infrastructure; it supplies no isolation by default. A working Docker Linux engine or dedicated Linux VM is the immediate host prerequisite. No API keys or fallback. Details: [canonical launch plan](https://github.com/mkant18/ai-class-persona-project/blob/main/docs/chamber-oauth-launch.md).

## Current observations

Installed versions: codex-cli 0.146.0; Pi 1.0.4; Claude Code 2.1.296; Grok Build 1.0.50. Codex login status reports ChatGPT. Sanitized Claude auth status reports loggedIn true, authMethod claude.ai, apiProvider firstParty, subscriptionType pro. Pi auth check --no-refresh reports OAuth/ready for openai-codex and anthropic. Grok active auth unverified; its login help supports --oauth and --device-auth. No bearer token printed or auth file read. These are configured readiness observations, not successful model inference or containment receipts.

Fresh docker info fails: Linux engine named pipe absent. Existing broker and secure CLI still intentionally refuse secure execution. The user's supplied fixture digest matches the archived scripted check; no new test suite or model turn was necessary for this documentation-only plan. No software installed, service started, login changed, global approval edited or API request made to a model.

## Provider evidence and boundaries

Official OpenAI authentication/app-server pages support managed ChatGPT sign-in, account/read auth mode, token refresh and structured orchestration. Claude docs support subscription auth and show that noninteractive API keys, bearer overrides and helpers may outrank subscription sign-in; tools removal and MCP removal are separate controls. Current Claude help allows SDK/claude -p subscription usage; installed/account compatibility still needs completed-turn checks. Pi docs support explicit model/session/resource/tool boundaries and acknowledge separate containment. Current Pi help exposes cross-session/Notion extension flags, so default CLI discovery is unsuitable for isolated personas. Official Grok docs describe OAuth/device login, first-party API-key denial policy, credential precedence and structured headless output. Its effective local authentication/policy remains unverified.

Source URLs and scoped paraphrases are preserved in the canonical plan; access date today. No broad authorization to reuse arbitrary third-party tokens inferred from a provider feature. Use native/provider-supported flows and recheck policies/entitlements before deployment. Model catalog/readiness is not a completed inference receipt. Provider comparisons are architectural recommendations, not Michael's research conclusions or a secure-run certification.

Launch gates: actual inaccessible worker filesystem/memory/process boundaries, no arbitrary network/host mounts/credentials/peers, gateway-enforced identity and context/tool schema, OAuth-only fail-closed policy without model/provider fallback, durable exact prompt/output capture, hostile-worker negative probes and an isolated complete synthetic model case. Existing secure refusal remains. Real cases also require first task, role/exposure resolution, odd adopted roster and source/calibration/filing gates.

## Freshness, reconciliation and methods

Read refreshed repository workflow, chambers, GitBook metadata, latest alignment record and receipt. During investigation, another coordinator published scope/navigation changes. Local HEAD later contained unpushed 0cdc4b9 (alignment filing receipt) while origin/main contained 35dd41d (visualization-plan revert). FF-only merge correctly refused divergence. Inspected both commits: receipt-only update versus unrelated reverted visualization files/navigation; no authentication/security requirement conflict. Merged with --no-ff as 163190b3575b2f622b2f44d7715fb761bb27b420, preserving both histories and the incoming revert without resetting/stashing/force-pushing. Unrelated .skillopt-sleep/ untouched. No new subagents or user-owned chats.

Applied OpenAI Docs, Chisle and code-security guidance. Source discovery used web search then fetched primary pages; local checks used native CLI version/help and safe auth-status commands. General search returned third-party discussion which was not relied on. The first guessed Grok headless routes failed; followed the enterprise documentation's actual headless link successfully. Pi's old GitHub repository redirected to earendil-works/pi; primary current docs checked. No credentials exported or archived. Existing tests were not rerun for a prose-only change; inherited protocol tests do not prove OAuth or sandbox readiness.

## Exact archive and filing

[Exact plan, inputs, status receipts and navigation before/after](setup-2026-10-15-oauth-chamber-launch/archive-v0.1.md). Record/receipt remain outside recursive archive; frozen record is separately mirrored exactly in Notion. Local status evidence includes command outputs with credential fields explicitly excluded.

Notion read-back, GitHub publication and rendered GitBook are tracked independently in [destination receipt](setup-2026-10-15-oauth-chamber-launch-receipt.md). Pending until checked. No implemented launcher or secure capability is implied by documentation publication.
