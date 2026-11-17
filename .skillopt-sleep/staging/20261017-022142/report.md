# SkillOpt-Sleep — night 1 report

- project: `M:\\Coding\_Projects\\ai\_ap\_outcomes`
- backend: `codex`  replay: `mock`
- sessions harvested: 10
- tasks mined: 3  (replayed: 3)
- held-out score: 0.990 -> 0.990
- gate: **reject** (accepted=False)
- no-regression gate: disabled
- tokens used: 12421

## Held-out task changes
_These are observed score changes under the configured gate metric; they do not establish that a particular edit caused the change._

### `skill` candidate — rejected (0.990 → 0.980)

| Task | Tags | Baseline | Candidate | Change |
|---|---|---:|---:|---|
| `llm_346d640c39ed` | mined:llm | 0.990 | 0.980 | regressed |

### `final` candidate — rejected (0.990 → 0.990)

| Task | Tags | Baseline | Candidate | Change |
|---|---|---:|---:|---|
| `llm_346d640c39ed` | mined:llm | 0.990 | 0.990 | unchanged |

## Rejected by gate (kept as negative feedback)
- \[skill/add\] When a user requests a project decision or workflow change, carry it through every requested instruction and process record; do not stop at noting it already exists in one source. State each required destination’s status separately and mark unconfirmed writes or read-backs pending.

_Review the staged artifacts, then use the adoption mode printed by the run command (`--skill` / `--all-skills` for fan-out proposals, `--legacy` for the managed skill or memory), or discard this folder._