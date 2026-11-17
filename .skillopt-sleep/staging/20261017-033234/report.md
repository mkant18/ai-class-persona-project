# SkillOpt-Sleep — night 1 report

- project: `M:\\Coding\_Projects\\ai\_ap\_outcomes`
- backend: `codex`  replay: `mock`
- sessions harvested: 1
- tasks mined: 1  (replayed: 1)
- held-out score: 0.390 -> 0.390
- gate: **reject** (accepted=False)
- no-regression gate: disabled
- tokens used: 8701
> **Not validated.** The gate's validation slice was not disjoint from the tasks the optimizer saw (an overlapping set), so the comparison above cannot detect overfitting. Mine more tasks so a disjoint validation slice exists. Any edits below are unverified suggestions, not rejections.

## Held-out task changes
_These are observed score changes under the configured gate metric; they do not establish that a particular edit caused the change._

### `skill` candidate — rejected (0.390 → 0.275)

| Task | Tags | Baseline | Candidate | Change |
|---|---|---:|---:|---|
| `llm_b680858fcfc3` | mined:llm | 0.390 | 0.275 | regressed |

### `final` candidate — rejected (0.390 → 0.390)

| Task | Tags | Baseline | Candidate | Change |
|---|---|---:|---:|---|
| `llm_b680858fcfc3` | mined:llm | 0.390 | 0.390 | unchanged |

## Unverified suggestions (not validated — review before adopting)
- \[skill/add\] When asked for a workplan, inspect the repository instructions, the specified branch, and the requested files before drafting; do not assume the branch is &\#96;main&\#96;.
- \[skill/add\] Match the requested scope: describe proposed actions without executing them when the task asks only for a plan.

_Review the staged artifacts, then use the adoption mode printed by the run command (`--skill` / `--all-skills` for fan-out proposals, `--legacy` for the managed skill or memory), or discard this folder._