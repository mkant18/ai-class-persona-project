# SkillOpt-Sleep — night 1 report

- project: `M:\\Coding\_Projects\\ai\_ap\_outcomes`
- backend: `codex`  replay: `mock`
- sessions harvested: 2
- tasks mined: 2  (replayed: 2)
- held-out score: 0.980 -> 0.980
- gate: **reject** (accepted=False)
- no-regression gate: disabled
- tokens used: 16538

## Held-out task changes
_These are observed score changes under the configured gate metric; they do not establish that a particular edit caused the change._

### `skill` candidate — rejected (0.980 → 0.390)

| Task | Tags | Baseline | Candidate | Change |
|---|---|---:|---:|---|
| `task_da09e37d4604` | tools:exec+wait+sleep | 0.980 | 0.390 | regressed |

### `final` candidate — rejected (0.980 → 0.980)

| Task | Tags | Baseline | Candidate | Change |
|---|---|---:|---:|---|
| `task_da09e37d4604` | tools:exec+wait+sleep | 0.980 | 0.980 | unchanged |

## Rejected by gate (kept as negative feedback)
- \[skill/add\] For planning-only requests, provide the requested plan without claiming prior completion or substituting links to existing work; do not implement the plan.

_Review the staged artifacts, then use the adoption mode printed by the run command (`--skill` / `--all-skills` for fan-out proposals, `--legacy` for the managed skill or memory), or discard this folder._