# WP0 / WP4 Methods handoff v0.1

Date: 2026-11-17 (America/New_York)

## Exact changes

- `scripts/project_doctor.py`: tier 0 forces `CHAMBER_SKIP_DOCKER=1` in the unittest child and reports Docker tests skipped. Tier 1+ removes inherited skip values; quick tier 1+ explicitly includes `tests.test_chamber_isolation`. Tier 2 auth is skipped below tier 2, requires explicit route selection, validates only selected route paths/auth, and requires exact path/auth route-name pairing. Unknown routes and empty selection fail closed.
- `tests/test_project_doctor.py`: regression coverage for tier-specific environment/suite, Docker gate, route selection/pairing, and lower-tier auth skip. `build_report` tests stub external probes and Git head.
- `scripts/provider_adapters.py`: canonical strict route validation and SHA-256; deterministic fake adapter returns compact `{"body":"SYNTHETIC[route_id]"}` and test-double usage without echoing prompt contents; OpenRouter fixed endpoint, explicit upstream-only route, no proxy/redirect, bounded prompt/response/output, no tools/fallback/transforms/plugins, sanitized errors, response route validation and normalized usage; Codex wrapper validates the existing gateway receipt and marks unimplemented token enforcement unavailable; Claude candidate validates a restricted fresh invocation transcript, text-only output and model, while reporting effective auth and CLI version as unobserved. Added `bounded_subprocess_runner` with byte-exact UTF-8 stdin, per-frame/total stdout ceilings, deadline, terminate/kill cleanup and discarded stderr; Claude can use it only through explicit runner injection. `create_adapter(route)` returns fake routes only and refuses live candidates.
- `tests/test_provider_adapters.py`: fake/factory contracts, local loopback HTTP server capture for fixed OpenRouter request, status/timeout/truncation/Unicode/usage/route/error handling, strict routes and aliases, stubbed Codex/Claude candidate transcripts, and harmless Python child-process tests for native runner input/output/deadline limits under `.chamber-runtime`.

No live provider/auth/inference operation ran. No credentials changed. Candidate adapter construction and flags do not qualify execution, auth, upstream privacy, or isolation. Spend reservation belongs to the supervisor, not these adapters. Claude effective auth and CLI version remain unobserved; its bounded runner is available only by explicit injection. These routes remain unavailable through the factory pending separate qualification and admission work.

## Verification

Commands executed:

```text
python -m unittest tests.test_provider_adapters tests.test_project_doctor -v
python -m py_compile scripts/provider_adapters.py tests/test_provider_adapters.py scripts/project_doctor.py tests/test_project_doctor.py
git diff --check
```

Results: 29 focused tests passed; `py_compile` passed; `git diff --check` passed. The OpenRouter request test connected only to its in-process `127.0.0.1` server. The native runner tests spawned harmless Python stubs only, from temporary directories under `.chamber-runtime`; they exercised UTF-8 stdin/stdout, discarded stderr, frame overflow, total overflow, input overflow and timeout cleanup. No Claude or Codex binary ran.

Earlier actual tier-0 entry result: `python -m scripts.project_doctor --profile coordinator --json --tier 0` reported overall pass, 81 tests passed with 4 Docker tests skipped, chamber verification and chamber01 software self-test passed. Docker was unavailable and reported nonblocking failure; auth qualification was skipped; secure admission stayed blocked. Existing doctor Git fetch failed due missing HTTPS credentials and was nonblocking. No tier-1 Docker integration execution was attempted.

## Milestone messages sent (exact text)

### WP0 handoff

> WP0 implementation done in scripts/project_doctor.py and tests/test_project_doctor.py only. Tier 0 now passes CHAMBER_SKIP_DOCKER=1 to the child unittest runner; tier 1/2 remove inherited skip, so Docker integration tests are selected and engine failures fail the suite. Report marks tier-0 Docker tests skipped and auth qualification skipped. Auth checks now run only at tier 2; tier 2 requires explicit --provider (repeatable), checks only selected route path/auth, and fails with no selection. Focused tests: 14 passed. Actual `python -m scripts.project_doctor --profile coordinator --json --tier 0`: overall pass; 81 unittest tests pass with 4 Docker skips; chamber verify + chamber01 software self-test pass; Docker status fails nonblocking because unavailable; auth routes explicitly skip; secure admission remains blocked. Existing doctor Git fetch failed due missing HTTPS credential; nonblocking, shown in report. py_compile and git diff --check pass. Did not run Docker tier 1 (engine unavailable), inference, credentials, installation, external filing, or edit docs. Filing handoff: coordinator archives exact WP0 prompt/output and changed files into process/ and Notion, publishes existing GitBook Git Sync, and verifies repository publication and live rendering separately; this agent did not file externally.

### WP4 initial API update

> WP4 module/tests are in place and focused tests pass (7). Public contract: `create_adapter(route)` returns fake-only by default; `FakeAdapter.complete(prompt) -> (text, receipt)` with route_sha256 and standard receipt fields. Direct test seams: `OpenRouterAdapter(route, credential, opener=...)`, `CodexAdapter(route, gateway=stub)`, `ClaudeCandidateAdapter(route, cli, runtime_root, runner=stub)`. Factory refuses all live candidates. I’ll address your WP0 review in the owned doctor/test files after finishing the WP4 tests.

### WP4 final API alignment

> WP4 supervisor factory API planned: `create_adapter(route: Mapping, *, credential=None, codex_cli=None, codex_home=None, claude_cli=None, runtime_root=None, http_transport=None) -> adapter`; route requires route_id, adapter, model, auth_class, status, limits, optional upstream. Each `.complete(prompt)` returns `(text, receipt)` where receipt has route_id, route_sha256 (canonical JSON), provider, model, auth_class, termination='stop', usage (dict or null), and explicitly unverified privacy metadata for OpenRouter. Fake route works offline; live OpenRouter/Codex/Claude remain refused unless status is candidate and `allow_candidate=True`? I recommend no such switch in this slice; candidate adapters construct only in direct local test with injected stubs, no real provider by default. Please confirm if worker needs a particular call signature; I’m implementing this now.

The preceding API proposal is superseded by the final implementation: `create_adapter(route)` takes only the route and returns fake routes only; direct candidate classes require injected test transports/stubs where applicable.

## Filing handoff

Coordinator archives this exact prompt, output, changed files, test evidence and limitations in Notion and versioned `process/` records; publishes through existing GitBook Git Sync; verifies repository publication and live GitBook rendering separately. This agent did not write to external destinations or enable secure execution.
