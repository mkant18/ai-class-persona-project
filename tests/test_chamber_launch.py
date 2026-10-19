import json
import os
import stat
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from scripts.chamber_launch import parse_output, save, SyntheticRun, ROSTER, select_session, session_gateway
from scripts.chamber_gateway import CodexOAuthGateway


BODY = 'Position x. Mechanism S1. Strongest objection S2. Evidence limits synthetic. Methods supplied fixture only.'


class FixtureWorker:
    """Test double, never isolation evidence."""
    def __init__(self, image, packet, **binding):
        self.packet, self.binding, self.launch_id = packet, binding, 'fixture-launch'

    def __enter__(self):
        return self

    def __exit__(self, *_):
        pass

    def start(self):
        return {'type': 'generate', 'launch_id': self.launch_id, 'packet': self.packet}

    def complete(self, text):
        return text


class FixtureGateway:
    """No model calls. Exercises supervisor's state/identity validation only."""
    def complete(self, prompt):
        packet = json.loads(prompt)
        value = {'body': BODY}
        if packet['stage'] == 'ballot':
            value.update(answer='y' if 'answer y' in packet['assignment'] else 'x', nomination=ROSTER[0])
            if packet['allow_abstention']:
                value.update(answer=None, nomination=None)
        return json.dumps(value), {'test_double': True}


class LaunchTests(unittest.TestCase):
    def test_startup_asks_provider_then_pi_model(self):
        answers = iter(('2', '2'))
        prompts = []
        def ask(prompt):
            prompts.append(prompt)
            return next(answers)
        self.assertEqual(select_session(ask=ask), {'provider': 'pi', 'model': 'gpt-6-luna'})
        self.assertEqual(len(prompts), 2)
        self.assertIn('Session provider', prompts[0])
        self.assertIn('Pi model', prompts[1])

    def test_explicit_choice_never_prompts_or_falls_back(self):
        def no_prompt(prompt):
            self.fail('Explicit choice must not prompt')
        self.assertEqual(select_session('pi', 'gpt-6-sol', ask=no_prompt)['model'], 'gpt-6-sol')
        self.assertEqual(select_session('codex', ask=no_prompt), {'provider': 'codex', 'model': None})
        from scripts.project_config import discover_codex_cli
        if discover_codex_cli() is None:
            with tempfile.TemporaryDirectory() as tmp:
                cli = Path(tmp) / "codex"
                cli.write_text("#!/bin/sh\nexit 0\n", encoding="utf-8")
                cli.chmod(cli.stat().st_mode | stat.S_IEXEC)
                previous = os.environ.get("PATH", "")
                os.environ["PATH"] = tmp + os.pathsep + previous
                try:
                    native = session_gateway({"provider": "codex", "model": None}, None)
                finally:
                    os.environ["PATH"] = previous
        else:
            native = session_gateway({"provider": "codex", "model": None}, None)
        self.assertIsInstance(native, CodexOAuthGateway)
        with self.assertRaises(ValueError):
            select_session('pi', 'arbitrary', ask=no_prompt)
        with self.assertRaises(ValueError):
            select_session('claude', 'gpt-6-sol', ask=no_prompt)

    def test_model_cannot_choose_identity_operation_or_path(self):
        body = 'Position x. Mechanism S1. Strongest objection S2. Evidence limits synthetic. Methods no research.'
        self.assertEqual(parse_output(json.dumps({'body': body}), 'argument'), {'body': body})
        for extra in ('actor', 'operation', 'session', 'path', 'endpoint', 'model', 'tools'):
            with self.subTest(extra=extra), self.assertRaises(ValueError):
                parse_output(json.dumps({'body': body, extra: 'forged'}), 'argument')
        with self.assertRaises(ValueError):
            parse_output(json.dumps({'body': body, 'answer': 'unknown', 'nomination': 'coordinator'}), 'ballot')

    def test_malformed_incomplete_and_oversized_outputs_fail(self):
        for value in ('[]', '{}', 'plain text', json.dumps({'body': 'missing methods'}),
                      json.dumps({'body': 'x' * 12001})):
            with self.subTest(value=value[:30]), self.assertRaises(ValueError):
                parse_output(value, 'initial')

    def test_exact_artifacts_are_create_only(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'stage' / 'prompt.json'
            save(path, {'prompt': 'exact\ntext'})
            before = path.read_bytes()
            with self.assertRaises(FileExistsError):
                save(path, {'prompt': 'overwritten'})
            self.assertEqual(path.read_bytes(), before)

    @patch('scripts.chamber_launch.DockerWorker', FixtureWorker)
    def test_supervisor_preserves_release_barriers_and_replays(self):
        with tempfile.TemporaryDirectory() as directory:
            run = SyntheticRun(Path(directory) / 'run', 'test-image', FixtureGateway())
            result = run.run()
            self.assertEqual((result['phase'], result['tally']['denominator'], result['generations']), ('closed', 3, 26))
            prompts = [json.loads(p.read_text(encoding='utf-8')) for p in sorted((run.path / 'stages').glob('*/prompt.json'))]
            for packet in prompts:
                if packet['phase'] == 'initial':
                    self.assertFalse(any(e['kind'] in {'initial', 'clerk-note'} for e in packet['visible']))
                if packet['phase'] == 'argument':
                    self.assertFalse(any(e['kind'] in {'argument', 'candidate'} and e['round'] == packet['round']
                                         and e['actor'] != packet['actor'] for e in packet['visible']))
                if packet['phase'] == 'ballot':
                    self.assertFalse(any(e['kind'] == 'ballot' for e in packet['visible']))

    @patch('scripts.chamber_launch.DockerWorker', FixtureWorker)
    def test_malicious_model_operation_is_not_executed(self):
        class MaliciousGateway:
            def complete(self, prompt):
                return json.dumps({'body': BODY, 'operation': 'shell', 'actor': 'coordinator'}), {}
        with tempfile.TemporaryDirectory() as directory:
            run = SyntheticRun(Path(directory) / 'run', 'test-image', MaliciousGateway())
            try:
                with self.assertRaises(ValueError):
                    run.stage(ROSTER[0], 'initial', 'synthetic')
                self.assertFalse(any(e['kind'] == 'initial' for e in run.broker.forum.events))
            finally:
                run.broker.close()

    @patch('scripts.chamber_launch.DockerWorker', FixtureWorker)
    def test_abstention_and_deadlock_preserve_full_roster_and_recovery(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            main = SyntheticRun(root / 'main', 'test-image', FixtureGateway())
            main.run()
            for scenario, phase in (('abstention', 'closed'), ('deadlock', 'deadlocked')):
                branch = SyntheticRun(root / scenario, 'test-image', FixtureGateway(),
                                      checkpoint=main.path / 'pre-ballot-checkpoint')
                result = branch.supplementary(scenario)
                self.assertEqual(result['phase'], phase)
                self.assertEqual(result['tally']['denominator'], 3)
                self.assertEqual(result['replay'], 'passed')


if __name__ == '__main__':
    unittest.main()
