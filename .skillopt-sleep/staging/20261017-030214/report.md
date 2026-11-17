# SkillOpt-Sleep — night 1 report

- project: `M:\\Coding\_Projects\\ai\_ap\_outcomes`
- backend: `codex`  replay: `mock`
- sessions harvested: 1
- tasks mined: 1  (replayed: 1)
- held-out score: 0.160 -> 0.160
- gate: **reject** (accepted=False)
- no-regression gate: disabled
- tokens used: 8152
> **Not validated.** The gate's validation slice was not disjoint from the tasks the optimizer saw (an overlapping set), so the comparison above cannot detect overfitting. Mine more tasks so a disjoint validation slice exists. Any edits below are unverified suggestions, not rejections.

## Held-out task changes
_These are observed score changes under the configured gate metric; they do not establish that a particular edit caused the change._

### `skill` candidate — rejected (0.160 → 0.150)

| Task | Tags | Baseline | Candidate | Change |
|---|---|---:|---:|---|
| `task_a17fbf71aee6` | tools:exec+send_message | 0.160 | 0.150 | regressed |

### `final` candidate — rejected (0.160 → 0.160)

| Task | Tags | Baseline | Candidate | Change |
|---|---|---:|---:|---|
| `task_a17fbf71aee6` | tools:exec+send_message | 0.160 | 0.160 | unchanged |

## Unverified suggestions (not validated — review before adopting)
- \[skill/add\] For repository work requests, follow the requested scope exactly: planning-only means inspect relevant project instructions and materials, then deliver a bounded implementation workplan without building, editing, or claiming completion of the implementation. Verify branch and existing artifacts before describing their status; a pre-existing plan does not by itself satisfy a request to develop or revise one.

_Review the staged artifacts, then use the adoption mode printed by the run command (`--skill` / `--all-skills` for fan-out proposals, `--legacy` for the managed skill or memory), or discard this folder._