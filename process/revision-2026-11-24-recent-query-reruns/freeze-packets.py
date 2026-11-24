"""Freeze new-run inputs; preserve historical excerpt bytes and selection limits."""
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from scripts.chamber_live import _packet, LIVE_POLICY
from scripts.run_library import load_run

HERE = Path(__file__).parent

def save(name, data):
    path = HERE / name
    with path.open('x', encoding='utf-8', newline='\n') as stream:
        json.dump(data, stream, ensure_ascii=False, indent=2)
        stream.write('\n')

original = json.loads((ROOT / 'process/setup-2026-11-24-live-web-research/source-packet.json').read_text(encoding='utf-8'))
ai = {key: original[key] for key in ('question', 'sources')}
archive = load_run()
selected = {
    'R01': 'Large-firm financial context; partial page capture, not full ranking.',
    'R09': 'Secondary commentary on fees and AI governance; not the underlying ethics opinion.',
    'R11': 'Billable-hour incentives; partial historical abstract.',
    'R18': 'Counterargument that hourly billing persists; partial abstract.',
    'R20': 'Hiring and training mechanism; cross-sector evidence, not law-firm causal proof.',
    'R21': 'Large-firm junior training; partial report.',
    'R29': 'Compute rent/buy tradeoffs; calculator excerpt, not a future-price forecast.',
    'R31': 'Counterevidence to inevitable prohibitive AI pricing; partial industry report.',
    'R39': 'Vendor-reported firm economics; population differs from elite leverage firms and causality is unverified.',
    'R46': 'Supervision and enterprise-scale differences; partial abstract, not verified findings.',
    'R57': 'Adoption by organization size; sponsor announcement with partial capture.',
    'R59': 'Possible energy-cost channel; partial secondary research abstract, not a legal-inference price estimate.',
}
sources = []
inventory = []
for ident, value in archive['research'].items():
    inventory.append({'id': ident, 'title': value['metadata']['title'],
                      'text_sha256': hashlib.sha256(value['text'].encode()).hexdigest(),
                      'included': ident in selected, 'web_source_id': 'S' + str(len(sources) + 1) if ident in selected else None,
                      'selection_note': selected.get(ident, 'Excluded from bounded subset: overlapping, off-topic or insufficiently useful captured text; no claim the full underlying source is irrelevant.')})
    if ident in selected:
        sources.append({'id': ident, 'title': value['metadata']['title'], 'locator': value['metadata']['url'],
                        'read_scope': 'Exact historical ask-002 capture, not refreshed; may end mid-sentence or contain encoding artifacts. ' + selected[ident],
                        'text': value['text']})
cravath = {'question': archive['status']['question'], 'sources': sources}
checks = []
for slug, packet in [('ai-proficiency', ai), ('cravath-cost', cravath)]:
    size = len(json.dumps(_packet(**packet), ensure_ascii=False, sort_keys=True).encode())
    if size > LIVE_POLICY['packet_bytes']:
        raise ValueError(f'{slug}: {size} exceeds packet bound')
    save(slug + '-packet.json', packet)
    checks.append({'query': slug, 'source_count': len(packet['sources']), 'full_live_packet_bytes': size,
                   'question_unchanged': True, 'included_source_text_unchanged': True})
save('source-selection.json', {'prior_archive': archive['run_id'], 'original_source_count': len(inventory),
     'original_text_bytes': sum(len(value['text'].encode()) for value in archive['research'].values()),
     'limit': LIVE_POLICY['packet_bytes'], 'comparison_limit': 'Cravath evidence set changed; not an isolated protocol-effect comparison.',
     'inventory': inventory, 'checks': checks})
print(json.dumps(checks))
