# SkillOpt-Sleep — night 1 report

- project: `M:\\Coding\_Projects\\ai\_ap\_outcomes`
- backend: `codex`  replay: `mock`
- sessions harvested: 2
- tasks mined: 2  (replayed: 2)
- held-out score: 0.095 -> 0.225
- gate: **accept\_new\_best** (accepted=True)
- no-regression gate: disabled
- tokens used: 7985

## Held-out task changes
_These are observed score changes under the configured gate metric; they do not establish that a particular edit caused the change._

### `skill` candidate — accepted (0.095 → 0.225)

| Task | Tags | Baseline | Candidate | Change |
|---|---|---:|---:|---|
| `task_a17fbf71aee6` | tools:exec+send_message | 0.095 | 0.225 | improved |

### `final` candidate — accepted (0.095 → 0.225)

| Task | Tags | Baseline | Candidate | Change |
|---|---|---:|---:|---|
| `task_a17fbf71aee6` | tools:exec+send_message | 0.095 | 0.225 | improved |

## Accepted edits
- \[skill/add\] When the user requests a concrete change, complete that change and report the result; do not substitute repository status or diagnosis for the requested deliverable.  
  _why: Addresses the recurring failure of reporting existing branch state instead of completing the requested work._

_Review the staged artifacts, then use the adoption mode printed by the run command (`--skill` / `--all-skills` for fan-out proposals, `--legacy` for the managed skill or memory), or discard this folder._