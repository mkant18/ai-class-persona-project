"""Freeze this task's exact files and split its archive for Notion read-back."""
import base64
import hashlib
import io
import json
from pathlib import Path
import tarfile

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).parent
FILES = [
    'AGENTS.md', 'docs/README.md', 'docs/chambers.md', 'docs/live-research-desk.md',
    'process/SUMMARY.md', 'prompts/chamber-dispatch.md', 'templates/chamber-case.md',
    'scripts/chamber_forum.py', 'scripts/chamber_runtime.py', 'scripts/chamber_live.py',
    'scripts/chamber_live_provider.py', 'tests/test_chamber_runoff.py',
    'tests/test_chamber_live.py', 'tests/test_chamber_live_provider.py', 'tests/test_chamber_web.py',
    'task-state.md', 'process/revision-2026-11-24-no-self-runoff.md',
]


def main():
    archive = HERE / 'task-evidence.tar.xz'
    if archive.exists():
        raise RuntimeError('Preserve the frozen archive; version a later edition separately')
    paths = [ROOT / name for name in FILES]
    paths += sorted(p for p in HERE.iterdir() if p.is_file() and p.name != 'filing-receipt.json')
    rows = []
    with tarfile.open(archive, 'x:xz') as tar:
        for path in paths:
            raw = path.read_bytes()
            name = path.relative_to(ROOT).as_posix()
            rows.append({'path': name, 'bytes': len(raw), 'sha256': hashlib.sha256(raw).hexdigest()})
            info = tarfile.TarInfo(name)
            info.size = len(raw)
            tar.addfile(info, io.BytesIO(raw))
    with tarfile.open(archive, 'r:xz') as tar:
        for row in rows:
            raw = tar.extractfile(row['path']).read()
            assert len(raw) == row['bytes'] and hashlib.sha256(raw).hexdigest() == row['sha256']
    raw = archive.read_bytes()
    encoded = base64.b64encode(raw).decode('ascii')
    pieces = [encoded[i:i + 48000] for i in range(0, len(encoded), 48000)]
    parts = []
    for number, data in enumerate(pieces, 1):
        part = {'encoding': 'base64', 'archive': archive.name, 'part': number, 'parts': len(pieces),
                'archive_sha256': hashlib.sha256(raw).hexdigest(), 'data': data}
        name = 'evidence-part-' + str(number).zfill(2) + '.json'
        (HERE / name).write_text(json.dumps(part, indent=2) + '\n', encoding='utf-8')
        parts.append(name)
    assert base64.b64decode(''.join(json.loads((HERE / name).read_text())['data'] for name in parts)) == raw
    manifest = {'base_commit': 'a6bc975', 'archive': archive.name, 'archive_bytes': len(raw),
                'archive_sha256': hashlib.sha256(raw).hexdigest(), 'files': rows, 'parts': parts,
                'member_readback': 'all exact bytes/hashes verified', 'parts_reconstruction': 'exact archive bytes verified'}
    (HERE / 'artifact-manifest.json').write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf-8')
    print(json.dumps({'archive_bytes': len(raw), 'files': len(rows), 'parts': len(parts)}))


if __name__ == '__main__':
    main()
