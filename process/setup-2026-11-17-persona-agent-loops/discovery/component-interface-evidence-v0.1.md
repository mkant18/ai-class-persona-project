# Component interface evidence, v0.1

Task: independent engineering discovery for `scout-brief-v0.1.txt`.
Scope: `M:/Coding_Projects/ai_ap_outcomes/.worktrees/persona-agent-loops`. Read only; no runtime/provider edits, no credentials, no auth checks, no inference, no paid requests. Date: 2026-11-17.

## Tool and local inventory

The WinGet `rg.exe` shim at `C:/Users/micha/AppData/Local/Microsoft/WinGet/Links/rg.exe` failed to start because its path crossed an untrusted mount point. The usable installed copy was `C:/Users/micha/.vscode-server/extensions/openai.chatgpt-26.1111.21308-win32-x64/bin/windows-x86_64/rg.exe`.

Read the installed TypeSafe AI skill (`C:/Users/micha/.agents/skills/typesafe-ai/SKILL.md`) and Jev skill (`C:/Users/micha/.codex/skills/jev/SKILL.md`). TypeSafe describes Jev as a System One decision model, with typed judgments, code-owned workflow, a target-domain validation requirement, and paid API calls. Jev skill was read for local workflow/API cautions; no Jev CLI/API was run.

A case-insensitive `CDM|JEV` search across the project `runtime`, `scripts`, `docs`, `process/setup-2026-11-17-persona-agent-loops` and installed skill Markdown found no documented expansion of `CDM`. Do not expand the acronym by inference; this is limited to the searched inventory.

## Exact local CLI evidence

Commands were limited to `--version` and `--help`:

```text
PS> claude --version
2.1.316 (Claude Code)

PS> codex --version
codex-cli 0.169.0

PS> codex app-server --help
[experimental] Run the app server or related tooling
Usage: codex app-server [OPTIONS] [COMMAND]
--listen <URL>
Transport endpoint URL. Supported values: `stdio://` (default), `unix://`, `unix://PATH`, `ws://IP:PORT`, `off`
```

Selected exact `claude --help` option text:

```text
--agents <json-or-file>  JSON object defining custom agents, or with --print the path to a file that holds one
--input-format <format>  Input format (only works with --print): "text" (default), or "stream-json"
--output-format <format>  Output format (only works with --print): "text" (default), "json" (single result), or "stream-json"
-p, --print  Print response and exit (useful for pipes)
setup-token  Set up a long-lived authentication token (requires Claude subscription)
```

No `auth`, `doctor`, login, or inference command was used. The CLI evidence establishes installed surface/version only; it does not establish an authenticated/effective account or route.

## Exact project interfaces inspected

- `scripts/agent_contract.py`: offline compiler; reads definitions inside the confined artifact root; rejects duplicate JSON keys/nonfinite JSON; validates versioned agent/workflow identities, actor/stage authorization, operation schema, packet and handoff provenance/hashes, canonical route and input limits; snapshots/fingerprints definitions, route, inputs and prompt. Preparation calls no adapter/transport.
- `scripts/agent_supervisor.py`: durable state transitions/journal, attempt and budget reservations; default budget specifies 10 generations, 100000 output tokens and 0 microusd. Current dispatch validation accepts only fake `test-double` routes. The supervisor has explicit no-retry-on-unknown handling in its state model and persists transitions.
- `scripts/provider_adapters.py`: OpenRouter candidate uses `https://openrouter.ai/api/v1/chat/completions`, explicit upstream, `provider.only/order`, fallbacks disabled, tools disabled, and response route/usage checks. Current `create_adapter` returns only a fake adapter; live routes fail closed pending qualification. Codex candidate requires an injected gateway and validates its receipt. Claude candidate requires an injected runner; its CLI transcript carries `auth_effective: unobserved`, and CLI flags do not establish effective isolation.
- `scripts/prepare_agent_stage.py`: states preparation is immutable/offline and gives the frozen route-limit contract.

These are code-reading observations, not a test run or end-to-end verification. No tests were added or run.

## Authoritative documentation checked

- TypeSafe documentation index: <https://docs.typesafe.ai/llms.txt>
- TypeSafe System One: <https://docs.typesafe.ai/concepts/system-one>
- TypeSafe primitive questions: <https://docs.typesafe.ai/primitives>
- TypeSafe API: <https://docs.typesafe.ai/api>
- OpenRouter chat completion API: <https://openrouter.ai/docs/api/api-reference/chat/create-a-chat-completion>
- Codex app-server README/protocol: <https://github.com/openai/codex/blob/main/codex-rs/app-server/README.md>
- Claude Code getting started/authentication: <https://code.claude.com/docs/en/getting-started>
- Claude Code legal/compliance and subscription authentication limits: <https://code.claude.com/docs/en/legal-and-compliance>

Exact TypeSafe documentation statements relevant to fit:

```text
System One models do not write replies, produce code, or generate explanations of their reasoning.
Call a System One model through one of our client SDKs or POST /v1/systemone in the HTTP API.
Choice fits when the answer is one of a known set of options.
A Choice always picks one, even when nothing fits; pair a companion Noul if inputs may match none.
System One models are trained for calibrated decisions ... calibration ... does not guarantee that an individual answer is correct.
```

Official OpenRouter reference describes a `provider` request field as allowing routing preference when multiple model providers are available. The current adapter's fixed `only/order` and no-fallback routing matches a bounded provider-selection use, not stage authorization, durable supervision, or agent orchestration.

Official Codex app-server docs are a moving upstream reference; local CLI labels the interface experimental. Do not assume schema/version stability across upgrades.

Claude Code docs identify Pro/Max/Ultra/Team/Enterprise subscriptions as eligible; legal/compliance says OAuth supports ordinary use of the unmodified native Anthropic app and developers building products that interact with Claude (including Agent SDK use) should use API key authentication. Subscription credentials/tokens must not be extracted, proxied, or intermediated for other users. The installed CLI has a first-party `-p` structured/streaming interface and subscription `setup-token` flow, but this discovery did not authenticate or assess account-specific compatibility. Any runtime use must remain within Anthropic terms and use the unmodified CLI under the account owner's control; do not turn subscription OAuth into an application backend.
