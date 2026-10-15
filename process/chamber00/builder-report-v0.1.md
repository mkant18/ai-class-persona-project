# Builder report v0.1

Date: 2026-10-15. Role: implementation collaborator, not a chamber participant. Case: `chamber00` synthetic setup only. Baseline: `310a443eb26f9081fa9e6f49e2b4ac12502d9951`. No real question, persona dispatch, ballot, or adoption occurred.

## Position

Implemented a durable, protocol-only local broker. Secure chamber invocation remains blocked before a case directory is created. This host has no verified worker isolation or model gateway that denies worker tools and cross-context access. A prompt, bearer token, loopback socket, per-case file lock, and unit tests do not establish secure isolation.

## Mechanism

- `scripts/chamber_runtime.py` adds `BrokerRuntime`. It delegates chamber policy to `Forum`, binds random worker session tokens to a single actor and current phase/round, and accepts only whitelisted broker operations. Worker requests carry no actor identity. The trusted coordinator uses a separate in-process authority key and issues a fresh worker session for each phase or round.
- Each operation receives a caller request ID. The broker fsyncs an intent before calling `Forum`, fsyncs its accepted or rejected outcome, and replays the journal on reopening. Repeated request IDs return the original response only when the actor and payload match. A failed durable write poisons the running broker until it is reopened. An OS file lock excludes a second live owner of the same store.
- Invalid sessions and prevalidation rejections are recorded without submitted credentials or bodies. Issued session tokens are stored only as SHA-256 digests; requests containing known credentials in IDs or parameters are refused before exact artifact storage. This protects known bearer strings in broker records, not arbitrary private content or encoded secrets supplied by a worker.
- `BrokerServer` exposes authenticated JSON-line calls on `127.0.0.1` with a request size and read timeout. `scripts/chamber_worker.py` supplies the client request function and refuses `--secure`. This transport is for trusted protocol trials only; ordinary local processes still have host capabilities.
- `BrokerRuntime.export` delegates exact event archive creation to `Forum.export`. Export and journal content are coordinator-owned and must remain inaccessible to any future isolated worker.

## Evidence and tests

`python -m unittest discover -s tests -v` on Python 3.14.0: 27 tests passed. Runtime tests cover secure fail-closed initialization, cross-channel rejection, response idempotency, recovery of an fsynced unfinished intent, crash/write failure poisoning, session expiry and reissue, credential redaction, and loopback transport. Independent reviewer tests cover forged actor claims, sealed candidate visibility, mutation of cached responses, reopened-token redaction, simultaneous store ownership, malformed requests, and closed-owner writes. `git diff --check` exited 0; it emitted only line-ending warnings for coordinator-owned Forum files.

The scout reported Windows 11 host; Docker CLI exists but Linux daemon is unavailable; WSL `unshare -n` fails with `Operation not permitted`; the tested Windows Codex command sandbox could read this repository; no verified model gateway or worker credential transport was found. These are observed blockers to secure dispatch, not a proof that every host isolation option is unavailable.

## Strongest objection and evidence limits

The broker's ordinary loopback session token is a bearer capability. A process that can read another process's token or the coordinator's store can impersonate it. Current desktop subagents share tools and workspace. No real isolated worker, model gateway, denied filesystem/network capability, or adversarial end-to-end run was demonstrated. Secure mode therefore remains closed. Unit tests establish protocol and crash handling only.

The journal is durable under the tested single-owner, fsynced-intent model. A torn final JSON line fails closed for manual recovery; it is not silently discarded. The lock file is host-local and is not a distributed coordinator election. Exact worker model outputs and prompts still require coordinator capture before phase-dependent dispatch. This setup does not make the separate GitBook or Notion filing complete.

## Methods filing handoff

Files changed by builder: `scripts/chamber_runtime.py`, `scripts/chamber_worker.py`, `tests/test_chamber_runtime.py`, `process/chamber00/builder-report-v0.1.md`. Coordinator owns `scripts/chamber_forum.py` and its tests; reviewer owns `tests/test_chamber_security_review.py`. No other files edited by builder. Commands observed: `python --version` → Python 3.14.0; `python -m unittest discover -s tests -v` → 27 passed; `git diff --check` → exit 0 with line-ending warnings. Earlier in development, reviewer tests exposed closed-owner write and cache mutation failures; both were fixed, then the full suite passed. No credentials were placed in prompts, this report, or source fixtures. Runtime: Windows PowerShell/Codex desktop; model identity was not exposed to this agent. Inputs read: project `AGENTS.md`, GitBook metadata and chamber process documents, dispatch template, existing Forum and tests, and scout/reviewer findings. Peer chamber outputs seen: none. External recipients contacted: none. Notion sync, GitBook repository publication, and live GitBook verification: pending coordinator work.
