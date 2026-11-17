# SkillOpt-Sleep — night 1 report

- project: `M:\\Coding\_Projects\\ai\_ap\_outcomes`
- backend: `codex`  replay: `mock`
- sessions harvested: 1
- tasks mined: 1  (replayed: 1)
- held-out score: 0.175 -> 0.175
- gate: **reject** (accepted=False)
- no-regression gate: disabled
- tokens used: 20025
> **Not validated.** The gate's validation slice was not disjoint from the tasks the optimizer saw (an overlapping set), so the comparison above cannot detect overfitting. Mine more tasks so a disjoint validation slice exists. Any edits below are unverified suggestions, not rejections.

## Held-out task changes
_These are observed score changes under the configured gate metric; they do not establish that a particular edit caused the change._

### `skill` candidate — rejected (0.175 → 0.110)

| Task | Tags | Baseline | Candidate | Change |
|---|---|---:|---:|---|
| `task_a17fbf71aee6` | tools:exec+send_message | 0.175 | 0.110 | regressed |

### `final` candidate — rejected (0.175 → 0.175)

| Task | Tags | Baseline | Candidate | Change |
|---|---|---:|---:|---|
| `task_a17fbf71aee6` | tools:exec+send_message | 0.175 | 0.175 | unchanged |

## Unverified suggestions (not validated — review before adopting)
- \[skill/add\] When a task requests a plan or workplan only, deliver the complete plan in the requested location or response and stop before implementation. State the scope, ordered steps, dependencies, and verification criteria; do not treat a file link or brief status line as the deliverable.

_Review the staged artifacts, then use the adoption mode printed by the run command (`--skill` / `--all-skills` for fan-out proposals, `--legacy` for the managed skill or memory), or discard this folder._