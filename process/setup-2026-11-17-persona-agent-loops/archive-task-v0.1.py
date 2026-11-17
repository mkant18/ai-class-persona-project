"""Freeze task artifacts exactly; exclude destination receipts and recursive archives."""
from pathlib import Path
import hashlib
import io
import json
import subprocess
import tarfile
import zipfile

root = Path(__file__).resolve().parents[2]
base = root / "process/setup-2026-11-17-persona-agent-loops"
archive = base / "archive"
archive.mkdir(exist_ok=False)
names = set(subprocess.check_output(["git", "diff", "--name-only", "HEAD"], cwd=root).decode().splitlines())
names.update(subprocess.check_output(["git", "ls-files", "--others", "--exclude-standard"], cwd=root).decode().splitlines())
names.update(["AGENTS.md", "process/setup-2026-11-17-persona-agent-worktree/session-prompt-v0.1.md",
              "process/setup-2026-10-15-secure-runtime/sol/native-text-catalog.json"])
names = {name for name in names if "/archive/" not in name
         and name != "process/setup-2026-11-17-persona-agent-loops.md"
         and not name.endswith("filing-receipt-v0.1.json")}
runtime = root / ".chamber-runtime"
for folder in runtime.iterdir():
    if folder.is_dir() and (folder.name.startswith(("agents-", "doctor-verify-"))
                            or folder.name == "operator-independent-review-run-v0.1"):
        names.update(path.relative_to(root).as_posix() for path in folder.rglob("*") if path.is_file())
names.add(".chamber-runtime/source-export-v0.2.zip")
export_run = runtime / "final-source-export-v0.2/.chamber-runtime/export-run"
names.update(path.relative_to(root).as_posix() for path in export_run.rglob("*") if path.is_file())
files = []
for name in sorted(names):
    path = root / name
    assert path.resolve().is_relative_to(root) and not path.is_symlink()
    raw = path.read_bytes()
    files.append({"path": name, "bytes": len(raw), "sha256": hashlib.sha256(raw).hexdigest()})
manifest = {"record_id": "setup-2026-11-17-persona-agent-loops", "format": "exact workspace bytes",
            "base_commit": "9d8e59e06235a6022bd18cd16209bab8a5d4c1e2", "files": files,
            "exclusions": "Separate frozen process record and destination receipt; no credentials, bytecode, unrelated workspace data or duplicated slow source-export historical copies."}
manifest_raw = (json.dumps(manifest, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
(archive / "manifest-v0.1.json").write_bytes(manifest_raw)
tar_path = runtime / "persona-task-archive-v0.1.tar"
with tarfile.open(tar_path, "w") as tar:
    for item in files:
        info = tarfile.TarInfo(item["path"])
        info.size = item["bytes"]
        info.mode = 0o644
        with (root / item["path"]).open("rb") as stream:
            tar.addfile(info, stream)
    info = tarfile.TarInfo("artifact-manifest-v0.1.json")
    info.size = len(manifest_raw)
    tar.addfile(info, io.BytesIO(manifest_raw))
target = archive / "artifacts-v0.1.zip"
with zipfile.ZipFile(target, "x", compression=zipfile.ZIP_LZMA) as z:
    z.write(tar_path, "artifacts-v0.1.tar")
expected = {item["path"]: item for item in files}
with zipfile.ZipFile(target) as z, z.open("artifacts-v0.1.tar") as stream, tarfile.open(fileobj=stream, mode="r|") as tar:
    for entry in tar:
        raw = tar.extractfile(entry).read()
        if entry.name == "artifact-manifest-v0.1.json":
            assert raw == manifest_raw
        else:
            wanted = expected.pop(entry.name)
            assert len(raw) == wanted["bytes"] and hashlib.sha256(raw).hexdigest() == wanted["sha256"]
assert not expected
tar_path.unlink()
sha = hashlib.sha256(target.read_bytes()).hexdigest()
readme = f"""# Exact task archive v0.1

ZIP SHA-256: `{sha}`. Bytes: {target.stat().st_size}.
Files: {len(files)}. Uncompressed artifact bytes: {sum(item['bytes'] for item in files)}.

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
"""
(archive / "README.md").write_text(readme, encoding="utf-8", newline="\n")
print(json.dumps({"files": len(files), "bytes": target.stat().st_size, "sha256": sha}))
