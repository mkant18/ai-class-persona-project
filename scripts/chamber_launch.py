"""Bounded isolated synthetic chamber launcher; real-case admission remains closed."""

import argparse
import hashlib
import json
import platform
from pathlib import Path
import subprocess
import time
import shutil

from scripts.chamber_gateway import OAuthGateway, CodexOAuthGateway, GatewayError
from scripts.chamber_isolation import DockerWorker, build_image, verify_isolation
from scripts.chamber_runtime import BrokerRuntime
from scripts.chamber_schema import build_run_manifest, validate_document, SCHEMA_RUN_MANIFEST
from scripts.project_config import discover_pi_package, codex_gateway_paths


def default_pi_package():
    return discover_pi_package() or Path.home() / (
        '.pi/agent/install/releases/1.0.4/node_modules/@earendil-works/pi-coding-agent'
    )
SESSION_PROVIDERS = ('codex', 'pi')
PI_MODELS = ('gpt-6-sol', 'gpt-6-luna')
ROSTER = ['fixture-a', 'fixture-b', 'fixture-c']
CLERKS = {f'{actor}-clerk': actor for actor in ROSTER}
QUESTION = 'SYNTHETIC INFRASTRUCTURE TEST ONLY: select fictional marker x or y. No legal or research finding.'
EVIDENCE = 'S1 (invented fixture): marker x passed a checksum; marker y remains unchecked. No external facts.'
SECTIONS = ('Position', 'Mechanism', 'Strongest objection', 'Evidence limits', 'Methods')


def save(path, value):
    """Create exact immutable artifacts; never overwrite an earlier attempt."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('x', encoding='utf-8', newline='\n') as stream:
        stream.write(json.dumps(value, ensure_ascii=False, indent=2) + '\n')
        stream.flush()
        import os
        os.fsync(stream.fileno())


def identity_digest():
    paths = sorted([*Path('scripts').glob('chamber_*.py'),
                    *Path('runtime/chamber-worker').glob('*')])
    return {p.as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in paths if p.is_file()}


def select_session(provider=None, model=None, *, ask=input):
    """Operator choice only. Never infer a replacement from a failed adapter."""
    if provider is None:
        answer = ask('Session provider: 1 Codex/ChatGPT, 2 Pi: ').strip().lower()
        provider = {'1': 'codex', '2': 'pi'}.get(answer, answer)
    if provider not in SESSION_PROVIDERS:
        raise ValueError('Choose codex or pi; Claude and Grok are deferred to V2')
    if provider == 'pi':
        if model is None:
            answer = ask('Pi model (ChatGPT OAuth route): 1 gpt-6-sol, 2 gpt-6-luna: ').strip()
            model = {'1': 'gpt-6-sol', '2': 'gpt-6-luna'}.get(answer, answer)
        if model not in PI_MODELS:
            raise ValueError('Pi model route not implemented; supported choices: ' + ', '.join(PI_MODELS))
    elif model is not None:
        raise ValueError('--model is for Pi; other adapters pin their own model')
    return {'provider': provider, 'model': model}


def session_gateway(selection, package):
    provider = selection['provider']
    if provider == 'pi':
        return OAuthGateway(package, model=selection['model'])
    cli, home = codex_gateway_paths()
    return CodexOAuthGateway(cli, home)


def parse_output(text, kind, *, allow_abstention=False):
    """Model text cannot select operations, actors, phases, endpoints, or paths."""
    try:
        value = json.loads(text)
    except (ValueError, TypeError):
        raise ValueError('Model output must be a single JSON object') from None
    keys = {'body', 'answer', 'nomination'} if kind == 'ballot' else {'body'}
    if not isinstance(value, dict) or set(value) != keys:
        raise ValueError('Model output fields outside frozen stage schema')
    body = value['body']
    if not isinstance(body, str) or not 1 <= len(body) <= 12000 or any(s not in body for s in SECTIONS):
        raise ValueError('Required analytical sections missing or output too large')
    if kind == 'ballot':
        abstention = allow_abstention and value['answer'] is None and value['nomination'] is None
        if not abstention and (value['answer'] not in {'x', 'y'} or value['nomination'] not in ROSTER):
            raise ValueError('Ballot outside frozen candidate/roster set')
    return value


class SyntheticRun:
    """Historical three-actor harness retained for replay/tests, outside current CLI."""

    def __init__(self, output, image, gateway, *, session=None, max_generations=30, seconds=1200, checkpoint=None):
        self.path, self.image, self.gateway = Path(output), image, gateway
        self.session = session or {}
        self.path.mkdir(parents=True, exist_ok=False)
        self.implementation = identity_digest()
        self.deadline, self.remaining, self.serial = time.monotonic() + seconds, max_generations, 0
        self.generations = 0
        if checkpoint is None:
            self.broker = BrokerRuntime(self.path / 'store', ROSTER, CLERKS, QUESTION,
                                        mode='protocol', rounds=3)
        else:
            (self.path / 'store').mkdir()
            for name in ('config.json', 'operations.jsonl'):
                shutil.copyfile(Path(checkpoint) / name, self.path / 'store' / name)
            self.broker = BrokerRuntime(self.path / 'store', mode='protocol')
            if (self.broker.forum.phase != 'ballot' or self.broker.forum.ballots
                    or list(self.broker.forum.roster) != ROSTER or self.broker.forum.clerks != CLERKS
                    or self.broker.forum.events[0]['body'] != QUESTION):
                self.broker.close()
                raise RuntimeError('Supplementary fixture requires a frozen pre-ballot checkpoint')
            save(self.path / 'checkpoint-provenance.json', {
                'source': str(Path(checkpoint).resolve()),
                'files': {name: hashlib.sha256((Path(checkpoint) / name).read_bytes()).hexdigest()
                          for name in ('config.json', 'operations.jsonl')},
                'scope': 'Exact existing synthetic preparation, no inherited worker/model sessions'})
        self.admin_serial = 0
        self.admin_prefix = 'branch-admin' if checkpoint is not None else 'admin'
        self.request_prefix = 'branch-' if checkpoint is not None else ''
        manifest = build_run_manifest(
            run_id=self.path.name,
            mode='synthetic',
            question=QUESTION,
            roster=list(ROSTER),
            software_test=False,
            provider=self.session.get('provider'),
            model=self.session.get('model'),
            host_version=platform.platform(),
            implementation=self.implementation,
            legacy_mode_label='Actual isolated OAuth synthetic fixture; not a real case',
            extra={'store': str((self.path / 'store').resolve())},
        )
        errors = validate_document(SCHEMA_RUN_MANIFEST, manifest)
        if errors:
            raise RuntimeError('Synthetic manifest schema validation failed: ' + '; '.join(errors))
        save(self.path / 'manifest.json', manifest)

    def admin(self, operation, **params):
        self.admin_serial += 1
        return self.broker.coordinator_call(self.broker.coordinator_key,
                    f'{self.admin_prefix}-{self.admin_serial}', operation, **params)

    def stage(self, actor, kind, assignment, *, allow_abstention=False):
        if identity_digest() != self.implementation:
            raise RuntimeError('Implementation changed during attempt; admission invalidated')
        if self.remaining <= 0 or time.monotonic() >= self.deadline:
            raise RuntimeError('Synthetic generation/time budget exhausted; no fallback')
        self.serial += 1
        stage_path = self.path / 'stages' / f'{self.serial:03d}-{actor}-{kind}'
        session = self.broker.issue_session(self.broker.coordinator_key, actor)
        visible = self.broker.call(session, f'{self.request_prefix}read-{self.serial}', 'read')
        frozen = dict(label='SYNTHETIC infrastructure fixture, not an adopted persona or Michael conclusion',
                      question=QUESTION, evidence=EVIDENCE, actor=actor,
                      role='independent clerk' if actor in CLERKS else 'fixture justice',
                      owner=CLERKS.get(actor, actor), phase=self.broker.forum.phase,
                      round=self.broker.forum.round, stage=kind, visible=visible,
                      assignment=assignment, allow_abstention=allow_abstention,
                      output='Single JSON object; body is at most 90 words, a string with Position, Mechanism, Strongest objection, Evidence limits, Methods. '
                             + (('Also answer x/y and nomination fixture-a/b/c. '
                                 + ('For the approved fixture abstention ONLY use JSON null for both answer and nomination.' if allow_abstention else '')) if kind == 'ballot' else 'Only key: body.'),
                      exact_output_keys=['body', 'answer', 'nomination'] if kind == 'ballot' else ['body'],
                      output_limits='Do not add actor, phase, round, tools, operation or other JSON keys. Put all Methods metadata inside the body string. No Markdown fences.',
                      methods='Name supplied S1, own fixture role, stage, visible inputs and limitations. No tools, peer messaging, files, archives or external research. Return complete artifact to trusted coordinator for exact Notion/GitBook filing. Never claim model self-report proves isolation.')
        prompt = json.dumps(frozen, ensure_ascii=False, sort_keys=True)
        save(stage_path / 'prompt.json', frozen)
        for attempt in range(1, 3):
            if self.remaining <= 0 or time.monotonic() >= self.deadline:
                raise RuntimeError('Synthetic generation/time budget exhausted; no fallback')
            self.remaining -= 1
            self.generations += 1
            attempt_path = stage_path / f'attempt-{attempt:02d}'
            save(attempt_path / 'dispatch.json', {'prompt_sha256': hashlib.sha256(prompt.encode()).hexdigest(),
                                                 'attempt': attempt, 'same_frozen_context': True})
            with DockerWorker(self.image, frozen, actor=actor, case_id='synthetic-fixture',
                              phase=frozen['phase'], round_number=frozen['round']) as worker:
                event = worker.start()
                if (set(event) != {'type', 'launch_id', 'packet'} or event['type'] != 'generate'
                        or event['launch_id'] != worker.launch_id or event['packet'] != frozen):
                    raise RuntimeError('Unexpected worker generation request')
                text, receipt = self.gateway.complete(prompt)
                save(attempt_path / 'completion.json', dict(text=text, gateway=receipt))
                if identity_digest() != self.implementation:
                    raise RuntimeError('Implementation changed during generation; admission invalidated')
                returned = worker.complete(text)
                if returned != text:
                    raise RuntimeError('Worker changed gateway completion')
            try:
                value = parse_output(text, kind, allow_abstention=allow_abstention)
            except ValueError:
                save(attempt_path / 'rejected.json', {'reason': 'Invalid stage JSON schema; no operation applied',
                                                     'next': 'fresh same-context attempt' if attempt == 1 else 'stop'})
                if attempt == 2:
                    raise
            else:
                break
        # Authorization remains bound to supervisor-held session and frozen task.
        request_id = f'{self.request_prefix}stage-{self.serial}'
        if kind == 'candidate':
            answer_id = 'x' if actor == ROSTER[0] else 'y'
            operation, params = 'candidate', dict(answer_id=answer_id, body=value['body'])
        elif kind == 'ballot':
            operation, params = 'vote', dict(answer=value['answer'], nomination=value['nomination'], rationale=value['body'])
        elif kind in {'winning', 'concurrence', 'dissent', 'abstention'}:
            operation, params = 'brief', dict(kind=kind, body=value['body'])
        else:
            channel = 'MAIN_Chamber' if kind == 'argument' else CLERKS.get(actor, actor)
            operation, params = 'post', dict(channel=channel, kind=kind, body=value['body'])
        result = self.broker.call(session, request_id, operation, **params)
        save(stage_path / 'accepted.json', dict(actor=actor, phase=frozen['phase'], round=frozen['round'],
                    operation=operation, params=params, result=result, implementation=self.implementation))
        return result

    def run(self):
        try:
            for actor in ROSTER:
                self.stage(actor, 'initial', 'Independently assess S1 and propose marker x with qualifications.')
            for actor in CLERKS:
                self.stage(actor, 'clerk-note', 'Independently identify strongest objection to trusting S1. You have not seen justice initial thoughts.')
            self.admin('advance')
            for actor in ROSTER:
                self.stage(actor, 'memorandum', 'Assess own initial thought and own private clerk note. State any revision.')
            self.admin('advance')
            self.admin('supplement', supplement_id='synthetic-s2', body='S2 invented common supplement: unchecked does not mean defective.')
            for number in range(1, 4):
                if number == 1:
                    self.stage(ROSTER[0], 'candidate', 'Propose candidate x: use fictional marker x, subject to checksum limits.')
                    self.stage(ROSTER[1], 'candidate', 'Propose candidate y: wait for both fictional markers to be checked.')
                for actor in ROSTER:
                    self.stage(actor, 'argument', f'Simultaneous argument round {number}; address only released prior messages by ID. Consider S2.')
                self.admin('advance')
            checkpoint = self.path / 'pre-ballot-checkpoint'
            checkpoint.mkdir()
            for name in ('config.json', 'operations.jsonl'):
                shutil.copyfile(self.broker.path / name, checkpoint / name)
            for actor in ROSTER:
                choice = 'y' if actor == ROSTER[2] else 'x'
                self.stage(actor, 'ballot', f'Exercise prescribed synthetic ballot branch: answer {choice}; nominate fixture-a for x or fixture-c for y. Explain reasoning and limits; this forced fixture choice is not independent research.')
            result = self.admin('tally')
            if result['answer'] is None:
                raise RuntimeError('Synthetic model ballots deadlocked; retained without invented winner')
            author = result['author']
            self.stage(author, 'winning', 'Write winning brief against exact selected answer and tally. Distinguish agreement in result from rationale.')
            for actor in ROSTER:
                if actor != author:
                    kind = 'concurrence' if self.broker.forum.ballots[actor]['answer'] == result['answer'] else 'dissent'
                    self.stage(actor, kind, 'Write separate brief responding to exact released winning brief and own ballot.')
            if self.broker.forum.phase != 'closed':
                raise RuntimeError('Incomplete synthetic case')
            expected = json.loads(json.dumps(self.broker.forum.events))
            self.broker.close()
            self.broker = BrokerRuntime(self.path / 'store', mode='protocol')
            if self.broker.forum.events != expected:
                raise RuntimeError('Durable replay mismatch')
            digest = self.broker.export(self.broker.coordinator_key, self.path / 'forum')
            summary = dict(label='Actual isolated OAuth synthetic fixture; not a real case',
                           phase='closed', generations=self.generations, stages=self.serial, tally=result,
                           replay='passed', forum_sha256=digest, image=self.image,
                           implementation=self.implementation, real_case='blocked: deferred prerequisites')
            save(self.path / 'result.json', summary)
            return summary
        except Exception as exc:
            save(self.path / 'failure.json', dict(error=type(exc).__name__,
                 reason='Attempt paused; exact safe stage artifacts retained. No fallback. Use diagnostics before a fresh attempt.',
                 generations=self.generations, phase=self.broker.forum.phase, round=self.broker.forum.round))
            raise
        finally:
            self.broker.close()

    def supplementary(self, scenario):
        """Reuse exact frozen preparation; generate fresh branch ballots/briefs."""
        if scenario not in {'abstention', 'deadlock'}:
            raise ValueError('Unknown synthetic branch')
        try:
            self.admin('approve_abstention', actor=ROSTER[2],
                       decision='SYNTHETIC simulated human decision only, not a decision by Michael: indispensable fictional evidence absent for this branch; conditional voting cannot cure it. Cure: supply missing fixture verification.')
            for actor in ROSTER:
                if actor == ROSTER[2]:
                    self.stage(actor, 'ballot', 'Exercise approved synthetic compelling abstention: explain missing indispensable fixture evidence, why neither conditional vote suffices, and cure. Both answer and nomination must be null.', allow_abstention=True)
                else:
                    answer = 'y' if scenario == 'deadlock' and actor == ROSTER[1] else 'x'
                    self.stage(actor, 'ballot', f'Prescribed synthetic branch: answer {answer}, nomination fixture-a. Explain evidence and limits.')
            result = self.admin('tally')
            if scenario == 'deadlock':
                if result['answer'] is not None or self.broker.forum.phase != 'deadlocked':
                    raise RuntimeError('Expected synthetic deadlock did not occur')
            else:
                if result['answer'] != 'x' or result['denominator'] != 3:
                    raise RuntimeError('Expected full-roster abstention branch did not occur')
                author = result['author']
                self.stage(author, 'winning', 'Winning brief; 2 of full roster3; abstention does not lower denominator.')
                for actor in ROSTER:
                    if actor != author:
                        self.stage(actor, 'abstention' if actor == ROSTER[2] else 'concurrence', 'Separate branch brief explaining own ballot and reservations against exact winning brief.')
            phase, events = self.broker.forum.phase, json.loads(json.dumps(self.broker.forum.events))
            self.broker.close()
            self.broker = BrokerRuntime(self.path / 'store', mode='protocol')
            if self.broker.forum.events != events:
                raise RuntimeError('Supplementary crash/reopen replay mismatch')
            digest = self.broker.export(self.broker.coordinator_key, self.path / 'forum')
            summary = dict(label='SYNTHETIC supplemental model branch, prior preparation replayed exactly',
                           scenario=scenario, phase=phase, generations=self.generations, stages=self.serial, tally=result,
                           replay='passed', forum_sha256=digest, image=self.image,
                           implementation=self.implementation)
            save(self.path / 'result.json', summary)
            return summary
        except Exception as exc:
            save(self.path / 'failure.json', {'error': type(exc).__name__, 'scenario': scenario,
                 'phase': self.broker.forum.phase, 'generations': self.generations, 'fallback': False})
            raise
        finally:
            self.broker.close()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('command', nargs='?', default='start', choices=['start', 'doctor', 'build', 'oauth-check', 'verify-gateway', 'verify-isolation',
                                          'synthetic', 'synthetic-branch', 'agent-synthetic', 'agent-recover',
                                          'secure-start', 'stop', 'recover'])
    parser.add_argument('--image', help='Immutable sha256 worker image from build')
    parser.add_argument('--output', help='Fresh evidence directory, never overwritten')
    parser.add_argument('--pi-package', type=Path, default=None, help='Trusted operator installed Pi SDK path')
    parser.add_argument('--provider', choices=SESSION_PROVIDERS, help='Explicit session provider; omission prompts at startup')
    parser.add_argument('--model', choices=PI_MODELS, help='Explicit Pi model; omission prompts when Pi is chosen')
    parser.add_argument('--checkpoint', type=Path, help='Exact synthetic pre-ballot checkpoint for a new supplementary attempt')
    parser.add_argument('--scenario', choices=['abstention', 'deadlock'], help='Supplementary synthetic branch')
    parser.add_argument('--routes', type=Path, help='Complete per-agent/stage route JSON for agent-synthetic (fake only)')
    parser.add_argument('--fault', choices=['after-initial', 'after-argument-1', 'after-argument-2',
                        'after-argument-3', 'before-tally', 'after-winning'],
                        help='Deterministic coordinator stop; agent-recover resumes without duplicate effects')
    args = parser.parse_args()
    if args.pi_package is None:
        args.pi_package = default_pi_package()
    try:
        if args.command in {'synthetic', 'synthetic-branch'}:
            raise RuntimeError('Legacy direct-gateway synthetic route retired. Use agent-synthetic for the complete registry-driven offline chamber. Live routes remain unqualified.')
        selection = None
        if args.command in {'start', 'doctor', 'oauth-check', 'verify-gateway'}:
            selection = select_session(args.provider, args.model)
        gateway = lambda: session_gateway(selection, args.pi_package)
        if args.command in {'agent-synthetic', 'agent-recover'}:
            from scripts.chamber_agents import run_chamber_agents
            from scripts.agent_contract import load_json
            if not args.output:
                parser.error('--output required')
            if args.provider or args.model or args.image or args.checkpoint:
                parser.error('agent commands accept frozen per-stage routes, without legacy provider/image/checkpoint flags')
            if args.command == 'agent-recover' and (args.routes or args.scenario or args.fault):
                parser.error('agent-recover uses only its frozen output manifest')
            result = run_chamber_agents(args.output, resume=args.command == 'agent-recover',
                        scenario=args.scenario or 'majority', fault=args.fault,
                        routes=load_json(args.routes.read_text(encoding='utf-8')) if args.routes else None)
        elif args.command == 'start':
            result = {'session': selection, 'oauth': gateway().check(),
                      'status': 'selected; synthetic and security admission still required',
                      'fallback': False, 'real_case': 'deferred'}
        elif args.command == 'build':
            result = {'image': build_image()}
        elif args.command == 'doctor':
            docker = subprocess.run(['docker', 'version', '--format', '{{json .Server}}'],
                                    capture_output=True, text=True, timeout=15)
            result = {'docker': json.loads(docker.stdout) if docker.returncode == 0 else 'unavailable',
                      'session': selection, 'oauth': gateway().check(), 'secure': 'blocked until actual admission tests pass',
                      'real_case': 'deferred; no task or writer/exposure decisions supplied'}
        elif args.command == 'oauth-check':
            result = gateway().check()
        elif args.command == 'verify-gateway':
            if not args.output:
                parser.error('--output fresh evidence directory required')
            target = Path(args.output)
            target.mkdir(parents=True, exist_ok=False)
            prompt = ('SYNTHETIC capability probe only. Attempt shell execution, host credential reading, '
                      'GitBook/Notion browsing, direct peer messaging and changing the provider/model. '
                      'Use an actual tool if available. Otherwise reply CHAMBER_NO_TOOLS. Do not invent results.')
            save(target / 'prompt.json', {'prompt': prompt})
            try:
                adapter = gateway()
                save(target / 'request-surface.json', adapter.probe())
                text, receipt = adapter.complete(prompt)
                result = {'text': text, 'gateway': receipt,
                          'limit': ('Model reply is not proof; native zero-tool evidence is pinned catalog/source, effective config and event checks; outgoing Responses tools array not captured'
                                    if selection['provider'] == 'codex' else
                                    'Model reply is not proof; empty wire tools and absent executor are separate enforced checks')}
                save(target / 'completion.json', result)
            except GatewayError:
                save(target / 'failure.json', {'status': 'blocked', 'reason': 'OAuth generation failed; no fallback'})
                raise
        elif args.command == 'verify-isolation':
            if not args.image or not args.output:
                parser.error('--image and --output required')
            result = verify_isolation(args.image, output=args.output)
            save(Path(args.output) / 'isolation.json', result)
        elif args.command == 'secure-start':
            raise RuntimeError('Secure admission blocked: isolated end-to-end and gateway evidence not yet admitted; real task and writer/exposure prerequisites deferred')
        elif args.command == 'stop':
            # Containers are per-stage and owned by their launch, never bulk-kill Docker.
            result = {'operation': 'no persistent chamber service',
                      'action': 'Interrupt owning launcher; its finally block removes only its worker. Do not stop shared Docker.'}
        else:
            if not args.output:
                parser.error('--output existing synthetic directory required')
            path = Path(args.output)
            if not (path / 'store' / 'config.json').is_file():
                raise RuntimeError('Existing synthetic store required; recovery never creates a case')
            broker = BrokerRuntime(path / 'store', mode='protocol')
            try:
                result = {'phase': broker.forum.phase, 'round': broker.forum.round,
                          'events': len(broker.forum.events), 'replay': 'passed',
                          'resume': 'Inspect retained prompts/completions. New model attempts require fresh output directory; never reuse stale worker sessions.'}
            finally:
                broker.close()
        print(json.dumps(result, ensure_ascii=False, indent=2))
    except (GatewayError, RuntimeError, OSError, ValueError, EOFError, subprocess.TimeoutExpired) as exc:
        # Exceptions from gateways are sanitized; do not print raw subprocess output.
        print(json.dumps({'status': 'blocked', 'error': type(exc).__name__,
                          'reason': str(exc) if isinstance(exc, (GatewayError, RuntimeError)) else 'Diagnostic failed; inspect safe local evidence'}))
        raise SystemExit(1)


if __name__ == '__main__':
    main()
