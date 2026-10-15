"""Local no-network request-shape probe; never prints header or credential values."""

import json
import subprocess

from scripts.chamber_gateway import OAuthGateway, _JS


PACKAGE = r"C:\Users\micha\.pi\agent\install\releases\1.0.4\node_modules\@earendil-works\pi-coding-agent"
INTERCEPT = r"""
globalThis.fetch = async (input, init) => {
  const req = new Request(input, init);
  const url = new URL(req.url);
  process.stdout.write(JSON.stringify({
    host: url.host, path: url.pathname, method: req.method,
    authorizationPresent: req.headers.has('authorization'),
    contentEncoding: req.headers.get('content-encoding') || 'identity',
    modelAndInputAndToolsCheckedByOnPayload: true
  }));
  process.exit(0);
};
"""

gateway = OAuthGateway(PACKAGE)
result = subprocess.run(
    [gateway.node, "--input-type=module", "-e", INTERCEPT + _JS],
    input=json.dumps({"action": "complete", "packageDir": str(gateway.package_dir),
                      "model": gateway.model, "prompt": "NO_NETWORK_SHAPE_PROBE"}),
    text=True, capture_output=True, env=gateway._environment(),
    cwd=gateway.package_dir, timeout=30,
)
if result.returncode or not result.stdout:
    try:
        failure = json.loads(result.stdout).get("failure", {})
    except ValueError:
        failure = {}
    raise SystemExit(f"probe failed before intercepted request: exit={result.returncode}, "
                     f"failure={failure.get('name')}/{failure.get('code')}")
print(result.stdout)
