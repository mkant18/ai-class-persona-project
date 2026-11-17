# SkillOpt-Sleep — night 1 report

- project: `M:\\Coding\_Projects\\ai\_ap\_outcomes`
- backend: `codex`  replay: `mock`
- sessions harvested: 2
- tasks mined: 2  (replayed: 2)
- held-out score: 0.350 -> 0.350
- gate: **reject** (accepted=False)
- no-regression gate: disabled
- tokens used: 22398

## Held-out task changes
_These are observed score changes under the configured gate metric; they do not establish that a particular edit caused the change._

### `skill` candidate — rejected (0.350 → 0.325)

| Task | Tags | Baseline | Candidate | Change |
|---|---|---:|---:|---|
| `task_a17fbf71aee6` | tools:exec+send_message | 0.350 | 0.325 | regressed |

### `final` candidate — rejected (0.350 → 0.350)

| Task | Tags | Baseline | Candidate | Change |
|---|---|---:|---:|---|
| `task_a17fbf71aee6` | tools:exec+send_message | 0.350 | 0.350 | unchanged |

## Rejected by gate (kept as negative feedback)
- \[skill/add\] Treat a read-only workspace as a constraint to diagnose, not an automatic stopping point: complete permitted inspection and verification, check for an authorized writable project location, and report the concrete blocker only when no authorized path can complete the requested work.

_Review the staged artifacts, then use the adoption mode printed by the run command (`--skill` / `--all-skills` for fan-out proposals, `--legacy` for the managed skill or memory), or discard this folder._