# SkillOpt-Sleep — night 1 report

- project: `M:\\Coding\_Projects\\ai\_ap\_outcomes`
- backend: `codex`  replay: `mock`
- sessions harvested: 26
- tasks mined: 12  (replayed: 12)
- held-out score: 0.000 -> 0.000
- gate: **reject** (accepted=False)
- no-regression gate: disabled
- tokens used: 6698

## Held-out task changes
_These are observed score changes under the configured gate metric; they do not establish that a particular edit caused the change._

### `final` candidate — rejected (0.000 → 0.000)

| Task | Tags | Baseline | Candidate | Change |
|---|---|---:|---:|---|
| `task_3e7f331e5167` | tools:exec | 0.000 | 0.000 | unchanged |
| `task_2244a1368864` | tools:exec+spawn_agent+send_message+wait_agent | 0.000 | 0.000 | unchanged |
| `task_dc3ff93deb20` | tools:exec+js | 0.000 | 0.000 | unchanged |
| `task_8c5061940be1` | tools:exec | 0.000 | 0.000 | unchanged |
| `task_6aa243461c4e` | tools:exec+js | 0.000 | 0.000 | unchanged |

_Review the staged artifacts, then use the adoption mode printed by the run command (`--skill` / `--all-skills` for fan-out proposals, `--legacy` for the managed skill or memory), or discard this folder._