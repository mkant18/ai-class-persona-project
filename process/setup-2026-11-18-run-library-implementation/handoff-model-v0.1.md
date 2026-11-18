# Luna model/Markdown handoff v0.1

## Owned outputs

- `scripts/run_library.py`: strict stdlib-only reader/model, validated broker links, Markdown renderer and fresh-directory edition writer.
- `tests/test_run_library.py`: isolated physical-copy fault fixtures and full-text checks.
- `process/run-editions/ask-002/v1/report.md`: corrected derived reading edition.
- `process/run-editions/ask-002/v1/edition-manifest.json`: source/transform hashes and integrity counts.

No source archive or shared navigation/docs were intentionally changed. Source commit was not supplied, so the edition manifest records `null`; it does not infer a commit from archive metadata.

## Frozen reader API

`load_run(path=DEFAULT_SOURCE, *, source_commit=None)` returns the contract keys: `run_id`, `root` (`Path`), `archive`, `manifest`, `status`, `result`, ordered raw `events`, ordered `roster`, actor-keyed exact `ballots` and `briefs`, candidate-ID-keyed exact `candidates`, ID-keyed `research`, `research_log`, `stages`, `integrity`, `source_commit`.

Each research row has exact packet text, character offsets and exact admitted log metadata. Stage rows preserve the raw frozen prompt record, prompt string/hash, each raw attempt dispatch/completion, accepted artifact, broker event IDs and the declared join rule. Research-plan stages have no broker event join. Ballot links explicitly map accepted output `value.body` to broker event `body.rationale`; brief links map accepted `value.body` to event `body.text` and accepted stage to brief kind. The static reader worker was notified of this shape.

## Methods and verification

The model validates every path and SHA-256 from `ARCHIVE.json.files` and `.generated`, exact listed path-set equality, UTF-8/JSON uniqueness, event sequence and uniqueness, manifest/forum roster, question hash/status, result forum byte hash, unique question/tally, tally/event/result equality, recomputed vote counts/majority/nominations/author, status tally summary, candidate references, complete ballots/briefs, research packet/log ID equality and exact spans, stage prompts/dispatch hashes, bounded retry prompts, and accepted ballot/brief equality to broker events. No model calls, credentials, network, or writes to source are used by `load_run`.

Canonical ask-002 validated as: 478 archived source files, 3 generated documents, 98 ordered events, 9 ballots, 9 briefs, 9 candidates, 60 research spans, 117 stages; all 481 recorded file hashes matched. The edition preserves the original report, explains that its `result.json`-based “not recorded” filing table conflicts with event evidence, avoids repeating the unsupported policy-date assertion, labels all text NON-SECURE/not a finding and states all three archive-time filing flags remain pending. Every ballot rationale and full brief is included as exact text. The transformed report and inputs are hashed in the edition manifest.

### Exact test command/result

Command: `python -m unittest tests.test_run_library -v`

Result:

```text
Ran 14 tests in 21.351s
OK
```

Coverage includes actual archive integrity, exact full ballot/brief round-trips, malformed/missing/tampered inventory, duplicate keys/event IDs, traversal paths, result/forum/tally disagreement, detached ballot and brief disagreement, bounded retry prompt suffix, and fresh destination/hash behavior. Fault tests now use full independent physical copies under the project tree, never hardlinks. `python -m py_compile scripts/run_library.py` also completed successfully before final model tests.

### Test-fixture incident disclosure

An earlier fixture draft used hardlinks to reduce copy time. Its traversal-path probe wrote `ARCHIVE.json` directly without unlinking the test copy, so the write changed the canonical archive through the hardlink. I restored only `process/runs/ask-002/ARCHIVE.json` to its Git baseline blob, corrected the fixture to make physical copies, and repeated all tests. The canonical source then passed a fresh complete `load_run()` verification; `git status --short -- process/runs/ask-002` was empty. Baseline archive SHA-256 after restoration: `7f9dee538bed48d654b1ed3d0b855cf4d0759198b62636db5b436fdfb7b0d389`.

The test-mutated archive bytes were reconstructed from the exact faulty fixture operation (remove `files.status.json`, append the same digest at `files[../status.json]`, JSON indent 2 with Windows CRLF) and preserved at `evidence-model/archive-mutated-by-fault-test.json`, SHA-256 `35db6d8b812fd6e2c0a2a95719e087b19eb127bf9bf9ba25253cab10b921f616` (62,906 bytes). This is a deterministic reconstruction of the mutated state from the test code and captured diff/length, not a separately captured pre-restoration copy. It does not alter ask-002.

## Filing handoff

Record these owned outputs and hashes in the coordinator's process record. Mirror the exact Markdown edition and model handoff to Notion, then verify body/attachments by read-back and hash. Publish through the existing Git Sync route, fetch remote and compare exact bytes for the report, edition manifest, script, tests, handoff and incident evidence. Inspect the rendered GitBook page and navigation separately; unavailable rendering remains pending. This worker did not write Notion, commit, push, or claim live rendering.

Suggested verification commands from repository root:

```powershell
python -m unittest tests.test_run_library -v
python -X utf8 -m scripts.run_library
Get-FileHash -Algorithm SHA256 -LiteralPath 'process/runs/ask-002/ARCHIVE.json'
Get-FileHash -Algorithm SHA256 -LiteralPath 'process/run-editions/ask-002/v1/report.md'
Get-FileHash -Algorithm SHA256 -LiteralPath 'process/run-editions/ask-002/v1/edition-manifest.json'
git status --short -- 'process/runs/ask-002'
```

## Limits

This slice does not implement the HTML viewer, v2 bundle, receipt schema, archive lifecycle, navigation, browser acceptance, Notion/GitHub/GitBook filing or publication. Citation span parsing preserves R packet entries; it does not validate legal citation truth or human disposition. Source commit remains unknown to this worker. No claim of browser accessibility, secure isolation, provider qualification, or completion of the full six-step project follows.
