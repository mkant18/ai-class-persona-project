# OAuth chamber launch plan v0.1

2026-10-15, America/New_York. Proposed implementation; not an available launcher or secure-run receipt. MAIN_Chamber and the nine adopted v0.1 jurors remain unchanged. First case/task and writer exposures remain deferred/unresolved.

## Recommended first implementation

Use native Codex app-server with ChatGPT-managed OAuth as the first coordinator-side model adapter. Add Claude Code/Agent SDK and Grok Build adapters after that path passes the same tests. Pi is an optional multi-provider runtime, not another model subscription or an isolation boundary. No API-key fallback. Authentication and containment are separate acceptance requirements.

Current local observations: codex-cli 0.146.0 reports ChatGPT sign-in; Claude Code 2.1.296 reports loggedIn true, authMethod claude.ai, firstParty provider, Pro subscription. Pi 1.0.4 non-refreshing checks report status ready/authType oauth for openai-codex and anthropic. Grok Build 1.0.50 is installed; its active authentication was not verified. These are readiness observations, not completed inference or sandbox tests. Docker Linux engine remains unavailable in the current probe.

## Three boundaries

1. **Trusted coordinator/broker:** owns exact prompts, phase manifests, durable events and research/archive access. Selects worker identity, provider and model outside model text. Issues/revokes session access and freezes common transcripts/supplements.
2. **Isolated workers:** separate filesystem/process/memory contexts; no repository or home mounts, provider credentials, Docker socket, shell, browser, arbitrary network or peer route. Launch fresh per authorized stage, with only own card and frozen packet. For a Linux container design, use a working Linux VM/engine, separate unprivileged containers, read-only roots, isolated scratch, no network, dropped capabilities and restricted syscalls. These settings are design targets requiring actual probes, not present guarantees. Stdio IPC avoids opening worker network access just to reach the host broker.
3. **Trusted OAuth model gateway:** credentials and refresh remain in provider-native coordinator-side processes/stores. Isolated workers never receive tokens or auth files. Gateway admits only manifest-bound generation and authorized broker actions over launch-bound IPC; never accepts actor names, provider URLs, arbitrary shell commands or credential requests from model text. Each stage gets fresh model context, no inherited history, memory, installed MCP/skills/plugins/hooks or context-file discovery. Active tool schemas must be exactly the broker allowlist, or empty for plain text stages. Tool attempts are checked by code rather than instructions.

Stock CLI launches from the project directory are unsuitable. Current Pi help exposes installed cross-session and Notion extension flags, demonstrating ambient capabilities that must be excluded. A process with OAuth sign-in still needs the full containment and tool-removal checks.

## Provider adapters and OAuth-only policy

| Adapter | Supported route to evaluate | Required enforcement |
| --- | --- | --- |
| Codex / ChatGPT | Native app-server managed ChatGPT login and token refresh | Require account/read type chatgpt/authMode chatgpt; constrain provider/model, tool surface and discovery; stop on account/auth changes. Do not extract browser cookies or reuse API-key mode. |
| Claude | Official Claude Code or Agent SDK using subscription sign-in | Require claude.ai/first-party auth. Sanitize child-only API-key/bearer/cloud overrides and helpers; use scoped supported login policy and inspect effective auth. Remove built-in and MCP tools independently. Safe-mode/restricted flags are additional controls, not OS isolation. |
| Pi | SDK using explicitly supplied model runtime, in-memory sessions/settings and controlled ResourceLoader | Require the selected credential's OAuth type, empty/default-disabled tools plus exact custom broker tools, no ambient extensions/MCP/context discovery. No installed-provider assumption; verify every selected provider/model. |
| Grok Build | Official browser OAuth or device-code login and headless JSON transport | Verify active OAuth before inference. Evaluate enforced disable_api_key_auth and pin first-party model/endpoint; that policy alone does not exclude third-party BYOK endpoints. Remove built-in/remote tools and discovery before admitting the adapter. |

Never print tokens or use Pi print-bearer-token/print-api-key as diagnostic output. Do not copy auth files into worker images or archives. Do not alter global approvals or another agent's configuration. Child environments/configuration must exclude competing credential routes; an OAuth-present check alone is insufficient because API keys or helpers can take precedence. Record provider, actual model, auth mechanism, CLI/SDK version and sanitized receipts, never secrets. Login expiry/quota failure pauses the attempt; it never switches to an API key or another provider/model silently. A catalog listing is not entitlement proof; perform a bounded synthetic completed turn after adapter isolation is ready.

## Implementation and release gates

First obtain a working sandbox host: repair/start Docker Desktop's Linux engine or use a dedicated Linux VM. No host service was started or software installed during this planning task. Native Windows AppContainer is an alternative only after its exact capabilities are implemented and tested; WSL presence alone is insufficient.

Then implement the model adapter, launch-bound IPC/session binding, worker lifecycle and exact prompt/output capture around the existing durable broker. Add real worker attack probes for other chambers, host files, tokens, shell, GitBook/Notion, arbitrary network, peers, spoofing and phase bypass. Exercise crash/retry, quota/expiry and no-fallback behavior. Run an isolated synthetic model case through initial justice/clerk stages, memoranda, simultaneous arguments, frozen candidates, sealed ballots, abstention/deadlock paths and required briefs. Every adapter needs its own configuration/negative-test receipts; one provider passing does not certify the others.

Only an implementation-bound passing receipt may permit secure invocation. Keep today's refusal until then; do not turn it into a user-supplied verified boolean. Real cases additionally require odd adopted roster, case task, resolved writer/jury exposures, sufficient evidence, calibration and filing gates. Runtime commands described above are design requirements; no new chamber launch command exists in this planning change.

## Primary sources checked

- [OpenAI authentication](https://learn.chatgpt.com/docs/auth): ChatGPT versus API-key sign-in, status and forced-login controls.
- [Codex app-server](https://learn.chatgpt.com/docs/app-server): managed chatgpt auth, account/read, fresh threads, tools and event transport. Installed-version compatibility still requires adapter testing.
- [Claude authentication](https://code.claude.com/docs/en/authentication): subscription OAuth and credential precedence; noninteractive API keys can override subscription sign-in.
- [Claude CLI](https://code.claude.com/docs/en/cli-reference): tools, MCP, safe/restricted modes; allowedTools is approval policy, not removal of all other tools.
- [Claude plan usage](https://support.claude.com/en/articles/15036540-use-the-claude-agent-sdk-with-your-claude-plan): currently permits subscription usage through SDK/claude -p; recheck before implementation rather than assuming plan billing/entitlements.
- [Pi SDK](https://pi.dev/docs/latest/sdk), [providers](https://pi.dev/docs/latest/providers), [containerization](https://pi.dev/docs/latest/containerization): explicit runtime/resource/tool boundaries and separate isolation patterns. Do not copy a stock example that puts credentials in the worker.
- [Grok enterprise authentication](https://docs.x.ai/build/enterprise) and [headless scripting](https://docs.x.ai/build/cli/headless-scripting): OAuth/device login, credential precedence, API-key denial policy and structured output. Active local Grok auth and policy compatibility remain unverified.

Read date 2026-10-15. Documentation supports the integration routes, not this project's enforcement. No live inference, persona run or secure capability certification occurred. [Exact process record and receipts](https://github.com/mkant18/ai-class-persona-project/blob/main/process/setup-2026-10-15-oauth-chamber-launch.md).
