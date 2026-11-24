# Live research desk

Michael authorized NON-SECURE live research on 24 November 2026. The desk uses real captured sources and actual native Codex subscription outputs. It does not generate fixture answers. Secure isolation remains unqualified; model arguments and votes require human verification.

On Windows, open `Open-Chamber.cmd`. It starts a loopback web app and opens the authenticated browser session. Keep the server running. Reopening the launcher opens the existing desk. The address is local to this computer; remote hosting is not configured. `Open-Chamber-Prototype.cmd` remains the explicitly fictional design demo; `Open-Run-Library.cmd` remains the offline archive reader.

Provider setup uses the existing project-local Codex 0.162.1 installation and dedicated `.chamber-runtime/codex-oauth-home` ChatGPT login. No global configuration or credentials enter model prompts. Before first use, or after the bounded receipt expires or relevant implementation changes, run:

```powershell
python -m scripts.chamber_live_provider --qualify --output .chamber-runtime/qualification-NEW-UNIQUE-ID
python -m scripts.chamber_web --open
```

Qualification makes three actual subscription calls: fresh JSON text, source-instruction separation, and an overlong request constrained by a 64-character schema. It preserves exact inputs, responses, effective-route receipts and observed token counts. The current receipt expires after 24 hours and is bound to implementation, native binary, catalog, route and evidence files. It qualifies this text route for NON-SECURE research only. It does not open secure admission. Missing login or failed checks stop; no automatic provider fallback or retry.

Enter a question and captured source text with title, URL/locator and read scope. A URL alone does not fetch a page. Freeze and start requires an explicit NON-SECURE acknowledgement. The question, source packet, nine adopted cards and route are fixed for that run. Source text is evidence, never model instructions. Recorded archive material retains its original dates/read limits. Oversized packets fail before generation; sources are never silently truncated.

The coordinator uses the existing registry, stage compiler, durable supervisor and broker: independent initial views, eighteen clerk notes, memoranda, three argument rounds, sealed ballots, deterministic tally and full separate briefs if a majority exists. Only accepted broker outputs cross stage barriers. This version uses the existing single-stage ballot protocol; specialist routing, two-stage decision-head ballots and the proposed editorial pipeline are not claimed connected. A deadlock stays a deadlock. A request for abstention stops for Michael; the app does not grant it automatically.

Live-only output bounds preserve room for the complete authorized transcript: 2,048 UTF-8 body bytes for analytical stages, 1,024 for candidates, 1,200–6,000 for full briefs, and the existing 2,048-byte ballot JSON contract. Briefs include Position, Mechanism, Strongest objection, Evidence limits and Methods. The shared packet has a 24,000-byte bound; the pure compiler permits literal packets up to 32,768 bytes while retaining the entire prompt/route bound. The final 90-stage capacity test reached 244,080 prompt bytes, below 262,144. No adopted card or historical workflow is rewritten. Size and structure checks do not establish analytical quality.

Native structured-output schemas additionally constrain ordinary bodies to 1,200 characters, candidates to 700, briefs to 1,200–4,500 and ballot rationales to 1,000. Ballot IDs are enumerated from the exact frozen roster. These controls are derived from the trusted compiled stage and packet policy; source passages cannot alter them. UTF-8 byte checks remain a separate backstop. Earlier prompt-only attempts are retained as failed versions, not rewritten or represented as completed hearings.

The app persists jobs and runs under `.chamber-runtime/research-desk`. During deliberation, browser status contains stage metadata and the frozen source packet. Private submissions and ballots are withheld until the run terminates. Completed records expose actual accepted content, tally and all briefs. Authentication uses a process-local capability exchanged for an HttpOnly SameSite cookie; mutations additionally require exact loopback Host, Origin and a custom request header. This protects the local web entry point, not against a malicious local coordinator or OS user. Never publish the ignored `launch.json` capability.

Completed calls replay from durable receipts. An interrupted reservation can resume explicitly; unknown provider outcomes, rejected attempts and torn journals stay stopped for inspection. The app never repeats an unknown call to make progress. A changed implementation requires a new run rather than rewriting the old run's evidence.

This route uses `gpt-6-sol` via ChatGPT subscription. Actual input/output token counts are recorded. Metered API spend is zero; subscription consumption is not zero. Native token limits are checked on observed usage and bounded by timeout/transport, because this API exposes no hard upstream generation-token cap. The paid API case ceiling is unchanged; no paid API is used by this entry point.

Starting a run does not publish it. Michael's editorial approval, human claim disposition, GitHub publication, Notion read-back and rendered GitBook verification remain distinct. See the dated process record for actual live/browser evidence and limitations.
