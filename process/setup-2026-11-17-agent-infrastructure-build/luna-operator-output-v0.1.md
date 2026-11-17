# Luna operator verification v0.1

Date: 2026-11-17, America/New_York. Fresh operator task based only on the frozen export and its instructions.

## Scope and handling

Read `M:/Coding_Projects/ai_ap_outcomes/.chamber-runtime/offline-agent-export-20261117/AGENTS.md` and `docs/agent-infrastructure.md`. This was a source-export engineering verification, not a Git clone or authenticated clean-checkout verification. No implementation/source edits, installs, auth/login, credential reads or changes, provider generation, external filing, or secure enablement were performed. The only generated runtime artifacts are under the export's newly created `.chamber-runtime/luna-*20261117` directories. `rg` could not start in this environment (`ResourceUnavailable`: no application associated with the configured `rg.exe` path); fallback PowerShell searches were used.

## Commands and evidence

All commands below ran with working directory `M:/Coding_Projects/ai_ap_outcomes/.chamber-runtime/offline-agent-export-20261117`. Empty stderr is stated as `(empty)`.

1. `python -m scripts.project_doctor --profile coordinator --json --tier 0`
   - Exit: `1`. Stderr: `(empty)`.
   - Exact stdout saved at `.chamber-runtime/luna-tier0-capture-20261117/stdout.txt`; exact stderr and exit code saved beside it as `stderr.txt` and `exit-code.txt`.
   - Result: `overall=fail`; `git_head=8b5e847a61ce83e617116ac860e91b77ddd89f02`. Git discovery/fetch reports branch `main`, 40 dirty files, fetch failed because Git could not prompt for GitHub credentials (`/dev/tty` unavailable; could not read Username). This export is not an authenticated clean clone. Required checks: Python/imports pass (3.14.0), repository docs and schemas pass, chamber protocol/recovery self-test passes, chamber01 software self-test passes; unittest fails one test because the pinned native Codex binary is unavailable (`test_explicit_choice_never_prompts_or_falls_back`, `GatewayError: pinned native Codex binary unavailable`; 138 tests, 1 error, 4 skipped). Optional operator paths report missing Codex native binary; Docker engine unavailable. Secure admission remains blocked. Tier 0 skipped Docker integration and authentication qualification.

2. `python -m scripts.prepare_agent_stage --request tests/fixtures/agent-contract/request-a1.json --artifact-root . --output .chamber-runtime/luna-a1-20261117`
   - Exit: `0`. Stderr: `(empty)`.
   - Exact stdout: `{"authorization_sha256": "2e9498c6738c0f6ff5cb87fddc2c775555c40871f684184366db61c7ed32ad30", "dispatch_id": "2e9498c6738c0f6ff5cb87fddc2c775555c40871f684184366db61c7ed32ad30", "ok": true}`
   - Generated exact prompt and dispatch. Prompt contains only `CANARY_PACKET_A1_ONLY` and the synthetic card/assignment/output contract.

3. `python -m scripts.agent_supervisor --artifact-root . --output .chamber-runtime/luna-supervisor-20261117`
   - Exit: `0`. Stderr: `(empty)`.
   - Exact stdout: `{"accepted": {"A1": "M:\\Coding_Projects\\ai_ap_outcomes\\.chamber-runtime\\offline-agent-export-20261117\\.chamber-runtime\\luna-supervisor-20261117\\supervisor\\accepted-daca3dce4a7b4caeab95b103ffbff236.json", "A2": "M:\\Coding_Projects\\ai_ap_outcomes\\.chamber-runtime\\offline-agent-export-20261117\\.chamber-runtime\\luna-supervisor-20261117\\supervisor\\accepted-8834e209d28ea660fc0d6e715d07c27f.json", "B1": "M:\\Coding_Projects\\ai_ap_outcomes\\.chamber-runtime\\offline-agent-export-20261117\\.chamber-runtime\\luna-supervisor-20261117\\supervisor\\accepted-9be9c343aff8583c97bdde2f535aac0a.json"}, "canary_checks": {"A2_excludes_A1": true, "A2_includes_B1_handoff": true, "B1_excludes_A1": true}, "handoff_provenance": {"B1_output_sha256": "7c4beb2b0ccd6af9264aa3a235f3d57d3306207b5c64660ac3dd2b47d1d3132e", "broker_acceptance": "exact durable lookup matched", "handoff_text_sha256": "72bffacf22bb5e3bb75dd3102b8b6f9636d0d31d20c131b780f049cd812421a4"}, "route_ids": {"A1": "fake-synthetic", "A2": "fake-synthetic", "B1": "fake-clerk"}, "stages": {"A1": "broker-applied", "A2": "broker-applied", "B1": "broker-applied"}}`
   - Inspected the full A1/B1/A2 prompt and dispatch files plus all three acceptances. A1 contained only its A1 packet canary; B1 contained only its B1 packet canary; A2 contained its A2 canary and the explicit B1 handoff. A2 excluded A1; B1 excluded A1. B1 used route `fake-clerk`, while A1/A2 used `fake-synthetic`. All stages used fake adapters and completed `broker-applied`; output strings were synthetic fixtures. This verifies fixture routing/handoff mechanics only.

4. `python -m scripts.agent_qualification inspect --root . --output .chamber-runtime/luna-qualification-20261117`
   - Exit: `0`. Stderr: `(empty)`.
   - Exact stdout returned JSON saved in `.chamber-runtime/luna-qualification-20261117/qualification.json`; implementation fingerprint `7eba7f281b850b1605cefa727b5dd789bb224a4a881d8d3c6a350d66d6475186`, all relay/inference-gateway/provider controls `unobserved`, and `secure_admission=blocked`. Blockers explicitly include no admitted current boundary probe suite and missing dependency/image/execution-policy identifiers.

5. `python -m scripts.chamber_launch secure-start`
   - Exit: `1`. Stderr: `(empty)`.
   - Exact stdout: `{"status": "blocked", "error": "RuntimeError", "reason": "Secure admission blocked: isolated end-to-end and gateway evidence not yet admitted; real task and writer/exposure prerequisites deferred"}`
   - Expected refusal observed; secure gate unchanged.

## Outcome

**ISSUES** for tier-0 doctor due to source-export Git discovery/fetch limitations, an unavailable native Codex binary causing one unit-test error, and unavailable Docker. **PASS** for synthetic A1/B1/A2 preparation/supervisor fixture and canary/handoff/route checks. **PASS** for qualification inspection and expected secure-start refusal. These results do not establish a clean authenticated clone, current native clients/authentication, Docker qualification, provider/upstream/privacy qualification, OS isolation, or secure execution. They also do not verify rendered GitBook or Notion filing.

## Methods

Read only the frozen exported `AGENTS.md` and `docs/agent-infrastructure.md`, plus command implementation/usage regions needed to select the offline fixture commands. Ran the real tier-0 doctor, A1 preparation, fake-only three-stage supervisor fixture, qualification `inspect`, and `secure-start` expected refusal. Inspected generated prompt, dispatch, and acceptance artifacts for exact packet canaries, handoff provenance, actor/stage binding and distinct fake route IDs. No provider inference occurred. The doctor's orchestration checks and test suite are scoped as reported in its JSON and do not upgrade export, host, native client, Docker, provider or isolation qualification. Preserve this exact output and prompt in the coordinator's Notion/GitBook filing; filing remains coordinator-owned.
