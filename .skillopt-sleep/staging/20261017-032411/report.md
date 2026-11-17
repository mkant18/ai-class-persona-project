# SkillOpt-Sleep — night 1 report

- project: `M:\\Coding\_Projects\\ai\_ap\_outcomes`
- backend: `codex`  replay: `mock`
- sessions harvested: 3
- tasks mined: 1  (replayed: 1)
- held-out score: 0.000 -> 0.050
- gate: **reject\_unverified** (accepted=False)
- no-regression gate: disabled
- tokens used: 4679
> **Not validated.** The gate's validation slice was not disjoint from the tasks the optimizer saw (an overlapping set), so the comparison above cannot detect overfitting. Mine more tasks so a disjoint validation slice exists. Any edits below are unverified suggestions, not rejections.

## Held-out task changes
_These are observed score changes under the configured gate metric; they do not establish that a particular edit caused the change._

### `skill` candidate — accepted (0.000 → 0.050)

| Task | Tags | Baseline | Candidate | Change |
|---|---|---:|---:|---|
| `llm_fd56d70dd1e7` | mined:llm | 0.000 | 0.050 | improved |

### `final` candidate — rejected (0.000 → 0.050)

| Task | Tags | Baseline | Candidate | Change |
|---|---|---:|---:|---|
| `llm_fd56d70dd1e7` | mined:llm | 0.000 | 0.050 | improved |

## Unverified suggestions (not validated — review before adopting)
- \[skill/add\] \#\# Learned preferences When asked to run a repository skill or workflow, locate and read the requested skill’s implementation first; apply any user corrections to which skill or version is intended before acting.

_Review the staged artifacts, then use the adoption mode printed by the run command (`--skill` / `--all-skills` for fan-out proposals, `--legacy` for the managed skill or memory), or discard this folder._