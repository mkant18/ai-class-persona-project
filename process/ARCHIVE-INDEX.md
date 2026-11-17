# process/ — Archive index

Concise index of the historical archive directories under `process/`. Each archive is a frozen, hash-verified payload of a past run; consult these when you need the exact bytes, prompts or receipts of a completed stage — not as living procedure. Live procedure lives in `docs/` (especially `docs/chamber-operator.md` and `docs/agent-infrastructure.md`).

## Chamber archives

- `chamber00/` — Exact archive of the secure-execution preparation and MAIN_Chamber protocol build (2026-10-15): final code, canonical docs, tests, exact requests/prompts/reports, fixture events and Michael's nine-card roster adoption decision. Working bytes stored as JSON text with SHA-256, split across `archive-part1..10-v0.1.md`; see `archive-index-v0.1.md` and `chamber00.md` (status: secure execution BLOCKED; scripted transport check only, no model workers). Consult for the broker/runtime baseline, the roster adoption record, and the secure blockers.
- `chamber01-preparation-archive/` — tar.gz/base64 payload (16 parts) of the chamber01 preparation record: setup document, frozen persona cards/claims/source registers, evidence v0.1 (R01–R15), coordinator search strategy and clerk research plans. Consult when you need the exact frozen preparation inputs for the completed chamber01 run.
- `chamber01-format-archive/` — tar.xz/base64 payload (6 parts) of the 2026-10-15 format revision: gateway transport change (`scripts/chamber_gateway.py` + tests), run_case.py v0.2 and run-001 console/exit records. Consult for the first format revision and its run receipts.
- `chamber01-format-v0.3-archive/` — tar.xz/base64 payload (6 parts) of the follow-up format revision v0.3: run_case.py v0.3 with the v0.2 snapshot preserved, run-002 console/exit/recovery records. Consult for the second format revision and recovery-format provenance.
- `chamber01-recovery-archive/` — tar.xz/base64 payload (14 parts) of the 2026-10-16 interrupted-run recovery (recorded in `revision-2026-10-16-chamber01-recovery.md`): the interrupted run-003, original and revised driver snapshots, recovery tests, checkpoint review and methods. Consult when tracing the run-003 freeze / run-004 recovery lineage.
- `chamber01-final-archive/` — The exact final archive of the completed chamber01 non-secure simulation: 1013 exact files (case artifacts, failure attempts, source versions, code/tests, methods, frozen final records) in 25 ordered base64 tar.xz parts; full path/size/SHA-256 manifest and README. Archive control metadata and filing receipts are kept outside the payload to avoid recursion. Consult this for the authoritative byte-level record of the completed run; do not re-run chamber01 under the current CLI.

## Rehearsal records (with artifact directories)

- `rehearsal-2026-10-15-ai-contracts/` — Artifact directory for the approved non-secure rehearsal of a fictional law-firm AI contract review decision (`rehearsal-2026-10-15-ai-contracts.md`): frozen run driver, approved packet, attempt-001 outputs, check script/results, receipts. Result: option x selected 3–0 by generic fixture justices; noted format and content deviations are recorded. Consult for the first live-gateway transport rehearsal evidence.
- `rehearsal-2026-10-15-nine-personas/` — Artifact directory for the nine-card activation and gateway transport repair (`rehearsal-2026-10-15-nine-personas.md`): frozen driver and retry-v0.2, attempt-001 failure records, attempt-002 outputs, source-before/after snapshots, regression red/green results. 9/9 initial answers completed after the native transport cap was raised 250 KB → 2 MB. Consult for the nine-persona dispatch evidence and the transport-cap change provenance.

## Legacy chamber_launch commands

Historical CLI routes on `scripts/chamber_launch.py`. Current operator path is `python -m scripts.chamber_launch agent-synthetic --output <fresh directory>` (and `agent-recover`) — see `docs/chamber-operator.md` and `docs/agent-infrastructure.md`.

| Command | Current status |
| --- | --- |
| `synthetic` | Refuses execution by design: raises "Legacy direct-gateway synthetic route retired. Use agent-synthetic … Live routes remain unqualified." |
| `synthetic-branch` | Refuses execution by design with the same retirement error; dated deadlock-retry examples are preserved in `docs/chamber-operator.md` for context. |
| `start` | Still runs, but only selects an OAuth provider/model session and checks the gateway; reports "selected; synthetic and security admission still required" and never launches a case. |
| `verify-gateway` | Still runs: a repeatable tier-2 auth/path inspection against an explicit `--provider`/`--model` writing to a fresh `--output` directory; no generation. |
| `secure-start` | Refuses by design, exiting nonzero: secure admission is blocked until isolated end-to-end and gateway evidence is admitted; no verified flag or test report can open it, and first-case prerequisites remain an additional gate. |

Live provider routes and secure admission remain unqualified; the deterministic `agent-synthetic` chamber performs no inference and is not a secure run.
