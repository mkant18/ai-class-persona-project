# Builder report v0.1 — chamber_ask operator migration

## Scope

Implemented only `scripts/chamber_ask.py` and `tests/test_chamber_ask.py` for the operator migration. Added this report for coordinator filing. No commits, provider calls, credential changes, persona dispatch, or edits to cards, process history, or other runtime modules.

## Changes

- Added mutually exclusive `--agent-synthetic`, `--agent-recover`, and `--self-test` modes with explicit `--output` for run/recovery.
- Both operator modes delegate to existing `scripts.chamber_agents.run_chamber_agents`. Synthetic runs accept existing route JSON, scenario, and fault options; route validation remains in ChamberAgents. Recovery rejects those overrides and relies on the frozen manifest.
- Mixed question, live/provider, source, research, and viewer options are rejected before route-file reads or runtime side effects. The former question-driven live route always exits through an argparse error before credentials, prompts, provider construction, source reads, output creation, research, or viewer/browser setup. No legacy live escape hatch remains.
- The historical `Case` helper rejects `software_test=False` before directory or broker creation. Existing Case/Fake regression seams remain available to their software-only unit tests.
- `--self-test` now exercises the nine-agent registry workflow via ChamberAgents. Runtime/recovery errors return 1 with a small blocked JSON record and no fallback.
- Added behavior coverage for Case rejection, actual CLI synthetic/fault/recovery dispatch, and zero side-effect seams on retired live and mixed-option paths.

## Verification

Exact commands run from `M:/Coding_Projects/ai_ap_outcomes/.worktrees/persona-agent-loops`:

```text
python -m unittest tests.test_chamber_ask -v
Ran 12 tests in 12.704s
OK
```

```text
python -m scripts.chamber_ask --self-test
Output: chamber_ask self-test passed through ChamberAgents; no inference or isolation evidence.
```

```text
python -m unittest tests.test_chamber_ask.ChamberAskTests.test_agent_cli_runs_and_recovers_existing_runtime -v
Ran 1 test in 8.834s
OK
```

The CLI test executes an actual synthetic run with the `before-tally` fault, verifies sanitized blocked exit code 1, then recovers the same output to the `closed` phase. The self-test reports nine-agent software-only completion and zero provider inference. Full-workflow and self-test results do not establish secure isolation or live qualification.

`git diff --check` passed for the working diff. The full focused suite emitted one `ResourceWarning` from the existing intentional HTTP 404 viewer test cleanup; all 12 tests passed.

## Filing handoff

Coordinator: file this exact report together with the frozen `builder-brief-v0.1.txt` through the requested Notion and repository/GitBook routes. Verify the saved bytes independently at each destination and keep Notion read-back, repository publication, and live GitBook rendering as separate statuses. No destination was written by this builder.

