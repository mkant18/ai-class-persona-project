# Exact artifact archive v0.1

`exact-artifacts-v0.1.zip` is the authoritative raw-byte archive. It contains:

- `repository/`: exact changed/new source, tests, definitions, documentation, process record, briefs, worker outputs, reports and retained fixture evidence.
- `evidence/clean-export-v0.1/` and `evidence/clean-export-v0.2/`: complete retained non-secret export sources and durable command/run captures. The first failed portability check is retained, not relabeled as a pass.
- `artifact-manifest-v0.1.json`: byte lengths and SHA-256 for every payload entry, with scope/exclusions. The same manifest is adjacent to the ZIP.

Bytecode caches are excluded. No credential store, project-local native installation, unrelated workspace directory or actual authentication token is included. Runtime locks in retained synthetic fixtures are inert bytes, not live capabilities; session journals contain digests. Disposable unit-test scratch and transient editor states are not independently archived.

`delivery-manifest-v0.1.json` independently hashes the ZIP and ordered Markdown base64 segments. Concatenate the payloads of `base64-part-*.md` in numbered order (ignore whitespace), then base64-decode to reproduce the exact ZIP. These same segments are filed as Notion child pages. This preserves CRLF, Unicode and binary bytes despite rich-text normalization. Readable current source and the implementation narrative remain outside this machine appendix.

Verify after extraction with Python standard-library `zipfile`, `hashlib` and the artifact manifest. Never execute archived code merely to inspect it. The manifest excludes itself and delivery metadata from its payload list to avoid recursive hashing; the ZIP/delivery hashes cover the exact manifest bytes. The separate filing receipt is not recursively embedded in the archive.

Notion read-back of every base64 segment and remote Git blob verification are distinct checks. Successful repository publication does not prove live GitBook rendering. See `../filing-receipt-v0.1.json` for definitive independent destination statuses.
