# Operator surface repairs

Findings 3, 4 and 5 from the 2026-11-23 repository review are implemented.

Manual import validates the envelope metadata, complete prospective receipt and any previously saved accepted body before issuing a broker session or posting. Invalid imports leave the request id available. A simulated receipt-write failure after a successful post recovers by replaying the identical request after reopening the store, without a duplicate event.

Bootstrap resolves the discovered Windows npm batch launcher to its adjacent JavaScript entry and runs it with Node. It never interpolates installation paths into a shell command. Missing npm or its adjacent entry fails before creating the installation directory. Native npm executables remain supported.

The doctor CLI now routes every presentation mode through the same report builder. `--quick` selects the unittest subset while preserving tier, profile, provider and fix arguments; adding `--json` or `--write-report` cannot change qualification semantics. The old compact helper remains independently callable, but the CLI no longer bypasses the report gates.

Evidence:

- `red.log`: targeted regression tests against the original implementation failed before repairs. Invalid-envelope subtests cascade after the original first invalid import consumes the request id; the log is evidence of the defect, not independent reproductions of every subcase. Three ephemeral synthetic coordinator capabilities in mock assertion text were redacted; no live credentials were used.
- `green.log`: all 33 tests in `tests.test_chamber_manual`, `tests.test_project_doctor` and `tests.test_bootstrap_codex` passed after repairs. Includes actual manual CLI export/import, invalid-envelope refusal, replay after receipt-write failure, CLI output-mode gate parity, literal npm argv and missing-entry refusal.
- `npm-version.json`: the real resolved Node/npm entry ran only `--version`, exited zero and reported npm 10.9.4. No npm installation was run.
- Scoped `git diff --check` passed. An AST check found no duplicate test method names.

Tests used offline fixtures and injected checks. No live OAuth, model or Docker execution occurred. The npm version probe verifies executable resolution, not package installation. Full-suite and publication evidence belongs to the parent revision record.
