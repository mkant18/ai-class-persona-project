# Skill-router log — ARS skill not surfaced for the original request

Date: 2026-12-10. Tool: `mcp__skills-gateway__skill_route` (`~/.agents/tools/skills_gateway.py`, index 444 skills).

## What happened

1. **Original call** (the user's request text, a long paragraph about restoring sources, footnotes and running the academic-research-skill loop). Result: `needs_skill: true`, `degraded: false`, `status: ok`, source jev. Ranked: grounded-citations 0.85, cite-checker 0.76, record-clerk 0.70, quote-auditor 0.59. **No ARS / academic-research skill was returned.**
2. I then reported "no ARS skill in the catalog". **That was wrong.** The catalog does contain them (below). The accurate statement is "the router did not rank them for that query".
3. Fallback: I used the repository's own pinned route, `scripts/ars_portable.py` (commit 140a4d6), which is the route this project gates on.

## Re-test (same session, later)

| Query | Top results (prob) |
|---|---|
| `/academic-research-skill` | academic-research-suite 0.79, deeper-research 0.76, skill-router 0.66 |
| "run the academic research skill to verify sources and citations in my draft" | academic-research-suite 0.93, cite-checker 0.88, grounded-citations 0.85, research-counsel 0.78, quote-auditor 0.68 |
| "academic-research-suite deep-research source verification" | grounded-citations 0.87, jev-documents 0.86, deeper-research 0.81, research-counsel 0.81, academic-research-suite 0.79 |

All `status: ok`, `degraded: false`.

## Present in the catalog (skill_catalog)

academic-research-suite (agents), academic-paper, academic-paper-reviewer, academic-pipeline, deep-research, deeper-research (claude). On disk: `~/.agents/skills/academic-research-suite/SKILL.md`; `~/.ars/academic-research-skills/{deep-research,academic-paper,academic-pipeline,academic-paper-reviewer,sr-screener}/SKILL.md`.

## Reading

Routing is query-sensitive: a long, multi-topic request that mentions citations, logging and verification ranked generic citation skills (grounded-citations, cite-checker) above the ARS suite, and ARS did not make the top four. A short, explicit phrase ("academic research skill") surfaces it. The skill that should be a clear match for "run an ARS source-verification loop" was not shortlisted for the realistic phrasing. The exact original query text is in the session transcript, not reproduced here.

Impact: no wrong skill was loaded; I used the project's pinned ARS route. Risk: a user who does not name the skill would not be offered the ARS suite.

## Upstream issue

Filed: https://github.com/mkant18/local-llm-processing-system/issues/1 (mkant18/local-llm-processing-system, named by the author as the router's repo). Issue text is in `skill-router-issue-draft.md`.
