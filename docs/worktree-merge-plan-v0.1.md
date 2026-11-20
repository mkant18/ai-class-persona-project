# Worktree merge and connection plan v0.1

2026-11-19, America/New_York. **Plan for review; no commit or push.** Michael requested inclusion of all three worktrees and priority for the most recent relevant work. Decisions and unresolved choices are in [CORE_DECISIONS.md](../CORE_DECISIONS.md).

## Verified starting point

| Worktree / branch | Inspected state | Unique work |
| --- | --- | --- |
| `M:/Coding_Projects/ai_ap_outcomes`, `main` | `94e7099`, equal to fetched `origin/main` at task start | Published run library/archive lifecycle; uncommitted nightly SkillOpt staging. |
| `.worktrees/persona-agent-loops`, `codex/persona-agent-loops` | `4486e30`; two feature commits absent from main; clean source checkout | Registry-backed `chamber_ask`, legacy runner moved under tests, verification records and archives. |
| `.worktrees/Cleaning_Crew-and-Potential_Qs`, `Cleaning_Crew-and-Potential_Qs` | Branch tip `94e7099`; modified state file and twelve untracked paths | Approved specialist plan/handoff; routing/adapters, evidence index, support stores, role/route manifests, workflow and two test modules. These changes are not committed on that branch. |
| `M:/Coding_Projects/ai_ap_outcomes_visualization`, `codex/chamber-visualization` | `47e8525`; no unique commits relative to main; staged/unstaged/untracked work | Workplan v0.4, fictional prototype, browser journey and Python tests, exact historical evidence. Its remote branch is absent. |

Worktree and file inventories are retained under [the inspection evidence](../process/revision-2026-11-19-main-consolidation/). Refresh all tips and working-file hashes immediately before implementation; the table is a dated snapshot.

A temporary, uncommitted merge preview exposed conflicts in `.gitattributes`, `AGENTS.md` and `task-state.md`. No substantive source conflict occurred in the persona merge. Incoming specialist/prototype files were copied for inspection without changing their source worktrees. The merge was aborted under the planning stop; all 73 imported preview files were byte-checked against their sources and moved to local recovery storage. Main remains at `94e7099`, with no unresolved merge or integration source changes. The source worktrees remain intact.

The candidate unittest attempt recorded 51 passing tests before stalling at the first archive test. Its identified process was stopped before withdrawing the preview; exit `-1` and the partial log are retained. No full-suite pass, new component verification or connected-journey acceptance is claimed. Diagnose the stall before the next full test run; do not treat interruption as a demonstrated source regression.

## Precedence and conflict handling

Use Git ancestry and the last substantive change to each conflicting component. Branch-tip date alone is misleading: main's cleanup receipt is newer than the persona feature, but main's operator implementation predates the feature's operator revision. Uncommitted work needs a frozen byte manifest and its approved specification; mtime alone cannot establish authority.

1. Direct current instructions and confirmed policies govern. Newer provisional proposals do not override approved decisions automatically.
2. Prefer the latest relevant implementation within those limits, preserving unique compatible additions from the other version.
3. Log source tips/hashes, selected version, rejected alternative, behavior impact and a verifying check for each conflict.
4. Union compatible `.gitattributes` rules. Keep LF pins and exact historical byte protections from both branches.
5. Reconcile `AGENTS.md` against the actual resulting operator and tests. Replace stale test totals with dated evidence. Do not copy obsolete branch instructions wholesale.
6. Archive earlier `task-state.md` versions, then write one current state. Union navigation links; preserve both sets of process records. Merge ignore rules without losing runtime-state exclusions.
7. Do not force-push, stash others' work, delete worktrees or purge runtime data. A rejected push requires fetch and safe reconciliation.

## Connection gaps and intended ownership

| Connection | Current gap | Proposed integration and acceptance |
| --- | --- | --- |
| Operator → persona registry/compiler/supervisor/broker | Main's direct live runner bypasses the supervisor; feature intentionally refuses that route. | Integrate the newer supervised operator after reviewing P02. Exercise its real CLI, all nine cards, majority/abstention/deadlock, full briefs and recovery. |
| Research → evidence index → phase packet | Existing research uses excerpts; the new index is not called by the runner. | Coordinator retrieves/deduplicates accessible sources, records read scope and immutable captures, validates exact spans, builds a common phase packet and freezes its hash before release. Retain qualifications, counterevidence and omitted-item reasons. |
| Role task → shared routing → validated handoff | New routing modules are standalone; routing/adapter tests were not delivered alongside them. | Add task-specific fake transport tests first. Map permitted role/phase/scope, route eligibility, reservations, output validation and accepted handoffs through one documented coordinator boundary. No live enable switch. |
| Completed briefs → Cleaning Crew → original-author review | `SupportStore` exists with an injected completion callback; no operator/reader integration. | Build the P04 mapping, preserve full originals and edition hashes, enforce one revision/two reviews, and bind Michael's approval to the exact edition. Test drift, stale approvals and interrupted completion. |
| Case barriers → Potential Questions | Question state exists independently of Forum release barriers. | Route before-case framing and three probes after rounds 1/2 through coordinator-controlled, equally released barriers. Keep later discoveries in the next-case queue. No automatic next hearing. |
| Decision head → sealed vote → rationale → tally | Approved design exists; the supervised operator still uses deterministic fixture ballots. | Add a versioned two-stage contract. Freeze answer/nomination before rationale, reject unsupported explanations, preserve sealed independent submissions and deterministic tally; never reroll for agreement. |
| Broker/archive → real-run reading views | Prototype consumes fictional Store projections; run library reads immutable archived runs. | Keep current readers separate first. A future adapter may expose authorized, read-only projections. Simulated audience selection must never authorize access to real private records. Test HTTP paths and withheld/ sealed content. |
| Approved edition → publication/archival receipts | New editorial states do not publish or prove filing. | Explicit coordinator filing after exact-edition approval, human claim disposition as applicable, separate Notion/GitHub/live-render receipts. Preserve archived inputs unchanged. |

Keep Python runtime stdlib-only and reuse the compiler, supervisor and broker. Do not introduce a second agent framework. One implementer can own the sequence; delegation is optional and must use explicit non-overlapping ownership if later authorized.

## Execution sequence after review

1. **Freeze and preserve.** Fetch origin, record all refs/statuses and exact pending-file hashes. Preserve all source worktrees and existing ignored state. Inspect nightly SkillOpt proposals separately; publishing their artifacts must not install or adopt their suggested instructions. Exclude credentials and unrelated private session material.
2. **Integrate the persona operator.** Merge its two commits into refreshed main, resolve the three known conflicts as above, retain main's library/archive work, and update current operator documentation/callers. Stop if reviewed P02 is rejected.
3. **Import and verify standalone components.** Commit specialist definitions/modules/tests and the prototype with their historical records. Keep the prototype explicitly fictional. Add the ignore rules for prototype state and Reticle state. Update navigation and task state. A green module test is only component evidence.
4. **Connect research and routing.** Implement scoped research/index/packet and task/route/ledger contracts. Resolve dual-journal recovery ownership before dispatch integration. Add missing routing/adapter tests for reservation limits, exact identities, malformed responses, unknown outcomes, option order and access leakage.
5. **Connect support and ballots.** Add author review, shared question barriers and versioned ballots. Preserve fixed justice reasoning routes, no Astra, paid/free helper separation and the aggregate $2 API ceiling. No real model calls in this stage.
6. **Connect review and archive views.** Complete the approved read-only projection/review journey, exact edition comparisons and explicit approval controls. Exercise original/edited comparisons, protected content, separate views, unresolved issues and receipt boundaries in the running app.
7. **Run the connected offline rehearsal below.** Preserve exact prompts, outputs, failures, result manifests and limitations. Compare protected historical paths against the frozen baseline. Review all changes and `git diff --check`.
8. **Publish only after the review stop is lifted.** Commit coherent completed units, fetch again, reconcile safely, push main without force, fetch and verify the publication commit and affected file blobs. File exact artifacts in Notion and confirm read-back. Check rendered GitBook separately; unavailable rendering remains pending. Keep worktrees until preservation and integration are verified.

## Next test run to prepare

The next run should be a **synthetic integration rehearsal**, not a new legal question. Use fictional markers, the nine unchanged cards and injected fake providers. No credential/auth probe or paid generation is needed. Preparation is documented here; no new test runner is implemented under the review stop.

From the final integrated repository, with a fresh output directory:

```powershell
Set-Location M:/Coding_Projects/ai_ap_outcomes
$env:CHAMBER_SKIP_DOCKER = '1'
python -m unittest discover -s tests -v
python -m scripts.project_doctor --profile coordinator --json --tier 0
python -m scripts.chamber_ask --agent-synthetic --scenario majority --output .chamber-runtime/rehearsal-review-001/majority
python -m scripts.chamber_ask --agent-synthetic --scenario abstention --output .chamber-runtime/rehearsal-review-001/abstention
python -m scripts.chamber_ask --agent-synthetic --scenario deadlock --output .chamber-runtime/rehearsal-review-001/deadlock
python -m scripts.chamber_ask --agent-synthetic --fault before-tally --output .chamber-runtime/rehearsal-review-001/recovery
# The injected stop above must exit nonzero. Recover twice without new dispatch:
python -m scripts.chamber_ask --agent-recover --output .chamber-runtime/rehearsal-review-001/recovery
python -m scripts.chamber_ask --agent-recover --output .chamber-runtime/rehearsal-review-001/recovery
```

These commands require the reviewed persona merge. They are not instructions for unchanged main. Use another fresh suffix if any output path already exists; never delete a prior run to make the command succeed.

Expected existing chamber assertions: nine agents; 90 executed stages for majority/abstention, 81 for deadlock; majority/abstention close, deadlock has no winner; full required briefs; nine-person denominator; zero provider inference; secure admission blocked. Recovery must preserve accepted events/output and dispatch no completed stage again. Verify exact current result schemas when implementing assertions.

Add a connected rehearsal after steps 4–6 that captures fictional source → validated exact spans → identical phase packets → allowed broker handoffs → sealed decision/rationale → full original/edited briefs → author review/revision → pending Michael approval → read-only reader. Test missing sources, changed negations/numbers, wrong citations, stale approvals, sealed-input leakage, option-label/order sensitivity, $2 reservation exhaustion and unknown-cost interruption. Editorial approval and human verification must remain pending until actually given. This connected route does not exist today.

Run the prototype's existing `python -m unittest discover -s tests -p test_chamber_viewer.py -v` and `node prototype/browser-checks.cjs` against a separately launched disposable fictional server state. Launch instructions and any required path updates must be verified after import. This proves the prototype journey only. A separate real-run projection test is required before connecting real records. Docker skips, fixture tests and browser checks do not qualify providers or secure isolation.

## Planned agents versus actual deployment

**Adopted and registered on current main, available to the deterministic agent operator:** Builders; Displaced; Disruptors; Environmental Critics; Geopolitical Hawks; Humanists; Power Critics; Safety Community; Truth Defenders. Their versioned JSON definitions and card hashes are in `agents/persona-registry-v1.json`. Registration does not mean a persistent process is running or that live inference is qualified.

**Existing workflow assignments:** supporting clerk and opposing clerk for each of the nine chambers (18 assignments using the adopted identities), with the trusted coordinator brokering their communication. They are not eighteen additional adopted personas. `agents/synthetic-a1-v1.json` and `synthetic-b1-v1.json` are compiler fixtures. `.codex/agents/placeholder-a.toml` and `placeholder-b.toml` are optional host fixtures, not adopted jury members or evidence of runtime loading. This session did not launch participant agents or establish a roster of running background processes.

**Approved planned support roles, implemented only as disconnected worktree components:** Cleaning Crew (planned Sonnet 5.5, medium); Potential Questions (planned GPT-6.2 Sol, medium/high final agenda); original-author review (a fresh assignment for each existing author). The manifests do not establish deployed inference.

**Planned helper routes, not separate personas or qualified deployments:** Jev 1.14; ScaleDown Extract, Classify-1 and Summarize; paid Ling 3.0 Flash/Novita and free Ling 3.2 Flash/Ant Digital; subscription clerk/editor/question routes; Haiku 5.5 and GPT-6 Luna ballot-rationale candidates. Deterministic code handles hashes, permissions, budgets and tally. Laya is explicitly outside the initial approved runtime.

**Additional provisional 19 November Notion designs, not adopted/deployed:** named coordinator model assignment; GPT-6.2 Sol assignments for the nine justices; Sonnet clerk assignments; an evidence examiner (proposed Opus 5.5); cheap source triager (proposed Ministral 3B); optional public OCR helper (proposed free Nemotron VL). See the [model-design proposal](https://app.notion.com/p/41d550ccf4a7813e8965f2ba5a1da912) and [architecture refresh](https://app.notion.com/p/41d550ccf4a7812e8f20e4bd41f1aeec). These proposals do not supersede approved policy by date alone. Exact identifiers, endpoints, exclusions and native-client compatibility require review before use.

**Actually qualified live deployment:** none established for the supervised mixed-provider architecture. Main still has its separate NON-SECURE live question runner; historical use of that route does not qualify the new architecture. No model/provider assignment above is newly enabled by this plan.

## Review handoff

Review CORE_DECISIONS P01–P08, then decide whether to authorize the execution sequence. Acceptance is a connected verified journey plus preservation and independent filing evidence, not merely all files appearing on main. Until that review, retain the original worktrees and leave commits/pushes pending.
