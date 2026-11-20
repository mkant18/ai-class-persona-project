# Intended-flow test checklist (tier 0, offline)

Each step lists the check that proves it. All run from the repo root; the full suite covers every row:
`CHAMBER_SKIP_DOCKER=1 python -m unittest discover -s tests` (302 tests, OK, 4 Docker skips, 2026-11-19).

| # | Flow step | Check |
| --- | --- | --- |
| 1 | Preflight / config | `python -m scripts.project_doctor --profile coordinator --json --tier 0`; `tests/test_project_doctor.py` |
| 2 | Schemas and artifact validation | `tests/test_chamber_schema.py` |
| 3 | Persona registry resolves all nine cards (path, hash, version) | `tests/test_persona_agents.py` |
| 4 | Stage contract compiles to frozen bundle | `tests/test_agent_contract.py`; `python -m scripts.prepare_agent_stage ...` |
| 5 | Forum: channels, phase barriers, sealed ballots, tally, brief | `tests/test_chamber_forum.py` |
| 6 | Durable runtime: fsynced intents, replay, lock, loopback transport | `tests/test_chamber_runtime.py`, `tests/test_agent_broker_recovery.py` |
| 7 | Supervisor: reserve, dispatch, validate, apply, two-attempt repair | `tests/test_agent_supervisor.py` |
| 8 | Full nine-agent synthetic chamber, then crash recovery | `tests/test_chamber_agents.py`, `tests/test_chamber_launch.py`; `python -m scripts.chamber_launch agent-synthetic --output .chamber-runtime/agents-NNN` |
| 9 | Gateway and provider adapters (fakes only) | `tests/test_chamber_gateway.py`, `tests/test_provider_adapters.py` |
| 10 | Isolation transport (Docker; skipped without engine) | `tests/test_chamber_isolation.py` |
| 11 | Question-driven runner (`--self-test`, fake gateway) | `tests/test_chamber_ask.py`, `tests/test_chamber_manual.py` |
| 12 | Qualification never opens secure admission | `tests/test_agent_qualification.py`, `tests/test_chamber_security_review.py` |
| 13 | Run archive, bundle, receipts, retention | `tests/test_archive_run.py`, `tests/test_run_bundle.py`, `tests/test_run_receipts.py`, `tests/test_runtime_retention.py` |
| 14 | Run library and offline reader | `tests/test_run_library.py`, `tests/test_run_library_web.py` |
| 15 | Claim disposition and filing status dashboards | `tests/test_claim_disposition.py`, `tests/test_filing_status.py` |

Not covered offline: live OAuth model calls, Docker isolation without an engine, Notion/GitBook rendering receipts.
