# Frozen implementation sources

Exact source bytes for all 59 `source_hashes` entries in each of three live-run manifests: 177 run/path entries, 61 distinct content-addressed blobs. `index.json` maps each run and source path to its pinned SHA-256, blob and recovery origin. CRLF is replaced with LF before hashing, matching the source fingerprint convention; other bytes remain unchanged.

`verification.json` records the verified counts and hashes of the index and preservation script. Verify the retained sources independently of the runtime directories or Git objects:

```powershell
python process/setup-2026-11-24-live-web-research/implementation-snapshots/freeze_sources.py --verify-only
```

The initial run's uncommitted `scripts/chamber_live.py` was reconstructed from commit `b3790a2`: output policy v2 to v1, body budget 2048 to 1536, ordinary target 120 to 150 words, brief target 500 to 600 words, and removal of the added `registry_context` field. Its exact SHA-256 matched the frozen first-run manifest: `fed3a835ba5f8df1ffbcf2444efb9736ff9db96c3d2d3722b3513c44ae05fc7b`. This is a verified byte reconstruction, not an inferred substitute. The script retains these exact transformations.

Other source versions were recovered from current working-tree bytes or Git objects only when their canonical SHA-256 exactly matched a manifest. Blob filenames use `.txt` so preserved executable source remains archival data. These snapshots preserve implementation evidence; they do not qualify provider behavior, secure isolation, research conclusions or the success of any run. No journals, credentials, binaries or model calls are involved. The original run artifacts were not modified.
