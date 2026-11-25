"""Sequential native chamber handoff through the real HTTP entry; no model retries.

Launch capability stays in ignored local runtime state. Failed/unknown runs halt
the queue; rerunning this coordinator reads receipts and never resubmits them.
"""
import http.cookiejar
import json
from pathlib import Path
import time
import urllib.request

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).parent
launch = json.loads((ROOT / '.chamber-runtime/research-desk/launch.json').read_text(encoding='utf-8'))
origin = 'http://127.0.0.1:' + str(launch['port'])
opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))
opener.open(launch['url'], timeout=10).read()

def save(name, value):
    (HERE / name).write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

results = []
for number in range(1, 6):
    key = f'q{number}'
    packet = json.loads((HERE / (key + '-packet.json')).read_text(encoding='utf-8'))
    payload = {'question': packet['question'], 'sources': [
        {'title': s['title'], 'url': s['locator'], 'read_scope': s['read_scope'], 'text': s['text']}
        for s in packet['sources']], 'acknowledge_non_secure': True,
        'request_id': 'hiring-cycle-20261125-v1-' + key}
    frozen = HERE / (key + '-http-request.json')
    receipt = HERE / (key + '-submission.json')
    if receipt.exists():
        if not frozen.exists() or json.loads(frozen.read_text(encoding='utf-8')) != payload:
            raise RuntimeError('Frozen submission changed; preserve identity')
        submitted = json.loads(receipt.read_text(encoding='utf-8'))
    else:
        if frozen.exists():
            raise RuntimeError('Submission outcome uncertain; inspect server jobs before any resend')
        save(frozen.name, payload)
        request = urllib.request.Request(origin + '/api/runs', data=json.dumps(payload).encode('utf-8'),
            headers={'Origin': origin, 'X-Chamber-Request': '1', 'Content-Type': 'application/json'}, method='POST')
        with opener.open(request, timeout=30) as response:
            submitted = json.load(response)
        save(receipt.name, submitted)
        print(json.dumps({'submitted': key, **submitted}), flush=True)
    previous = None
    while True:
        detail = json.load(opener.open(origin + '/api/runs/' + submitted['id'], timeout=30))
        state = {k: detail.get(k) for k in ('id', 'state', 'phase', 'completed_stages', 'can_resume', 'error')}
        state['attempts'] = len(detail.get('attempts', []))
        if detail.get('tally'):
            state['tally'] = {k: detail['tally'].get(k) for k in ('answer', 'counts', 'ballot_round', 'denominator')}
        if state != previous:
            event = {'question': key, 'observed_at_epoch': time.time(), **state}
            with (HERE / 'progress.jsonl').open('a', encoding='utf-8') as stream:
                stream.write(json.dumps(event) + '\n')
            print(json.dumps(event), flush=True)
            previous = state
        if state['state'] not in ('running', 'queued'):
            save(key + '-terminal-http.json', detail)
            results.append({'question': key, **state})
            save('queue-result.json', results)
            if state['state'] != 'complete':
                raise RuntimeError('Queue halted after terminal non-completion; no automatic retry or fallback')
            break
        time.sleep(30)
    time.sleep(2)
print(json.dumps({'queue_finished': True, 'results': results}), flush=True)
