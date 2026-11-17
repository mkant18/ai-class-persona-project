# Exact task archive v0.1

ZIP SHA-256: `295f1b7a600e1d47f06a4219989c81075225ae0e97e7d7e4fc771cbefc56458d`. Bytes: 1450325.
Files: 2892. Uncompressed artifact bytes: 454078764.

[Exact ZIP](artifacts-v0.1.zip) contains a single LZMA-compressed TAR to compress
the repeated frozen snapshots without losing any bytes. Python's standard library
reads both formats. [Per-file manifest](manifest-v0.1.json) is also inside the TAR
as `artifact-manifest-v0.1.json`. Every member was streamed back and checked by
length/SHA-256 before this archive was accepted. No extraction is needed to inspect.

```python
import tarfile, zipfile
with zipfile.ZipFile('artifacts-v0.1.zip') as z:
    with z.open('artifacts-v0.1.tar') as stream:
        with tarfile.open(fileobj=stream, mode='r|') as t:
            for member in t:
                print(member.name, member.size)
```

Paths retain this worktree's relative layout. `.chamber-runtime/agents-verification-v0.1`
is the final three-scenario operator evidence. `source-export-v0.2.zip` freezes Git
LF source; its final export-run is included separately. Initial/reviewer runs are
development evidence with earlier snapshots, not current provider qualification.
The slow failed full source copy is retained locally; its Git tree and complete
file hash manifest reconstruct duplicated inherited content without republishing it.

Frozen process record and later filing receipts are separate to prevent recursive
archives. Native credentials and unrelated workspace data are excluded. No provider
inference or secure/production qualification is represented by this package.
