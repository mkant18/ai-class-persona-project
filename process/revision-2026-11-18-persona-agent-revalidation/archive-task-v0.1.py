"""Freeze exact current source, task records and synthetic evidence, without credentials."""
import hashlib
import json
from pathlib import Path
import zipfile

ROOT = Path(__file__).resolve().parents[2]
TASK = Path(__file__).resolve().parent
DEST = TASK / 'archive'
DEST.mkdir(exist_ok=False)
paths = set()
for name in ('scripts', 'tests', 'agents', 'workflows', 'schemas', 'docs'):
    paths.update(p for p in (ROOT / name).rglob('*') if p.is_file()
                 and p.suffix in {'.py', '.md', '.json', '.html', '.js', '.css'})
paths.update(p for p in (ROOT / 'runtime').rglob('*') if p.is_file())
paths.update((ROOT / '.codex/agents').glob('*.toml'))
paths.update(ROOT / p for p in ('AGENTS.md', 'task-state.md', '.gitattributes', 'gitbook-docs.yaml',
    'process/SUMMARY.md',
    'process/revision-2026-11-18-persona-agent-revalidation.md',
    'process/setup-2026-11-17-persona-agent-worktree/session-prompt-v0.1.md',
    'process/setup-2026-10-15-secure-runtime/sol/native-text-catalog.json',
    'process/chamber01/run_case.py',
    'personas/roster-adoption-2026-10-15.md'))
paths.update(p for p in (ROOT / 'process/chamber01/frozen-personas').rglob('*') if p.is_file())
paths.update((ROOT / 'personas/nine-composites').glob('*/card-v0.1.md'))
paths.update(p for p in TASK.rglob('*') if p.is_file() and not p.is_relative_to(DEST)
             and not p.name.startswith(('filing-receipt', 'archive-build')))
for run in (ROOT / '.chamber-runtime').glob('revalidation-*'):
    paths.update(p for p in run.rglob('*') if p.is_file() and '__pycache__' not in p.parts)
entries = []
with zipfile.ZipFile(DEST / 'artifacts-v0.1.zip', 'x', zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
    for path in sorted(paths):
        if path.is_symlink() or '__pycache__' in path.parts:
            raise RuntimeError('Unexpected archive source: ' + str(path))
        data = path.read_bytes()
        name = path.relative_to(ROOT).as_posix()
        entries.append(dict(path=name, bytes=len(data), sha256=hashlib.sha256(data).hexdigest()))
        archive.writestr(name, data)
    manifest = dict(version='0.1', files=entries,
                    scope='Exact current sources/task records and retained synthetic evidence. No auth homes or credentials.')
    archive.writestr('manifest-v0.1.json', json.dumps(manifest, indent=2) + '\n')
(DEST / 'manifest-v0.1.json').write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf-8')
with zipfile.ZipFile(DEST / 'artifacts-v0.1.zip') as archive:
    for entry in entries:
        data = archive.read(entry['path'])
        assert len(data) == entry['bytes'] and hashlib.sha256(data).hexdigest() == entry['sha256']
data = (DEST / 'artifacts-v0.1.zip').read_bytes()
print(json.dumps(dict(files=len(entries), uncompressed_bytes=sum(e['bytes'] for e in entries),
                     archive_bytes=len(data), sha256=hashlib.sha256(data).hexdigest(), roundtrip='pass')))
