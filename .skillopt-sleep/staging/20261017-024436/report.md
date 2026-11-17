# SkillOpt-Sleep — night 1 report

- project: `M:\\Coding\_Projects\\ai\_ap\_outcomes`
- backend: `codex`  replay: `mock`
- sessions harvested: 1
- tasks mined: 1  (replayed: 1)
- held-out score: 0.290 -> 0.290
- gate: **reject** (accepted=False)
- no-regression gate: disabled
- tokens used: 10194
> **Not validated.** The gate's validation slice was not disjoint from the tasks the optimizer saw (an overlapping set), so the comparison above cannot detect overfitting. Mine more tasks so a disjoint validation slice exists. Any edits below are unverified suggestions, not rejections.

## Held-out task changes
_These are observed score changes under the configured gate metric; they do not establish that a particular edit caused the change._

### `skill` candidate — rejected (0.290 → 0.025)

| Task | Tags | Baseline | Candidate | Change |
|---|---|---:|---:|---|
| `llm_100216653482` | mined:llm | 0.290 | 0.025 | regressed |

### `final` candidate — rejected (0.290 → 0.290)

| Task | Tags | Baseline | Candidate | Change |
|---|---|---:|---:|---|
| `llm_100216653482` | mined:llm | 0.290 | 0.290 | unchanged |

## Unverified suggestions (not validated — review before adopting)
- \[skill/add\] \#\#\# Learned preferences - When asked for an implementation workplan, follow the repository’s applicable instructions and the user’s explicit scope; inspect relevant project context before proposing work. State the objective, bounded steps, affected areas, and verification approach. Never invent a feature or claim missing context makes planning impossible when the request provides enough to plan.

_Review the staged artifacts, then use the adoption mode printed by the run command (`--skill` / `--all-skills` for fan-out proposals, `--legacy` for the managed skill or memory), or discard this folder._