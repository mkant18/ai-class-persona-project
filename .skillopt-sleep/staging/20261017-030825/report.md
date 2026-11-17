# SkillOpt-Sleep — night 1 report

- project: `M:\\Coding\_Projects\\ai\_ap\_outcomes`
- backend: `codex`  replay: `mock`
- sessions harvested: 6
- tasks mined: 1  (replayed: 1)
- held-out score: 0.075 -> 0.100
- gate: **reject\_unverified** (accepted=False)
- no-regression gate: disabled
- tokens used: 7546
> **Not validated.** The gate's validation slice was not disjoint from the tasks the optimizer saw (an overlapping set), so the comparison above cannot detect overfitting. Mine more tasks so a disjoint validation slice exists. Any edits below are unverified suggestions, not rejections.

## Held-out task changes
_These are observed score changes under the configured gate metric; they do not establish that a particular edit caused the change._

### `skill` candidate — accepted (0.075 → 0.100)

| Task | Tags | Baseline | Candidate | Change |
|---|---|---:|---:|---|
| `llm_9eaae5b47911` | mined:llm | 0.075 | 0.100 | improved |

### `final` candidate — rejected (0.075 → 0.100)

| Task | Tags | Baseline | Candidate | Change |
|---|---|---:|---:|---|
| `llm_9eaae5b47911` | mined:llm | 0.075 | 0.100 | improved |

## Unverified suggestions (not validated — review before adopting)
- \[skill/add\] When the user explicitly requests named skills, tools, installation, or delegation, satisfy those instructions before producing the report: read the relevant skill guidance, install a requested missing tool when available, and delegate independent review areas to multiple agents when requested. Keep the audit's required output format and scope.

_Review the staged artifacts, then use the adoption mode printed by the run command (`--skill` / `--all-skills` for fan-out proposals, `--legacy` for the managed skill or memory), or discard this folder._