# setup-2026-12-07-active-project-graph — Active-project Graphify without historical evidence

Date and timezone: 2026-12-07, America/Toronto.
Kind: setup.
Status: graph created and viewer verified; destination filing tracked separately.
Notion parent: https://app.notion.com/p/3f9550ccf4a7813a8e4dc51ccc582f48
Repository and base commit: mkant18/ai-class-persona-project at 0b92404e2155c2cbf25f4aee133e1004bb7fb330.

## Request and scope

Michael's exact requests:

> Now please create a /graphify of this repo

> .Yep, active project, and remove the historical evidence from the /graphify

Michael selected the active project after the initial 5,071-file scan exceeded Graphify's large-corpus threshold. The final graph covers 340 supported files (approximately 266,739 words): active code, current documentation, persona material, sources, templates and writing. Process and round archives, retired placeholders, the historical test report, generated document/diagram copies, runtime/scratch data and unrelated tmpe4llstc1/ are excluded. Current documents can still describe dated decisions and historical boundaries; their linked historical evidence is not imported. No original research record was deleted or modified.

## Changes and rationale

Added .graphifyignore so future scans retain the agreed exclusions. Preserved the previous graph and cache outside the active graph at .chamber-runtime/graphify-20261207/previous-graphify-out/. Rebuilt graphify-out from fresh inputs with installed Graphify 0.9.113. The output folder remains Gitignored; this dated process archive freezes the checked deliverable.

Local structural extraction includes Markdown headings, links, code references and code symbols. Three fresh host workers extracted 227 document files in eleven bounded batches, with exact prompts, outputs and full line-coverage receipts. Twenty-eight data JSON files skipped by the stock parser received deterministic identity, top-level-key and explicit file-reference indexing. The JSON keeps supported parallel relations; the viewer and clustering use a simple graph projection. Community labels are descriptive, not adoption decisions or findings.

No live hearing, persona adoption, runtime behavior change or external paid model API call occurred. Host-agent token counts are unavailable, not zero. An earlier progress note incorrectly described CJS files as file-level-only; inspection confirms static imports and symbols are present.

## Exact inputs and artifacts

[Exact output and build-evidence archive](setup-2026-12-07-active-project-graph/active-project-graph-2026-12-07.zip) — 2,752,599 bytes; SHA-256 e1fbe3639b7c9a898d8736f376da4c06acec9149996e2c23bb6a325786090af0. It contains graph.html, graph.json, GRAPH_REPORT.md, source fingerprints, raw extractions, semantic chunks and exact prompts, cache, labels, local build helpers, diagnostics, independent audit, CLI query/benchmark output and viewer receipt. [Member manifest](setup-2026-12-07-active-project-graph/artifact-manifest.json) records every archived member's byte length/hash. Source contents are bound to the base Git commit and working-file hashes; 185 selected files differ from committed bytes only in line endings.

[Final verification](setup-2026-12-07-active-project-graph/verification.json). [Previous task state](setup-2026-12-07-active-project-graph/prior-task-state.md) is preserved separately.

Exact exclusion rules:

```gitignore
# Active-project graph only. Historical evidence remains in the repository.
/process/
/rounds/
/personas/history/
/personas/historical-placeholders/
/personas/groups/historical-placeholders.md
/personas/placeholder-a.md
/personas/placeholder-b.md
/TEST-REPORT.md
/task-state.md
# Generated copies of source documents and diagrams.
/output/
/floorplan/
# Unrelated local test copy; never index runtime state or scratch work.
/tmpe4llstc1/
/.reticle/
/.chamber-runtime/
/.worktrees/
/.skillopt-sleep/
/tmp/
/graphify-out/
```

## Verification

Graph: 4,542 nodes, 10,654 exported links, 251 named communities. All 340 selected sources are represented with matching source hashes. All 227 semantic sources were read to the end. Forty-eight historical reference edges were removed. Final graph and hyperedge endpoints are closed; no excluded-source or historical-stub leakage was found. Independent review passed with limitations.

Pre-export diagnostics flag 1,055 unresolved endpoints. Graphify resolved/remapped supported targets and omitted unsupported targets; final exported dangling links are zero. Seven self-loops remain. JSON preserves parallel relations: 10,654 links correspond to 10,332 unique undirected endpoint pairs. The clustering projection had 10,525 edges, including expanded hyperedges; that is a different representation. Static extraction is not runtime-call or research-validity verification.

Real entry-point checks passed: graphify query located BrokerRuntime and Supervisor with source lines; the visible Codex browser rendered the graph at http://127.0.0.1:58004/graph.html. Search for BrokerRuntime returned matching nodes; selecting it showed scripts/chamber_runtime.py, the Durable Broker Runtime community, degree 101 and 93 neighbors. The tab was marked as a deliverable. This loopback URL is local to this PC; graph.html can also be opened directly in a browser. Its pinned visualization library loads from a CDN.

The tool's synthetic benchmark estimates 185.5x fewer tokens per query, not measured billing or answer-quality improvement. No runtime regression suite was rerun because application code was unchanged; graph extraction, coverage, exclusions, endpoint integrity, actual CLI traversal and the interactive viewer were verified instead.

## Filing recovery

The frozen record and archive are separate from filing-receipt.json. Notion attachment/read-back, repository publication and live GitBook rendering are independent receipts. Required next action at freeze: finish Notion and GitHub filing, then check the rendered GitBook destination. Preserve pending status for any unverified destination.

## GitBook filing

GitBook record path: process/setup-2026-12-07-active-project-graph.md.
Notion sync: pending at record freeze; see filing-receipt.json.
GitBook repository publication: pending at record freeze; see filing-receipt.json.
Navigation: process/SUMMARY.md.
Live GitBook verification: pending at record freeze; see filing-receipt.json.
