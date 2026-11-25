"""Archive stopped hearing evidence only; exclude credentials and HTTP capabilities."""
import base64
import hashlib
import io
import json
from pathlib import Path
import tarfile

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).parent

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))

archive = HERE / 'hearing-evidence.tar.xz'
if archive.exists():
    raise RuntimeError('Existing evidence is immutable; use a new version')
results = read(HERE / 'completion-result.json')
if len(results) != 5:
    raise RuntimeError('All five requested hearings require recorded outcomes before final freeze')
excluded = {'artifact-manifest.json', 'filing-receipt.json', archive.name, 'launch.json'}
paths = {p for p in HERE.iterdir() if p.is_file() and p.name not in excluded and not p.name.startswith('evidence-part-')}
paths.update(ROOT / name for name in ('.gitattributes', 'task-state.md', 'process/SUMMARY.md',
    'process/setup-2026-11-25-hiring-cycle.md', 'docs/SUMMARY.md',
    'docs/reading-and-storage.md', 'docs/gitbook-metadata.md', 'overview/README.md',
    'docs/live-research-desk.md', 'docs/chambers.md'))
qualification = Path(read(HERE / 'provider-admission.json')['qualification']['evidence'])
paths.update(p for p in qualification.rglob('*') if p.is_file())
for result in results:
    run = ROOT / '.chamber-runtime/research-desk/runs' / result['id']
    if read(run / 'status.json')['state'] not in {'complete', 'blocked'}:
        raise RuntimeError('Run still active; no partial evidence freeze')
    paths.update(p for p in run.rglob('*') if p.is_file() and p.suffix != '.lock')
    paths.add(ROOT / '.chamber-runtime/research-desk/jobs' / (result['id'] + '.json'))
rows = []
with tarfile.open(archive, 'x:xz') as tar:
    for path in sorted(paths):
        if path.is_symlink() or not path.resolve().is_relative_to(ROOT) or path.name == 'launch.json' or 'codex-oauth-home' in path.parts:
            raise RuntimeError('Unsafe archive path')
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
with tarfile.open(archive, 'r:xz') as tar:
    for row in rows:
        raw = tar.extractfile(row['path']).read()
        assert len(raw) == row['bytes'] and hashlib.sha256(raw).hexdigest() == row['sha256']
        assert (ROOT / row['path']).read_bytes() == raw, 'Artifact changed during freeze'
raw = archive.read_bytes()
encoded = base64.b64encode(raw).decode()
pieces = [encoded[i:i+96000] for i in range(0, len(encoded), 96000)]
parts = []
for index, piece in enumerate(pieces, 1):
    name = f'evidence-part-{index:02}.json'
    value = {'format': 'base64-tar-xz-v1', 'part': index, 'parts': len(pieces),
             'archive_bytes': len(raw), 'archive_sha256': hashlib.sha256(raw).hexdigest(), 'data': piece}
    (HERE / name).write_text(json.dumps(value) + '\n', encoding='utf-8')
    parts.append(name)
assert base64.b64decode(''.join(read(HERE / name)['data'] for name in parts)) == raw
manifest = {'base_commit': '3d849336101c9d940f7acb3301f8c5e2e17c3181',
    'preparation_commit': '74a871bad663cac843ac7226add1ea0692964fdf',
    'archive': archive.name, 'archive_bytes': len(raw), 'archive_sha256': hashlib.sha256(raw).hexdigest(),
    'files': rows, 'parts': parts, 'archive_readback': 'every member and reconstructed byte checked',
    'excluded': 'HTTP launch capabilities/cookies, OAuth state, locks and unrelated runtime data; original stores retained'}
(HERE / 'artifact-manifest.json').write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf-8')
print(json.dumps({k: v for k, v in manifest.items() if k != 'files'}))
