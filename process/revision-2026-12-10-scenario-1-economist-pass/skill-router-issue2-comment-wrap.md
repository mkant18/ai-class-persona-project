**Addendum (2026-12-10): slash-command names that are not skills, and a wrong confident match**

Same pattern as the original report, now with a concrete wrong match.

**Observed (`skill_route`, `status: ok`, `degraded: false`, source jev)**
- Task text `/wrap`: top result **gsap-utils 0.88** (GSAP's `gsap.utils.wrap` helper), then skill-router 0.58. The user meant a "wrap up the session" command. The 0.88 clears the load threshold, so a caller following the documented rule would load an animation-library skill.
- Task text `/handoff`: handoff 0.92, then context-checkpoint 0.72. Correct.
- `skill_search` for "wrap up session end of session wrap" (local BM25): context-checkpoint, gsap-utils, handoff, all at 0.99, then rigs and verify-login-logout. The BM25 scores look saturated and do not separate them.
- A catalog check finds no skill named `wrap`, `wrap-up` or `session-wrap`, and no `wrap*` command file under ~/.claude, ~/.agents, ~/.codex or ~/.pi. So the request named something the index does not contain, and the router answered with a confident near-neighbour instead of "no match".

**Why this matters**
It is the same silent-substitution behaviour as in the first report (named skills not in the index). Here it is worse: the substitute is high confidence and unrelated.

**Suggestions (in addition to the ones above)**
1. Treat a bare slash token (`/name`) as a request for a skill or command named `name`. If no indexed skill or command has that name or an alias, return `unmatched_named_skills: ["wrap"]` and withhold a load decision for lexical-only matches (here `wrap` as a GSAP function name).
2. Add routing-eval cases: `/wrap` should return no load (or the session-wrap family if one is installed), `/handoff` should return handoff.
3. Consider an alias table so conversational names ("/wrap", "wrap up") reach handoff or context-checkpoint where that is intended; this needs the owner to say which.
4. Check BM25 score normalization in `skill_search`: three different skills all at 0.99 makes the score useless for ranking.

**Impact**
No skill was loaded from the wrong match: the caller noticed the mismatch and stopped. Without that check, `gsap-utils` would have loaded for a session wrap-up request.