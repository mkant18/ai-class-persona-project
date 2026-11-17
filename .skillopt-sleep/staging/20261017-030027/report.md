# SkillOpt-Sleep — night 1 report

- project: `M:\\Coding\_Projects\\ai\_ap\_outcomes`
- backend: `codex`  replay: `mock`
- sessions harvested: 4
- tasks mined: 2  (replayed: 2)
- held-out score: 0.970 -> 0.970
- gate: **reject** (accepted=False)
- no-regression gate: disabled
- tokens used: 9627

## Held-out task changes
_These are observed score changes under the configured gate metric; they do not establish that a particular edit caused the change._

### `skill` candidate — rejected (0.970 → 0.940)

| Task | Tags | Baseline | Candidate | Change |
|---|---|---:|---:|---|
| `llm_b539c647bef5` | mined:llm | 0.970 | 0.940 | regressed |

### `final` candidate — rejected (0.970 → 0.970)

| Task | Tags | Baseline | Candidate | Change |
|---|---|---:|---:|---|
| `llm_b539c647bef5` | mined:llm | 0.970 | 0.970 | unchanged |

## Rejected by gate (kept as negative feedback)
- \[skill/add\] When asked to test an AI workflow, inspect available project context, run a realistic sample case, and verify each configured participant or route executes and reports; do not stop at launch checks or request details already discoverable from context.

_Review the staged artifacts, then use the adoption mode printed by the run command (`--skill` / `--all-skills` for fan-out proposals, `--legacy` for the managed skill or memory), or discard this folder._