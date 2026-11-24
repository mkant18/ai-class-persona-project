# Independent review of operator surface repairs

Reviewed the current changes to `scripts/chamber_manual.py`, `scripts/bootstrap_codex.py`, `scripts/project_doctor.py`, their focused tests, and `docs/getting-started.md`. No blocking defect found in the repairs for findings 3, 4 and 5.

- Manual import validates the envelope, prospective receipt and existing accepted body before issuing a session or calling the broker. The request remains available after invalid metadata. The injected post-acceptance receipt-write failure recovers on reopening and reimporting without another post.
- Windows bootstrap resolves the npm batch shim to Node plus its JavaScript entry and preserves installation paths as individual arguments. Missing launchers and incomplete batch-shim layouts fail before creating the installation directory. Native executable launch remains supported. The documentation accurately states the unsupported nonstandard-shim boundary.
- Every doctor CLI output mode now calls the same report builder with the requested tier, profile, providers, quick and fix settings. The builder retains Docker and selected-route requirements; quick tier 1 or higher includes the isolation tests and clears an inherited Docker skip.

Independent verification: `python -m unittest tests.test_chamber_manual tests.test_project_doctor tests.test_bootstrap_codex -v` passed all 33 tests in 0.400 seconds, with no skips. Full output: `independent-tests.log`. Scoped `git diff --check` passed. No package installation, live provider call, OAuth qualification or Docker execution was performed by this review.

Nonblocking cleanup: `tests/test_chamber_manual.py` imports `patch` twice consecutively; remove one import.

Residual boundary: manual recovery is demonstrated while the broker remains in the exported stage's phase and round. The existing phase barrier still rejects reimport after the coordinator advances; this patch does not introduce cross-phase receipt recovery. Preserve that limitation when describing recovery. The npm version probe reported by the implementing worker verifies executable resolution, not installation success. These limits do not invalidate the repaired pre-mutation and CLI-gating defects.
