"""Nine adopted cards, separate fresh ChatGPT contexts; approved non-secure test."""
from pathlib import Path
import hashlib
import json
import shutil
import sys

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parents[1]
sys.path.insert(0, str(REPO))
from scripts.chamber_launch import save, session_gateway, parse_output, identity_digest

ROSTER = ('builders', 'displaced', 'disruptors', 'environmental-critics',
          'geopolitical-hawks', 'humanists', 'power-critics', 'safety-community', 'truth-defenders')


def main():
    proposal = REPO / 'process/proposal-2026-10-15-question-rehearsal.md'
    text = proposal.read_text(encoding='utf-8')
    question = text.split('**Question:** ', 1)[1].split('\n', 1)[0]
    evidence = 'All following conditions' + text.split('All following conditions', 1)[1].split('## Proposed execution', 1)[0]
    template = (REPO / 'prompts/persona-dispatch.md').read_text(encoding='utf-8')
    template = template.split('\n---\n', 1)[1]
    shutil.copyfile(proposal, ROOT / 'approved-question-packet.md')
    implementation = identity_digest()
    frozen = []
    for slug in ROSTER:
        source = REPO / 'personas/nine-composites' / slug
        snapshot = ROOT / 'frozen' / slug
        snapshot.mkdir(parents=True, exist_ok=False)
        documents = {}
        for name in ('card-v0.1.md', 'claims-v0.1.md', 'sources-v0.1.md'):
            shutil.copyfile(source / name, snapshot / name)
            documents[name] = (snapshot / name).read_text(encoding='utf-8')
        assignment = (
            'Approved NON-SECURE nine-persona activation rehearsal. One independent initial answer only; no hearing, vote or prescribed result. '
            'Michael reconfirmed this exact v0.1 card; its historical proposed/unadopted status text is preserved but superseded for adoption only. '
            'Use its designed commitments as a lens, not factual evidence or named-speaker endorsement. '
            'The supplied source register/claim ledger are historical documentary identity context with their stated limits; do not promote them to human-verified findings. '
            'Answer the hypothetical question using S1-S4 for case facts. You may select x, y, recommend conditionally, or explain inability to choose. '
            'Do not fabricate disagreement, persona-specific legal expertise, costs, forecasts or source contents. '
            'Keep processing hours distinct from lawyer hours: S1 does not say who performs the processing hour. '
            'You have seen no other participant answer. Do not claim expert consensus or verified isolation. '
            'Return ONLY a JSON object with one string key body. Body must contain Position, Mechanism, Strongest objection, Evidence limits, Methods. '
            'Include the complete Methods filing handoff required below.\n\nQuestion: ' + question)
        packet = (evidence + '\n\nIdentity claim ledger — supplied context, not case facts:\n' + documents['claims-v0.1.md']
                  + '\n\nIdentity source register — supplied documentary paraphrases and read limits, no external access:\n' + documents['sources-v0.1.md'])
        prompt = template.replace('[round ID]', 'rehearsal-2026-10-15-nine-personas')
        prompt = prompt.replace('[version]', 'v0.1').replace('[ID and version]', slug + ' v0.1')
        prompt = prompt.replace('[exactly one complete persona card]', documents['card-v0.1.md'])
        prompt = prompt.replace('[exact common assignment]', assignment)
        prompt = prompt.replace('[complete frozen source texts, source IDs, versions, and hypothetical assumptions]', packet)
        if len(prompt) > 30000:
            raise RuntimeError('Frozen prompt exceeds native bounded input; no partial or silent truncation')
        save(snapshot / 'dispatch.json', {'persona': slug, 'version': 'v0.1', 'prompt': prompt,
                                         'prompt_sha256': hashlib.sha256(prompt.encode()).hexdigest()})
        frozen.append({'persona': slug, 'prompt_characters': len(prompt),
                       'files': {name: hashlib.sha256((snapshot / name).read_bytes()).hexdigest() for name in documents}})
    save(ROOT / 'manifest.json', dict(mode='Explicitly approved non-secure rehearsal, nine initial answers only',
         authorization='Michael: Ok, so then let\'s now make sure all 9 can fire; continues approved non-secure rehearsal',
         roster=ROSTER, packet='v0.1 hypothetical S1-S4', frozen=frozen, implementation=implementation,
         driver_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
         provider='codex', model='gpt-6-sol', fresh_context=True,
         secure_admission='blocked; no change', adopted_cards='unmodified v0.1', retries=0))
    gateway = session_gateway({'provider': 'codex', 'model': None}, None)
    results = []
    for slug in ROSTER:
        path = ROOT / 'frozen' / slug
        try:
            if identity_digest() != implementation:
                raise RuntimeError('Shared implementation changed; frozen dispatch invalidated')
            prompt = json.loads((path / 'dispatch.json').read_text(encoding='utf-8'))['prompt']
            response, receipt = gateway.complete(prompt)
            save(path / 'completion.json', {'text': response, 'gateway': receipt})
            draft = parse_output(response, 'initial')['body']
            if identity_digest() != implementation:
                raise RuntimeError('Shared implementation changed during generation')
            save(path / 'accepted.json', {'persona': slug, 'body': draft, 'structural_validation': 'passed'})
            results.append({'persona': slug, 'status': 'completed', 'characters': len(draft)})
        except Exception as exc:
            save(path / 'failure.json', {'persona': slug, 'error': type(exc).__name__,
                  'scope': 'No retry, fallback or invented output; exact available completion retained'})
            results.append({'persona': slug, 'status': 'failed', 'error': type(exc).__name__})
        print(json.dumps(results[-1]), flush=True)
    save(ROOT / 'result.json', {'requested': 9, 'completed': sum(r['status'] == 'completed' for r in results),
                                'results': results, 'full_hearing': False, 'secure': False})
    if any(r['status'] != 'completed' for r in results):
        raise SystemExit(1)


if __name__ == '__main__':
    main()
