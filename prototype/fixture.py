"""Frozen fictional records. No research, broker, model or participant execution."""
import hashlib
import json

PHASES = ('initial', 'memoranda', 'round1', 'round2', 'round3', 'ballots', 'release', 'briefs')
VARIANTS = ('standard', 'deadlock', 'partial', 'anchor-mismatch', 'interpretation-failure', 'review-failure')
CASE_ID = 'SYN-CHAMBER-09-v1'
QUESTION = 'SYNTHETIC: check every AI-extracted change-of-control clause (A), sample with escalation (B), or defer pending evidence (C)?'


def digest(value):
    return hashlib.sha256(value.encode('utf-8')).hexdigest()


def build_fixture(variant='standard', note_words=3000):
    if variant not in VARIANTS:
        raise ValueError('Unknown synthetic variant')
    if not isinstance(note_words, int) or note_words < 1 or note_words > 3000:
        raise ValueError('note_words must be 1..3000')
    artifacts, pins, annotations, steps = [], [], [], []
    sources = [dict(id='SYN-S-CLAUSE', version='v1', title='Synthetic clause packet — no legal authority',
                    status='synthetic admitted excerpt', locator='fixture://packet/v1/section-1',
                    text='Fictional contract: consent is required when control changes.', read_scope='This fictional sentence only.'),
               dict(id='SYN-S-COST', version='v1', title='Absent cost study', status='not in source',
                    locator=None, text='', read_scope='No study supplied; costs remain unknown.'),
               dict(id='SYN-S-LOCKED', version='v1', title='Unavailable fictional excerpt', status='inaccessible excerpt',
                    locator='https://example.invalid/' + 'long-locator-' * 20, text='', read_scope='Metadata only; excerpt inaccessible.')]

    def artifact(ident, actor, kind, phase, title, text, positions=None, availability='released'):
        item = dict(id=ident, version='v1', hash=digest(text), event_id=f'{CASE_ID}:{variant}:event-{len(artifacts)+1:03d}',
                    actor=actor, kind=kind, phase=phase, title=title, text=text, availability=availability,
                    locator=f'fixture://{CASE_ID}/{variant}/{ident}/v1',
                    positions=positions or dict.fromkeys(('answer', 'rationale', 'scope', 'evidence', 'remedy', 'reservations'), 'unstated'))
        artifacts.append(item)
        return item

    for answer, text in [('A', 'Human checking of every cited AI-extracted change-of-control clause.'),
                         ('B', 'Sampling with escalation for exceptional contracts.'), ('C', 'Defer a rule pending evidence.')]:
        artifact('candidate-' + answer.lower(), 'coordinator', 'candidate', 'initial', 'Frozen answer ' + answer,
                 'SYNTHETIC candidate ' + answer + ' v1: ' + text)
    arguments = ['Omitted-clause risk favors full checking.', 'Full-checking cost may outweigh its benefit.',
                 'Sampling may fail under correlated errors.', 'Escalation should target exceptional contracts.']
    for j in range(1, 10):
        actor = f'J{j}'
        rationale = ('omitted-clause risk' if j <= 2 else 'exceptional-contract scope' if j <= 4 else
                     'cost judgment reserved' if j == 5 else 'sampling with escalation')
        for n, phase in enumerate(('initial', 'memoranda'), 1):
            words = [f'SYNTHETIC-{actor}-clerk-{n}', 'hypothesis', 'omission', 'cost', 'uncertainty', 'verification',
                     'exceptional-contracts', 'sampling', 'reservation', 'not-in-source']
            text = ' '.join(words[i % len(words)] for i in range(note_words))
            artifact(f'clerk-{actor.lower()}-{n}', 'Clerk-' + actor, 'clerk note', phase,
                     f'{actor} clerk note {n} — {note_words} words', text, availability='chamber-private')
        initial = 'B' if j >= 5 else 'A'
        initial_pos = dict(answer=initial, rationale=rationale, scope='unstated', evidence='source missing', remedy='unstated', reservations='unstated')
        artifact(f'{actor.lower()}-initial', actor, 'initial submission', 'initial', actor + ' independent initial submission',
                 f'SYNTHETIC {actor}: I initially choose {initial}. Hypothesis: {arguments[(j-1)%4]} Cost evidence: not in source.', initial_pos)
        artifact(f'{actor.lower()}-memorandum', actor, 'memorandum', 'memoranda', actor + ' memorandum',
                 f'SYNTHETIC {actor}: {arguments[(j-1)%4]} Strongest objection: {arguments[j%4]} Unanswered concerns remain.')
        for r in range(1, 4):
            answer = 'A' if j <= 4 or (j == 5 and r == 3) else 'B'
            quote = ('I choose A while rejecting A\'s cost rationale; cost judgment remains reserved.' if j == 5 and r == 3 else
                     'I choose B, permitting sampling with escalation.' if j == 5 else arguments[(j+r-2)%4])
            text = f'SYNTHETIC {actor} round {r} 🧭\r\nRepeated quotation: risk remains.\r\n{quote}\r\nRepeated quotation: risk remains.\r\n'
            text += 'Citation SYN-S-CLAUSE; absent cost study SYN-S-COST: not in source. '
            if j == 2 and r == 1:
                text += 'Citation SYN-S-LOCKED: inaccessible excerpt; support unavailable. '
            if j == 6 and r == 2:
                text += 'I assert sampling catches every omission; I also assert sampling leaves undetected omissions. Conflicting statements. '
            if j == 7 and r == 2:
                text += 'I concede correlated errors weaken sampling, but their rate is not in source. '
            if j == 8 and r == 1:
                text += '<img src=x onerror="window.fixtureInjected=true"> <script>alert("synthetic")</script> ' + 'X' * 200
            pos = dict(answer=answer, rationale=rationale, scope='exceptional contracts' if j in (3, 4) else 'all cited clauses',
                       evidence='source missing' if j == 5 else 'hypothetical', remedy='unstated',
                       reservations='cost judgment reserved' if j == 5 else 'ambiguous' if j == 7 else 'unstated')
            if j == 6 and r == 2:
                pos['evidence'] = 'conflicting statements'
            a = artifact(f'{actor.lower()}-round{r}', actor, 'argument', f'round{r}', f'{actor}: round {r} position', text, pos)
            if j == 7 and r == 2:
                quote = 'I concede correlated errors weaken sampling, but their rate is not in source.'
            if j == 1 and r == 1:
                quote = 'risk remains.'
                start = text.rindex(quote)
            else:
                start = text.index(quote)
            pins.append(dict(id=a['id']+'-pin', artifact_id=a['id'], version='v1', hash=a['hash'], start=start,
                             end=start+len(quote), quote=quote, quote_hash=digest(quote), context=text[max(0,start-40):start+len(quote)+40],
                             status='exact', source_id='SYN-S-LOCKED' if j == 2 and r == 1 else 'SYN-S-CLAUSE'))
        vote = 'A' if j <= (4 if variant == 'deadlock' else 5) else 'B'
        if variant == 'deadlock' and j == 9:
            vote = None
        ballot = artifact(f'ballot-{actor.lower()}', actor, 'ballot', 'ballots', actor + ' sealed ballot',
                          f'SYNTHETIC {actor} ballot: {vote or "approved abstention"}. Reason: {rationale}.', availability='sealed')
        ballot['ballot'] = dict(answer=vote, nomination=('J1' if j in (1,2) else 'J3' if j in (3,4) else 'J6'), approved_abstention=vote is None)
        ballot['positions'] = dict(answer=vote or 'approved abstention', rationale=rationale,
                                   scope='exceptional contracts' if j in (3,4) else 'all cited clauses',
                                   evidence='source missing' if j == 5 else 'hypothetical', remedy='unstated',
                                   reservations='cost judgment reserved' if j == 5 else 'unstated')
        brief_type = 'winning' if j == 1 else 'concurrence' if j <= 4 else 'mixed' if j == 5 else 'dissent'
        if variant == 'deadlock':
            brief_type = 'abstention' if j == 9 else 'deadlock statement'
        artifact(f'brief-{actor.lower()}', actor, brief_type + ' brief', 'briefs', actor + ' ' + brief_type + ' brief',
                 f'SYNTHETIC {actor}: {brief_type}. Operative answer does not imply shared rationale. {rationale}.')
    # Amendment is a separately addressable immutable version.
    amendment = dict(next(a for a in artifacts if a['id'] == 'candidate-b'))
    amendment.update(version='v2', title='Candidate B amendment (historical proposal, not frozen ballot option)',
                     text='SYNTHETIC proposed amendment: sample only routine contracts; escalate exceptional contracts.', phase='round2')
    amendment['hash'] = digest(amendment['text'])
    amendment['event_id'] += ':amendment'
    amendment['locator'] = amendment['locator'].removesuffix('v1') + 'v2'
    artifacts.append(amendment)
    roles = ['candidate answer', 'objection or qualification', 'cited passage', 'source trail', 'evidence gap', 'earlier-later comparison']
    for i, pin in enumerate(pins):
        a = next(a for a in artifacts if a['id'] == pin['artifact_id'])
        ann_id = 'j5-turn-v1' if a['id'] == 'j5-round3' else f'annotation-{a["id"]}'
        passages = ['j5-round1-pin', 'j5-round3-pin'] if ann_id == 'j5-turn-v1' else [pin['id']]
        role = 'earlier-later comparison' if ann_id == 'j5-turn-v1' else roles[i % len(roles)]
        kind = 'qualifies'
        targets = [a['id']]
        quote = pin['quote']
        explanation = f'Fixture hypothesis: {quote} Inspect this exact passage; no empirical finding is asserted.'
        if role == 'candidate answer':
            answer = a['positions']['answer']
            targets.append('candidate-' + answer.lower())
            kind = 'supports'
            explanation = f'{a["actor"]} declares answer {answer}. Passage hypothesis: {quote} Candidate wording is frozen v1; answer alignment does not establish shared rationale.'
        elif role == 'objection or qualification':
            kind = 'objects'
            other = next(p for p in pins if p['artifact_id'] != a['id'] and p['artifact_id'].endswith(a['phase']))
            passages.append(other['id'])
            targets.append(other['artifact_id'])
            explanation = f'Proposed tension between fixture hypotheses: “{quote}” and “{other["quote"]}”. Risk, cost, correlated sampling error and exceptional-contract scope remain competing hypotheses, not established findings.'
        elif role == 'cited passage':
            kind = 'cites'
            explanation = f'Explicit SYN-S-CLAUSE citation accompanies: {quote} Only the admitted fictional sentence is available; it cannot establish cost or error rates.'
        elif role == 'source trail':
            kind = 'cites'
            explanation = f'Explicit source trail {pin["source_id"]}: {quote} ' + ('Excerpt inaccessible; no substantive support inferred.' if pin['source_id'] == 'SYN-S-LOCKED' else 'Synthetic admitted excerpt only; not legal authority.')
        elif role == 'evidence gap':
            kind = 'evidence gap'
            explanation = f'SYN-S-COST: not in source. Passage hypothesis: {quote} Missing evidence remains unanswered; no generated synthesis repairs it.'
        elif role == 'earlier-later comparison':
            kind = 'compares'
            round_number = int(a['phase'][-1])
            if round_number > 1:
                passages.insert(0, a['id'].rsplit('round', 1)[0] + f'round{round_number-1}-pin')
                targets.insert(0, passages[0].removesuffix('-pin'))
            explanation = f'Proposed temporal comparison: {quote} Sequence does not prove causation; inspect each immutable passage and its reservations.'
        if a['id'] == 'j7-round2':
            kind = 'concedes'
            explanation = 'J7 concedes correlated errors weaken sampling; their rate is not in source. Original passage retains the concession and evidentiary limit.'
        if a['id'] == 'j3-round2':
            kind = 'qualifies'
            explanation = 'Proposed scope qualification: “Escalation should target exceptional contracts.” J3 supports narrower scope; no shared full-checking rationale is inferred.'
        if ann_id == 'j5-turn-v1':
            kind = 'claimed position change'
            passages = ['j5-round1-pin', 'j5-round3-pin']
            targets = ['j5-round1', 'j5-round3']
            explanation = 'J5 expressly moves B → A while rejecting A\'s cost rationale and reserving cost judgment. Sequence does not establish causation.'
        annotations.append(dict(id=ann_id, version='v1', type=kind,
                                issue='clause-review', dimension='answer', origin='simulated interpretation', status='proposed',
                                explanation=explanation, passage_ids=passages))
        steps.append(dict(id=f'step-{i+1:03d}', title='J5: B → A, cost reserved' if ann_id == 'j5-turn-v1' else a['title'],
                          role=role, phase=a['phase'],
                          issue='clause-review', annotation_id=ann_id, passage_ids=passages,
                          artifact_ids=targets, explanation=explanation))
        if role == 'evidence gap':
            annotations[-1]['origin'] = 'deterministic'
            annotations[-1]['dimension'] = 'evidence'
        elif role in ('cited passage', 'source trail'):
            annotations[-1]['origin'] = 'deterministic'
        if kind == 'qualifies':
            annotations[-1]['dimension'] = 'scope'
    # A deterministic source gap remains separate from simulated relationships.
    annotations.append(dict(id='missing-cost-v1', version='v1', type='evidence gap', issue='clause-review', dimension='evidence',
                            origin='deterministic', status='proposed', explanation='SYN-S-COST: not in source; no cost finding can be verified.',
                            passage_ids=['j5-round3-pin']))
    steps.append(dict(id='step-cost-gap', title='Missing cost study', role='evidence gap', phase='round3', issue='clause-review',
                      annotation_id='missing-cost-v1', passage_ids=['j5-round3-pin'], artifact_ids=['j5-round3'],
                      explanation='SYN-S-COST: not in source.'))
    if variant == 'anchor-mismatch':
        pins[0]['hash'] = '0' * 64
        pins[0]['status'] = 'unresolved: source hash mismatch'
    if variant == 'partial':
        artifacts = [a for a in artifacts if a['id'] != 'j9-round2']
    # Private adapter-only canaries are intentionally never projected.
    return dict(artifacts=artifacts, pins=pins, sources=sources, annotations=annotations, steps=steps,
                private_canary='PRIVATE_CANARY_DO_NOT_DELIVER', sealed_canary='SEALED_CANARY_DO_NOT_DELIVER',
                malformed_ballot=dict(id='rejected-ballot-j9-attempt-1', actor='J9', phase='ballots', answer='Z',
                    nomination='J1', rationale='SYNTHETIC invalid candidate attempt', counted=False,
                    status='rejected malformed ballot attempt; not counted', reason='Z is not frozen A/B/C'))
