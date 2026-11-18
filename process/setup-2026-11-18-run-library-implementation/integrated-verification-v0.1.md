# Independent integrated verification v0.1

Status: integrated offline/model/archive verification passed within the stated scope. Browser acceptance and external filing remain pending. Verification used the committed base `2a0bdf088d9b7ecbcb5a357b56e28e0506cb8d29` as source provenance and made no implementation edits.

## Methods and evidence

All verification evidence is under `integrated-verification/`; the real CLI outputs are disposable and remain under `.chamber-runtime/run-library/`.

| Check | Command / artifact | Result |
| --- | --- | --- |
| Compile focused modules | `compile-final-v0.1.txt` | Exit 0 |
| Integrated unit tests | `focused-tests-final-v0.1.txt` | 96 tests passed in 93.682s; exit 0. Covers model, reader, v2 bundle/archive, strict receipts and legacy filing dashboard. |
| Final reader tests after navigation, ambiguity and print repairs | `reader-tests-final-v0.1.txt` | 5 tests passed in 14.621s; exit 0. |
| Model entry point | `model-cli-with-source-commit-v0.1.txt`; `.chamber-runtime/run-library/integrated-model-ask-002-final/` | Exit 0. The generated Markdown bytes equal canonical `process/run-editions/ask-002/v1/report.md`; both SHA-256 `4278e56977eae4a8994e48845526b9c96dab4681731f9fc63b1dbbb6372e8bc3`. Edition manifest SHA-256 `bf322c2e26a4b4f6afa43d79121d368c8f9dcbd378c3ad57f536f301d669037f`. |
| HTML entry point | `reader-cli-with-source-commit-v0.1.txt`; `.chamber-runtime/run-library/integrated-reader-ask-002-final/` | Exit 0; `run_id=ask-002`, 816 rendered files. Build manifest SHA-256 `61be1142c72df435fbcdb2d1bb59195ba579b865de58822d04ddb8806cef0ff1`. |
| Output and preserved-source audit | `verify_outputs.py`, `output-integrity-v0.1.txt` | 686 protected-baseline hashes matched; all 481 ask-002 archive hashes matched; all 816 HTML-rendered-file hashes matched; 302 source-text hashes present; no `store/` path exposed; print-page requirements present. Exit 0. |
| Final artifact hashes and filing state | `hashes-and-source-state-final-v0.1.txt` | Final model report/manifest hashes equal canonical v1; HTML manifest SHA-256 recorded; `process/runs/ask-002` has no Git changes; no scoped structured receipts currently exist. |
| v2 archive lifecycle | `lifecycle-fixture/archive-lifecycle-v0.1.md`, `lifecycle-fixture/independent-restore-output.json`, and archive worker transcript files | Disposable finished fixture only. 10 fetched archive paths/blobs matched; remote bundle restored to all 10 inventory members and matched the quarantined source. Identical retry reused the archive; next invocation found no source. No purge. Local bare-remote commit `77f25824caf1b152059bf27739d57dc77118f725`; this is not project GitHub publication. |

The independent output audit found zero mismatches across the full `preservation-baseline-v0.1.json`. `git status --short -- process/runs/ask-002` was empty. The original report and run archive remain unchanged. Corrected Markdown is a separate edition and makes no manuscript finding.

Model output counts: 478 archived source files, 3 generated documents, 98 ordered events, 9 ballots, 9 briefs, 9 candidates, 60 research spans and 117 stages. The model rechecked all hashes and exact ballot/brief joins. Reader tests compared all nine full ballot and brief strings, research text, prompts and candidates; checked static links/anchors, local assets and source immutability. The HTML build contains 816 rendered files and hashes every non-manifest rendered file; no private `store/` files are copied. The print-all page includes the full question, NON-SECURE warning, source edition/commit/archive hash, ballot and brief event IDs, full paired texts, captured research text/metadata and the ordered statement locator appendix.

Strict v1 receipts require exact schema, destination-specific evidence, current record/archive/edition hashes, unambiguous attempts and Michael's human confirmation before `verified`. Unknown writes, missing confirmation, malformed/unknown schemas, stale hashes, duplicate/conflicting attempts and supersession errors remain pending. Legacy receipts remain labeled unvalidated declarations; substring matches do not validate structured run receipts. `collect_receipts(Path('.'), 'ask-002')` currently returns no scoped receipt attempts. Archive-time destination flags remain pending.

## Findings and repairs observed

1. **Reader output path could retain lexical `..`.** Initial inspection found `Path(output).absolute()` retained parent components, and `relative_to(project_root)` alone did not prove containment. No outside write was attempted. Coordinator repair now rejects `..`, checks source ancestors for links/reparse points before resolving, and rechecks resolved output containment before creation. The in-project sentinel test passes.
2. **Malformed citation groups were silently left unmarked.** Ask-002 contains archived tokens such as `[S21�S22]`, `[S54�S55]`, `[R06�R07, snippets]` and `[R59�R60]`. The separator is U+FFFD, so treating it as a range would infer unsupported structure. Reader repair preserves the exact token and exposes it as unresolved with an accessible label; the synthetic behavior test passes, and full source text equality remains intact.
3. **Print-all omitted key provenance and locator content.** It now includes the question, warning, edition and source hashes, each ballot/brief event ID, full texts, the complete captured research appendix and statement locators. This is static content verification only; no browser print preview was inspected.

## Blocked gates and filing handoff

Browser automation remains blocked by the recorded Windows URL-confidence refusal and unavailable browser host. No browser or alternate automation path was used here. The actual `file:` justice → dissent → R09/S65 → return → exact-prompt journey, visible opening, keyboard behavior, 320px layout, 200% zoom, browser themes and print preview/PDF remain unverified. Static route/anchor checks do not establish these behaviors.

No external filing was performed by this verifier. Notion exact read-back, repository publication/fetched bytes and live GitBook rendering require separate receipts. Keep all three pending until each destination-specific check succeeds and run-filing confirmation is recorded. The disposable local bare remote and its restoration evidence do not attest project GitHub, provider qualification, isolation or secure operation. The chamber remains NON-SECURE / not a finding.

Coordinator filing handoff: include this report and exact files in the process record; retain `integrated-verification/` logs and the two final CLI build manifests as evidence. Mirror required process outputs through the authorized Notion workflow and verify exact read-back. Publish through the existing Git Sync route, fetch and compare exact bytes, then inspect live GitBook rendering only on an authorized surface. Do not mark any unavailable destination complete.
