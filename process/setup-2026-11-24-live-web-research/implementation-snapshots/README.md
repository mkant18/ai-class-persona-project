# Frozen implementation sources

Exact source bytes for all 59 `source_hashes` entries in each of four live-run manifests: 236 run/path entries, 65 distinct content-addressed blobs. `index.json` maps each run and source path to its pinned SHA-256, blob and recovery origin. CRLF is replaced with LF before hashing, matching the source fingerprint convention; other bytes remain unchanged.

The fourth manifest is `live-6dc27c72c4b643ad276b554ef62aac40`, started with production checkpoint `9bc743a` and live output policy v3. Its preservation adds four distinct blobs. All original 61 blobs were rehashed against the preceding snapshot index retained in `9bc743a` and remain unchanged. The third run's substantive acceptance remains failed; preserving the fourth implementation while its run is active does not establish that run's outcome or acceptance.

`verification.json` records the verified counts and hashes of the index and preservation script. Verify the retained sources independently of the runtime directories or Git objects:

```powershell
python process/setup-2026-11-24-live-web-research/implementation-snapshots/freeze_sources.py --verify-only
```

The initial run's uncommitted `scripts/chamber_live.py` was reconstructed from commit `b3790a2`: output policy v2 to v1, body budget 2048 to 1536, ordinary target 120 to 150 words, brief target 500 to 600 words, and removal of the added `registry_context` field. Its exact SHA-256 matched the frozen first-run manifest: `fed3a835ba5f8df1ffbcf2444efb9736ff9db96c3d2d3722b3513c44ae05fc7b`. This is a verified byte reconstruction, not an inferred substitute. The script retains these exact transformations.

Other source versions were recovered from current working-tree bytes, Git objects (`9bc743a`, `b3790a2`, `4f75c55`), or previously preserved blobs only when their canonical SHA-256 exactly matched a manifest. The third run's earlier provider implementation is recovered from its previously preserved blob; its original working-tree provenance remains recorded in the snapshot index committed at `9bc743a`. Blob filenames use `.txt` so preserved executable source remains archival data. These snapshots preserve implementation evidence; they do not qualify provider behavior, secure isolation, research conclusions or the success of any run. No journals, credentials, binaries or model calls are involved. The original run artifacts were not modified.
