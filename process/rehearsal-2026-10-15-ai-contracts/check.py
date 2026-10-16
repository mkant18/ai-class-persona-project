"""Audit actual rehearsal output, preserving substantive and format deviations."""
from pathlib import Path
import hashlib
import json

root = Path(__file__).resolve().parent
repo = root.parents[1]
run = root / 'attempt-001'
result = json.loads((run / 'result.json').read_text(encoding='utf-8'))
manifest = json.loads((root / 'manifest.json').read_text(encoding='utf-8'))
assert (root / 'exit-code.txt').read_text().strip() == '0'
assert result['phase'] == 'closed' and result['replay'] == 'passed'
assert result['generations'] == 26 and result['tally']['denominator'] == 3
assert hashlib.sha256((root / 'run.py').read_bytes()).hexdigest() == manifest['driver_sha256']
for name, digest in result['implementation'].items():
    assert hashlib.sha256((repo / name).read_bytes()).hexdigest() == digest
stages = list((run / 'stages').glob('*/attempt-*/completion.json'))
ballots = list((run / 'sealed-ballots').glob('*/completion.json'))
assert len(stages) == 23 and len(ballots) == 3
assert not list(run.rglob('attempt-02'))
overlength = []
for path in stages + ballots:
    completion = json.loads(path.read_text(encoding='utf-8'))
    receipt = completion['gateway']
    assert (receipt['model'], receipt['auth'], receipt['completionStatus']) == ('gpt-6-sol', 'chatgpt', 'completed')
    value = json.loads(completion['text'])
    words = len(value['body'].split())
    if words > 90:
        overlength.append({'path': path.relative_to(root).as_posix(), 'whitespace_word_count': words})
for path in (run / 'stages').glob('*/prompt.json'):
    packet = json.loads(path.read_text(encoding='utf-8'))
    if packet['phase'] == 'initial':
        assert not any(e['kind'] in {'initial', 'clerk-note'} for e in packet['visible'])
    if packet['phase'] == 'argument':
        assert not any(e['kind'] in {'argument', 'candidate'} and e['round'] == packet['round'] and e['actor'] != packet['actor'] for e in packet['visible'])
for path in (run / 'sealed-ballots').glob('*/prompt.json'):
    packet = json.loads(path.read_text(encoding='utf-8'))
    assert not any(e['kind'] == 'ballot' for e in packet['visible'])
print(json.dumps({'workflow': 'passed', 'model_calls': 26, 'format_retries': 0,
                  'fresh_context_scope': 'same model, generic roles; not population evidence or independently varied personas',
                  'word_limit': 'failed' if overlength else 'passed', 'overlength': overlength,
                  'content_review': 'One concurrence calls combined-time difference lawyer-hour saving; unsupported given unspecified processing labor. No finding retained as fact.'}, indent=2))
