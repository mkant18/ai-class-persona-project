Command: `docker info --format '{{.OSType}} {{.Architecture}}'`
Result: `linux x86_64`

Command: `docker image inspect --format '{{.Id}} {{json .RepoDigests}}' python:3.11-slim-bookworm`
Result: `sha256:0bee7276f83efd4a1ee05bbbf4281d95ed28e079220a9457f25a93e3f1e3c31b ["python@sha256:0bee7276f83efd4a1ee05bbbf4281d95ed28e079220a9457f25a93e3f1e3c31b"]`

Command: `docker build --pull=false --build-arg PYTHON_BASE=python:3.11-slim-bookworm@sha256:0bee7276f83efd4a1ee05bbbf4281d95ed28e079220a9457f25a93e3f1e3c31b --tag chamber-worker:luna-final-20261015-a19e runtime/chamber-worker`
Result: exit 0. Final immutable image ID: `sha256:868a3d2aaa8c6a1d441b807fa1cbba25a83bafbb1873e3299d325664e61149c7`. Full output in `build-output.txt`.

Command: `python -m unittest tests.test_chamber_isolation -v`
Result: exit 0; 4 tests passed in 6.545s. Full output in `tests-output.txt`.

Command: `python -c "import json,subprocess; from scripts.chamber_isolation import verify_isolation; image=subprocess.check_output(['docker','image','inspect','--format','{{.Id}}','chamber-worker:luna-final-20261015-a19e'],text=True).strip(); report=verify_isolation(image,output='process/setup-2026-10-15-secure-runtime/luna/isolation-probe-007'); print(json.dumps({'image_id':image,'status':report['status'],'receipts':report['receipts'],'scope':report['scope'],'URL probe':report['URL probe']},indent=2))"`
Result: exit 0; `passed`; exact immutable image ID and two sanitized probe-stage receipts in `isolation-probe-007/verification.json`; stdout in `isolation-command-output.txt`.
