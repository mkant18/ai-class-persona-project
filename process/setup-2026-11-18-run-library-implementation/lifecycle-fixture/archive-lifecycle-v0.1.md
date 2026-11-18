# Archive lifecycle fixture — Methods and evidence

Status: complete for the archive/bundle engineering slice. This is a disposable local fixture, not project publication, live GitHub, Notion, or GitBook evidence.

## Scope and exact artifacts

Implementation ownership:

- `scripts/archive_run.py` — snapshot, v2 archive, scoped git publish, fetched blob verification, external local receipt, guarded quarantine and separate purge.
- `scripts/run_bundle.py` — normalized member inventory, deterministic-metadata PAX tar.xz, reading-copy source checks, bounded and fail-closed restore.
- `tests/test_archive_run.py`, `tests/test_run_bundle.py` — archive lifecycle and bundle behavior/fault tests.
- `verify_remote_fixture.py` — separate read-only checker of the disposable bare remote and independently restored bundle.

SHA-256 at handoff:

| Artifact | SHA-256 |
| --- | --- |
| `scripts/archive_run.py` | `7578875D1153DE12F0F30C39FB196C42A1130FCDA73734446DE25D963E474744` |
| `scripts/run_bundle.py` | `CC877B509854518146002F2B946DAEFBED323F3DB2AD7B2D50B45A231AF11D07` |
| `tests/test_archive_run.py` | `C47DC94C9B14EF8013A6671218F2C48B2542D3A5216E19397D8C6087ECA0E891` |
| `tests/test_run_bundle.py` | `74082965CB2678962C88AA137A9DC6B2645450620DC0EF7713D28BC7397EFAF5` |
| `verify_remote_fixture.py` | `CB2DD77A5622B93CDEC52E45E0D7ED0E3F36DFFAD0808FF7F1805128205E10DB` |

The successful fixture ran with Python 3.14.0. Bundle writer uses `tarfile` PAX format and stdlib lzma XZ preset 6; Python stdlib does not expose a liblzma version string. The v2 manifest records Python version, compression preset and this version limitation. Generator script SHA-256 is recorded here because the v2 manifest does not recursively hash itself or embed a source-code hash.

## Verification

Commands and full unit output are saved in `compile-output.txt`, `focused-tests-output.txt`, and `focused-tests-exit.txt`.

```powershell
python -m py_compile scripts/run_bundle.py scripts/archive_run.py
python -m unittest tests.test_run_bundle tests.test_archive_run -v
```

Result: 25 tests passed. Coverage includes exact binary/CRLF bytes; normalized and case-collision paths; traversal, symlink and unsupported tar types; missing/partial/tampered members; modern key patterns and credential-bearing filenames; failed push; remote-only missing/tampered blobs; source mutation during snapshot, after publish, and at clear; terminal deadlocked partial output; archive reuse/conflict; receipt-scoped quarantine; minimum purge grace; and a guarded purge of test-only data. Symlink creation passed on this host. The tests never target canonical `process/runs/ask-002`.

The real CLI fixture lives entirely under `.chamber-runtime/run-library-fixture-archive-v01-20261118/`: a labelled synthetic finished source, disposable worktree, and local bare remote. No provider, model, external remote or real project publication was used. Its archived manifest and raw inventory are copied into `fixture-archive-manifest.json` and `source-inventory.json`.

Successful entry-point command:

```powershell
python -m scripts.archive_run --root .chamber-runtime/run-library-fixture-archive-v01-20261118/archive-root --repo .chamber-runtime/run-library-fixture-archive-v01-20261118/repo --glob ask-fixture-* --min-age-min 0 --apply
```

It reported `moved ask-fixture-20261118 -> _quarantine\ask-fixture-20261118__1795022084 (archive reused)`. The initial staging attempt had already published the same fixture archive; byte verification correctly kept the source when the disposable repository lacked `process/runs/** -text` and Git normalized `report.md` line endings. That first mismatch showed `remote blob bytes differ: report.md`. The fixture was corrected with the byte-preserving attribute, source was left present, and the CLI retry verified all blobs before quarantine. The CLI now returns nonzero for verification/source-race failures; a regression test confirms this. A separate initial filename-scan false positive (`ask-fixture-20261118` looked like a short `sk-` token) was fixed by narrowing generic key matching while retaining explicit current key prefixes, and the focused credential tests pass.

For idempotence, an identical copy of the quarantined fixture was restored to the source location and the CLI ran again. It reported `archive reused`, verified the same remote path set, and moved the copy to quarantine. A further invocation reported `no runs found`; its output is in `cli-repeat-no-source-output.txt`. No purge was run by either CLI lifecycle invocation.

`verify_remote_fixture.py` then compared the full fetched `origin/main` path set and `git cat-file` bytes with the worktree archive, manually decompressed the fetched tar.xz with Python `tarfile`, restored all ten members, and compared restored and quarantined source inventories. Results are in `independent-restore-output.json`: remote commit `77f25824caf1b152059bf27739d57dc77118f725`, 10 archive paths, 10 source members, bundle SHA-256 `37cffb85163c011468675cfc72fd03ab0320a2398fb2f3c3c51ca5a055168911`, exact restored bytes and exact quarantine inventory.

Additional bounded test evidence: failed publication and mutation faults keep source; archive `--apply` never purges. Purge is a separate explicit action with at least seven days’ grace and requires matching external receipt, current remote bytes and source inventory; only the disposable unit fixture exercises actual deletion. Real evidence purge was not run.

## Limits and filing

The local bare-remote round trip does not establish any project remote publication. Notion read-back, actual GitHub publication, live GitBook rendering, coordinator receipt/dashboard integration, and browser acceptance remain separate. Archive-time filing flags stay `pending`; human confirmation is not inferred. The successful archive fixture source and restored copy remain available under ignored `.chamber-runtime/` paths.

Coordinator should integrate the source changes, run the broader suite, and create/file the project process record through existing Notion/Git Sync workflows. Keep the local bare-remote receipt separate from destination receipts.
