# Current task — repair repository review findings

2026-11-23 America/New_York. Michael authorized subagents to implement fixes for the ten findings and continuously publish verified GitHub checkpoints. Baseline: f909a7054c62617cce81c99f9a6b8fa2eb5b7beb. Prior review remains immutable at process/verification-2026-11-23-repo-review.md.

Assignments: fix_archive owns purge/retention and focused tests/docs (findings 1–2); fix_runtime owns contract/supervisor/broker and focused tests (7–9); fix_surfaces owns manual import/bootstrap/doctor and focused tests/docs (3–5). Coordinator owns complete editorial ledger and public-only pinned research transport (6,10), integration, independent review, documentation, filing and publication. Every worker has explicit disjoint file ownership; only coordinator commits/pushes.

Constraints: stdlib only, no live inference/qualification, no real purge, no changes to protected historical artifacts, no pending P04–P07 integrations, no unrelated work staged. Existing .gitignore, SkillOpt and unfinished integration files preserved.

Checkpoint protocol: freeze plan first; then each coherent implementation batch with focused regression evidence; then full suite/operator journey and final audit. Fetch before pushes, never force, verify remote commit and exact changed file blobs, retain receipts. GitHub copies are separately tracked from Notion read-back and live GitBook rendering.

Evidence and next action: process/revision-2026-11-23-review-repairs.md and adjacent directory. Workers implementing; coordinator implementing findings 6 and 10. Previous fixture-directory sandbox denial is known; use approved access when necessary, never leave tempfile retry loops running.

Milestone: runtime findings 7–9 fixed and reviewed; seven regressions failed before and all 60 focused tests passed after. Publishing this batch; other owners continue.

Milestone: runtime checkpoint 5aa87d9, surfaces a1c2443 and coordinator boundaries 7ac951d published and fetched with changed-file byte verification. Independent critique resolved socket fallback. Retention Windows rename correction now requires external lifecycle ownership held through move, preserving existing internal locks; archive worker owns helper and three writer integration sites. Full suite waits for final source freeze. GitBook rendering remains inaccessible via administration redirect.
