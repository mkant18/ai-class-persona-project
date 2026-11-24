# Surface, launcher, and preflight review

Reviewed baseline: `3905e48`. Date: 2026-11-23, America/New_York. Read-only implementation review; only this report and offline reproduction evidence were added. No model calls, credentials, installation, Docker execution, or changes to historical artifacts.

## Findings

### P2 — Resolve npm's Windows launcher before starting installation

Location: `scripts/bootstrap_codex.py:26-27`.

`install_codex` launches `subprocess.run(['npm', 'install', ...])` with the default `shell=False`. On this Windows host, Node installs npm as `C:\Program Files\nodejs\npm.CMD`; Python cannot resolve bare `npm` through the Windows executable search used here. The identical executable lookup with harmless `--version` raised `FileNotFoundError [WinError 2]` while `shutil.which('npm')` successfully located npm.CMD. Consequently both the documented bootstrap command and doctor `--fix` fail before installation on this standard Windows setup. Resolve the platform launcher explicitly and invoke it safely; do not infer that PowerShell's successful `npm` lookup proves Python's lookup works.

Evidence: `surface-repros.py`, `surface-repros.json` (`npm_lookup`, `npm_argv`). This repro does not install packages.

### P2 — Do not silently discard explicitly requested qualification tiers in quick mode

Location: `scripts/project_doctor.py:784-787`.

`--quick --tier 2 --provider codex` enters the early compact-summary branch, which always calls `run_unittest(quick=True, tier=0)` and never checks the selected provider. It exits zero whenever that subset passes, even if the selected tier's Docker/auth/path requirements fail. Adding `--json` changes the same command's qualification semantics. Explicit `--fix` is also ignored in this branch. Either reject combinations with incompatible qualification/fix flags or route them through the requested checks, keeping presentation separate from capability gates. A passing quick summary is correctly labeled as an unittest gate, but accepting an explicit tier while silently skipping it remains a CLI behavior defect.

Evidence: `surface-repros.py`, `surface-repros.json` (`doctor_quick_tier2`). The repro mocks the quick summary to pass and observes that `build_report` is never called; it does not assert any real account is qualified.

### P2 — Validate the complete manual envelope before applying its broker operation

Location: `scripts/chamber_manual.py:356-370` (application precedes receipt construction/validation at 384-387).

Importing an otherwise intact exported stage whose `envelope.json` lacks `run_id` successfully adds an initial submission to the broker and consumes its request ID, then raises `KeyError` while building the receipt. No `stage-receipt.json` is created. Invalid receipt field values and mismatched existing `body.txt` likewise are checked only after broker application. This contradicts the importer's documented pre-application validation guarantee and leaves the caller seeing failure after an accepted effect. Build and validate the receipt and inspect any existing accepted-body artifact before `broker.call`; retain durable recovery for actual I/O failure after acceptance.

Evidence: `surface-repros.py`, `surface-repros.json` (`manual_missing_run_id`): one accepted event despite error and no receipt. This concerns malformed local coordinator artifacts, not a malicious-coordinator security claim.

## Coverage and limits

Inspected `prototype/server.py`, `store.py`, `fixture.py`, `web/app.js`, HTML/CSS surface and browser-check script, prototype contract, `scripts/chamber_isolation.py`, `chamber_worker.py`, `chamber_manual.py`, `chamber_launch.py`, `chamber_ask.py`, `chamber_verify.py`, `bootstrap_codex.py`, `project_config.py`, `project_doctor.py`, `runtime/chamber-worker/worker.py`, Dockerfile, `Open-Run-Library.cmd`, and related test contracts. `floorplan/` has no Git-tracked files and was not treated as published implementation. Historical `SyntheticRun` is retained outside current CLI; its direct live execution was not mistaken for the active operator. Public/Michael prototype audience labels are explicitly simulation, not authentication.

Static review found no additional confirmed isolation or prototype finding worth reporting. Browser checks and real Docker were not executed by this reviewer. Parent owns full-suite verification. No secure-isolation, visual-acceptance, provider-qualification, or whole-repository bug-free claim follows from this review.

The doctor captures full unittest output and waits up to 600 seconds. A stalled test therefore explains a long silent doctor invocation; `TimeoutExpired` is not converted to a structured failure report. Inspection during the parent run found no active archive fixture child directory, so an archive-git hang was not established. Archive test helpers do lack subprocess deadlines, but that observation alone is not a reproduced root cause.

An invalid `BrokerRuntime` construction during first repro setup exposed an open lock after `Forum` rejects missing clerks; this was handed to the runtime reviewer rather than duplicated here. The final repro uses valid fixture clerks and completes successfully.
