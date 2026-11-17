# SkillOpt-Sleep — night 2 report

- project: `M:\\Coding\_Projects\\ai\_ap\_outcomes`
- backend: `codex`  replay: `mock`
- sessions harvested: 8
- tasks mined: 4  (replayed: 4)
- held-out score: 0.370 -> 0.370
- gate: **reject** (accepted=False)
- no-regression gate: disabled
- tokens used: 12249

## Held-out task changes
_These are observed score changes under the configured gate metric; they do not establish that a particular edit caused the change._

### `skill` candidate — rejected (0.370 → 0.360)

| Task | Tags | Baseline | Candidate | Change |
|---|---|---:|---:|---|
| `task_2b49c9ea869a` | tools:exec+spawn_agent+send_message+js | 0.370 | 0.360 | regressed |

### `final` candidate — rejected (0.370 → 0.370)

| Task | Tags | Baseline | Candidate | Change |
|---|---|---:|---:|---|
| `task_2b49c9ea869a` | tools:exec+spawn_agent+send_message+js | 0.370 | 0.370 | unchanged |

## Rejected by gate (kept as negative feedback)
- \[skill/add\] Complete the requested work before reporting. A status summary, diagnosis, or launch check does not replace an explicitly requested fix, workflow, or review; use available supported routes and report any genuinely blocked steps precisely.
- \[skill/add\] Honor explicit execution requirements, including requested tools, delegation, and verification. Do not silently omit them; when a requirement cannot be met, state the concrete blocker and distinguish completed work from pending work.

_Review the staged artifacts, then use the adoption mode printed by the run command (`--skill` / `--all-skills` for fan-out proposals, `--legacy` for the managed skill or memory), or discard this folder._