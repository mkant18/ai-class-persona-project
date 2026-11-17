"""Freeze exact merge evidence, including the preserved local Git history."""
from pathlib import Path
import hashlib
import io
import json
import tarfile
import zipfile

root = Path(__file__).resolve().parents[2]
base = root / "process/revision-2026-11-17-persona-agents-main-merge"
runtime = root / ".chamber-runtime/merge-persona-agents-2026-11-17"
archive = base / "archive"
archive.mkdir(exist_ok=False)
paths = {p for p in runtime.rglob("*") if p.is_file()}
paths.update(p for p in base.rglob("*") if p.is_file() and archive not in p.parents)
paths.update(root / p for p in [".gitattributes", "task-state.md", "process/SUMMARY.md"])
items = [{"path": p.relative_to(root).as_posix(), "bytes": p.stat().st_size,
          "sha256": hashlib.sha256(p.read_bytes()).hexdigest()} for p in sorted(paths)]
manifest = {"record_id": "revision-2026-11-17-persona-agents-main-merge", "files": items,
            "exclusions": "Frozen process record and later destination receipts are separate. No credentials or untracked unrelated files added."}
raw = (json.dumps(manifest, indent=2) + "\n").encode()
(archive / "manifest-v0.1.json").write_bytes(raw)
temporary = runtime.parent / "main-merge-evidence-v0.1.tar"
with tarfile.open(temporary, "w") as t:
    for item in items:
        info = tarfile.TarInfo(item["path"])
        info.size = item["bytes"]
        info.mode = 0o644
        with (root / item["path"]).open("rb") as f:
            t.addfile(info, f)
    info = tarfile.TarInfo("artifact-manifest-v0.1.json")
    info.size = len(raw)
    t.addfile(info, io.BytesIO(raw))
target = archive / "exact-evidence-v0.1.zip"
with zipfile.ZipFile(target, "x", compression=zipfile.ZIP_LZMA) as z:
    z.write(temporary, "exact-evidence-v0.1.tar")
expected = {item["path"]: item for item in items}
with zipfile.ZipFile(target) as z, z.open("exact-evidence-v0.1.tar") as stream, tarfile.open(fileobj=stream, mode="r|") as t:
    for member in t:
        data = t.extractfile(member).read()
        if member.name == "artifact-manifest-v0.1.json":
            assert data == raw
        else:
            item = expected.pop(member.name)
            assert len(data) == item["bytes"] and hashlib.sha256(data).hexdigest() == item["sha256"]
assert not expected
temporary.unlink()
sha = hashlib.sha256(target.read_bytes()).hexdigest()
(archive / "README.md").write_text(f"""# Main merge exact evidence v0.1

[ZIP](exact-evidence-v0.1.zip): {target.stat().st_size} bytes; SHA-256 `{sha}`.
[Manifest](manifest-v0.1.json): {len(items)} exact files, also inside the TAR.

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
""", encoding="utf-8", newline="\n")
print(json.dumps({"files": len(items), "bytes": target.stat().st_size, "sha256": sha}))
