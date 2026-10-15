"""Freeze task-owned bytes; exclude archive/receipts and unrelated local state."""
import base64
import gzip
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
EVIDENCE = Path(__file__).resolve().parent
DEST = EVIDENCE / 'archive'
files = [ROOT / p for p in (
    'docs/README.md', 'docs/SUMMARY.md', 'docs/chamber-oauth-launch.md',
    'docs/chamber-runtime.md', 'docs/chambers.md', 'docs/chamber-operator.md',
    'scripts/chamber_gateway.py', 'scripts/chamber_isolation.py',
    'scripts/chamber_launch.py', 'tests/test_chamber_gateway.py',
    'tests/test_chamber_isolation.py', 'tests/test_chamber_launch.py',
    'process/SUMMARY.md', 'process/setup-2026-10-15-secure-runtime.md')]
files += list((ROOT / 'runtime/chamber-worker').rglob('*'))
files += list(EVIDENCE.rglob('*'))
files = sorted({p for p in files if p.is_file() and DEST not in p.parents
                and '__pycache__' not in p.parts and p.suffix != '.pyc'},
               key=lambda p: p.relative_to(ROOT).as_posix())
entries = []
for p in files:
    data = p.read_bytes()
    entries.append(dict(path=p.relative_to(ROOT).as_posix(), size=len(data),
                        sha256=hashlib.sha256(data).hexdigest(),
                        base64=base64.b64encode(data).decode('ascii')))
raw = json.dumps(dict(format='exact-file-map-v1', files=entries),
                 ensure_ascii=True, separators=(',', ':')).encode()
packed = gzip.compress(raw, mtime=0)
encoded = base64.b64encode(packed).decode('ascii')
DEST.mkdir(exist_ok=False)
parts = [encoded[i:i+70000] for i in range(0, len(encoded), 70000)]
for n, part in enumerate(parts, 1):
    (DEST / f'part-{n:03}.md').write_text(
        f'# Exact archive part {n} of {len(parts)}\n\n```text\n{part}\n```\n', encoding='utf-8')
manifest = dict(format='exact-file-map-v1', file_count=len(entries),
                raw_sha256=hashlib.sha256(raw).hexdigest(),
                gzip_sha256=hashlib.sha256(packed).hexdigest(),
                parts=[dict(path=f'part-{n:03}.md', chars=len(part),
                            sha256=hashlib.sha256(part.encode()).hexdigest())
                       for n, part in enumerate(parts, 1)],
                files=[{k:v for k,v in e.items() if k != 'base64'} for e in entries])
(DEST / 'manifest.json').write_text(json.dumps(manifest, indent=2)+'\n', encoding='utf-8')
(DEST / 'index.md').write_text(
    '# Exact secure-runtime archive v0.1\n\n'
    'Concatenate fenced text from numbered parts in order; base64-decode, then gzip-decompress. '
    'Result is UTF-8 JSON exact-file-map-v1: each file has path, size, SHA-256 and base64 bytes. '
    'Validate every decoded file against size/hash before use. No extraction outside a chosen empty directory. '
    'Archive excludes itself and subsequent filing receipts.\n\n'
    '[Full file/hash manifest](manifest.json)\n\n'+
    '\n'.join(f'* [Part {n}](part-{n:03}.md)' for n in range(1,len(parts)+1))+'\n', encoding='utf-8')
restored = json.loads(gzip.decompress(base64.b64decode(''.join(parts))))
assert restored['files'] == entries
for entry in restored['files']:
    data = base64.b64decode(entry['base64'])
    assert len(data) == entry['size']
    assert hashlib.sha256(data).hexdigest() == entry['sha256']
print(json.dumps(dict(files=len(entries), parts=len(parts), compressed_bytes=len(packed),
                      exact_roundtrip='passed')))
