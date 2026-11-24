"""Coordinator HTTP entry for these authorized reruns; never prints capabilities."""
import argparse
import http.cookiejar
import json
from pathlib import Path
import urllib.request

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).parent
parser = argparse.ArgumentParser()
parser.add_argument('action', choices=['submit', 'status'])
parser.add_argument('query', choices=['ai-proficiency', 'cravath-cost', 'hiring-2027'])
args = parser.parse_args()
launch = json.loads((ROOT / '.chamber-runtime/research-desk/launch.json').read_text(encoding='utf-8'))
origin = 'http://127.0.0.1:' + str(launch['port'])
opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))
opener.open(launch['url'], timeout=10).read()
receipt = HERE / (args.query + '-submission.json')
if args.action == 'submit':
    packet = json.loads((HERE / (args.query + '-packet.json')).read_text(encoding='utf-8'))
    payload = {'question': packet['question'], 'sources': [
        {'title': s['title'], 'url': s['locator'], 'read_scope': s['read_scope'], 'text': s['text']}
        for s in packet['sources']], 'acknowledge_non_secure': True,
        'request_id': 'repair-20261124-separate-brief-' + args.query}
    request_file = HERE / (args.query + '-http-request.json')
    if request_file.exists():
        if json.loads(request_file.read_text(encoding='utf-8')) != payload:
            raise RuntimeError('Frozen request differs; do not reuse identity')
    else:
        request_file.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    req = urllib.request.Request(origin + '/api/runs', data=json.dumps(payload).encode(),
        headers={'Origin': origin, 'X-Chamber-Request': '1', 'Content-Type': 'application/json'}, method='POST')
    with opener.open(req, timeout=30) as response:
        result = json.load(response)
    if receipt.exists() and json.loads(receipt.read_text()) != result:
        raise RuntimeError('Submission identity changed')
    receipt.write_text(json.dumps(result, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(result))
else:
    ident = json.loads(receipt.read_text())['id']
    detail = json.load(opener.open(origin + '/api/runs/' + ident, timeout=30))
    summary = {k: detail.get(k) for k in ['id', 'state', 'phase', 'completed_stages', 'can_resume', 'error']}
    summary['attempts'] = len(detail.get('attempts', []))
    if detail.get('tally'):
        summary['tally'] = {k: detail['tally'].get(k) for k in ['answer', 'counts', 'ballot_round', 'denominator']}
    print(json.dumps(summary))
    if not detail.get('running') and detail.get('state') not in ['running', 'queued']:
        (HERE / (args.query + '-terminal-http.json')).write_text(json.dumps(detail, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
