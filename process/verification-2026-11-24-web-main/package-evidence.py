"""Freeze changed source and exact repair evidence into bounded Notion attachments."""
import base64
import hashlib
import io
import json
from pathlib import Path
import subprocess
import tarfile

folder = Path(__file__).resolve().parent
root = folder.parents[1]
baseline = '1078af3e3be43ba668ad8377dcc89532161a7950'
changed = subprocess.check_output(['git', 'diff', '--name-only', '--diff-filter=ACMRT', baseline], cwd=root).decode().splitlines()
changed += subprocess.check_output(['git', 'ls-files', '--others', '--exclude-standard'], cwd=root).decode().splitlines()
paths = {root / name for name in changed if not name.startswith('.skillopt-sleep/')}
paths.update(p for p in folder.rglob('*') if p.is_file())
excluded = {'artifact-manifest.json', 'filing-receipt.json', 'web-evidence.tar.xz'}
paths = sorted(p for p in paths if p.is_file() and p.name not in excluded
               and not p.name.startswith('evidence-part-') and '__pycache__' not in p.parts)
rows = []
with tarfile.open(folder / 'web-evidence.tar.xz', 'x:xz') as archive:
    for path in paths:
        raw = path.read_bytes()
        name = path.relative_to(root).as_posix()
        rows.append(dict(path=name, size=len(raw), sha256=hashlib.sha256(raw).hexdigest()))
        info = tarfile.TarInfo(name)
        info.size = len(raw)
        info.mode = 0o644
        archive.addfile(info, io.BytesIO(raw))
    manifest = json.dumps(rows, indent=2).encode() + b'\n'
    info = tarfile.TarInfo('ARTIFACT-MANIFEST.json')
    info.size = len(manifest)
    archive.addfile(info, io.BytesIO(manifest))
(folder / 'artifact-manifest.json').write_bytes(manifest)
with tarfile.open(folder / 'web-evidence.tar.xz', 'r:xz') as archive:
    for row in rows:
        raw = archive.extractfile(row['path']).read()
        assert len(raw) == row['size'] and hashlib.sha256(raw).hexdigest() == row['sha256']
raw = (folder / 'web-evidence.tar.xz').read_bytes()
sha = hashlib.sha256(raw).hexdigest()
chunks = [raw[i:i+100_000] for i in range(0, len(raw), 100_000)]
for index, chunk in enumerate(chunks, 1):
    data = dict(format='base64-tar-xz-parts-v1', archive_sha256=sha, archive_size=len(raw),
                part=index, parts=len(chunks), data=base64.b64encode(chunk).decode())
    (folder / f'evidence-part-{index:02}.json').write_text(json.dumps(data)+'\n', encoding='utf-8', newline='\n')
print(json.dumps(dict(files=len(rows), archive_size=len(raw), sha256=sha, parts=len(chunks))))
