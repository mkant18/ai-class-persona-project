# Reader implementation handoff v0.1

## Scope and methods

Implemented step 3 in `scripts/run_library_web.py`, `scripts/run_library_assets/library.css`, and `tests/test_run_library_web.py`. Consumes the validated `scripts.run_library.load_run()` model; no edits to the loader, source archive, shared docs, historical artifacts, personas, filing code, or server routes. Static standard-library HTML output only. Source is escaped as text; citations link only to known run-scoped event/research IDs, while unresolved groups stay literal with an explicit warning. The package copies only declared stage JSON files, never the raw `store/` tree. The build manifest records all 481 source/generated archive hashes, supporting process-record hashes, 302 projected text hashes and hashes for each output file.

Edition surfaces: top-level run list; full question, recorded selection, frozen roster, candidates, selected-author and persistent dissent shortcuts; nine paired ballot/brief readers with stable paragraph IDs and return links; all-event phase/round jump index; exact captured research spans, metadata and query log; per-stage prompt, attempts, accepted provenance and broker-event links; warning-labeled raw stage downloads; independent receipt snapshot plus legacy archive flags; separate ordinary process-record list; print-all page. Every HTML route carries `NON-SECURE simulation — not a finding`, sole-author status and pending human disposition. Theme follows system preference with native System/Light/Dark radio controls. CSS includes narrow and print layouts, visible focus, reduced-motion handling, and no remote assets or executable code.

The destination chooser was verified fresh before generation. Final offline edition:

`M:/Coding_Projects/ai_ap_outcomes/.chamber-runtime/run-library-reader-ask-002-v1-final/index.html`

Build manifest SHA-256: `f3ae6584199ff82b1d4d3ebfc59aed0316bece1fb71c5e80e6b1f05af123633f`. It describes 816 edition files, including local assets and exact stage downloads. `source_text_sha256` has 302 entries; archive inventory hashes cover 478 source files plus 3 generated files; 96 copied ordinary process records have their own source hashes. The manifest does not recursively hash itself.

## Verification evidence

Exact commands and results:

```powershell
python -m py_compile scripts/run_library_web.py tests/test_run_library_web.py
```

Exit 0. Reader tests:

```powershell
python -m unittest tests.test_run_library_web -q
```

Exit 0: 4 tests passed in 9.341 seconds. Checks cover literal reconstruction of all nine ballots and briefs, XSS escaping and exact citation text, static-only/local routes, all generated file links and fragment targets, fresh-output refusal, output hashes, and unchanged hashes for all archived inputs.

Final CLI build:

```powershell
python -m scripts.run_library_web --output M:/Coding_Projects/ai_ap_outcomes/.chamber-runtime/run-library-reader-ask-002-v1-final
```

Exit 0. Output: `run_id=ask-002`, `files=816`. A repeated build to an existing destination is refused by implementation and covered by test.

The model loader validated ask-002 inventory before rendering; no canonical run files were modified. Browser acceptance remains **blocked**: the coordinator reports the browser host unavailable and the existing URL-confidence refusal applies. No bypass was attempted. Thus actual file-URL visual inspection, keyboard walk, 320 px/200% zoom, theme interaction, and print-preview checks remain outstanding for the coordinator.

## Filing handoff

The offline filing page calls `collect_receipts()` and displays every scoped receipt attempt separately with status/issues. No receipt is present for a destination unless the collector finds and validates one. The three archive-time flags remain pending and are labeled legacy metadata, not read-back. No Notion write/read-back, GitHub publication, Git Sync, or live GitBook rendering was performed by this worker. Those receipts remain coordinator-owned and unverified. Browser gate remains blocked as stated above.
