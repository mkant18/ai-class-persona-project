# SkillOpt-Sleep — night 1 report

- project: `M:\\Coding\_Projects\\ai\_ap\_outcomes`
- backend: `codex`  replay: `mock`
- sessions harvested: 3
- tasks mined: 1  (replayed: 1)
- held-out score: 0.380 -> 0.380
- gate: **reject** (accepted=False)
- no-regression gate: disabled
- tokens used: 6875
> **Not validated.** The gate's validation slice was not disjoint from the tasks the optimizer saw (an overlapping set), so the comparison above cannot detect overfitting. Mine more tasks so a disjoint validation slice exists. Any edits below are unverified suggestions, not rejections.

## Held-out task changes
_These are observed score changes under the configured gate metric; they do not establish that a particular edit caused the change._

### `skill` candidate — rejected (0.380 → 0.025)

| Task | Tags | Baseline | Candidate | Change |
|---|---|---:|---:|---|
| `llm_d40b1fe40735` | mined:llm | 0.380 | 0.025 | regressed |

### `final` candidate — rejected (0.380 → 0.380)

| Task | Tags | Baseline | Candidate | Change |
|---|---|---:|---:|---|
| `llm_d40b1fe40735` | mined:llm | 0.380 | 0.380 | unchanged |

## Unverified suggestions (not validated — review before adopting)
- \[skill/add\] When asked for a workplan, first read every explicitly required source file and extract scope limits, branch constraints, required deliverables, and exclusions; make the plan satisfy those constraints and name the required files.

_Review the staged artifacts, then use the adoption mode printed by the run command (`--skill` / `--all-skills` for fan-out proposals, `--legacy` for the managed skill or memory), or discard this folder._