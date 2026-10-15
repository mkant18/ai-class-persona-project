"""Start supported native ChatGPT sign-in; browser interaction belongs to Michael."""
import subprocess
from pathlib import Path
from scripts.chamber_gateway import OAuthGateway

root = Path(__file__).resolve().parents[2]
home = root / '.chamber-runtime/codex-oauth-home'
home.mkdir(parents=True, exist_ok=True)
environment = OAuthGateway._environment()
environment['CODEX_HOME'] = str(home)
# Login output remains in the ignored trusted native store, never the process archive.
with (home / 'login-output.log').open('w', encoding='utf-8') as stream:
    result = subprocess.run(['node', str(root / '.chamber-runtime/codex-current/node_modules/@openai/codex/bin/codex.js'),
                             '-c', 'forced_login_method="chatgpt"', 'login'],
                            cwd=home, env=environment, stdout=stream, stderr=subprocess.STDOUT)
print('Native sign-in completed' if result.returncode == 0 else 'Native sign-in did not complete')
raise SystemExit(result.returncode)
