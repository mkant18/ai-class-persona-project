# SkillOpt-Sleep — night 1 report

- project: `M:\\Coding\_Projects\\ai\_ap\_outcomes`
- backend: `codex`  replay: `mock`
- sessions harvested: 1
- tasks mined: 1  (replayed: 1)
- held-out score: 0.225 -> 0.225
- gate: **reject** (accepted=False)
- no-regression gate: disabled
- tokens used: 11907
> **Not validated.** The gate's validation slice was not disjoint from the tasks the optimizer saw (an overlapping set), so the comparison above cannot detect overfitting. Mine more tasks so a disjoint validation slice exists. Any edits below are unverified suggestions, not rejections.

## Held-out task changes
_These are observed score changes under the configured gate metric; they do not establish that a particular edit caused the change._

### `skill` candidate — rejected (0.225 → 0.125)

| Task | Tags | Baseline | Candidate | Change |
|---|---|---:|---:|---|
| `task_a17fbf71aee6` | tools:exec+send_message | 0.225 | 0.125 | regressed |

### `final` candidate — rejected (0.225 → 0.225)

| Task | Tags | Baseline | Candidate | Change |
|---|---|---:|---:|---|
| `task_a17fbf71aee6` | tools:exec+send_message | 0.225 | 0.225 | unchanged |

## Unverified suggestions (not validated — review before adopting)
- \[skill/add\] Honor the requested work scope and deliverable: when asked for a plan or workplan only, produce the plan without building, modifying, or presenting an existing artifact as the requested work unless the user asks for that.
- \[skill/add\] Before applying this workflow, confirm the task concerns diagnosing a broken behavior in a running web app; for unrelated requests, follow the task’s stated scope instead of forcing a UI-debugging investigation.

_Review the staged artifacts, then use the adoption mode printed by the run command (`--skill` / `--all-skills` for fan-out proposals, `--legacy` for the managed skill or memory), or discard this folder._