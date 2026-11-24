"""Freeze exact source, terminal run and verification bytes; never include launch/OAuth state.

Adapted from the previous web verification packager. Run only after cases and
checks stop writing. Explicit run IDs prevent collecting unrelated local data.
"""
import base64
import hashlib
import io
import json
from pathlib import Path
import subprocess
import tarfile

folder = Path(__file__).resolve().parent
root = folder.parents[1]
baseline = '4f75c5511276655c5a2235bfaa458072f33ed158'
run_ids = ['live-84ed06ae368d469bbedc33452a945f0e',
           'live-e4ce27cbc5c5ddc94ae8bc5e1fc3660b',
           'live-fadff181ea7d5ae5735390e719fa39a6',
           'live-6dc27c72c4b643ad276b554ef62aac40']
changed = subprocess.check_output(['git', 'diff', '--name-only', '--diff-filter=ACMRT', baseline], cwd=root).decode().splitlines()
changed += subprocess.check_output(['git', 'ls-files', '--others', '--exclude-standard'], cwd=root).decode().splitlines()
paths = {root / name for name in changed if not name.startswith('.skillopt-sleep/')}
paths.update(p for p in folder.rglob('*') if p.is_file())
evidence = root / '.chamber-runtime/live-web-20261124'
paths.update(p for p in evidence.rglob('*') if p.is_file())
for ident in run_ids:
    run = root / '.chamber-runtime/research-desk/runs' / ident
    state = json.loads((run / 'status.json').read_text(encoding='utf-8'))['state']
    if state not in {'complete', 'blocked'}:
        raise RuntimeError(f'{ident} is still writing; no incomplete snapshot substituted')
    paths.update(p for p in run.rglob('*') if p.is_file())
    paths.add(root / '.chamber-runtime/research-desk/jobs' / (ident + '.json'))
    audit = root / '.chamber-runtime/research-desk/audits' / (ident + '.json')
    if audit.is_file():
        paths.add(audit)
excluded = {'artifact-manifest.json', 'filing-receipt.json', 'live-evidence.tar.xz', 'launch.json'}
paths = sorted(p for p in paths if p.is_file() and p.name not in excluded
               and not p.name.startswith('evidence-part-') and '__pycache__' not in p.parts
               and p.suffix != '.lock' and 'codex-oauth-home' not in p.parts)
rows = []
with tarfile.open(folder / 'live-evidence.tar.xz', 'x:xz') as archive:
    for path in paths:
        if path.is_symlink() or not path.resolve().is_relative_to(root):
            raise RuntimeError('Evidence path is linked or outside the project')
        raw = path.read_bytes()
        name = path.relative_to(root).as_posix()
        rows.append(dict(path=name, size=len(raw), sha256=hashlib.sha256(raw).hexdigest()))
        info = tarfile.TarInfo(name)
        info.size, info.mode = len(raw), 0o644
        archive.addfile(info, io.BytesIO(raw))
    manifest = json.dumps(rows, indent=2).encode() + b'\n'
    info = tarfile.TarInfo('ARTIFACT-MANIFEST.json')
    info.size = len(manifest)
    archive.addfile(info, io.BytesIO(manifest))
(folder / 'artifact-manifest.json').write_bytes(manifest)
with tarfile.open(folder / 'live-evidence.tar.xz', 'r:xz') as archive:
    for row in rows:
        raw = archive.extractfile(row['path']).read()
        assert len(raw) == row['size'] and hashlib.sha256(raw).hexdigest() == row['sha256']
        assert hashlib.sha256((root / row['path']).read_bytes()).hexdigest() == row['sha256'], 'Source changed while freezing'
raw = (folder / 'live-evidence.tar.xz').read_bytes()
sha = hashlib.sha256(raw).hexdigest()
chunks = [raw[i:i+100_000] for i in range(0, len(raw), 100_000)]
for index, chunk in enumerate(chunks, 1):
    data = dict(format='base64-tar-xz-parts-v1', archive_sha256=sha, archive_size=len(raw),
                part=index, parts=len(chunks), data=base64.b64encode(chunk).decode())
    (folder / f'evidence-part-{index:02}.json').write_text(json.dumps(data)+'\n', encoding='utf-8', newline='\n')
print(json.dumps(dict(files=len(rows), archive_size=len(raw), sha256=sha, parts=len(chunks))))
