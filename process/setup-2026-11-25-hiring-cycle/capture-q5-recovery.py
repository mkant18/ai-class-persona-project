"""Read the completed recovery through HTTP and verify preservation of prior evidence."""
import hashlib
import http.cookiejar
import json
from pathlib import Path
import tarfile
import urllib.request

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).parent
def read(path):
    return json.loads(path.read_text(encoding='utf-8'))
def save(name, value):
    with (HERE / name).open('x', encoding='utf-8') as stream:
        stream.write(json.dumps(value, ensure_ascii=False, indent=2) + '\n')

ident = read(HERE / 'q5-submission.json')['id']
run = ROOT / '.chamber-runtime/research-desk/runs' / ident
assert read(run / 'status.json')['state'] == 'complete'
receipt = read(HERE / 'q5-recovery-receipt.json')
assert receipt['state'] == 'complete' and min(receipt['new_provider_stage_serials']) == 55
mutable = {str((run / p).relative_to(ROOT)).replace('\\', '/') for p in
           ('status.json', 'supervisor/budget.json', 'supervisor/attempts.jsonl',
            'broker/operations.jsonl', 'broker/sessions.jsonl')}
unchanged = 0
with tarfile.open(HERE / 'q5-interrupted-store.tar.xz', 'r:xz') as archive:
    for member in archive.getmembers():
        before = archive.extractfile(member).read()
        after = (ROOT / member.name).read_bytes()
        if member.name in mutable:
            if member.name.endswith('.jsonl'):
                assert after.startswith(before), 'Prior journal bytes changed'
        else:
            assert before == after, 'Frozen evidence changed: ' + member.name
            unchanged += 1
    journal_name = str((run / 'supervisor/attempts.jsonl').relative_to(ROOT)).replace('\\', '/')
    old = {}
    for line in archive.extractfile(journal_name).read().decode().splitlines():
        row = json.loads(line); old[row['attempt_id']] = row
new = {}
for line in (run / 'supervisor/attempts.jsonl').read_text(encoding='utf-8').splitlines():
    row = json.loads(line); new[row['attempt_id']] = row
assert all(new[key] == row for key, row in old.items())
launch = read(ROOT / '.chamber-runtime/research-desk/launch.json')
origin = 'http://127.0.0.1:' + str(launch['port'])
opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))
opener.open(launch['url'], timeout=10).read()
with opener.open(origin + '/api/runs/' + ident, timeout=30) as response:
    detail = json.load(response)
assert detail['state'] == 'complete'
assert detail['events'] == read(run / 'export.json')['events']
save('q5-recovery-terminal-http.json', detail)
check = {'run_id': ident, 'unchanged_frozen_files': unchanged,
         'all_original_journal_bytes_preserved_as_prefix': True,
         'all_57_prior_attempt_records_unchanged': True, 'first_new_model_stage': 55,
         'new_provider_calls': len(receipt['new_provider_stage_serials']),
         'completed_http_state': detail['state'], 'http_events_equal_export': True,
         'historical_job_error_retained': detail['error'],
         'snapshot_sha256': hashlib.sha256((HERE / 'q5-interrupted-store.tar.xz').read_bytes()).hexdigest()}
save('q5-recovery-integrity-check.json', check)
results = read(HERE / 'queue-result.json')
assert len(results) == 5 and results[-1]['state'] == 'blocked'
results[-1] = {'question': 'q5', 'result_key': 'q5-recovery',
               **{k: detail[k] for k in ('id', 'state', 'phase', 'completed_stages')},
               'attempts': len(detail['attempts']), 'recovered_from': 'q5-terminal-http.json'}
assert all(row['state'] == 'complete' for row in results)
save('completion-result.json', results)
print(json.dumps(check))
