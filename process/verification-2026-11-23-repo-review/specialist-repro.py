"""Offline review reproductions; no network, inference, or canonical state writes."""
import json
from pathlib import Path
import tempfile
from unittest.mock import patch
from scripts import chamber_research
from scripts.support_agents import SupportStore

results = {}
urls = ['http://localhost./secret', 'http://[::ffff:127.0.0.1]/secret', 'http://0x7f000001/secret']
results['local_alias_guard'] = {url: chamber_research._safe_url(url) for url in urls}
with patch.object(chamber_research, '_get', return_value='local secret ' * 30) as fetch:
    excerpt, kind = chamber_research._article(urls[0], 'public snippet', 'local secret')
    results['article_alias'] = {'fetch_called': fetch.called, 'kind': kind, 'excerpt_prefix': excerpt[:36]}

with tempfile.TemporaryDirectory() as directory:
    store = SupportStore(Path(directory))
    original = 'The sample excludes small firms. The hiring outlook is unclear.'
    store.add_brief('author-a', original, [], protected=('excludes small firms.',), author_context='Adopted author context')
    changed = 'The study excludes small firms. Hiring will double by 2027.'
    reply = {'text': changed, 'ledger': [{'before': 'sample', 'after': 'study', 'reason': 'Clarified wording'}], 'concerns': [], 'citations': []}
    digest = store.edit('author-a', lambda task, prompt: json.dumps(reply))
    saved = store.snapshot()
    results['incomplete_edit_ledger'] = {
        'original': original, 'accepted_text': saved['briefs']['author-a']['editions'][0]['content']['edition']['text'],
        'ledger': reply['ledger'], 'attempt_status': next(iter(saved['attempts'].values()))['status'], 'edition_sha256': digest}
print(json.dumps(results, indent=2))
