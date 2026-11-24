# Chamber run library

Michael authorized implementation steps 1–6 on 18 November 2026. The [v0.1 design](chamber-run-library-design-v0.1.md) and its mockups remain historical proposals; the [implementation record](../process/setup-2026-11-18-run-library-implementation.md) records current behavior and acceptance limits. Hosting is separate. Michael remains sole author. **NON-SECURE simulation — not a finding.** Human claim disposition and run-filing confirmation remain required.

## Read archived runs

On Windows, run [Open-Run-Library.cmd](../Open-Run-Library.cmd) to build a fresh edition and open it in your default browser. To build without opening, run from the repository root:

```powershell
python -m scripts.run_library_web --output .chamber-runtime/run-library/my-edition
```

Open the resulting `index.html` locally. Ordinary relative links work without network access or JavaScript; no server, CDN, font service or project-provider call is needed. Full vote explanations and briefs are paired, with selected-author and dissent shortcuts. Research references identify captured excerpts; statement references identify broker events. Neither is human verification. The exact prompts, attempts and broker linkage are available through provenance pages. The former metadata-only live status server was retired with the question runner on 2026-11-19 (P02) and refuses; it is not a substitute reader.

The [corrected ask-002 Markdown edition](../process/run-editions/ask-002/v1/report.md) derives completeness from observed broker events. Historical `result.json` lacks `filings`; the original report's claim about predating a policy is unsupported. Its original report, archive inventory and archive-time pending flags remain unchanged. Rebuilds use fresh directories; a changed source/transform creates a new edition.

`scripts.run_library.load_run` validates v1 archive inventories, required content and broker cross-checks before rendering. Integrity failure blocks a clean edition with a locator. Full texts remain escaped literal data; arbitrary Markdown/HTML is never executed. Counts come from validated evidence. Source hashes and transformation versions travel with editions. Source commit is separately supplied when known, never inferred as an execution commit.

Current browser acceptance is recorded in [verification-2026-11-24-web-main](../process/verification-2026-11-24-web-main.md): Chromium opened actual local files and checked complete paired text, exact prompts, citation return links, keyboard skip navigation, themes, narrow layouts and print media. Doubled computed font sizes test text enlargement; native browser zoom, screen readers and physical printing remain unverified. Local files and loopback are not phone delivery. Raw evidence links preserve original bytes; a browser may open local JSON directly instead of showing a download dialog.

## Future archive storage

`python -m scripts.archive_run` remains dry-run by default. Future archives use versioned lossless tar.xz evidence with full member path/size/hash inventory and small verified reading copies. Existing v1 archives remain readable and immutable. The archive action publishes only its explicit paths, fetches the remote and validates blob bytes, restores evidence independently, rechecks the source and records verification before a contained quarantine move. Failures retain the source. No bulk migration or history rewrite is authorized. See `python -m scripts.archive_run --help` for separate purge restrictions; never use real evidence to satisfy a test gate.

The labelled disposable lifecycle fixture uses a local bare remote under the existing M: project. Its pass proves that entry point and restoration, not GitHub service behavior, provider qualification or secure isolation. Project publication receives a separate fetched-GitHub-byte check.

Explicit purge re-fetches the receipt's exact `origin` branch, rejects an unavailable or deleted branch, and checks archive bytes against the immutable fetched commit. The recorded publication must remain in that branch's history. Both purge dry-run eligibility and `--purge --apply` perform this fresh check; a cached remote-tracking ref cannot authorize deletion. The minimum quarantine grace remains seven days.

`python -m scripts.runtime_retention` is separate, move-only maintenance. It measures the newest modification anywhere in each store, retains unknown or running completion states, and checks existing broker/supervisor/support ownership locks. Recognized terminal markers include closed/deadlocked `result.json`, terminal `status.json`, passed protocol/recovery `verification.json`, and terminal receipt status. Isolation stores use their actual `verification.json` format: passed status, image identifier and receipt list. Incomplete and unrecognized stores require manual inspection. Before a move it rechecks the entire observed inventory/activity, ownership and destination containment, and uses a rename only. Unsafe links/reparse paths are refused. Changed stores, active owners and move failures are retained with reasons.

On Windows, stores containing ownership files require `--apply --writers-stopped`. This flag acknowledges that all legacy or different-installation writers have stopped and no new store owners will be started during maintenance. Without it, those stores remain in place with an actionable reason. Existing internal locks still detect active legacy owners. Matching current-version writers additionally acquire external lifecycle locks in this installation's `.chamber-runtime/_ownership/`; retention keeps these locks held while closing internal Windows handles immediately before rename. Every concurrent writer must use the same repository installation and registry. Preexisting stores need no rewrite, but their older processes must be stopped before acknowledgement. Do not remove registry lock files while any writer or retention process is running. The registry is excluded from retention inventory. This is trusted-coordinator maintenance, not isolation from arbitrary concurrent filesystem writers.

## Filing attestations

`scripts.run_receipts` handles append-only `process/run-receipts/<run-id>/*-receipt.json` using [run-filing-receipt-v1](../schemas/run-filing-receipt-v1.schema.json). Each destination is independent. Exact record/archive/artifact hashes, destination-specific evidence, check actor/time and Michael's recorded human run-filing confirmation are required for `verified`. Unknown writes, missing confirmation, stale hashes, conflicting attempts and unsupported versions remain pending. Later invalidation or correction is a new attempt with explicit supersession; old bytes stay intact. Structured declarations are attestations, not fresh network checks.

`python -m scripts.filing_status` reads strict receipts before legacy compatibility. Legacy strings/booleans remain visible as historical declarations and cannot attest current verification through substring matching. Archive-time pending fields remain alongside later attestations. The viewer never writes receipts. General task filing read-back is distinct from human confirmation that a research run's filings are complete.
