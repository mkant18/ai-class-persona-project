"""Read-only assertions against this launch's retained artifacts."""
from pathlib import Path
import hashlib
import json

root = Path(__file__).resolve().parent
repo = root.parents[1]
run = root / 'synthetic-001'
image = json.loads((root / 'build.txt').read_text(encoding='utf-8-sig'))['image']
assert (root / 'exit-code.txt').read_text().strip() == '0'
assert (root / 'secure-gate-exit.txt').read_text().strip() == '1'
isolation = json.loads((run / 'isolation.json').read_text())
assert isolation['status'] == 'passed' and isolation['image_id'] == image
summary = []
for branch, phase, calls in (('', 'closed', 26), ('abstention', 'closed', 6), ('deadlock', 'deadlocked', 3)):
    path = run / branch
    result = json.loads((path / 'result.json').read_text(encoding='utf-8'))
    assert (result['phase'], result['generations'], result['replay']) == (phase, calls, 'passed')
    assert result['tally']['denominator'] == 3 and result['image'] == image
    for name, digest in result['implementation'].items():
        assert hashlib.sha256((repo / name).read_bytes()).hexdigest() == digest, name
    completions = list((path / 'stages').glob('*/attempt-*/completion.json'))
    assert len(completions) == calls
    for p in completions:
        receipt = json.loads(p.read_text(encoding='utf-8'))['gateway']
        assert (receipt['auth'], receipt['model'], receipt['completionStatus']) == ('chatgpt', 'gpt-6-sol', 'completed')
        assert receipt['tools'] == 0 and receipt['freshThread'] is True
    assert not list((path / 'stages').glob('*/attempt-02'))
    summary.append({'branch': branch or 'main', 'phase': phase, 'generations': calls, 'replay': 'passed', 'denominator': 3})
print(json.dumps({'status': 'passed', 'image': image, 'generations': 35, 'format_retries': 0, 'branches': summary}, indent=2))
