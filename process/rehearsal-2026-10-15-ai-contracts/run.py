"""Approved non-secure rehearsal; uses generic fixtures, never adopted personas."""
from pathlib import Path
import hashlib
import json
import shutil
import sys
import time

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parents[1]
sys.path.insert(0, str(REPO))
from scripts import chamber_launch as launch
from scripts.chamber_runtime import BrokerRuntime


def ballot(run, actor):
    """Collect sealed free choices; null requests human review, never auto-approval."""
    if run.remaining <= 0 or time.monotonic() >= run.deadline:
        raise RuntimeError('Rehearsal budget exhausted')
    session = run.broker.issue_session(run.broker.coordinator_key, actor)
    visible = run.broker.call(session, f'rehearsal-read-{actor}', 'read')
    packet = dict(label='Approved NON-SECURE fictional rehearsal, not a research case',
                  question=launch.QUESTION, evidence=launch.EVIDENCE, actor=actor,
                  role='generic fixture justice', stage='sealed ballot', visible=visible,
                  assignment='Independently choose x (90-day pilot) or y (immediate firmwide deployment). No prescribed vote or author. '
                             'Nominate fixture-a/b/c based on released arguments. If unable to choose, return null for answer AND nomination, '
                             'explain indispensable missing evidence, why conditional choice is insufficient and what would cure it. '
                             'Null pauses for Michael review; it is not an approved abstention. Do not infer peer ballots.',
                  output='Only JSON keys body, answer, nomination. body <=90 words with Position, Mechanism, Strongest objection, Evidence limits, Methods. '
                         'Cite supplied S1-S4; distinguish assumptions, arithmetic and inference. Unsupported claims: not in source.',
                  methods='Supplied frozen packet and released transcript only; no tools, files, browsing, memory, delegation or peer messages. '
                          'Return exact output to coordinator for Notion/GitBook filing. No secure isolation claim.')
    path = run.path / 'sealed-ballots' / actor
    launch.save(path / 'prompt.json', packet)
    run.remaining -= 1
    run.generations += 1
    text, receipt = run.gateway.complete(json.dumps(packet, ensure_ascii=False, sort_keys=True))
    launch.save(path / 'completion.json', dict(text=text, gateway=receipt))
    value = launch.parse_output(text, 'ballot', allow_abstention=True)
    launch.save(path / 'parsed.json', value)
    return value


def main():
    packet_path = REPO / 'process/proposal-2026-10-15-question-rehearsal.md'
    proposal = packet_path.read_text(encoding='utf-8')
    launch.QUESTION = proposal.split('**Question:** ', 1)[1].split('\n', 1)[0]
    launch.EVIDENCE = proposal.split('All following conditions', 1)[1].split('## Proposed execution', 1)[0]
    launch.EVIDENCE = 'All following conditions' + launch.EVIDENCE
    image = json.loads((ROOT / 'build.json').read_text(encoding='utf-8-sig'))['image']
    launch.save(ROOT / 'manifest.json', dict(
        mode='explicitly approved NON-SECURE rehearsal', approval='Michael: Yes',
        question=launch.QUESTION, evidence=launch.EVIDENCE,
        proposal_sha256=hashlib.sha256(packet_path.read_bytes()).hexdigest(),
        driver_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        roster=launch.ROSTER, clerks=launch.CLERKS, rounds=3,
        provider='codex', model='gpt-6-sol', image=image,
        max_generations=30, seconds=1200, abstention='pause for human; never automatic',
        scope='Generic one-use test roles, no adopted cards. No new reusable personas or legal findings.'))
    run = launch.SyntheticRun(ROOT / 'attempt-001', image,
                              launch.session_gateway({'provider': 'codex', 'model': None}, None))
    try:
        for actor in launch.ROSTER:
            run.stage(actor, 'initial', 'Independently answer the frozen question. Choose either option conditionally or explain inability to choose. No prescribed position. Cite S1-S4; unsupported assertions: not in source.')
        for actor in launch.CLERKS:
            run.stage(actor, 'clerk-note', 'Independently present the strongest case for EACH option and the most decision-relevant uncertainty, using S1-S4 only. Do not infer own justice initial view.')
        run.admin('advance')
        for actor in launch.ROSTER:
            run.stage(actor, 'memorandum', 'Assess own initial view and own clerk note. Explain any revision, strongest rival mechanism and what evidence would change your view. No required conclusion.')
        run.admin('advance')
        for number in range(1, 4):
            if number == 1:
                run.stage(launch.ROSTER[0], 'candidate', 'State frozen option x: 90-day pilot in one trained practice group, mandatory named lawyer approval. Explain qualifications. Drafting this candidate does not prescribe your position or vote; do not change its operative scope.')
                run.stage(launch.ROSTER[1], 'candidate', 'State frozen option y: immediate firmwide deployment with mandatory named lawyer approval. Explain qualifications. Drafting this candidate does not prescribe your position or vote; do not silently turn it into a pilot.')
            purpose = {1: 'opening position', 2: 'strongest opposing argument and rebuttal', 3: 'concessions, remaining disagreement and decision-changing evidence'}[number]
            for actor in launch.ROSTER:
                run.stage(actor, 'argument', f'Simultaneous round {number}: {purpose}. Cite released prior message IDs and S1-S4. No new facts. Choose independently; no required result. Do not claim peer agreement beyond released statements.')
            run.admin('advance')
        choices = {actor: ballot(run, actor) for actor in launch.ROSTER}
        if any(value['answer'] is None for value in choices.values()):
            launch.save(run.path / 'result.json', dict(status='pending-human-review', reason='At least one independent ballot declined choice; no automatic abstention approval or tally', ballots=choices, generations=run.generations))
            return
        for actor, value in choices.items():
            session = run.broker.issue_session(run.broker.coordinator_key, actor)
            run.broker.call(session, f'rehearsal-vote-{actor}', 'vote', answer=value['answer'],
                            nomination=value['nomination'], rationale=value['body'])
        result = run.admin('tally')
        author = result['author']
        if author:
            run.stage(author, 'winning', 'Write winning brief against exact selected candidate and tally. Explain mechanisms, strongest rival, limitations and decision-changing evidence from S1-S4. No invented agreement in reasoning; no claim about real law or Michael conclusions.')
            for actor in launch.ROSTER:
                if actor != author:
                    kind = 'concurrence' if choices[actor]['answer'] == result['answer'] else 'dissent'
                    run.stage(actor, kind, 'Write your own separate brief against the exact winning brief and own ballot. Explain any difference in reasoning, scope or evidence weight. Do not invent disagreement or claim identical views without support.')
        events = json.loads(json.dumps(run.broker.forum.events))
        phase = run.broker.forum.phase
        run.broker.close()
        run.broker = BrokerRuntime(run.path / 'store', mode='protocol')
        assert run.broker.forum.events == events
        digest = run.broker.export(run.broker.coordinator_key, run.path / 'forum')
        launch.save(run.path / 'result.json', dict(label='Approved NON-SECURE fictional rehearsal, independent ballots',
                    phase=phase, tally=result, generations=run.generations,
                    replay='passed', forum_sha256=digest, image=image,
                    implementation=run.implementation, real_case=False, secure_admission='blocked'))
    except Exception as exc:
        launch.save(run.path / 'failure.json', dict(error=type(exc).__name__, generations=run.generations,
                    phase=run.broker.forum.phase, limit='Exact artifacts retained; no fallback or invented vote'))
        raise
    finally:
        run.broker.close()


if __name__ == '__main__':
    main()
