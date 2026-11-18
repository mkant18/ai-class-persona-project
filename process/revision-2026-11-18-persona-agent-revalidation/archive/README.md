# Exact archive delivery

The frozen ZIP contains 4,271 files, 653,225,329 uncompressed bytes. ZIP SHA-256: c53352470c51b9d9b4344f3e89a554255ff94a526fd0e3f45cae3b8207a0f21f. It exceeds Notion's single-file limit; nothing was omitted. Lossless LZMA compression and three ZIP-wrapped pieces keep each upload below 20 MiB. The compressed payload SHA-256 is 0bb63d1262a8d234f72afd2d13d0973d283adc5afa8a692a576904a6d9c48d87. Delivery part hashes and exact order are in delivery-manifest-v0.1.json; all source-member sizes/hashes are in manifest-v0.1.json and inside the restored ZIP.

From the project root, restore into a fresh local directory:

```powershell
python process/revision-2026-11-18-persona-agent-revalidation/restore-archive-v0.1.py .chamber-runtime/persona-agent-restored-archive
```

This verifies every delivery part, concatenated payload, decompressed original ZIP and all 4,271 source/evidence members before writing the ZIP. It performs no extraction, inference, network, deletion or credential access. The ZIP's paths are repository-relative and can be inspected with any archive viewer. Unchanged baseline files outside this selected snapshot remain available at the recorded base Git commit. Original packaging intermediates are preserved locally under .chamber-runtime/persona-agent-packaging; all their bytes are recoverable from these published parts. Filing receipts remain separate metadata and do not recursively alter the frozen archive.
