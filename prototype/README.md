# Synthetic chamber viewer v0.1

Local prototype of workplan slices 0–3. **SYN-CHAMBER-09-v1 is fictional.** Implementation is not Michael's design adoption, research conclusion, real chamber case, model extractor, or secure-run approval.

From PowerShell:

```powershell
Set-Location M:\Coding_Projects\ai_ap_outcomes
python prototype/server.py --open
```

Open http://127.0.0.1:8765 in a browser. Python 3.10+; no application packages or build step. Keep the process running while reading. Stop with Ctrl+C. Default durable state: `prototype/.state/` (ignored by Git). Choose a separate `--data-dir PATH` for a fresh case; never remove existing state to recover a failed save. Optional `--port 8766` supports another isolated instance.

On Windows, double-click [Open-Chamber-Prototype.cmd](../Open-Chamber-Prototype.cmd). It selects a free loopback port and opens your default browser; keep its server window open. This fictional interactive prototype is separate from [the archived-run reader](../docs/chamber-run-library.md). Neither launches live AI deliberations.

Trigger **each synthetic phase** explicitly in order. Each receipt persists completion and automatically prepared authorized records. Closing the browser does not cancel preparation. Ballot completion remains sealed until the separate synthetic release action. Review steps never advance phases. Inspect J5's earlier/later pair and missing cost study, then release A5/B4 to compare separate reasons. Board, ledger, matrix and exact reader consume the same projection; no manual pinning, linking or arrangement.

Select an alternative attempt for deadlock, missing contribution, anchor mismatch, interpretation unavailability or failed save. Attempts retain separate history. Same phase/request retries reuse the receipt; corrections append acknowledged events; stale writes return 409 and failed writes preserve the draft. Exact records and previous annotations remain immutable. Review confirmation does not verify a legal/factual claim or adopt an AI recommendation.

The server owns fixture text and prepares policy-scoped projections before delivery. Client assets contain no raw export. Audience selection is **simulated policy, not authentication**: anyone with local access can choose Michael. Only use fictional data. Server binds `127.0.0.1`, checks Host and mutation Origin, allowlists static files, escapes source text through text nodes, and disables response caching. Do not deploy or connect real private records. No broker, model, justice or clerk is invoked.

Run data/API checks:

```powershell
python -m unittest discover -s tests -p test_chamber_viewer.py -v
python -m unittest discover -s tests -v
```

Browser journey checks use the already installed pinned Playwright runtime; see `browser-checks.cjs` for its invocation. No package installation is required. Automated keyboard events do not prove native Tab order, focus traps, screen reader behavior, mobile virtual keyboard or physical phone usability. Michael's comprehension/design-adoption checks require his own session.

Optional pinned local Reticle instrumentation:

```powershell
python prototype/server.py --reticle
```

This serves the installed Reticle 3.6 browser SDK from its fixed machine path only when enabled. Existing daemon configuration retains `RETICLE_STATE_DIR=C:\Users\micha\.codex\tools\reel10\reticle-state` and `RETICLE_TELEMETRY=0`. No global config, agent approval or package changes. Reticle `init` does not support this package-free server. Manual opt-in wiring was attempted, but daemon pairing rejected it and leased verification reported a CSP restriction even with the bridge explicitly allowed. **No Reticle verdict was obtained.** Default launch does not enable this experimental instrumentation. Pinned Playwright supplies current browser verification. Resolving Reticle pairing remains separate from app launch.

Contract: [CONTRACT.md](CONTRACT.md). Source originals remain generated server-side. No unrestricted snapshot export or production release/download policy is supplied.
