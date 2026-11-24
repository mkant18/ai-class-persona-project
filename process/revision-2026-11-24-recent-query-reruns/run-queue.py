"""Run the three authorized independent cases sequentially; never retry a model call."""
import json
from pathlib import Path
import subprocess
import sys
import time
HERE = Path(__file__).parent
client = HERE / 'desk-client.py'
results = []
for query in ['ai-proficiency', 'cravath-cost', 'hiring-2027']:
    if not (HERE / (query + '-submission.json')).exists():
        subprocess.run([sys.executable, str(client), 'submit', query], check=True)
    previous = None
    while True:
        raw = subprocess.check_output([sys.executable, str(client), 'status', query], text=True, encoding='utf-8')
        state = json.loads(raw)
        if state != previous:
            event = {'query': query, 'observed_at_epoch': time.time(), **state}
            with (HERE / 'progress.jsonl').open('a', encoding='utf-8') as stream:
                stream.write(json.dumps(event) + '\n')
            print(json.dumps(event), flush=True)
            previous = state
        if state['state'] not in ['running', 'queued']:
            results.append({'query': query, **state})
            time.sleep(2)
            break
        time.sleep(45)
(HERE / 'queue-result.json').write_text(json.dumps(results, indent=2) + '\n', encoding='utf-8')
print(json.dumps({'queue_finished': True, 'results': results}), flush=True)
