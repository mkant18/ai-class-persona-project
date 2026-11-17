# Current task — agent architecture investigation

Date: 2026-11-17, America/New_York.

Objective: explain the current system and propose independent custom-agent workflows combining OpenRouter with native Codex/Claude subscription routes. Investigation precedes implementation.

Constraints: preserve nine adopted v0.1 composites, historical cases, sole authorship, secure refusal, owner policies and unrelated untracked `.reticle/`, `.skillopt-sleep/`, `tmp/`. No substantive discussion or paid model call authorized by this investigation. No credential copying or global configuration changes.

Verified: local base 8b5e847a61ce83e617116ac860e91b77ddd89f02. Git CLI fetch failed authentication; authenticated GitHub connector compare reports main identical to base. Two read-only coordinator explorers inspected provider/runtime and broker/isolation slices. These collaborators share workspace and are not chamber participants. Current gateway selection supports only codex/pi and is run-wide. Pi uses ChatGPT OAuth. Docker workers relay packets; model inference runs in trusted host gateway. Secure entry points refuse unconditionally.

Current checks: project_doctor coordinator tier0 ran 74 tests with one Docker setup error (engine pipe unavailable). Scripted broker/recovery and chamber01 software self-test passed. This is not current model or isolation evidence. Global Codex 0.169.0 and Claude Code 2.1.316 detected; project Codex pin remains 0.162.1. Rendered GitBook unavailable through web tool (redirects to administration site).

Evidence: investigation record `process/setup-2026-11-17-agent-architecture.md` and linked architecture-v0.1.md. Official OpenAI manual downloaded under ignored `tmp/openai-docs-cache/`; source URLs retained in the report. Notion process parent fetched; GitHub connector is readable despite CLI token failure.

Confirmed steering: Michael selected fresh stages with explicit handoffs. Unresolved: Claude subscription-compatible context/tool isolation needs qualification; OpenRouter adapter and per-stage routing absent. No runtime changes made.

Completed investigation: report and exact archive verified in Notion and published to remote main at b8d6ae153a037ca117aff66cad7a12b7fbadf61a using the authenticated connector. See process/setup-2026-11-17-agent-architecture/filing-receipt-v0.1.json for final publication receipt. Live GitBook rendering unavailable. Local HEAD remains the inspected base because CLI Git authentication is invalid; task documentation matches published content, with this milestone state recorded separately from its frozen earlier snapshot. Preserve these files and integrate remote main safely after native Git authentication is restored; never reset/stash unrelated work. Next engineering action: implement per-stage route/workflow contracts using fresh contexts and explicit handoffs; qualify OpenRouter and native subscription adapters. No runtime implementation/admission claimed.
