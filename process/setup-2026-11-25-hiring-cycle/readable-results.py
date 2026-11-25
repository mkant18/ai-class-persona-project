"""Produce paired ballots and full briefs from terminal HTTP evidence, without inference."""
import json
from pathlib import Path
import sys

HERE = Path(__file__).parent
for key in sys.argv[1:] or ['q1', 'q2', 'q3', 'q4', 'q5']:
    data = json.loads((HERE / (key + '-terminal-http.json')).read_text(encoding='utf-8'))
    if data['state'] != 'complete':
        raise RuntimeError('Only complete hearings have a final reading edition')
    events = data['events']
    tallies = [e['body'] for e in events if e['kind'] == 'tally']
    final = tallies[-1]
    candidates = {e['body']['id']: e['body']['answer'] for e in events if e['kind'] == 'candidate'}
    parts = [f'# {key.upper()}: full briefs and vote explanations', '',
        'NON-SECURE AI-generated discussion; not a finding, probability estimate or human verification.', '',
        'Each ballot is constrained by the no-self rule. Read the author’s full Position independently of that ballot.', '',
        f"Run: `{data['id']}`. Accepted stages: {data['completed_stages']}.", '',
        '[Question and evidence](questions.md) · [Exact transcript](' + key + '-transcript.md)', '',
        '## Selected answer', '', candidates.get(final['answer'], 'No majority answer.'), '',
        '## Procedural tallies', '']
    for index, tally in enumerate(tallies, 1):
        parts.append(f"Ballot {index}: denominator {tally['denominator']}; " + ', '.join(f'{k}: {v}' for k,v in tally['counts'].items()) + '.')
    parts.append('')
    briefs = [e for e in events if e['kind'] == 'brief']
    for brief in briefs:
        actor = brief['actor']
        parts.extend([f"## {actor}: {brief['body']['kind']} brief", ''])
        ballots = [e for e in events if e['kind'] == 'ballot' and e['actor'] == actor]
        for index, ballot in enumerate(ballots, 1):
            body = ballot['body']
            parts.extend([f"### Ballot {index}: {body['answer']}", '', body['rationale'], ''])
        parts.extend(['### Full brief', '', brief['body']['text'], ''])
    rendered = '\n'.join(parts)
    assert all(brief['body']['text'] in rendered for brief in briefs)
    assert all(e['body']['rationale'] in rendered for e in events if e['kind'] == 'ballot')
    (HERE / (key + '-briefs.md')).write_text(rendered, encoding='utf-8')
    print(json.dumps({'question':key,'full_briefs':len(briefs),'ballot_explanations':sum(e['kind']=='ballot' for e in events)}))
