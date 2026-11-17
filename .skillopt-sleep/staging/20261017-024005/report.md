# SkillOpt-Sleep — night 1 report

- project: `M:\\Coding\_Projects\\ai\_ap\_outcomes`
- backend: `codex`  replay: `mock`
- sessions harvested: 3
- tasks mined: 2  (replayed: 2)
- held-out score: 0.940 -> 0.940
- gate: **reject** (accepted=False)
- no-regression gate: disabled
- tokens used: 12370

## Held-out task changes
_These are observed score changes under the configured gate metric; they do not establish that a particular edit caused the change._

### `skill` candidate — rejected (0.940 → 0.275)

| Task | Tags | Baseline | Candidate | Change |
|---|---|---:|---:|---|
| `task_a17fbf71aee6` | tools:exec+send_message | 0.940 | 0.275 | regressed |

### `final` candidate — rejected (0.940 → 0.940)

| Task | Tags | Baseline | Candidate | Change |
|---|---|---:|---:|---|
| `task_a17fbf71aee6` | tools:exec+send_message | 0.940 | 0.940 | unchanged |

## Rejected by gate (kept as negative feedback)
- \[skill/add\] When a task explicitly requests implementation in a named workspace, make the requested changes there and return the concrete result; do not substitute an access limitation for the requested deliverable when an authorized route is available.

_Review the staged artifacts, then use the adoption mode printed by the run command (`--skill` / `--all-skills` for fan-out proposals, `--legacy` for the managed skill or memory), or discard this folder._