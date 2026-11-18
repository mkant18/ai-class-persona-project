# Reader implementation handoff v0.2

Supersedes handoff v0.1 for final reader behavior and build location; v0.1 remains unchanged as the earlier checkpoint.

## Final additions

Hardened `scripts/run_library_web.py` output paths. Run, actor and stage IDs are allowlisted before route creation; URL path components are encoded; output and source must resolve inside the project; output ancestors and stage entries reject symlinks/reparse points. Validation finishes before creating output. Stage JSON copies are checked against the validated archive hash, copied bytes are rehashed, and every archived input plus `ARCHIVE.json` is rechecked before the manifest is written. Added unsafe run/actor/stage/output sentinel tests. Theme controls are native CSS-only System/Light/Dark radios. Added exact captured research-span and prompt checks, raw-download byte equality, and complete file/fragment route validation.

## Final verification

Exact commands:

```powershell
python -m py_compile scripts/run_library_web.py tests/test_run_library_web.py
python -m unittest tests.test_run_library_web -q
```

Both exit 0. Five tests passed in 12.482 seconds. The suite checks all nine ballots and briefs, all 60 exact research spans, all stage prompts, exact raw JSON download bytes, citation escaping and unresolved-reference display, malicious identifier/output containment with sentinel preservation, complete local links/anchors, fresh output refusal, all 481 archived source/generated hashes unchanged, and output hashes.

Final CLI build (fresh destination):

```powershell
python -m scripts.run_library_web --output M:/Coding_Projects/ai_ap_outcomes/.chamber-runtime/run-library-reader-ask-002-v1-final-v2
```

Exit 0; `run_id=ask-002`, 816 files. Final `build-manifest.json` SHA-256: `f3ae6584199ff82b1d4d3ebfc59aed0316bece1fb71c5e80e6b1f05af123633f`. It covers 481 archive files, 96 supporting process records, 302 source-text locators, and all generated file hashes. The manifest excludes its own recursive digest.

Open the offline viewer at:

`M:/Coding_Projects/ai_ap_outcomes/.chamber-runtime/run-library-reader-ask-002-v1-final-v2/index.html`

## Methods and filing

Static tests and CLI build only. No browser was opened. Coordinator reports browser-host unavailability and the binding URL-confidence refusal; no bypass was attempted. File-URL visual acceptance, keyboard walk, 320 px/200% zoom, theme interaction, and print preview remain blocked for coordinator follow-up.

The viewer shows archive-time Notion, GitHub and GitBook flags as pending legacy metadata. It separately lists validated append-only receipt attempts from `collect_receipts`; no receipt means pending. This worker made no Notion write/read-back, GitHub publication, Git Sync, or live GitBook check. Those three destination receipts remain independently coordinator-owned and pending.
