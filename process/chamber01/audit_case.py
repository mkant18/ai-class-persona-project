"""Audit retained case artifacts; no model calls or isolation certification."""
from pathlib import Path
from collections import Counter
import hashlib
import json

ROOT = Path(__file__).resolve().parent


def read(path):
    return json.loads(path.read_text(encoding='utf-8'))


def audit():
    run = ROOT / 'run-004'
    manifest = read(run / 'manifest.json')
    roster, clerks = manifest['roster'], manifest['clerks']
    counts, public_rounds, transport, lengths = Counter(), {}, [], []
    attempts = rejected = 0
    for path in sorted((run / 'stages').iterdir()):
        packet_record = read(path / 'prompt.json')
        packet, prompt = packet_record['packet'], packet_record['prompt']
        assert hashlib.sha256(prompt.encode()).hexdigest() == packet_record['prompt_sha256']
        assert json.loads(prompt) == packet and len(prompt) <= manifest['prompt_limit']
        context = packet['authorized_context']
        assert hashlib.sha256(json.dumps(context, sort_keys=True).encode()).hexdigest() == packet['transcript_sha256']
        actor, owner, stage = packet['identity'], packet['owner'], packet['stage']
        assert actor in roster or actor in clerks
        assert owner == clerks.get(actor, actor)
        for name, body in packet['identity_documents'].items():
            assert body == (ROOT / 'frozen-personas' / owner / name).read_text(encoding='utf-8')
        assert packet['common_evidence'] == (ROOT / 'evidence-v0.1.md').read_text(encoding='utf-8')
        if stage == 'initial':
            assert all(m['kind'] == 'question' for m in context)
        elif stage == 'clerk-note':
            assert all(m['kind'] == 'question' or (m['kind'] == 'research-request' and m['actor'] == actor) for m in context)
        elif stage == 'memorandum':
            assert all(m['channel'] in ('MAIN_Chamber', owner) for m in context)
        if stage in ('argument', 'candidate'):
            assert all(m['round'] < packet['round'] or (m['kind'] == 'candidate' and m['actor'] == actor)
                       for m in context if m['kind'] in ('argument', 'candidate'))
            public = [m for m in context if m['kind'] != 'research-request'
                      and not (m['kind'] == 'candidate' and m['round'] == packet['round'])]
            key = (stage, packet['round'])
            assert key not in public_rounds or public_rounds[key] == public
            public_rounds[key] = public
        if stage in ('review', 'ballot'):
            assert not any(m['kind'] in ('vote', 'ballot', 'review') for m in context)
        for attempt in sorted(path.glob('attempt-*')):
            dispatch = read(attempt / 'dispatch.json')
            assert hashlib.sha256(dispatch['prompt'].encode()).hexdigest() == dispatch['prompt_sha256']
            if attempt.name == 'attempt-01':
                assert dispatch['prompt'] == prompt
            else:
                assert dispatch['prompt'].startswith(prompt + '\nFORMATTING RETRY ONLY:')
            completion = read(attempt / 'completion.json')
            receipt = completion['gateway']
            assert receipt['freshThread'] and receipt['completionStatus'] == 'completed'
            assert receipt['model'] == 'gpt-6-sol' and receipt['auth'] == 'chatgpt'
            assert all(receipt[k] == 0 for k in ('tools', 'instructionSources', 'mcpServers', 'environments'))
            assert receipt['itemTypes'] == ['agentMessage']
            assert receipt['transportBytes'] <= manifest['transport_byte_limit']
            transport.append(receipt['transportBytes'])
            attempts += 1
            rejected += (attempt / 'rejected.json').exists()
        accepted = read(path / 'accepted.json')
        body = accepted['value']['body']
        assert 0 < len(body) <= packet['body_character_limit']
        assert all(s in body for s in ('Position', 'Mechanism', 'Strongest objection', 'Evidence limits', 'Methods'))
        counts[stage] += 1
        lengths.append(len(prompt))
    expected = {'initial': 9, 'clerk-note': 18, 'memorandum': 9, 'argument': 27, 'candidate': 9, 'review': 9, 'ballot': 9}
    for stage, number in expected.items():
        assert counts[stage] == number, (stage, counts[stage])
    result = read(run / 'result.json')
    assert result['replay'] == 'passed' and result['calls'] == attempts
    assert result['tally']['denominator'] == 9
    if result['phase'] == 'closed':
        assert counts['winning'] == 1 and counts['concurrence'] + counts['dissent'] == 8
    else:
        assert result['phase'] == 'deadlocked' and counts['deadlock-brief'] == 9
    copied = 0
    for stage in (ROOT / 'run-003' / 'stages').iterdir():
        if (stage / 'accepted.json').is_file():
            copied += 1
            for path in stage.rglob('*'):
                if path.is_file():
                    assert path.read_bytes() == (run / 'stages' / stage.name / path.relative_to(stage)).read_bytes()
    assert copied == 63
    report = dict(status='passed',stage_counts=dict(counts),actual_generations=attempts,
                  copied_stages_verified=copied,rejected_format_attempts=rejected,max_prompt_characters=max(lengths),
                  max_transport_bytes=max(transport),replay=result['replay'],
                  limits='Artifact/config/event checks only; no outgoing native tool-array interception, verified isolation, human factual/legal verification or forecast calibration.')
    (ROOT / 'audit-result.json').write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    audit()
