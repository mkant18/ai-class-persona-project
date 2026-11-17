# Current task — agent infrastructure improvement plan

Date: 2026-11-17, America/New_York.

Objective: evaluate actual infrastructure against the prior investigation and current official interfaces; save a ranked, dependency-ordered plan before runtime changes.

Constraints: preserve nine adopted v0.1 cards, historical cases, sole authorship, fresh stages with explicit authorized handoffs, enforced channels and secure refusal. No inference, discussions, credential changes or secure enablement. Preserve unrelated .reticle/, .skillopt-sleep/, tmp/ and prior architecture artifacts. No subagents dispatched.

Verified: local HEAD 8b5e847a61ce83e617116ac860e91b77ddd89f02. Connector main identical to e86d6f0dec070528715d27ceb66efeb9958afc6b (two documentation commits ahead of local); CLI fetch fails authentication. Remote coordinator guide read. Prior task-state/navigation match normalized remote blobs; prior receipt matches parsed JSON with trailing-whitespace-only difference, preserved. No unsafe local integration.

Current verification: doctor tier0 exits 1; 74 tests, one Docker setup error (Linux engine pipe absent). Scripted broker/recovery and chamber01 software self-test pass. run_unittest builds but does not pass skip environment. No current inference/isolation qualification. Installed help/version: Claude Code 2.1.316, global Codex 0.169.0; project pin 0.162.1.

Findings: Docker worker is a relay; inference executes in trusted host gateway. Broker/replay/barriers are reusable. Stage contracts, per-stage routing and provider-attempt recovery are missing. Native Claude subscription SDK/claude -p use is currently documented as supported; bare mode excludes OAuth and is unsuitable for that route. No adapter currently implements OpenRouter or Claude.

Plan: process/setup-2026-11-17-agent-infrastructure-plan/plan-v0.1.md. First useful slice WP1 is an offline two-stage fixture compiler; WP0 repairs software-only preflight. Then durable attempt ledger, routing, adapters, separate gateway/relay qualification, and implementation-bound admission gates. All proposed, not implemented.

Evidence: same stable-ID process overview, exact archive/manifest, doctor report and observations. Prior task-state preserved as baseline-task-state-v0.1.md. Required filing is in progress; destination-specific final outcomes live in filing-receipt-v0.1.json. Live GitBook unavailable at planning check.

Next action: finish exact Notion read-back and expected-head connector publication to existing main; verify remote files, retry rendered GitBook, then report separate statuses. Future implementation requires a subsequent implementation task; this request was planning only.
