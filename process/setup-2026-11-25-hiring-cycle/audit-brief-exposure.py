"""Read-only exposure check against immutable native brief-stage prompts."""
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).parent
for key in sys.argv[1:] or ['q1', 'q2', 'q3', 'q4', 'q5']:
    data = json.loads((HERE / (key + '-terminal-http.json')).read_text(encoding='utf-8'))
    if data['state'] != 'complete':
        raise RuntimeError('Only stopped complete cases are audited')
    run = ROOT / '.chamber-runtime/research-desk/runs' / data['id']
    briefs = [e for e in data['events'] if e['kind'] == 'brief']
    rows = []
    for brief in briefs:
        slug = brief['actor'].removeprefix('justice-')
        stage = 'winning-brief' if brief['body']['kind'] == 'winning' else 'separate-brief'
        path = run / 'bundles' / f'justice.{stage}.{slug}' / 'prompt.txt'
        prompt = path.read_text(encoding='utf-8')
        seen = []
        for prior in briefs:
            if prior['id'] >= brief['id']:
                continue
            text = prior['body']['text']
            needles = (text, json.dumps(text, ensure_ascii=False)[1:-1], json.dumps(text, ensure_ascii=True)[1:-1])
            if any(needle in prompt for needle in needles):
                seen.append({'actor': prior['actor'], 'event_id': prior['id'], 'kind': prior['body']['kind']})
        rows.append({'actor': brief['actor'], 'event_id': brief['id'],
            'frozen_prompt_sha256': hashlib.sha256(path.read_bytes()).hexdigest(),
            'prior_complete_briefs_in_frozen_prompt': seen})
    result = {'run_id': data['id'], 'method': 'Exact entire prior brief text, raw or JSON-escaped, matched against frozen prompt. Establishes exposure, not cognitive influence.', 'rows': rows}
    destination = HERE / (key + '-brief-exposure-check.json')
    if destination.exists():
        assert json.loads(destination.read_text(encoding='utf-8')) == result, 'Existing verification differs; preserve and version'
    else:
        destination.write_text(json.dumps(result, indent=2) + '\n', encoding='utf-8')
    print(json.dumps({'question': key, 'earlier_full_briefs_per_author': [len(r['prior_complete_briefs_in_frozen_prompt']) for r in rows]}))
