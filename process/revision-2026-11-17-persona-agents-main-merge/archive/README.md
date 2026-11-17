# Main merge exact evidence v0.1

[ZIP](exact-evidence-v0.1.zip): 3248224 bytes; SHA-256 `e38c2fd343f99e53ec216b0a673da034a3f6b8510b0fd91671368053c9d0527d`.
[Manifest](manifest-v0.1.json): 515 exact files, also inside the TAR.

ZIP uses standard-library-supported LZMA on one TAR member to compress repeated
snapshots. Read with Python zipfile, then tarfile.open(fileobj=stream, mode='r|').
Every member was streamed back and checked by byte length/SHA-256.

Original conflict buffers, Git index, both sides and base are in the pre-resolution
ZIP; the second conflict ZIP preserves the three later documentation conflicts.
The verified local-main-history-v0.1.bundle preserves the exact original local
main commits and objects; its backup ref remains on this machine. It requires
the three existing ancestor commits listed in bundle-verify-v0.1.txt.

Current operator evidence includes all 90 exact stage prompts, dispatches, outputs,
acceptance and loop receipts plus durable journals and fresh software checks.
This is deterministic software verification, not live provider or isolation
qualification. Frozen process record and later filing receipts remain separate.
