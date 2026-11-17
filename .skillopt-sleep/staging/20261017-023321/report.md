# SkillOpt-Sleep — night 1 report

- project: `M:\\Coding\_Projects\\ai\_ap\_outcomes`
- backend: `codex`  replay: `mock`
- sessions harvested: 3
- tasks mined: 3  (replayed: 3)
- held-out score: 0.160 -> 0.280
- gate: **accept\_new\_best** (accepted=True)
- no-regression gate: disabled
- tokens used: 59292

## Held-out task changes
_These are observed score changes under the configured gate metric; they do not establish that a particular edit caused the change._

### `skill` candidate — accepted (0.160 → 0.280)

| Task | Tags | Baseline | Candidate | Change |
|---|---|---:|---:|---|
| `task_f30698076164` | tools:exec+spawn_agent+js+request_user_input_async | 0.160 | 0.280 | improved |

### `final` candidate — accepted (0.160 → 0.280)

| Task | Tags | Baseline | Candidate | Change |
|---|---|---:|---:|---|
| `task_f30698076164` | tools:exec+spawn_agent+js+request_user_input_async | 0.160 | 0.280 | improved |

## Accepted edits
- \[skill/add\] When the user requests a specific deliverable, produce that deliverable directly; do not replace it with an inferred project description, process explanation, or readiness judgment.  
  _why: Prevents substituting an assumed answer for the requested work._
- \[skill/add\] For project questions, ground explanations in the supplied project materials and any sources the user explicitly names; separate documented process from assumptions, and state readiness against the actual stated prerequisites.  
  _why: Keeps project explanations source-based and makes readiness judgments verifiable._
- \[skill/add\] Treat explicit deliverable constraints, including requested format and length, as hard requirements; check the completed result against each before responding.  
  _why: Addresses failure to meet a specified planning-document scope and length._
- \[skill/add\] If the environment blocks creating or filing a requested artifact, provide the complete requested content in the best available form and state the specific blocked action; do not stop at a limitation report.  
  _why: Preserves useful task completion when artifact or filing tools are unavailable._

_Review the staged artifacts, then use the adoption mode printed by the run command (`--skill` / `--all-skills` for fan-out proposals, `--legacy` for the managed skill or memory), or discard this folder._