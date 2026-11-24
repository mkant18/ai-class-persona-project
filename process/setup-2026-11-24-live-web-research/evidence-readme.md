# Retained live-web evidence

`live-evidence.tar.xz` contains the exact task source, all four versioned run records, prompts, provider completions, broker journals, source packets, qualification attempts and verification receipts. It includes failed attempts and the clipped third edition. Credentials, OAuth homes, launch capabilities and unrelated runtime data are excluded. `artifact-manifest.json` lists member byte counts and SHA-256 hashes; the archive contains the same manifest as `ARTIFACT-MANIFEST.json`.

`implementation-snapshots/` separately retains every source version named by the four immutable manifests. Its 236 entries resolve to 65 content-addressed canonical-LF blobs. Verify without a model call:

```powershell
python process/setup-2026-11-24-live-web-research/implementation-snapshots/freeze_sources.py --verify-only
```

Notion stores the archive as numbered `evidence-part-*.json` attachments, each containing a base64 chunk and the full archive hash/size. Download all parts to one directory. This reconstructs a new archive without overwriting an existing file:

```python
import base64, hashlib, json
from pathlib import Path

parts = sorted((json.loads(p.read_text(encoding="utf-8"))
                for p in Path(".").glob("evidence-part-*.json")), key=lambda p: p["part"])
assert parts and [p["part"] for p in parts] == list(range(1, parts[0]["parts"] + 1))
assert all((p["parts"], p["archive_size"], p["archive_sha256"]) ==
           (parts[0]["parts"], parts[0]["archive_size"], parts[0]["archive_sha256"]) for p in parts)
data = b"".join(base64.b64decode(p["data"], validate=True) for p in parts)
assert len(data) == parts[0]["archive_size"]
assert hashlib.sha256(data).hexdigest() == parts[0]["archive_sha256"]
with Path("restored-live-evidence.tar.xz").open("xb") as out:
    out.write(data)
```

Inspect with `python -m tarfile -l restored-live-evidence.tar.xz`. Restoring archived files over a running desk is a separate operation; retained evidence is readable without doing so. Launch the current app using `Open-Chamber.cmd` and follow `docs/live-research-desk.md` for dedicated-account setup and qualification.

Filing receipts are written after freezing and refer to the archive rather than recursively including themselves. Notion read-back, GitHub main publication and live GitBook rendering are separate checks. All generated research remains NON-SECURE, AI-authored and subject to Michael's human verification.
