"""Package the byte-exact archive within Notion's per-file limit; no bytes discarded."""
import hashlib
import json
from pathlib import Path
import zipfile

task = Path(__file__).resolve().parent
base = task / 'archive'
original = base / 'artifacts-v0.1.zip'
payload = base / 'payload-v0.1.zip.xz'
data = payload.read_bytes()
info = dict(original_sha256=hashlib.sha256(original.read_bytes()).hexdigest(),
            original_bytes=original.stat().st_size, payload_sha256=hashlib.sha256(data).hexdigest(),
            payload_bytes=len(data), method='concatenate fixed-order payload pieces, LZMA decompress, verify original ZIP and every member')
parts = []
for offset in range(0, len(data), 15 * 1024 * 1024):
    number = len(parts) + 1
    name = f'delivery-part-{number:03}.zip'
    member = f'payload.part-{number:03}'
    target = base / name
    with zipfile.ZipFile(target, 'x', zipfile.ZIP_STORED) as archive:
        archive.writestr(member, data[offset:offset + 15 * 1024 * 1024])
        archive.writestr('package-info-v0.1.json', json.dumps(info, indent=2) + '\n')
        for source in ('package-delivery-v0.1.py', 'restore-archive-v0.1.py', 'archive-build-v0.1.log', 'compression-v0.1.log'):
            archive.writestr(source, (task / source).read_bytes())
    assert target.stat().st_size < 20 * 1024 * 1024
    parts.append(dict(file=name, member=member, bytes=target.stat().st_size,
                      sha256=hashlib.sha256(target.read_bytes()).hexdigest()))
manifest = dict(info, parts=parts)
(base / 'delivery-manifest-v0.1.json').write_bytes((json.dumps(manifest, indent=2) + '\n').encode())
# Preserve packaging intermediates locally, outside the publication and synthetic run scan.
root = task.parents[1].resolve()
retained = (root / '.chamber-runtime/persona-agent-packaging').resolve()
assert retained.is_relative_to(root / '.chamber-runtime')
retained.mkdir(exist_ok=False)
for path in (original, payload):
    path.rename(retained / path.name)
print(json.dumps(dict(status='pass', parts=parts, intermediate_location=str(retained), **info)))
