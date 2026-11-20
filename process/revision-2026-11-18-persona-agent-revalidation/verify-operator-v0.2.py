"""Retain actual registry-backed operator checks; no provider/authentication calls."""
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from scripts.chamber_agents import ChamberAgents
from scripts.persona_agents import load_persona_registry

DEST = ROOT / '.chamber-runtime/revalidation-20261118-operator-v02'
DEST.mkdir(parents=True, exist_ok=False)
commands = []


def cli(label, module, *args, expected=0):
    command = [sys.executable, '-m', 'scripts.' + module, *map(str, args)]
    result = subprocess.run(command, cwd=ROOT, capture_output=True, text=True,
                            encoding='utf-8', timeout=120)
    (DEST / (label + '.stdout.txt')).write_text(result.stdout, encoding='utf-8')
    (DEST / (label + '.stderr.txt')).write_text(result.stderr, encoding='utf-8')
    commands.append(dict(label=label, command=command, exit=result.returncode, expected=expected))
    (DEST / 'commands.json').write_text(json.dumps(commands, indent=2) + '\n', encoding='utf-8')
    assert result.returncode == expected, (label, result.stdout, result.stderr)
    return result


scenarios = {}
for scenario, fault in [('majority', 'before-tally'), ('abstention', 'after-winning'), ('deadlock', 'before-tally')]:
    target = DEST / scenario
    cli(scenario + '-stop', 'chamber_ask', '--agent-synthetic', '--output', target,
        '--scenario', scenario, '--fault', fault, expected=1)
    recovered = cli(scenario + '-recover', 'chamber_ask', '--agent-recover', '--output', target)
    replay = cli(scenario + '-replay', 'chamber_launch', 'agent-recover', '--output', target)
    result = json.loads(recovered.stdout)
    assert result == json.loads(replay.stdout)
    assert (result['agents'], result['provider_inference_calls']) == (9, 0)
    assert result['stages'] == (81 if scenario == 'deadlock' else 90)
    reopened = ChamberAgents(target, resume=True)
    try:
        assert reopened.run() == result and reopened.adapter_calls == 0
        assert len(reopened.broker.forum.ballots) == 9
        assert result['reservations']['generations'] == result['stages']
        events = reopened.broker.forum.events
        (target / 'replayed-events.json').write_text(json.dumps(events, indent=2) + '\n', encoding='utf-8')
    finally:
        reopened.close()
    scenarios[scenario] = result

cli('ask-self-test', 'chamber_ask', '--self-test')
cli('live-refusal', 'chamber_ask', 'SUBSTANTIVE_CANARY_MUST_NOT_DISPATCH', '--yes-non-secure', expected=2)
cli('mixed-refusal', 'chamber_ask', '--agent-synthetic', '--output', DEST / 'must-not-exist',
    '--provider', 'openrouter', '--sources', 'missing-canary-source', expected=2)
assert not (DEST / 'must-not-exist').exists()
cli('mixed-self-test-refusal', 'chamber_ask', '--agent-synthetic', '--self-test',
    '--output', DEST / 'also-must-not-exist', expected=2)
assert not (DEST / 'also-must-not-exist').exists()
cli('secure-refusal', 'chamber_launch', 'secure-start', expected=1)
cli('retired-refusal', 'chamber_launch', 'synthetic', expected=1)
registry = load_persona_registry(ROOT)
summary = dict(status='pass', registry_agents=len(registry['personas']), scenarios=scenarios,
               commands=commands, completed_replay_adapter_calls=0,
               limitations='Deterministic software only; no provider/account/OS isolation qualification.')
(DEST / 'verification-summary.json').write_text(json.dumps(summary, indent=2) + '\n', encoding='utf-8')
print(json.dumps(dict(status='pass', output=str(DEST), scenarios={k: v['phase'] for k, v in scenarios.items()})))

