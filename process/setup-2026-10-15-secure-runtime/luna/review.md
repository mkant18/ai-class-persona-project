# Secure runtime integration review — Luna

Date: 2026-10-15
Scope: review only; no source edits. Files reviewed: `AGENTS.md`, `scripts/chamber_forum.py`, `scripts/chamber_runtime.py`, `scripts/chamber_worker.py`, `scripts/chamber_verify.py`, `tests/test_chamber_forum.py`, `tests/test_chamber_runtime.py`, `tests/test_chamber_security_review.py`, `docs/chambers.md`, and `prompts/chamber-dispatch.md`.

## Finding

The existing broker enforces useful protocol rules inside its trusted process and correctly keeps secure execution blocked. It does not authenticate a worker process. `BrokerRuntime.issue_session()` gives a bearer token bound to actor plus phase/round, and the loopback TCP handler trusts possession of that token. Any process that obtains or steals the token can act as that worker until phase/round changes. Loopback binding and the token's actor field do not prove which launched process made the call. Consequently, do not replace the secure gate with this transport or call the current verification an isolation test.

Current phase/round checking does reject stale sessions after transitions. Within a phase the same session supports multiple requests. Idempotent request replay returns the original result, including a frozen read result, which avoids a retry gaining later context. But a new request ID from that same session can read again; this is acceptable only if worker context remains phase-appropriate and all disclosures remain broker-filtered. A real runner must freeze exactly what each launch receives and record that context receipt.

The scripted acceptance harness runs the workflow from one coordinator Python process, with synthetic clients carrying session tokens. It verifies broker transitions, transport rejection, recovery, and the fail-closed secure constructor. It does not launch separate restricted workers, prove filesystem/network/tool denial, test process identity binding, test model gateway denial, or enforce fresh model contexts. Existing tests accurately disclaim those limits.

## Minimum integration shape

1. Keep the coordinator as sole owner of `BrokerRuntime`, credentials, journal, and export. Do not pass `Forum`, `BrokerRuntime`, coordinator key, participant credential, or session bearer token into model context.
2. Add a launch registry under coordinator control. `launch(actor, phase, round, context_digest)` creates a one-worker launch record and a private stdio pipe/socket endpoint. The supervisor retains endpoint ownership; the child receives only its dedicated endpoint. Broker derives actor and launch identity from that endpoint/registry entry, never from JSON fields or a model-provided token. Reject endpoint reuse by another child and invalidate it at child exit or phase transition. A subprocess boundary alone is insufficient unless OS policy actually denies other capabilities.
3. Provide a narrow `call_for_launch(launch_handle, request_id, operation, params)` adapter for trusted supervisor transport. The adapter validates the launch's actor, phase, round, allowed operation set and lifecycle before calling existing `call`/`_invoke`. Persist launch ID, actor, phase, round and context digest in durable receipts without storing bearer material. Stable request IDs preserve retry semantics.
4. Freeze each worker's exact prompt, one authorized card, evidence packet, released transcript and other phase inputs before launch; hash and record that context receipt. Give every phase a newly created process/model context and endpoint. No context reuse across initial, memorandum, argument rounds, ballot or brief; collect all submissions before releasing the next barrier. Existing broker visibility filters are not a substitute for an orchestrator that freezes and records actual model input.
5. Build a synthetic end-to-end verifier that drives the actual supervisor/worker process path through all workflow phases, including clerk/justice boundaries, all argument rounds, candidate sealing, ballots, tally, winning author, separate briefs and closure. Exercise adversarial child attempts to read another chamber, forge actor/phase, access shared files, invoke shell/browser/network, browse GitBook/Notion, message peers, and bypass broker. Verify denials from OS/runner receipts and broker receipts, not worker self-report. Verify fresh process/context IDs and exact input digests at every stage. Persist configuration, receipts, event archive, operation journal, and run summary; report fixture-only status.
6. Keep `mode="secure"` blocked until an actual isolated runner and model gateway pass those checks. The gate should depend on reviewable runner configuration and validated receipt set tied to its digest/version, not a caller-supplied `verified=True` flag. A failed, partial, or stale check remains blocked.

The current protocol worker API can remain useful for tests. A narrower route is a per-child stdio request loop whose closure captures the launch record, then broker-side `invoke(actor, launch_id, phase, round, ...)`; avoid building a general-purpose RPC surface. Keep `OPERATIONS` allowlist and `Forum` as the policy layer.

## Recovery and protocol cautions

- Session records are intentionally durable across restart, which allows exact retry/recovery but also preserves bearer-token validity until the stored phase/round ceases to match. Launch authorization should be reconstituted only for a supervisor-confirmed still-live launch, or revoked on restart and new launch IDs issued.
- `_recover()` replays intents before serving calls and records accepted/rejected results, preserving idempotency. Truncated final records fail closed and require manual recovery; do not “repair” by truncating evidence. The journal has no tamper-evident chain; local store is trusted coordinator state, not proof against coordinator modification.
- `_sync_append` fsyncs records and poisons runtime after write errors. `_atomic_json` fsyncs the file before rename but not the containing directory; if crash-durability of initial config rename is a requirement, consider directory fsync in the target platform implementation.
- The transport handler catches expected parse/authorization errors; an unexpected exception can terminate a handler without a durable response. Verifier should detect missing response/receipt and retain incomplete-run evidence.
- `Forum.export()` archives forum events; operation journal and transport receipts are separate outputs in the harness. Production archive should include and hash all required artifacts before close, while preserving private visibility until authorized release.
- Procedure docs additionally require a role/exposure ledger and writer exchange before jury stages. The broker's current complete scripted flow covers its protocol phases, but does not implement those broader research-workflow stages. Do not label its phase sequence the complete chamber procedure.

## Verification performed

Command: `python -m unittest tests.test_chamber_forum tests.test_chamber_runtime tests.test_chamber_security_review -v`

Result: exit code 0; 32 tests passed in 3.003 seconds. Tests covered forum phase/channel/ballot rules; fail-closed initialization; idempotency/recovery; token redaction; stale phase rejection; single store ownership; durable failure handling; malformed transport; export failure receipt; and synthetic harness error receipt. This establishes broker protocol behavior only.

Pre-run `git status --short` showed `?? .skillopt-sleep/` and `?? process/setup-2026-10-15-secure-runtime/`; those pre-existing untracked paths were left untouched except creation of this assigned `luna/` review directory.

## Exact command/results record

1. `Get-Content AGENTS.md; Get-Content scripts/chamber_forum.py; Get-Content scripts/chamber_runtime.py; Get-Content scripts/chamber_verify.py` — read requested project instructions and core files; terminal output was truncated, so narrower follow-up reads were used.
2. `rg --files tests scripts | rg 'chamber|forum|runtime|worker|verify' ; Get-Content scripts/chamber_runtime.py -TotalCount 130; Get-Content scripts/chamber_worker.py; rg -n "BrokerRuntime|issue_session|phase|verify|secure|recover|replay" tests` — located related code/tests and inspected runtime initialization, worker client, and targeted references.
3. `Get-Content tests/test_chamber_security_review.py; Get-Content tests/test_chamber_runtime.py; Get-Content docs/chambers.md; rg -n "secure|capability|worker|runner|verification" docs/chambers.md prompts/chamber-dispatch.md` — inspected adversarial coverage and documented gate/runner requirements.
4. `git status --short; New-Item -ItemType Directory -Force process/setup-2026-10-15-secure-runtime/luna | Out-Null; python -m unittest tests.test_chamber_forum tests.test_chamber_runtime tests.test_chamber_security_review -v` — initial status as above; focused tests exit 0, 32 passed.

## Methods handoff

This is an independent implementation review, not a chamber/persona submission and not a research conclusion. No web, external systems, persona dispatch, case question, or real research evidence used. No source files changed. Coordinator may file this exact review and command record; Notion and GitBook remain unfiled/unverified by this agent.
