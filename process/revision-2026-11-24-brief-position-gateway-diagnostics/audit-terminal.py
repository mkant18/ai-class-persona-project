"""Read-only mechanical checks and exact readable transcripts for stopped cases."""
import collections
import hashlib
import json
from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from scripts.agent_contract import fingerprint
from scripts.chamber_live import live_output_failure
HERE = Path(__file__).parent

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))

for query in sys.argv[1:] or ['ai-proficiency', 'cravath-cost', 'hiring-2027']:
    ident = read(HERE / (query + '-submission.json'))['id']
    run = ROOT / '.chamber-runtime/research-desk/runs' / ident
    status = read(run / 'status.json')
    if status['state'] not in ['complete', 'blocked']:
        raise RuntimeError('Case is still active; do not freeze partial results')
    manifest = read(run / 'live-run.json')
    assert manifest['packet']['ballot_policy'] == 'no-self-runoff-v1'
    frozen = read(HERE / (query + '-packet.json'))
    assert manifest['packet']['question'] == frozen['question']
    assert len(manifest['packet']['sources']) == len(frozen['sources'])
    for index, (actual, source) in enumerate(zip(manifest['packet']['sources'], frozen['sources']), 1):
        assert actual == {**source, 'id': 'S' + str(index)}
    rows = {}
    for line in (run / 'supervisor/attempts.jsonl').read_text(encoding='utf-8').splitlines():
        row = json.loads(line)
        rows[row['attempt_id']] = row
    accepted = [r for r in rows.values() if r['state'] == 'broker-applied']
    assert len(accepted) == status['completed_stages']
    schemas = {read(p / 'dispatch.json')['dispatch_id']: read(p / 'output-schema.json')
               for p in (run / 'bundles').iterdir() if (p / 'output-schema.json').is_file()}
    issues = []
    usage = collections.Counter()
    for row in rows.values():
        if 'receipt' in row:
            assert row['receipt']['output_schema_sha256'] == fingerprint(schemas[row['dispatch']['dispatch_id']])
            usage.update({k: v for k, v in row['receipt']['usage'].items() if type(v) is int})
        if row['state'] != 'broker-applied':
            continue
        value = json.loads(row['completion'])
        assert fingerprint(value) == row['output_sha256']
        failure = live_output_failure(row['operation'], value)
        if failure:
            issues.append({'attempt': row['attempt_id'], 'failure': failure})
    assert not issues, issues
    report = {'query': query, 'run_id': ident, 'state': status['state'], 'phase': status['phase'],
              'accepted_stages': len(accepted), 'attempts': len(rows), 'usage': dict(usage),
              'nonaccepted_attempts': [{'id': r['attempt_id'], 'state': r['state'],
                  'failure': r.get('failure'), 'live_failure': r.get('live_failure')} for r in rows.values() if r['state'] != 'broker-applied'],
              'maximum_prompt_bytes': max(r['dispatch']['prompt']['byte_count'] for r in rows.values()),
              'all_accepted_completion_hashes_match': True, 'all_accepted_local_format_checks_pass': True,
              'all_observed_native_schema_hashes_match_frozen_schema': True,
              'question_and_source_contents_match_frozen_input': True,
              'human_verification': 'pending', 'content_review_scope': 'Mechanical checks do not verify research claims or argument quality.'}
    transcript = [f'# {query}: exact terminal outputs', '', 'NON-SECURE AI-generated discussion; not a finding.', '']
    if status['state'] == 'complete':
        export = read(run / 'export.json')
        events = export['events']
        api = read(HERE / (query + '-terminal-http.json'))
        assert api['events'] == events
        owners = {e['body']['id']: e['actor'] for e in events if e['kind'] == 'candidate'}
        tallies = [e['body'] for e in events if e['kind'] == 'tally']
        ballots = [e for e in events if e['kind'] == 'ballot']
        briefs = [e for e in events if e['kind'] == 'brief']
        assert len(owners) == 9 and len(set(owners.values())) == 9
        assert max(e['id'] for e in events if e['kind'] == 'candidate') < min(e['id'] for e in ballots)
        assert all(b['body']['answer'] is None or owners[b['body']['answer']] != b['actor'] for b in ballots)
        assert 1 <= len(tallies) <= 2
        assert all(t['denominator'] == 9 for t in tallies)
        if len(tallies) == 2:
            finalists = tallies[0]['runoff_candidates']
            assert len(finalists) == 2
            assert all(v['answer'] is None or v['answer'] in finalists for v in tallies[1]['ballots'].values())
        winner = tallies[-1]['answer']
        if winner:
            assert tallies[-1]['counts'][winner] >= 5
            assert len(briefs) == 9 and len({e['actor'] for e in briefs}) == 9
            assert len([e for e in briefs if e['body']['kind'] == 'winning']) == 1
            assert len([e for e in briefs if e['body']['kind'] == 'separate']) == 8
            assert status['phase'] == 'closed'
        report.update({'tallies': tallies, 'ballot_count': len(ballots), 'brief_count': len(briefs),
                       'no_self_votes': True, 'http_events_equal_saved_export': True,
                       'export_sha256': hashlib.sha256((run / 'export.json').read_bytes()).hexdigest()})
        for e in events:
            transcript.extend([f"## {e['id']}: {e['actor']} / {e['kind']} / round {e['round']}", '',
                e['body'] if isinstance(e['body'], str) else '```json\n' + json.dumps(e['body'], ensure_ascii=False, indent=2) + '\n```', ''])
    else:
        for row in rows.values():
            if 'completion' in row:
                transcript.extend([f"## {row['attempt_id']}: {row['dispatch']['stage']['id']} / {row['state']}", '',
                    '```json\n' + row['completion'] + '\n```', ''])
    (HERE / (query + '-mechanical-checks.json')).write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    (HERE / (query + '-transcript.md')).write_text('\n'.join(transcript), encoding='utf-8')
    print(json.dumps({k: v for k, v in report.items() if k not in ['tallies', 'usage']}))
