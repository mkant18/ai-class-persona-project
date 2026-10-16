"""Explicit fresh attempt from the preserved, unapplied round-three barrier."""
from pathlib import Path
import hashlib
import json
import shutil
import time
from run_case import Case, ROOT, ROSTER, CLERKS, session_gateway, identity_digest, BrokerRuntime, save


def main():
    source, target = ROOT / 'run-003', ROOT / 'run-004'
    original = json.loads((source / 'manifest.json').read_text(encoding='utf-8'))
    assert json.loads((source / 'failure.json').read_text(encoding='utf-8'))['phase'] == 'argument'
    gateway = session_gateway({'provider': 'codex', 'model': None}, None)
    gateway.check()  # Explicit new attempt; no credential change, generation retry or fallback.
    target.mkdir(exist_ok=False)
    (target / 'store').mkdir()
    for name in ('config.json', 'operations.jsonl', 'sessions.jsonl'):
        shutil.copyfile(source / 'store' / name, target / 'store' / name)
    case = Case.__new__(Case)
    case.path, case.gateway = target, gateway
    case.source = identity_digest()
    assert case.source == original['source']
    case.driver_hash = hashlib.sha256((ROOT / 'run_case.py').read_bytes()).hexdigest()
    case.evidence = (ROOT / 'evidence-v0.1.md').read_text(encoding='utf-8')
    case.evidence_version = 'v0.1'
    case.identity = {owner: {name: (ROOT / 'frozen-personas' / owner / name).read_text(encoding='utf-8')
                     for name in ('card-v0.1.md', 'claims-v0.1.md', 'sources-v0.1.md')} for owner in ROSTER}
    case.broker = BrokerRuntime(target / 'store', mode='protocol')
    assert case.broker.forum.phase == 'argument' and case.broker.forum.round == 3
    assert len(case.broker.forum.answers) == 9
    assert not any(e.get('kind') == 'argument' and e.get('round') == 3 for e in case.broker.forum.events)
    for stage in sorted((source / 'stages').iterdir()):
        if (stage / 'accepted.json').is_file():
            shutil.copytree(stage, target / 'stages' / stage.name)
    assert len(list((target / 'stages').glob('*/accepted.json'))) == 63
    for name in ('research-checkpoint-review.json', 'research-closure.json'):
        shutil.copyfile(source / name, target / name)
    case.deadline, case.calls, case.software_test = time.monotonic() + 1800, 74, False
    case.plans = json.loads((ROOT / 'research-plans.json').read_text(encoding='utf-8'))['plans']
    save(target / 'manifest.json', {**original, 'driver_sha256': case.driver_hash,
         'resumed_from': 'run-003', 'copied_accepted_stages': 63,
         'prior_recorded_generations_in_copied_stages': 74, 'fresh_remaining_seconds': 1800,
         'resume_driver_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
         'recovery': 'All nine round-three arguments regenerated fresh; no failed round-three output supplied. Candidates and prior transcript unchanged. Original failure preserved.'})
    try:
        case.hearing(start_round=3, candidates_frozen=True)
    except Exception as exc:
        save(target / 'failure.json', {'error': type(exc).__name__, 'phase': case.broker.forum.phase,
             'round': case.broker.forum.round, 'completed_batch_calls': case.calls, 'fallback': False})
        raise
    finally:
        case.broker.close()


if __name__ == '__main__':
    main()
