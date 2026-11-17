# Luna operator verification v0.2

Date: 2026-11-17, America/New_York. Operator run against the new frozen source export only.

## Scope

Read `.chamber-runtime/offline-agent-export-20261117-v02/AGENTS.md`, its current `docs/agent-infrastructure.md`, and `process/setup-2026-11-17-agent-infrastructure-build/clean-export-manifest-v0.2.json`. The export is a source snapshot, not an authenticated Git clone. No source edits, installs, auth/login, credential reads or changes, provider generation, external filing, or secure enablement. Generated runtime output and command captures are inside the new export only. Root owns Notion/GitBook filing and verification.

## Required code gate

**PASS.** Ran the full tier-0 doctor and the real fake-only stage CLI. All required tier-0 checks pass. The test suite ran 142 tests, `OK (skipped=4)`. Stage A1/B1/A2 all reached `broker-applied`; canary checks passed, the explicit B1 handoff was admitted into A2, and the fake routes remained distinct. `secure-start` returned the expected refusal. This is software and fixture evidence only; it does not qualify native clients, auth, providers, Docker isolation, or secure execution.

## Nonblocking environment outcomes

Tier-0 `overall=pass`, exit `0`. Optional `git` check failed because the export cannot authenticate a Git fetch; it reported `main`, 41 dirty files, and unavailable prompt/username. Optional `operator_paths` reports the native Codex binary absent. Optional Docker check reports engine unavailable. The tier-0 contract marks these checks nonrequired; Docker integration and authentication checks are skipped at this tier. Secure admission remains blocked. These do not fail the required code gate and do not establish a clean authenticated clone or host qualification.

## Commands and exact output captures

All commands ran from `M:/Coding_Projects/ai_ap_outcomes/.chamber-runtime/offline-agent-export-20261117-v02`. Stdout, stderr and exit code are retained separately. Empty stderr files are zero bytes.

1. `python -m scripts.project_doctor --profile coordinator --json --tier 0`
   - Exit `0`; stderr empty. Exact stdout: `.chamber-runtime/luna-tier0-capture-20261117-v02/stdout.txt`; stderr and exit code in adjacent `stderr.txt` and `exit-code.txt`.
   - Parsed result: `overall=pass`, `git_head=8b5e847a61ce83e617116ac860e91b77ddd89f02`; required `python`, `python_imports`, `repository_docs`, `artifact_schemas`, `unittest`, `chamber_verify`, and `chamber01_self_test` all pass. Tests: 142, OK, 4 skipped. Optional Git, Codex path, and Docker findings are recorded above and in the exact JSON stdout.

2. `python -m scripts.prepare_agent_stage --request tests/fixtures/agent-contract/request-a1.json --artifact-root . --output .chamber-runtime/luna-a1-20261117-v02`
   - Exit `0`, stderr empty. Exact stdout: `{"authorization_sha256": "2e9498c6738c0f6ff5cb87fddc2c775555c40871f684184366db61c7ed32ad30", "dispatch_id": "2e9498c6738c0f6ff5cb87fddc2c775555c40871f684184366db61c7ed32ad30", "ok": true}`.

3. `python -m scripts.agent_supervisor --artifact-root . --output .chamber-runtime/luna-supervisor-20261117-v02`
   - Exit `0`, stderr empty. Exact stdout: `{"accepted": {"A1": "M:\\Coding_Projects\\ai_ap_outcomes\\.chamber-runtime\\offline-agent-export-20261117-v02\\.chamber-runtime\\luna-supervisor-20261117-v02\\supervisor\\accepted-beaa3028f0f35badcbb2827fa2d310bb.json", "A2": "M:\\Coding_Projects\\ai_ap_outcomes\\.chamber-runtime\\offline-agent-export-20261117-v02\\.chamber-runtime\\luna-supervisor-20261117-v02\\supervisor\\accepted-abcb0dec9ce7858ae08dc95b109aee6f.json", "B1": "M:\\Coding_Projects\\ai_ap_outcomes\\.chamber-runtime\\offline-agent-export-20261117-v02\\.chamber-runtime\\luna-supervisor-20261117-v02\\supervisor\\accepted-951ea8c99fdc75c755f55238f2db6fc1.json"}, "canary_checks": {"A2_excludes_A1": true, "A2_includes_B1_handoff": true, "B1_excludes_A1": true}, "handoff_provenance": {"B1_output_sha256": "7c4beb2b0ccd6af9264aa3a235f3d57d3306207b5c64660ac3dd2b47d1d3132e", "broker_acceptance": "exact durable lookup matched", "handoff_text_sha256": "72bffacf22bb5e3bb75dd3102b8b6f9636d0d31d20c131b780f049cd812421a4"}, "route_ids": {"A1": "fake-synthetic", "A2": "fake-synthetic", "B1": "fake-clerk"}, "stages": {"A1": "broker-applied", "A2": "broker-applied", "B1": "broker-applied"}}`.
   - Inspected A1/B1/A2 prompts, dispatches, and accepted artifacts. A1 prompt includes `CANARY_PACKET_A1_ONLY`; B1 includes `CANARY_PACKET_B1_ONLY`; A2 contains `CANARY_PACKET_A2_ONLY` and the accepted `SYNTHETIC[fake-clerk]` B1 handoff. A2 excludes A1; B1 excludes A1. A1/A2 use `fake-synthetic`; B1 uses `fake-clerk`. All dispatches are fresh-context fixtures. Handoff acceptance binds the source output hash and exact broker-applied source record; code lookup also binds source stage hash from the frozen workflow snapshot and sender agent definition hash. `Supervisor.execute` runs the Forum post-policy preflight on an inert Forum copy before adapter construction, and broker application enforces policy again. Accepted outputs are deterministic synthetic strings, not inference.

4. `python -m scripts.chamber_launch secure-start`
   - Exit `1`, stderr empty. Exact stdout: `{"status": "blocked", "error": "RuntimeError", "reason": "Secure admission blocked: isolated end-to-end and gateway evidence not yet admitted; real task and writer/exposure prerequisites deferred"}`. This is the expected fail-closed result.

The required commands were rerun with fresh output directories to persist exact streams and exit codes in `.chamber-runtime/luna-command-captures-20261117-v02/` (`prepare.*`, `supervisor.*`, `secure-start.*`). The doctor capture is in `.chamber-runtime/luna-tier0-capture-20261117-v02/`. Initial fixture outputs are in `luna-a1-20261117-v02` and `luna-supervisor-20261117-v02`; second fresh fixture outputs used for command capture are in `luna-a1-capture-20261117-v02` and `luna-supervisor-capture-20261117-v02`.

## Methods and limits

Read only this export's governing instructions and current infrastructure guide, then ran the tier-0 doctor, fresh A1 stage preparation, fake-only three-stage supervisor CLI, and expected secure-start refusal. Inspected exact prompts, dispatches and acceptance files for canary exclusivity, explicit handoff content, actor/stage/context binding, and distinct fake route IDs. Tier 0 exercises software orchestration/self-tests and skips provider auth and Docker integration. No provider inference occurred. Results do not establish OS isolation, current native client/auth policy, account entitlement, upstream/privacy controls, live GitBook rendering, or Notion filing. Archive this exact prompt and output through the coordinator's dual filing handoff; sync states remain coordinator-owned.
