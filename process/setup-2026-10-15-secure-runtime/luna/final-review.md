# Final independent runtime review

Date: 2026-10-15
Scope: read-only review of `scripts/chamber_launch.py`, `scripts/chamber_gateway.py`, `scripts/chamber_isolation.py`, `runtime/chamber-worker/{Dockerfile,.dockerignore,worker.py}`, and their launch, gateway, and isolation tests. No source files changed for this review. V1 target is ChatGPT/Codex and Pi; Claude/Grok remain deferred.

## Findings

1. **Startup advertises an adapter that cannot start.** `SESSION_PROVIDERS` and the prompt in `select_session()` allow `codex` / “Codex/ChatGPT”; selecting it returns a selection, but `session_gateway()` unconditionally raises `GatewayError` saying native Codex tool removal is not established. No startup readiness path works for that selected provider. Pi is the sole implemented OAuth route. Keep it explicitly unsupported in the menu/config until implemented, or make Pi the only selectable route. The failure stops with no fallback, which is correct.

2. **The worker seccomp policy does not deny io_uring syscalls.** `runtime/chamber-worker/worker.py:install_filter()` denies direct `socket` and `connect` and several process/namespace syscalls, but omits x86_64 `io_uring_setup` (425), `io_uring_enter` (426), and `io_uring_register` (427). Linux io_uring can issue socket operations through submission entries without direct `socket(2)`/`connect(2)` calls. The container relies on the Docker daemon default seccomp profile in addition to this filter; `inspect_configuration()` does not verify the effective profile, and daemon policy may independently block these calls. Docker `--network none` remains an independent egress barrier; review did not demonstrate egress or a host escape. The explicit worker filter and effective seccomp policy therefore do not prove these syscalls are denied. Verify the effective policy or deny/probe these calls before asserting the syscall policy is complete.

3. **Gateway adversarial tool-call probe is structural, not a model tool-call attempt.** `verify-gateway` asks one real text generation to try prohibited tools, but its preceding `probe()` exits from the outgoing-payload callback and sends no request. It confirms an outgoing request shape (no `tools`, `tool_choice: none`, one input, pinned model); it does not observe a model attempting a tool call. The implementation has meaningful enforcement: Pi gets `tools: []`; the outgoing callback removes `tools`, forces `tool_choice='none'`, validates model/input shape; `OAuthGateway` only extracts text, and no tool executor is constructed. Still, the requested actual model tool-call probe is not evidenced by this command. Do not describe the model's answer as proof.

4. **Synthetic acceptance does not exercise abstention/deadlock branches.** `SyntheticRun.run()` scripts a fixed 2–1 vote, then winning and separate briefs. It never attempts a compelling-abstention review or an isolated deadlock/recovery scenario. Existing broker unit tests exercise denominator/deadlock logic, but that is not an isolated model-worker end-to-end run. Thus the synthetic case covers the ordinary close path only; report the branch tests separately and keep secure admission blocked until acceptance criteria are met or explicitly scoped.

## Verified boundaries and limits

- The supervisor constructs phase packets and model prompts; model output schema only permits `body`, plus fixed-roster `answer` and `nomination` on ballots. Broker operations, actor/session, phase and channel are chosen by the trusted supervisor. Malformed/extra model fields fail before event submission. Launch identity is generated and bound in `DockerWorker`; worker echoes the launch ID and packet/completion frames are checked.
- Each worker is a new container from an immutable image ID. Creation requests `--network none`, read-only root, UID/GID 65534, dropped capabilities, no-new-privileges, bounded memory/CPU/PIDs, private `/tmp` tmpfs, and no mounts, environment overrides or published ports. Inspect checks image ID and the principal config properties. Worker installs its x86_64 filter before reading untrusted frames. Docker-backed probe evidence is separately produced by `verify_isolation()`; it is not an OAuth/model test.
- Gateway keeps credentials in Pi's trusted host-side store. Child environment is allowlisted; request pins `openai-codex`, the ChatGPT backend endpoint, model and OAuth auth; no API key fallback. Failure returns blocked. Receipt contains sanitized metadata, not token values. Actual OAuth entitlement/generation evidence must come from the separately recorded runtime execution, not unit tests.
- `tests/test_chamber_launch.py` patches both worker and gateway with fixture doubles. It verifies supervisor schema/barrier behavior only. `tests/test_chamber_gateway.py` mocks `subprocess.run`, so it cannot establish real OAuth, entitlement, HTTP request shape, or model-tool enforcement. `tests/test_chamber_isolation.py` is the Docker-backed integration suite; successful current run/image evidence should be cited from the coordinator's final receipts, since image tags/IDs have changed during concurrent builds. Do not infer current image verification from older probe receipts.
- Worker and gateway are not one isolation boundary: the gateway is trusted host-side code, and only the worker is containerized. No claim here certifies the entire chamber, GitBook/Notion filing, credentials, live OAuth session, a current image digest, or real-case readiness.

## Review method and result

Read-only source and test inspection, with focused searches for startup selection, seccomp policy, phase workflow, OAuth request construction, isolation configuration and test doubles. This review did not modify source, run model requests, inspect token material, or certify the latest Docker image. Parent-provided status at review start was 47 passing root tests and a Docker-backed `isolation002` pass on image `34b2...`; the parent also noted a newer worker image `92f...` required a final rebuild/check. These are coordinator-supplied leads, not independent current-image verification.


## Methods handoff

Exact review commands (PowerShell, repository root):

```powershell
Get-Content scripts/chamber_gateway.py
rg -n "def |class |seccomp|io_uring|SecurityOpt|SecurityOpts|failure|resume|ballot|CLERKS|MAX|word|OAuth|native|provider|complete\(" scripts/chamber_launch.py scripts/chamber_isolation.py runtime/chamber-worker/worker.py tests/test_chamber_launch.py tests/test_chamber_gateway.py tests/test_chamber_isolation.py
Get-Content scripts/chamber_launch.py | Select-Object -First 210
Get-Content scripts/chamber_isolation.py | Select-Object -Skip 100 -First 60
Get-Content runtime/chamber-worker/worker.py
Get-Content tests/test_chamber_launch.py
Get-Content tests/test_chamber_gateway.py
Get-Content runtime/chamber-worker/.dockerignore
Get-Content runtime/chamber-worker/Dockerfile
```

Observed result: reads completed; focused source search exposed selectable providers, worker deny list, launch gates, and fixture boundaries. No commands invoked Docker, pytest/unittest, model requests, OAuth diagnostics, or external filing during this independent review. Parent-supplied Docker/test status is recorded above as unverified coordinator evidence. This record is safe for the coordinator to copy verbatim to filing; it includes no secrets or real-case material. Only this new review file was written by this review.
