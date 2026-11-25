"""Explicit inspected recovery; existing supervisor policy, no repeated accepted calls.

Run once from the repository root. Preserve the stopped store before opening it.
No implementation, qualification, HTTP recovery flag or retry bound is changed.
"""
import hashlib
import io
import json
from pathlib import Path
import sys
import tarfile
import time

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).parent
sys.path.insert(0, str(ROOT))
from scripts.chamber_live import LiveChamber
from scripts.chamber_live_provider import QualifiedProvider, ROUTE

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))

ident = read(HERE / 'q5-submission.json')['id']
run_path = ROOT / '.chamber-runtime/research-desk/runs' / ident
snapshot = HERE / 'q5-interrupted-store.tar.xz'
if snapshot.exists():
    raise RuntimeError('Recovery already prepared; inspect receipts, never blindly repeat')
assert read(run_path / 'status.json')['state'] == 'blocked'
rows = {}
for line in (run_path / 'supervisor/attempts.jsonl').read_text(encoding='utf-8').splitlines():
    row = json.loads(line)
    rows[row['attempt_id']] = row
assert len(rows) == 57 and sum(r['state'] == 'broker-applied' for r in rows.values()) == 54
for key, row in rows.items():
    if row['state'] != 'broker-applied':
        assert row['state'] == 'failed' and row['failure'] == 'output-fields-mismatch'
        assert row['live_failure'] == 'required-sections-missing'
        assert key.endswith('-1') and rows[key[:-1] + '2']['state'] == 'broker-applied'
provider = QualifiedProvider()
provider.admit(ROUTE)
files = [p for p in run_path.rglob('*') if p.is_file() and p.suffix != '.lock']
files.append(ROOT / '.chamber-runtime/research-desk/jobs' / (ident + '.json'))
manifest = []
with tarfile.open(snapshot, 'x:xz') as archive:
    for path in sorted(files):
        assert not path.is_symlink() and path.resolve().is_relative_to(ROOT)
        raw = path.read_bytes()
        name = path.relative_to(ROOT).as_posix()
        manifest.append({'path': name, 'bytes': len(raw), 'sha256': hashlib.sha256(raw).hexdigest()})
        info = tarfile.TarInfo(name)
        info.size = len(raw)
        archive.addfile(info, io.BytesIO(raw))
with tarfile.open(snapshot, 'r:xz') as archive:
    for row in manifest:
        raw = archive.extractfile(row['path']).read()
        assert raw == (ROOT / row['path']).read_bytes()
(HERE / 'q5-interrupted-manifest.json').write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf-8')
for suffix in ('packet.json', 'submission.json'):
    (HERE / ('q5-recovery-' + suffix)).write_bytes((HERE / ('q5-' + suffix)).read_bytes())
calls = []
last = None
def progress(value):
    global last
    current = {k: value.get(k) for k in ('state', 'phase', 'round', 'completed_stages', 'stage', 'error')}
    if current != last:
        current['observed_at_epoch'] = time.time()
        with (HERE / 'q5-recovery-progress.jsonl').open('a', encoding='utf-8') as stream:
            stream.write(json.dumps(current) + '\n')
        print(json.dumps(current), flush=True)
        last = {k: v for k, v in current.items() if k != 'observed_at_epoch'}

def factory(route):
    assert run.serial >= 55, 'Accepted/repaired historical stage attempted a new model call'
    calls.append(run.serial)
    return provider.factory(route)

run = LiveChamber(run_path, resume=True, non_secure=True, provider_factory=factory,
                  route_admission=provider.admit, progress=progress)
try:
    result = run.run()
finally:
    run.close()
    receipt = {'run_id': ident, 'snapshot': snapshot.name,
               'snapshot_sha256': hashlib.sha256(snapshot.read_bytes()).hexdigest(),
               'prior_attempts': 57, 'prior_accepted': 54, 'new_provider_stage_serials': calls,
               'unchanged_implementation': True, 'http_recovery_flag_unchanged': True,
               'qualification_checked_normally': True,
               'state': read(run_path / 'status.json')['state']}
    (HERE / 'q5-recovery-receipt.json').write_text(json.dumps(receipt, indent=2) + '\n', encoding='utf-8')
print(json.dumps({'recovery_complete': result['phase'], 'new_provider_calls': len(calls)}), flush=True)
