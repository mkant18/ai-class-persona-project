"""Fresh tool-free research-request planning, before the substantive packet freezes."""
from pathlib import Path
import json
import sys
import hashlib
import shutil

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parents[1]
sys.path.insert(0, str(REPO))
from scripts.chamber_launch import save, session_gateway

ROSTER = ('builders', 'displaced', 'disruptors', 'environmental-critics', 'geopolitical-hawks',
          'humanists', 'power-critics', 'safety-community', 'truth-defenders')


def main():
    gateway = session_gateway({'provider': 'codex', 'model': None}, None)
    intake = (ROOT / 'intake.md').read_text(encoding='utf-8')
    plans = []
    for owner in ROSTER:
        source = REPO / 'personas/nine-composites' / owner
        target = ROOT / 'frozen-personas' / owner
        target.mkdir(parents=True, exist_ok=False)
        identity = {}
        for name in ('card-v0.1.md', 'claims-v0.1.md', 'sources-v0.1.md'):
            shutil.copyfile(source / name, target / name)
            identity[name] = (target / name).read_text(encoding='utf-8')
        for specialty in ('support', 'challenge'):
            actor = owner + '-' + specialty
            assignment = ('Identify the highest-value empirical test of a mechanism through which continuing legal-AI growth changes large U.S. firm hiring in 2027.'
                          if specialty == 'support' else
                          'Identify the strongest rival explanation or contrary evidence that could defeat an AI-driven change in large U.S. firm hiring in 2027.')
            prompt = json.dumps(dict(
                mode='Approved NON-SECURE simulation; research planning only, not substantive draft',
                case='chamber01', actor=actor, owner=owner, specialty=specialty,
                intake=intake, identity_documents=identity,
                adoption='Exact v0.1 card adopted; historical proposed status text preserved. Designed composite, no speaker endorsement.',
                assignment=assignment + ' Return one bounded search query, preferred primary source type, what observation would support the mechanism and what would refute it. '
                                       'Do not invent a result or pretend to have searched. Source materials in identity context retain their historical limits. '
                                       'Do not write the justice initial position or infer it.',
                output='ONLY JSON keys query, question, source_type, support_test, defeat_test, methods. Each value a nonempty string. query <=180 characters; other fields <=650 characters. '
                       'Methods: case/actor/card v0.1, planning stage, intake only plus own identity resources, actual tools/peer drafts, evidence missing, deviations, coordinator filing handoff.',
                restrictions='No tools, browsing, files, memory, delegation, peer messages or other drafts. Claims not supplied: not in source. No isolation claim. '
                             'Coordinator alone retrieves sources and files exact prompt/output in Notion and GitBook; never access either destination.'), ensure_ascii=False, sort_keys=True)
            if len(prompt) > 30000:
                raise RuntimeError('Planning packet too large; stop before dispatch')
            path = ROOT / 'research-plans' / actor
            save(path / 'prompt.json', {'prompt': prompt, 'sha256': hashlib.sha256(prompt.encode()).hexdigest()})
            text, receipt = gateway.complete(prompt)
            save(path / 'completion.json', {'text': text, 'gateway': receipt})
            value = json.loads(text)
            if not isinstance(value, dict) or set(value) != {'query','question','source_type','support_test','defeat_test','methods'}:
                raise ValueError('Invalid research plan schema; exact response retained')
            if any(not isinstance(v, str) or not v.strip() for v in value.values()) or len(value['query']) > 180:
                raise ValueError('Invalid research request')
            save(path / 'accepted.json', value)
            plans.append({'actor': actor, 'owner': owner, **value})
            print(json.dumps({'actor': actor, 'status': 'research request complete'}), flush=True)
    save(ROOT / 'research-plans.json', {'plans': plans, 'count': len(plans), 'scope': 'No tools/search by clerks; coordinator retrieval follows'})


if __name__ == '__main__':
    main()
