"""Verify delivery parts and restore the exact frozen ZIP into a fresh directory."""
import hashlib
import io
import json
import lzma
from pathlib import Path
import sys
import zipfile

base = Path(__file__).resolve().parent / 'archive'
manifest = json.loads((base / 'delivery-manifest-v0.1.json').read_text())
pieces = []
for part in manifest['parts']:
    raw = (base / part['file']).read_bytes()
    assert hashlib.sha256(raw).hexdigest() == part['sha256']
    with zipfile.ZipFile(io.BytesIO(raw)) as archive:
        pieces.append(archive.read(part['member']))
payload = b''.join(pieces)
assert hashlib.sha256(payload).hexdigest() == manifest['payload_sha256']
original = lzma.decompress(payload)
assert hashlib.sha256(original).hexdigest() == manifest['original_sha256']
with zipfile.ZipFile(io.BytesIO(original)) as archive:
    inventory = json.loads(archive.read('manifest-v0.1.json'))
    for entry in inventory['files']:
        data = archive.read(entry['path'])
        assert len(data) == entry['bytes'] and hashlib.sha256(data).hexdigest() == entry['sha256']
output = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[2] / '.chamber-runtime/persona-agent-restored-archive'
output.mkdir(parents=True, exist_ok=False)
(output / 'artifacts-v0.1.zip').write_bytes(original)
print(json.dumps(dict(status='pass', files=len(inventory['files']), bytes=len(original),
                     sha256=manifest['original_sha256'], output=str(output))))
