# Component interface review, v0.1

**Recommendation:** retain deterministic validation, routing and supervision. Do not add JEV/CDM as a runtime component on this evidence. No CDM meaning/interface was established, and no component inference or paid call was authorized. JEV could be reconsidered only for a separately specified semantic judgment that deterministic logic cannot decide, after a labeled target-domain comparison and explicit cost/reliability budget.

## Findings

`CDM` remains undefined in the checked local project/skill inventory. Any expansion would be a guess.

The current deterministic path already implements the project's structural control plane: offline frozen stage compilation, confined/versioned agent and workflow definitions, actor/stage/operation authorization, packet/handoff provenance and hashes, prompt/route fingerprints and byte bounds, then durable supervisor states and budgets. Current supervisor execution is explicitly fake-only; provider candidates are not qualified. These properties are direct code invariants. A semantic model judgment cannot replace hash checking, authorization, replay/idempotency, or budget accounting.

JEV is TypeSafe's System One model for bounded typed judgments (Choice, Score, Noul, Box), available through SDKs or `POST /v1/systemone`. It may help where a workflow needs semantic interpretation or selection among defined candidates. It does not generate agent content, code, or explanations, and typed/probability output is not a correctness guarantee. Adding it to stage/actor/route selection would make control decisions model-dependent without evidence that semantic ambiguity exists or improves outcomes.

OpenRouter's official Chat Completions API exposes model and provider routing preferences. The local adapter already has a narrow explicit-upstream route shape, but its factory refuses all live adapters pending qualification. Keep that explicit deterministic route contract. Provider selection does not decide which stage/actor is authorized.

Codex CLI 0.169.0 exposes `codex app-server`; local help calls it experimental and supports stdio, Unix socket and WebSocket transports. That is a native client/protocol candidate, not a semantic component. Local Codex adapter requires an injected gateway and validates returned route properties. A client protocol integration would need a separately verified versioned method lifecycle, result limits, cancellation/recovery and isolation; CLI help alone does not establish those properties.

Claude Code CLI 2.1.316 exposes `--print`, JSON/stream-JSON input/output, custom-agent definitions and a subscription setup-token command. The official legal documentation distinguishes subscription OAuth for ordinary use of Anthropic's unmodified native app from developer application access, for which API-key authentication is indicated. Do not extract or intermediate subscription tokens, or operate a subscription as a multi-user application backend. The local Claude adapter explicitly leaves effective auth unobserved and depends on an injected process runner. It remains unqualified. A candidate must be constrained to owner-controlled use of the unmodified CLI and checked against current terms.

## Baseline comparison

| Dimension | Deterministic baseline | Candidate component | Evidence and decision |
|---|---|---|---|
| Structural correctness | Verifies fixed schema, identities, hashes, limits, and handoff authorization before dispatch. | JEV returns one of defined judgments with probability/confidence fields. | JEV cannot guarantee truth or replace deterministic invariants. Retain baseline. |
| Semantic routing | Uses declared route and stage operation as data; local dispatcher currently allows fake only. | OpenRouter can route a completion to a preferred provider; JEV can classify/score/select among explicit options. | Useful only if a concrete ambiguity exists. No such labeled cases/evaluation were supplied. Retain baseline. |
| Reliability | Code checks are repeatable and local; execution is currently fake-only. | Network inference adds service/model/provider variability. | No candidate reliability measurements or target labels. No basis to claim improvement. |
| Cost | Offline compile/validation makes no inference request; supervisor default cost reservation is 0 micro-USD. | TypeSafe skill warns API calls incur charges; Claude subscription and OpenRouter availability/cost depend on account/model/provider. | No provider request was made and no exact per-case price/reliability measure is available here. The baseline has zero inference cost for its control-plane work. |
| Subscription compatibility | Not applicable to pure local checks. | Claude's unmodified CLI has a subscription path, but policy constrains OAuth use; API/SDK product access should use API-key billing. | No auth/account checks performed. Do not route or proxy subscription credentials. |

## Interfaces and limits

- **TypeSafe/JEV:** `POST /v1/systemone` or SDKs. Narrow question types and application-defined criteria; code composes output. API requires network and provider credentials and incurs charges. No call made. Docs do not establish project-specific error rates or costs.
- **OpenRouter:** `POST https://openrouter.ai/api/v1/chat/completions`; request includes `model`, `messages`, optional provider routing preferences. Local candidate pins upstream and disables fallback, but live factory is disabled. No key accessed or request made.
- **Codex:** local `codex app-server` experimental interface; `--listen` supports stdio (default), Unix socket and WebSocket. Version observed only; no server lifecycle/auth interaction. Native adapter needs injected gateway; candidate remains unqualified.
- **Claude:** installed `claude -p` supports `text`/`stream-json` input and `text`/`json`/`stream-json` output; `--agents` accepts JSON or a file; `setup-token` requires a subscription. Installed version/help only. Official terms constrain subscription OAuth; no authentication status or route effectiveness inferred.
- **CDM:** unresolved. No API/interface reported.

## Evidence limits

No inference, paid request, auth check, or tests were run. No target-labeled cases, empirical cost/latency/reliability data, or account entitlement evidence was supplied. Official docs establish interface shape and their stated policy, not success on this project's workflow. The report does not qualify isolation, subscription entitlement, or live provider behavior. The evidence snapshot records exact local command snippets, inspected files, and source URLs: `process/setup-2026-11-17-persona-agent-loops/discovery/component-interface-evidence-v0.1.md`.

## Methods and filing handoff

Read the required global harness guide and named frozen brief. Used the installed alternate `rg.exe` after the WinGet shim failed. Read `typesafe-ai` and `jev` skills; browsed the official TypeSafe, OpenRouter, OpenAI Codex and Anthropic docs listed in the evidence snapshot. Inspected local compiler, supervisor, adapters and stage preparation code. `CDM` expansion was not guessed. No runtime/provider code changed; no tests or inference were run.

Artifacts to file verbatim under the existing stable process record:

- `process/setup-2026-11-17-persona-agent-loops/component-interface-review-v0.1.md`
- `process/setup-2026-11-17-persona-agent-loops/discovery/component-interface-evidence-v0.1.md`

This worker did not access Notion or GitBook and did not publish. Coordinator filing and read-back remain pending; live GitBook rendering is a separate check.
