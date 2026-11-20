"""Durable local simulation; audience labels are not authentication."""
from collections import Counter
from copy import deepcopy
from datetime import datetime, timezone
import json
import os
from pathlib import Path

from .fixture import CASE_ID, PHASES, VARIANTS, QUESTION, build_fixture, digest


class Store:
    def __init__(self, directory):
        self.directory = Path(directory)
        self.directory.mkdir(parents=True, exist_ok=True)
        self.path = self.directory / 'simulation.json'
        self.fixtures = {v: build_fixture(v) for v in VARIANTS}
        self.state = json.loads(self.path.read_text(encoding='utf-8')) if self.path.exists() else {'attempts': {}}

    def _attempt(self, variant):
        if variant not in VARIANTS:
            raise ValueError('Unknown synthetic variant')
        return self.state['attempts'].setdefault(variant, dict(completed=[], receipts=[], reviews=[], history=[]))

    def _save(self, state):
        target = self.directory / 'simulation.pending'
        with target.open('w', encoding='utf-8', newline='') as stream:
            json.dump(state, stream, ensure_ascii=False, separators=(',', ':'))
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(target, self.path)
        self.state = state

    def _authorized(self, artifact, completed, audience, variant):
        if audience not in ('michael', 'public'):
            raise PermissionError('Unknown or revoked audience')
        if artifact['phase'] not in completed:
            return False
        if artifact['phase'] == 'ballots' and 'release' not in completed:
            return False
        if artifact['availability'] == 'chamber-private' or artifact['phase'] == 'initial':
            if audience == 'public' and 'memoranda' not in completed:
                return False
        if variant == 'partial' and artifact['phase'] == 'round2':
            return False  # No partial-round publication.
        if variant == 'deadlock' and artifact['phase'] == 'briefs':
            return False  # Broker stops at deadlock; no winning/separate brief phase.
        return True

    def projection(self, audience='michael', variant='standard'):
        if audience not in ('michael', 'public'):
            raise PermissionError('Unknown or revoked audience')
        attempt = self._attempt(variant)
        fixture = self.fixtures[variant]
        completed = attempt['completed']
        # Authorization precedes pin extraction, interpretation, counts, errors and trails.
        artifacts = [deepcopy(a) for a in fixture['artifacts'] if self._authorized(a, completed, audience, variant)]
        versions = {(a['id'], a['version']): a for a in artifacts}
        artifact_ids = {a['id'] for a in artifacts}
        pins = []
        for p in fixture['pins']:
            a = versions.get((p['artifact_id'], p['version']))
            if not a:
                continue
            pin = deepcopy(p)
            if p['hash'] != a['hash'] or a['text'][p['start']:p['end']] != p['quote'] or digest(p['quote']) != p['quote_hash']:
                pin['status'] = 'unresolved: source hash mismatch'
            pins.append(pin)
        pin_ids = {p['id'] for p in pins}
        annotations = [deepcopy(a) for a in fixture['annotations'] if set(a['passage_ids']) <= pin_ids]
        if variant == 'interpretation-failure':
            annotations = [a for a in annotations if a['origin'] == 'deterministic']
        ann_ids = {a['id'] for a in annotations}
        steps = [deepcopy(s) for s in fixture['steps'] if s['annotation_id'] in ann_ids and
                 set(s['passage_ids']) <= pin_ids and set(s['artifact_ids']) <= artifact_ids]
        steps.sort(key=lambda s: (PHASES.index(s['phase']), s['id']))
        source_ids = {p['source_id'] for p in pins}
        if pins:
            source_ids.update(('SYN-S-COST', 'SYN-S-LOCKED'))
        sources = [deepcopy(s) for s in fixture['sources'] if s['id'] in source_ids]
        errors = []
        if variant == 'partial' and 'round2' in completed:
            errors.append('Synthetic round2 preparation partial: missing contribution; entire incomplete round withheld. Last good rounds retained.')
        if variant == 'anchor-mismatch' and any(p['status'] != 'exact' for p in pins):
            errors.append('Exact passage component partial: source hash mismatch; unresolved anchor retained without remapping.')
        if variant == 'interpretation-failure' and pins:
            errors.append('Simulated interpretation unavailable. Deterministic index and source gaps retained; no model was called.')
        status = 'partial' if errors else 'ready' if completed else 'not processed'
        export_hash = digest(json.dumps(artifacts, ensure_ascii=False, sort_keys=True))
        manifest = dict(version=f'{variant}-p{len(completed)}-g{attempt.get("generation", 0)}', export_hash=export_hash,
                        policy_version='local-policy-v1', extractor_version=attempt.get('extractor_version', 'synthetic-extractor-v1'), status=status,
                        components=dict(index='ready' if artifacts else 'not processed',
                                        pins=('partial' if any(p['status'] != 'exact' for p in pins) else 'ready') if pins else 'not processed',
                                        interpretation=('unavailable' if variant == 'interpretation-failure' else
                                                        'simulated interpretation' if any(a['origin'] == 'simulated interpretation' for a in annotations) else
                                                        'no proposed links found') if pins else 'not processed',
                                        alignments='explicit synthetic structured positions' if any(a['positions']['answer'] != 'unstated' for a in artifacts) else 'not processed'), errors=errors)
        reviews = [deepcopy(r) for r in attempt['reviews'] if r['annotation_id'] in ann_ids] if audience == 'michael' else []
        # Receipts contain only public phase status; request IDs are Michael-only.
        receipts = deepcopy(attempt['receipts']) if audience == 'michael' else [dict(phase=r['phase'], status='synthetic completed') for r in attempt['receipts']]
        history = []
        for entry in attempt['history']:
            old = entry.get('projections', {}).get(audience, {}).get('manifest')
            if old and not any(m['version'] == old['version'] for m in history):
                history.append({key: old[key] for key in ('version', 'export_hash', 'extractor_version', 'status')})
        failures = deepcopy(attempt.get('failures', [])) if audience == 'michael' else []
        if 'release' in completed:
            failures.append(deepcopy(fixture['malformed_ballot']))
        return dict(case_id=CASE_ID, attempt_id=f'{CASE_ID}:{variant}', synthetic=True, question=QUESTION, phases=list(PHASES),
                    completed=list(completed), manifest=manifest, artifacts=artifacts, pins=pins, sources=sources,
                    annotations=annotations, steps=steps, reviews=reviews, receipts=receipts,
                    history=history, failures=failures,
                    decision=self._decision(fixture) if 'release' in completed else None)

    def reprocess(self, variant='standard', expected_version=None, extractor_version=None):
        """Reprepare frozen authorized inputs; never trigger a broker phase."""
        attempt = self._attempt(variant)
        current = self.projection('michael', variant)['manifest']
        if expected_version is not None and expected_version != current['version']:
            state = deepcopy(self.state)
            state['attempts'][variant].setdefault('failures', []).append(dict(status='stale preparation rejected; newer manifest retained',
                expected_version=str(expected_version)[:160], current_version=current['version'], at=datetime.now(timezone.utc).isoformat()))
            self._save(state)
            raise RuntimeError('Stale preparation: newer manifest already applies; refresh before retry')
        extractor = current['extractor_version'] if extractor_version is None else extractor_version
        if not isinstance(extractor, str) or not extractor.strip() or len(extractor) > 120:
            raise ValueError('Nonempty extractor version (maximum 120 characters) required')
        reused = extractor == current['extractor_version']
        state = deepcopy(self.state)
        selected = state['attempts'][variant]
        if not reused:
            selected['generation'] = selected.get('generation', 0) + 1
            selected['extractor_version'] = extractor
        if current['status'] == 'partial':
            selected.setdefault('failures', []).append(dict(status='synthetic partial preparation retry; unresolved inputs retained',
                manifest_version=current['version'], errors=current['errors'], at=datetime.now(timezone.utc).isoformat()))
        old_state = self.state
        self.state = state
        try:
            snapshots = {audience: self.projection(audience, variant) for audience in ('michael', 'public')}
        finally:
            self.state = old_state
        if not reused:
            selected['history'].append(dict(operation='synthetic reprocessing', projections=snapshots))
        # Persist an audit receipt even when frozen outputs were reused.
        receipt = dict(synthetic=True, reused=reused, status='reused frozen preparation' if reused else 'new simulated extractor generation',
                       manifest=snapshots['michael']['manifest'])
        selected.setdefault('preparations', []).append(deepcopy(receipt))
        self._save(state)
        return receipt

    def _decision(self, fixture):
        ballots = [a for a in fixture['artifacts'] if a['kind'] == 'ballot']
        counts = Counter(a['ballot']['answer'] for a in ballots if a['ballot']['answer'] is not None)
        winner = next((answer for answer, count in counts.items() if count >= 5), None)
        supporters = [a['actor'] for a in ballots if winner is not None and a['ballot']['answer'] == winner]
        nominations = Counter(a['ballot']['nomination'] for a in ballots if a['actor'] in supporters and a['ballot']['nomination'] in supporters)
        author = max(supporters, key=lambda actor: nominations[actor], default=None)
        return dict(counts=dict(counts), denominator=9, threshold=5, winner=winner, author=author, nominations=dict(nominations),
                    explanation=('A5/B4: answer only. J1–J2 share omitted-clause rationale; J3–J4 restrict scope; J5 reserves cost judgment. '
                                 'Only winning-answer voters nominate eligible winning-answer voters. J1/J3 tie 2–2; frozen roster selects J1. '
                                 'No five-person shared rationale is implied.' if winner else
                                 'Deadlock A4/B4/one approved abstention. Denominator remains nine, threshold five. No author or briefs selected.'))

    def trigger(self, phase, request_id, variant='standard'):
        attempt = self._attempt(variant)
        if phase not in PHASES or not isinstance(request_id, str) or not request_id.strip() or len(request_id) > 160:
            raise ValueError('Valid phase and nonempty request_id (maximum 160 characters) required')
        prior = next((r for r in attempt['receipts'] if r['request_id'] == request_id), None)
        if prior:
            if prior['phase'] != phase:
                raise ValueError('request_id already belongs to another phase')
            return deepcopy(prior)
        if phase in attempt['completed']:
            return deepcopy(next(r for r in attempt['receipts'] if r['phase'] == phase))
        if len(attempt['completed']) >= len(PHASES) or PHASES[len(attempt['completed'])] != phase:
            raise ValueError('Synthetic phases must be explicitly triggered in order')
        if variant == 'deadlock' and phase == 'briefs':
            raise ValueError('Deadlocked attempt has no winning brief phase')
        state = deepcopy(self.state)
        current = state['attempts'][variant]
        current['completed'].append(phase)
        receipt = dict(id=f'{variant}-receipt-{len(current["completed"])}', phase=phase, request_id=request_id,
                       synthetic=True, status='synthetic completed; automatic preparation persisted',
                       acknowledged_at=datetime.now(timezone.utc).isoformat(),
                       frozen_inputs=dict(roster='J1–J9 v1', packet='synthetic-packet-v1', candidates='A/B/C v1', policy='local-policy-v1', extractor='synthetic-extractor-v1'))
        current['receipts'].append(receipt)
        # Prepare both policy-scoped snapshots before committing. Old snapshots remain in history.
        old_state = self.state
        self.state = state
        try:
            projections = {audience: self.projection(audience, variant) for audience in ('michael', 'public')}
        finally:
            self.state = old_state
        current['history'].append(dict(phase=phase, projections=projections))
        self._save(state)
        return deepcopy(receipt)

    def artifact(self, id, version, audience='michael', variant='standard'):
        return next((a for a in self.projection(audience, variant)['artifacts'] if a['id'] == id and a['version'] == version), None) or self._missing()

    @staticmethod
    def _missing():
        raise KeyError('Artifact unavailable')

    def review(self, payload):
        if not isinstance(payload, dict):
            raise ValueError('Review object required')
        if payload.get('audience', 'michael') != 'michael':
            raise PermissionError('Only local Michael simulation can review')
        variant = payload.get('variant', 'standard')
        attempt = self._attempt(variant)
        annotation = next((a for a in self.projection('michael', variant)['annotations'] if a['id'] == payload.get('annotation_id')), None)
        if not annotation:
            raise PermissionError('Annotation unavailable')
        action, value, reason = (payload.get(k) for k in ('action', 'value', 'reason'))
        if action not in ('confirm', 'correct', 'reject') or not isinstance(reason, str) or not reason.strip() or len(reason) > 10000:
            raise ValueError('Review action and nonempty reason (maximum 10000 characters) required')
        if not isinstance(value, str) or len(value) > 10000 or (action == 'correct' and not value.strip()):
            raise ValueError('Review value must be text; corrections require a replacement')
        previous = next((r for r in reversed(attempt['reviews']) if r['annotation_id'] == annotation['id']), None)
        if payload.get('base_version') != annotation['version'] or payload.get('previous_event_id') != (previous['id'] if previous else None):
            state = deepcopy(self.state)
            state['attempts'][variant].setdefault('failures', []).append(dict(status='stale review conflict; no review acknowledged',
                annotation_id=annotation['id'], attempted_base_version=str(payload.get('base_version'))[:160],
                attempted_previous_event_id=str(payload.get('previous_event_id'))[:160], current_base_version=annotation['version'],
                current_event_id=previous['id'] if previous else None,
                at=datetime.now(timezone.utc).isoformat()))
            self._save(state)
            raise RuntimeError('Stale review: compare current history and reconcile your retained draft')
        if variant == 'review-failure':
            state = deepcopy(self.state)
            state['attempts'][variant].setdefault('failures', []).append(dict(
                annotation_id=annotation['id'], status='synthetic save failed; no review acknowledged',
                at=datetime.now(timezone.utc).isoformat()))
            self._save(state)
            raise OSError('Synthetic failed save; retain browser draft and retry using standard attempt')
        event = dict(id=f'{variant}-review-{len(attempt["reviews"])+1}', annotation_id=annotation['id'], base_version=annotation['version'],
                     action=action, value=value, reason=reason, previous_event_id=payload.get('previous_event_id'), actor='Michael (local simulation)',
                     acknowledged_at=datetime.now(timezone.utc).isoformat())
        state = deepcopy(self.state)
        state['attempts'][variant]['reviews'].append(event)
        old_state = self.state
        self.state = state
        try:
            snapshots = {audience: self.projection(audience, variant) for audience in ('michael', 'public')}
        finally:
            self.state = old_state
        state['attempts'][variant]['history'].append(dict(review_event_id=event['id'], projections=snapshots))
        self._save(state)
        return deepcopy(event)
