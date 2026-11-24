"""Freeze the explicitly requested older hiring question and exact common packet."""
import hashlib
import json
from pathlib import Path
import re
import sys
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from scripts.chamber_live import _packet, LIVE_POLICY
HERE = Path(__file__).parent
source = ROOT / 'process/chamber01/evidence-v0.1.md'
text = source.read_text(encoding='utf-8')
question = re.search('Michael.s question: “(.*?)” Clarification: “(.*?)”', text)
packet = {'question': question.group(1) + ' Scope: ' + question.group(2), 'sources': [{
    'id': 'S1', 'title': 'chamber01 common evidence v0.1: R01-R15 and scenario discipline',
    'locator': 'archive:process/chamber01/evidence-v0.1.md',
    'read_scope': 'Entire unchanged coordinator evidence packet frozen 2026-10-15. Contains primary-source paraphrases with individual locators/read limits, not full underlying reports. Not refreshed; human verification pending.',
    'text': text}]}
size = len(json.dumps(_packet(**packet), ensure_ascii=False, sort_keys=True).encode())
if size > LIVE_POLICY['packet_bytes']:
    raise ValueError('Historical packet exceeds current bound')
with (HERE / 'hiring-2027-packet.json').open('x', encoding='utf-8', newline='\n') as stream:
    json.dump(packet, stream, ensure_ascii=False, indent=2)
    stream.write('\n')
record = {'question': packet['question'], 'evidence_sha256': hashlib.sha256(source.read_bytes()).hexdigest(),
          'full_live_packet_bytes': size, 'historical_text_unchanged': True,
          'limitation': 'Exact historical coordinator packet; no fresh clerk browsing or independent source verification.'}
(HERE / 'hiring-packet-check.json').write_text(json.dumps(record, indent=2) + '\n', encoding='utf-8')
print(json.dumps(record))
