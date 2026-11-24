"""Record a fetched GitHub checkpoint; no push or mutation of implementation."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys


def git(*args):
    return subprocess.check_output(['git', *args])


label = sys.argv[1]
if not label.replace('-', '').isalnum():
    raise ValueError('simple checkpoint label required')
git('fetch', 'origin')
commit = git('rev-parse', 'HEAD').decode().strip()
remote = git('rev-parse', 'origin/main').decode().strip()
if commit != remote:
    raise RuntimeError('HEAD differs from fetched origin/main')
paths = git('diff-tree', '--no-commit-id', '--name-only', '-r', commit).decode().splitlines()
rows = []
for path in paths:
    local = git('show', commit + ':' + path)
    published = git('show', remote + ':' + path)
    if local != published:
        raise RuntimeError('remote blob mismatch: ' + path)
    rows.append({'path': path, 'sha256': hashlib.sha256(published).hexdigest(), 'size': len(published)})
receipt = {'checkpoint': label, 'commit': commit, 'remote': 'origin/main',
           'status': 'verified', 'changed_blobs': rows,
           'scope': 'Exact committed bytes, including declared Git text filters; not live GitBook rendering.'}
destination = Path(__file__).parent / f'checkpoint-{label}.json'
with destination.open('x', encoding='utf-8', newline='\n') as stream:
    json.dump(receipt, stream, indent=2)
    stream.write('\n')
print(json.dumps({'commit': commit, 'verified_changed_blobs': len(rows), 'receipt': str(destination)}))
