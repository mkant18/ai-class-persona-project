# verification-2026-10-15-chatgpt-launch — launch acceptance

Date: 2026-10-15, America/New_York. Kind: verification. Frozen v0.1. Base: 5228a9ff27a2d3915785a272af9c4f8e363802e7. Request: “Ok, please run a launch test”. Scope: local Codex/ChatGPT chamber launcher, confirmed in preceding work. Notion parent: https://app.notion.com/p/3f9550ccf4a7813a8e4dc51ccc582f48. Filing statuses are tracked in a separate receipt.

## Purpose and scope

Test current launcher beyond credential metadata: startup selection, fresh worker build, actual hostile containment probes, complete synthetic model workflow, abstention and deadlock branches, reopen/replay, and closed secure gate. Coordinator fetched origin/main and safely checked fast-forward status before work and again before dispatch/publication. Repository-backed workflow/operator and GitBook metadata used; live operator page remained inaccessible through the web tool. No source implementation changed; prior test-suite receipts are inherited, not rerun here.

## Process and changes

Startup selected option 1 through normal stdin prompt and confirmed dedicated ChatGPT sign-in. Fresh build returned immutable worker image sha256:bc8ed4eb684de1eafa9b16a06b5f72a4fba078923b074f3e8764754f13431da5. Synthetic launcher ran actual current containment checks before model stages; all passed. Fresh native Codex 0.162.1 calls used gpt-6-sol / ChatGPT OAuth. Exact stage packets and completions were created by the launcher before/after each request. No shared-workspace persona agents were used.

## Decisions and status

PASS: 35 actual generations, zero format retries, no provider fallback. Main case closed after 26 calls, x won 2–1, fixture-a authored winning brief, with concurrence/dissent. Abstention branch closed after 6 calls with full denominator 3. Deadlock branch remained deadlocked after 3 calls with full denominator 3. All three reopened/replayed successfully within launcher and through separate recover invocations. Worker-image docker ps check returned no remaining containers. Shared Docker left running. secure-start returned blocked JSON and exit 1 as expected; synthetic command exited 0.

No real question, adopted persona run, manuscript finding, writer/exposure decision or new adoption. Michael remains sole author. Fixture votes and simulated abstention approval are infrastructure instructions, not Michael's substantive decisions.

## Verification and limitations

[Read-only assertions](verification-2026-10-15-chatgpt-launch/verify.py) validated current source hashes against all three results, immutable image identity, branch states, full denominators, 35 completed ChatGPT receipts, fresh-thread receipts and absent second attempts. [Machine result](verification-2026-10-15-chatgpt-launch/verification.json). [Main result](verification-2026-10-15-chatgpt-launch/synthetic-001/result.json). All prompt/output/store/probe artifacts retained.

Native outbound Responses tool JSON and server-side token caps remain unverified. Gateway's zero-tool receipt is catalog/source/config/event-derived; worker containment is separately tested. Secure real-case admission remains blocked. Invented fixture reasoning is not legal research. Power loss, hostile host/provider and quota exhaustion were not tested. Console capture displayed a replacement character for one typographic character; UTF-8 stage files are authoritative exact outputs. One read-only inspection used a nonexistent completion path before locating the correct attempt-01 directory; no run data was altered. Unrelated .reticle/, .skillopt-sleep/ and newly observed tmp/ were preserved and excluded.

## Exact source and artifacts

[Archive manifest](verification-2026-10-15-chatgpt-launch/archive/manifest.json) inventories byte lengths/SHA-256. Gzip/base64 parts in archive/ contain exact file bytes, including this frozen record, command record, assertions and every run artifact. Decode concatenated parts, decompress gzip, read tar members without extracting paths, and verify SHA-256. Archive excludes itself and filing receipts. No credentials/auth stores or unrelated private data included. Current implementation identity is retained in result.json and resolves to versioned source at the base commit.

## Filing recovery

Notion exact-part read-back, GitBook repository publication and rendered verification are independent. Receipt: verification-2026-10-15-chatgpt-launch-receipt.md. A successful launch does not imply live GitBook synchronization.
