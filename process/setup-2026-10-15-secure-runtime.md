# setup-2026-10-15-secure-runtime — Codex/ChatGPT and Pi launch infrastructure

Date: 2026-10-15, America/New_York. Kind: implementation, setup and verification. Frozen record v0.1; filing statuses live in the separate receipt. Repository base: `a868c7e31cc555b50f920f5022a46f73e3be297d`, origin/main. Notion parent: https://app.notion.com/p/3f9550ccf4a7813a8e4dc51ccc582f48.

Michael requested a launchable isolated chamber runtime with native subscription authentication, actual hostile probes and synthetic acceptance. He then limited V1 to Codex/ChatGPT and Pi, requested provider selection at startup and model selection for Pi, deferred Claude/Grok to V2, and completed the dedicated official ChatGPT browser sign-in. Original request, exact steering, implementation-agent dispatches/responses and coordinator action inputs are preserved in the linked archive. Summaries here do not replace exact artifacts.

## Delivered behavior

`python -m scripts.chamber_launch` asks Codex/ChatGPT or Pi for this invocation; Pi then asks gpt-6-sol or gpt-6-luna. Native Codex uses gpt-6-sol. No automatic provider fallback. See [operator instructions](../docs/chamber-operator.md).

Trusted gateways use native OAuth stores. Pi uses direct ModelRuntime without AgentSession discovery or tools; native Codex uses project-local official 0.162.1, a dedicated signed-in home, pinned direct-text model catalog, empty environments and checked disabled capabilities. Containers receive frozen text packets and completions, never credentials. Worker identity and broker operations remain supervisor-selected. Container restrictions and the gateway capability surface are separate boundaries.

Docker Desktop was repaired by quarantining both transient socket-parent directories together before one supported startup. Existing volumes, WSL and shared services were preserved. [Exact recovery record](setup-2026-10-15-secure-runtime/host-recovery.md) includes retained paths and limitations. Desktop4.85.0/Engine29.6.2 now launches restricted Linux workers. The final immutable image is `sha256:725926c22fdd8ff270983e427485e74033dc2ae41f1444ecd15ea249eb06e27d`.

## Current verification

[Machine-readable summary](setup-2026-10-15-secure-runtime/verification-summary.json) binds current source hashes, pinned dependencies and six actual final runs. Codex and Pi each completed 35 generations: main case closed (26), abstention branch closed (6), deadlock remained deadlocked (3). All six stores reopened/replayed; full voting denominator remained three. Final runs needed no format retry. Fixtures use invented participants and prescribed votes, not the nine adopted composites or research findings. Michael did not adjudicate the simulated abstention decision.

Final image passed two OS/filesystem/syscall probe containers and ten hostile IPC-frame containers in isolation-check-005. Actual killed-worker/stale-pipe, synthetic API-key profile and environment-override checks also passed. HTTPS archive probes mapped connection attempts to TEST-NET; seccomp denied connect before HTTP bytes. They demonstrate denied connection capability, not traffic to live archive sites. Gateway challenges returned CHAMBER_NO_TOOLS; denial prose alone is not enforcement evidence. Pi outgoing request shape was checked. Native outgoing Responses tools JSON was not intercepted: its zero-tool evidence derives from pinned catalog/source, effective configuration and observed events.

52 tests passed in tests-004.txt, including actual Docker integration and separately identified mocked software checks. Earlier failed probes, malformed model output, auth failures and test failures remain preserved. Pi initially returned HTTP401; supported SDK minimum-validity refresh advanced its managed OAuth expiry under the native store lock. No credential was copied or printed. Native setup initially exposed old-version capabilities; the dedicated newer CLI/catalog route replaced that attempt. One early exploratory read-only auth symlink was removed and is not a production route. An early stale unit test unexpectedly made one additional bounded native synthetic generation; its exact output was not retained. This is a recording gap, not part of the 70 exact final generations. Early preflight may have created unrelated .reticle state; attribution is unconfirmed and that state is excluded/preserved.

## Remaining limits and decisions

**Secure-case admission remains blocked.** Existing unconditional refusal remains; no receipt flag bypass was added. A successful synthetic text workflow does not certify the native outgoing tool surface or implement admission. Server-side token caps remain unproven; deadlines, call counts and output bounds are enforced separately. Quota exhaustion was not induced. Host/kernel/daemon/provider compromise is outside the stated boundary. Shared-workspace implementation agents Luna and Sol never qualified as isolated drafting personas.

No real first-case question or answer form was supplied. Michael remains sole author; existing nine-composite adoption and historical rounds are preserved. Writer assignments/exposures, real evidence and human factual/legal verification remain prerequisites. Claude and Grok are V2 only; a bounded Claude diagnostic predating that steering is retained as historical evidence, with no V1 adapter.

## Exact archive and filing recovery

[Archive index and manifest](setup-2026-10-15-secure-runtime/archive/index.md) describe byte-exact gzip/base64 parts covering task-owned source, tests, documentation, original requests, prompts, outputs, safe diagnostics and dependency identities. Each file has SHA-256 and size. Decode/reassembly is verified locally; Notion read-back and repository publication are verified separately in the receipt. The archive excludes credentials, installed third-party binaries, unrelated state, raw session logs and its own filing receipts. Installed dependency versions/hashes and image digests identify rather than reproduce those dependencies. Safe collaboration extraction excludes internal reasoning, system/developer messages, raw tool output and unrelated private content.

Frozen record and exact archive are separate from filing metadata to prevent recursive archiving. Notion filing is pending until full exact-part read-back; GitBook repository publication is pending until remote commit/file confirmation; live rendering requires an independent affected-page/navigation check. Recovery actions and URLs belong in `setup-2026-10-15-secure-runtime-receipt.md`.
