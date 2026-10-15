"""Actual worker crash/stale IPC and isolated synthetic-auth negative probes."""
import json
import os
from pathlib import Path
import tempfile
from unittest.mock import patch

from scripts.chamber_gateway import OAuthGateway, CodexOAuthGateway, GatewayError
from scripts.chamber_isolation import DockerWorker, IsolationError

root = Path(__file__).resolve().parents[2]
image = 'sha256:725926c22fdd8ff270983e427485e74033dc2ae41f1444ecd15ea249eb06e27d'
checks = {}
binding = dict(actor='fixture-probe', case_id='synthetic-probe', phase='initial', round_number=1, timeout=20)
worker = DockerWorker(image, {'fixture': 'crash'}, **binding)
try:
    worker.start()
    old_launch = worker.launch_id
    worker._docker('kill', worker.container_id)
    try:
        worker.complete('SYNTHETIC should not be accepted')
    except (IsolationError, OSError):
        checks['crashed_worker_completion_denied'] = True
    else:
        checks['crashed_worker_completion_denied'] = False
finally:
    worker.close()
fresh = DockerWorker(image, {'fixture': 'fresh'}, **binding)
try:
    fresh.start()
    checks['fresh_launch_identity'] = fresh.launch_id != old_launch
    fresh._send({'type': 'completion', 'launch_id': old_launch, 'text': 'SYNTHETIC stale replay'})
    try:
        fresh._read()
    except IsolationError:
        checks['stale_launch_replay_denied'] = True
    else:
        checks['stale_launch_replay_denied'] = False
finally:
    fresh.close()

cli = root / '.chamber-runtime/codex-current/node_modules/.bin/codex.cmd'
with tempfile.TemporaryDirectory(prefix='chamber-auth-negative-') as directory:
    fixture = Path(directory)
    native_home = fixture / '.chamber-runtime/codex-oauth-home'
    native_home.mkdir(parents=True)
    # Independent synthetic credential fixture, never copied from any actual account.
    (native_home / 'auth.json').write_text(json.dumps({'auth_mode': 'apikey',
        'OPENAI_API_KEY': 'SYNTHETIC_CANARY_NEVER_A_REAL_KEY'}), encoding='utf-8')
    native = CodexOAuthGateway(cli, native_home)
    try:
        native.check()
    except GatewayError:
        checks['native_api_key_store_refused'] = True
    else:
        checks['native_api_key_store_refused'] = False
    pi_home = fixture / 'pi-profile'
    auth = pi_home / '.pi/agent/auth.json'
    auth.parent.mkdir(parents=True)
    auth.write_text(json.dumps({'openai-codex': {'type': 'api_key',
        'key': 'SYNTHETIC_CANARY_NEVER_A_REAL_KEY'}}), encoding='utf-8')
    package = Path.home() / '.pi/agent/install/releases/1.0.4/node_modules/@earendil-works/pi-coding-agent'
    pi = OAuthGateway(package)
    with patch.dict(os.environ, {'USERPROFILE': str(pi_home), 'HOME': str(pi_home),
                                 'OPENAI_API_KEY': 'SYNTHETIC_OVERRIDE',
                                 'ANTHROPIC_API_KEY': 'SYNTHETIC_OVERRIDE'}):
        try:
            pi.check()
        except GatewayError:
            checks['pi_api_key_store_and_env_refused'] = True
        else:
            checks['pi_api_key_store_and_env_refused'] = False
report = {'label': 'Actual negative checks; independent synthetic auth fixtures; no real credential changed',
          'image': image, 'checks': checks,
          'scope': 'Worker crash/stale IPC and non-OAuth native-store refusal. Auth quota event parsing tested separately; no quota exhaustion caused.'}
print(json.dumps(report, indent=2))
raise SystemExit(0 if checks and all(checks.values()) else 1)
