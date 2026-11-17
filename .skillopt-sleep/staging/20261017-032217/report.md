# SkillOpt-Sleep — night 1 report

- project: `M:\\Coding\_Projects\\ai\_ap\_outcomes`
- backend: `codex`  replay: `mock`
- sessions harvested: 2
- tasks mined: 1  (replayed: 1)
- held-out score: 0.075 -> 0.100
- gate: **reject\_unverified** (accepted=False)
- no-regression gate: disabled
- tokens used: 7135
> **Not validated.** The gate's validation slice was not disjoint from the tasks the optimizer saw (an overlapping set), so the comparison above cannot detect overfitting. Mine more tasks so a disjoint validation slice exists. Any edits below are unverified suggestions, not rejections.

## Held-out task changes
_These are observed score changes under the configured gate metric; they do not establish that a particular edit caused the change._

### `skill` candidate — accepted (0.075 → 0.100)

| Task | Tags | Baseline | Candidate | Change |
|---|---|---:|---:|---|
| `llm_1266e5f33de2` | mined:llm | 0.075 | 0.100 | improved |

### `final` candidate — rejected (0.075 → 0.100)

| Task | Tags | Baseline | Candidate | Change |
|---|---|---:|---:|---|
| `llm_1266e5f33de2` | mined:llm | 0.075 | 0.100 | improved |

## Unverified suggestions (not validated — review before adopting)
- \[skill/add\] When the user requests skill installation and a repository review, identify official sources from the requested skill names, install and verify each skill against its official source, then review the requested repository and report findings. Do not stop because source URLs or review details are unstated when they can be determined from the request and workspace.

_Review the staged artifacts, then use the adoption mode printed by the run command (`--skill` / `--all-skills` for fan-out proposals, `--legacy` for the managed skill or memory), or discard this folder._