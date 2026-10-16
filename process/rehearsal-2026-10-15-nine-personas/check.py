"""Verify all nine accepted outputs, frozen identities and unchanged baselines."""
from pathlib import Path
import hashlib
import json

root = Path(__file__).resolve().parent
repo = root.parents[1]
attempt = root / 'attempt-002'
result = json.loads((attempt / 'result.json').read_text(encoding='utf-8'))
manifest = json.loads((attempt / 'manifest.json').read_text(encoding='utf-8'))
assert result['requested'] == result['completed'] == 9
assert len(set(manifest['roster'])) == 9
assert hashlib.sha256((root / 'run.py').read_bytes()).hexdigest() == manifest['driver_sha256']
for name, digest in manifest['implementation'].items():
    assert hashlib.sha256((repo / name).read_bytes()).hexdigest() == digest
rows = []
for item in manifest['frozen']:
    slug = item['persona']
    path = attempt / 'frozen' / slug
    for name, digest in item['files'].items():
        assert hashlib.sha256((path / name).read_bytes()).hexdigest() == digest
        assert (repo / 'personas/nine-composites' / slug / name).read_bytes() == (path / name).read_bytes()
    dispatch = json.loads((path / 'dispatch.json').read_text(encoding='utf-8'))
    assert hashlib.sha256(dispatch['prompt'].encode()).hexdigest() == dispatch['prompt_sha256']
    assert len(dispatch['prompt']) <= 30000
    assert sum(dispatch['prompt'].count('# ' + title) for title in (
        'Builders —', 'Displaced —', 'Disruptors —', 'Environmental Critics —',
        'Geopolitical Hawks —', 'Humanists —', 'Power Critics —',
        'Safety Community —', 'Truth Defenders —')) == 1
    accepted = json.loads((path / 'accepted.json').read_text(encoding='utf-8'))
    completion = json.loads((path / 'completion.json').read_text(encoding='utf-8'))
    assert accepted['persona'] == slug and json.loads(completion['text'])['body'] == accepted['body']
    for section in ('Position', 'Mechanism', 'Strongest objection', 'Evidence limits', 'Methods'):
        assert section in accepted['body']
    receipt = completion['gateway']
    assert receipt['model'] == 'gpt-6-sol' and receipt['auth'] == 'chatgpt'
    assert receipt['completionStatus'] == 'completed' and receipt['freshThread'] is True
    assert receipt['tools'] == receipt['instructionSources'] == receipt['mcpServers'] == receipt['environments'] == 0
    assert receipt['transportBytes'] <= receipt['transportLimitBytes'] == 2000000
    rows.append({'persona': slug, 'status': 'completed', 'transport_bytes': receipt['transportBytes'],
                 'body_characters': len(accepted['body'])})
print(json.dumps({'status': 'passed', 'completed': 9, 'results': rows,
                  'scope': 'Nine initial answers in sequential fresh contexts; no hearing, ballots or representative consensus',
                  'secure': False}, indent=2))
