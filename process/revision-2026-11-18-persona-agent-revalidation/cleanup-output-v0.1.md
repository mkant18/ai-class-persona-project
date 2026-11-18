# Cleanup report v0.1 — retired chamber helpers moved to tests

## Scope and change

Moved the retired question-runner implementation into `tests/legacy_chamber_ask.py` as a test-only regression fixture and removed its runnable CLI entrypoint. Updated the fixture's viewer asset path to the repository's existing `scripts/chamber_ask_web` assets. Removed the previous `software_test` boolean guard; the fixture has no operator role.

`scripts/chamber_ask.py` now contains only the standard-library argument parser, blocked legacy-option handling, and calls to the existing `ChamberAgents` runtime for synthetic, recovery and self-test modes. It no longer imports or exposes `Case`, `Fake`, `Status`, research, viewer, provider, session-selection, or direct gateway helpers. No compiler, supervisor, broker, registry, cards, or historical process files changed.

Migrated helper regressions to the test fixture. CLI and admission tests continue to exercise the active module, assert it has no retired helper exports, and patch actual session, provider, research, runtime, broker, file-read, directory-creation, input, and browser seams. They prove retired live and mixed routes refuse before those seams run. The CLI journey exercises a faulted synthetic run and frozen-manifest recovery, including sanitized failure output.

Exact pre-cleanup bytes were preserved before editing:

- `pre-cleanup-chamber_ask-v0.1.py`: SHA-256 `3aa924910849307a0b67a7ce7d44854312e6405b10054a603b438e52a3c55d70`
- `pre-cleanup-test_chamber_ask-v0.1.py`: SHA-256 `0b9b9c87fdda6b5265ba2653cd8d9700cb20f02c2b67652e3ed4221ce7250424`

## Focused verification before LF normalization

Exact commands from the worktree root:

```text
python -m unittest tests.test_chamber_ask tests.test_chamber_agents -v
Ran 22 tests in 27.625s
OK
```

```text
python -m scripts.chamber_ask --self-test
chamber_ask self-test passed through ChamberAgents; no inference or isolation evidence.
```

`git diff --check -- scripts/chamber_ask.py tests/test_chamber_ask.py tests/legacy_chamber_ask.py` passed. The focused tests reported one pre-existing `ResourceWarning` from the intentional HTTP 404 viewer test cleanup. These checks ran before the parent normalized tracked code text to LF; the parent is running final doctor and operator checks against normalized bytes.

## Final source hashes after LF normalization

- `scripts/chamber_ask.py`: `dc1992338255bb40d64681c7c121a9ef2dea447b81aa658ccf5efd8140af47b7`
- `tests/test_chamber_ask.py`: `357e2729214598678da3f613f871cdc801c717399dfb69d74fe3c9235e6c1f97`
- `tests/legacy_chamber_ask.py`: `fff9433b5d4283c0185a8e333fe621f1bb471fdf0cf63418d7b8e4891244eef4`

The deterministic fixture and self-test establish software behavior only. They do not establish secure isolation or live qualification.

## Filing handoff

Coordinator: file this report and the frozen cleanup brief to Notion and the repository/GitBook route. Verify each saved copy and track Notion read-back, repository publication, and live GitBook rendering separately. This builder made no destination writes or commits.
