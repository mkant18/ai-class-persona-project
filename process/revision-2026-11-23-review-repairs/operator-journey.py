"""Exercise and retain the final offline CLI creation and idempotent recovery."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tarfile

root = Path(__file__).resolve().parents[2]
evidence = Path(__file__).parent
run = root / '.chamber-runtime/review-repairs-20261123-final-operator'
if len(sys.argv) > 1:
    label = sys.argv[1]
    if not label.replace('-', '').isalnum():
        raise ValueError('simple run label required')
    evidence = evidence / label
    evidence.mkdir(exist_ok=False)
    run = run.with_name(run.name + '-' + label)

def inventory():
    return {p.relative_to(run).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in run.rglob('*') if p.is_file()}

def invoke(command):
    result = subprocess.run([sys.executable, '-m', 'scripts.chamber_launch', command,
                             '--output', str(run)], cwd=root, capture_output=True, timeout=600)
    (evidence / f'final-{command}.json').write_bytes(result.stdout)
    (evidence / f'final-{command}.stderr.log').write_bytes(result.stderr)
    if result.returncode:
        raise RuntimeError(f'{command} failed: {result.returncode}')
    return json.loads(result.stdout)

created = invoke('agent-synthetic')
before = inventory()
recovered = invoke('agent-recover')
after = inventory()
assert created == recovered
assert before == after, 'Recovery changed persisted run bytes'
assert created['phase'] == 'closed' and created['stages'] == 90
assert created['provider_inference_calls'] == 0
with tarfile.open(evidence / 'final-operator-evidence.tar.xz', 'x:xz') as archive:
    for name in sorted(after):
        archive.add(run / name, arcname=name)
with tarfile.open(evidence / 'final-operator-evidence.tar.xz', 'r:xz') as archive:
    for name, digest in after.items():
        assert hashlib.sha256(archive.extractfile(name).read()).hexdigest() == digest
summary = dict(status='passed', stages=90, provider_inference_calls=0,
               recovery_result_equal=True, recovery_run_bytes_unchanged=True,
               files=after, archive_sha256=hashlib.sha256(
                   (evidence / 'final-operator-evidence.tar.xz').read_bytes()).hexdigest())
(evidence / 'operator-journey.json').write_text(json.dumps(summary, indent=2)+'\n', encoding='utf-8')
print(json.dumps({k: v for k, v in summary.items() if k != 'files'}))
