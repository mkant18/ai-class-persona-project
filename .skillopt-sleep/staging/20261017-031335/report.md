# SkillOpt-Sleep — night 1 report

- project: `M:\\Coding\_Projects\\ai\_ap\_outcomes`
- backend: `codex`  replay: `mock`
- sessions harvested: 1
- tasks mined: 1  (replayed: 1)
- held-out score: 0.250 -> 0.250
- gate: **reject** (accepted=False)
- no-regression gate: disabled
- tokens used: 17490
> **Not validated.** The gate's validation slice was not disjoint from the tasks the optimizer saw (an overlapping set), so the comparison above cannot detect overfitting. Mine more tasks so a disjoint validation slice exists. Any edits below are unverified suggestions, not rejections.

## Held-out task changes
_These are observed score changes under the configured gate metric; they do not establish that a particular edit caused the change._

### `skill` candidate — rejected (0.250 → 0.125)

| Task | Tags | Baseline | Candidate | Change |
|---|---|---:|---:|---|
| `task_5d8354376680` | tools:exec+spawn_agent+send_message | 0.250 | 0.125 | regressed |

### `final` candidate — rejected (0.250 → 0.250)

| Task | Tags | Baseline | Candidate | Change |
|---|---|---:|---:|---|
| `task_5d8354376680` | tools:exec+spawn_agent+send_message | 0.250 | 0.250 | unchanged |

## Unverified suggestions (not validated — review before adopting)
- \[skill/add\] When a user names multiple skills or workflows, run each one that is available and applicable; do not treat one workflow’s results as completing another. If a named skill is unavailable, state that plainly and report which work you completed.
- \[skill/add\] When a user explicitly requests several subagents, use at least three independent subagents where the task permits. Report their distinct assignments and results, then provide your own complete summary.

_Review the staged artifacts, then use the adoption mode printed by the run command (`--skill` / `--all-skills` for fan-out proposals, `--legacy` for the managed skill or memory), or discard this folder._