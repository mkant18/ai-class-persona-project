"""Freeze only this task's stopped runs and qualification; no credentials or launch state."""
import base64
import hashlib
import io
import json
from pathlib import Path
import tarfile
import subprocess
ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).parent

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))

archive_path = HERE / 'repair-evidence.tar.xz'
if archive_path.exists():
    raise RuntimeError('Existing evidence is immutable; use a new version')
results = read(HERE / 'queue-result.json')
if len(results) != 1:
    raise RuntimeError('The authorized fresh case must have recorded outcomes')
excluded_names = {'artifact-manifest.json', 'filing-receipt.json', 'repair-evidence.tar.xz', 'launch.json'}
paths = {p for p in HERE.iterdir() if p.is_file() and p.name not in excluded_names and not p.name.startswith('evidence-part-')}
paths.update(ROOT / name for name in ['task-state.md', 'process/SUMMARY.md', 'process/revision-2026-11-24-brief-position-gateway-diagnostics.md'])
paths.add(ROOT / 'process/chamber01/evidence-v0.1.md')
paths.add(ROOT / 'docs/live-research-desk.md')
paths.update(ROOT / name for name in subprocess.check_output(['git', 'diff', '--name-only'], cwd=ROOT, text=True).splitlines())
qualification = ROOT / '.chamber-runtime/qualification-brief-position-20261124-001'
if not (qualification / 'qualification.json').is_file():
    raise RuntimeError('Native qualification evidence missing')
paths.update(p for p in qualification.rglob('*') if p.is_file())
for result in results:
    run = ROOT / '.chamber-runtime/research-desk/runs' / result['id']
    if read(run / 'status.json')['state'] not in {'complete', 'blocked'}:
        raise RuntimeError('Run still active; no partial snapshot substituted')
    paths.update(p for p in run.rglob('*') if p.is_file() and p.suffix != '.lock')
    paths.add(ROOT / '.chamber-runtime/research-desk/jobs' / (result['id'] + '.json'))
    audit = ROOT / '.chamber-runtime/research-desk/audits' / (result['id'] + '.json')
    if audit.is_file():
        paths.add(audit)
rows = []
with tarfile.open(archive_path, 'x:xz') as tar:
    for path in sorted(paths):
        if path.is_symlink() or not path.resolve().is_relative_to(ROOT) or path.name == 'launch.json' or 'codex-oauth-home' in path.parts:
            raise RuntimeError('Unsafe or unrelated archive path')
        raw = path.read_bytes()
        name = path.relative_to(ROOT).as_posix()
        rows.append({'path': name, 'bytes': len(raw), 'sha256': hashlib.sha256(raw).hexdigest()})
        info = tarfile.TarInfo(name)
        info.size = len(raw)
        tar.addfile(info, io.BytesIO(raw))
    raw = (json.dumps(rows, indent=2) + '\n').encode()
    info = tarfile.TarInfo('ARTIFACT-MANIFEST.json')
    info.size = len(raw)
    tar.addfile(info, io.BytesIO(raw))
with tarfile.open(archive_path, 'r:xz') as tar:
    for row in rows:
        raw = tar.extractfile(row['path']).read()
        assert len(raw) == row['bytes'] and hashlib.sha256(raw).hexdigest() == row['sha256']
        assert (ROOT / row['path']).read_bytes() == raw, 'Source changed during archive freeze'
raw = archive_path.read_bytes()
encoded = base64.b64encode(raw).decode()
pieces = [encoded[i:i+96000] for i in range(0, len(encoded), 96000)]
part_names = []
for index, piece in enumerate(pieces, 1):
    name = f'evidence-part-{index:02}.json'
    value = {'format': 'base64-tar-xz-v1', 'part': index, 'parts': len(pieces),
             'archive_bytes': len(raw), 'archive_sha256': hashlib.sha256(raw).hexdigest(), 'data': piece}
    (HERE / name).write_text(json.dumps(value) + '\n', encoding='utf-8')
    part_names.append(name)
assert base64.b64decode(''.join(read(HERE / name)['data'] for name in part_names)) == raw
manifest = {'base_commit': 'e2640c246003c45c9727ea951ce78725fcff0697', 'archive': archive_path.name,
            'archive_bytes': len(raw), 'archive_sha256': hashlib.sha256(raw).hexdigest(),
            'files': rows, 'parts': part_names, 'archive_readback': 'all members and reconstructed bytes verified',
            'excluded': 'HTTP capabilities/cookies, OAuth state, locks and unrelated runtime data; original runtime retained.'}
(HERE / 'artifact-manifest.json').write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf-8')
print(json.dumps({k: v for k, v in manifest.items() if k != 'files'}))
