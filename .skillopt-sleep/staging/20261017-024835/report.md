# SkillOpt-Sleep — night 1 report

- project: `M:\\Coding\_Projects\\ai\_ap\_outcomes`
- backend: `codex`  replay: `mock`
- sessions harvested: 1
- tasks mined: 1  (replayed: 1)
- held-out score: 0.175 -> 0.210
- gate: **reject\_unverified** (accepted=False)
- no-regression gate: disabled
- tokens used: 8927
> **Not validated.** The gate's validation slice was not disjoint from the tasks the optimizer saw (an overlapping set), so the comparison above cannot detect overfitting. Mine more tasks so a disjoint validation slice exists. Any edits below are unverified suggestions, not rejections.

## Held-out task changes
_These are observed score changes under the configured gate metric; they do not establish that a particular edit caused the change._

### `skill` candidate — accepted (0.175 → 0.210)

| Task | Tags | Baseline | Candidate | Change |
|---|---|---:|---:|---|
| `task_a17fbf71aee6` | tools:exec+send_message | 0.175 | 0.210 | improved |

### `final` candidate — rejected (0.175 → 0.210)

| Task | Tags | Baseline | Candidate | Change |
|---|---|---:|---:|---|
| `task_a17fbf71aee6` | tools:exec+send_message | 0.175 | 0.210 | improved |

## Unverified suggestions (not validated — review before adopting)
- \[skill/add\] When asked to develop a workplan in a named repository or branch, inspect that target directly and return the requested workplan there or as complete workplan content. Do not substitute a link to an existing artifact for the requested deliverable; reconcile it if present and report what changed.

_Review the staged artifacts, then use the adoption mode printed by the run command (`--skill` / `--all-skills` for fan-out proposals, `--legacy` for the managed skill or memory), or discard this folder._