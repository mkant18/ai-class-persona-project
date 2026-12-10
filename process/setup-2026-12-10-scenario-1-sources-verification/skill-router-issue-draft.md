Title: skill_route does not shortlist the academic-research-suite skill for a source-verification request

**Summary**
For a long request asking to run an academic-research-skills (ARS) source/citation verification loop on a draft, `skill_route` returned generic citation skills and no ARS skill, although academic-research-suite and the ARS workflow skills are indexed and installed.

**Observed**
- Query: a multi-sentence request to restore footnoted academic sources, log that an ARS research-skill loop was run, and check that sources support the claims.
- Result: `needs_skill: true`, `degraded: false`, `status: ok`. Ranked grounded-citations 0.85, cite-checker 0.76, record-clerk 0.70, quote-auditor 0.59. No academic-research-suite, deep-research or deeper-research.
- Catalog (`skill_catalog`) contains academic-research-suite, academic-paper, academic-paper-reviewer, academic-pipeline, deep-research, deeper-research.

**Shorter phrasings do route**
- "/academic-research-skill" → academic-research-suite 0.79
- "run the academic research skill to verify sources and citations in my draft" → academic-research-suite 0.93
- "academic-research-suite deep-research source verification" → academic-research-suite only 5th (0.79) behind grounded-citations 0.87, jev-documents 0.86, deeper-research 0.81, research-counsel 0.81

**Expected**
A request to run a research-skill source-verification loop should shortlist academic-research-suite.

**Notes**
Stage-1 shortlist (top 5, floor 0.02) may be crowding out the suite when several citation-flavoured skills score close. Consider a routing-eval case (routing-eval.jsonl) for this phrasing.
