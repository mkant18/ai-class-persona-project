# Core decisions — worktree integration

2026-11-19, America/New_York. Review ledger for Michael and the reviewing agent. This file records decisions and proposals; it does not adopt new agents, enable providers, or authorize inference.

## Authority and review status

Michael requested all three worktrees be included, with the most recent branches/worktrees taking precedence where they diverge. His final instruction is **stop at the plan for review**. No integration commit or push is authorized in this continuation. Earlier implementation permissions remain historical context, not permission to bypass this review stop.

The implementation plan is [docs/worktree-merge-plan-v0.1.md](docs/worktree-merge-plan-v0.1.md). Git history, working changes and source documents were inspected locally; current account entitlement and live provider isolation were not tested.

## Confirmed constraints

| ID | Decision | Basis and consequence |
| --- | --- | --- |
| C01 | Include the specialists, persona operator and visualization worktrees. | Michael's explicit selection on 19 November. Preserve their unique work and historical records. |
| C02 | Most recent relevant work takes priority when versions diverge. | Michael's explicit instruction. Compare the history of the conflicting file/decision, not merely each branch tip or filesystem timestamp. Log the selected version and displaced behavior. |
| C03 | Stop after preparing the plan. | Michael's explicit follow-up. No commit, push, worktree deletion or substantive case. |
| C04 | Michael remains sole author; retain the nine adopted v0.1 jury personas. | Existing project policy. Clerks/support roles do not add votes. Writer/jury exposure remains unresolved. |
| C05 | Secure admission stays blocked; provider candidates remain unqualified. | Existing runtime policy. A merged file, fake test, configuration flag or container relay does not qualify the inference process. |
| C06 | Preserve exact historical archives, cards, ballots and full briefs. | Existing project policy. Corrected editions and new protocols are separate versioned artifacts. |
| C07 | Preserve the approved specialist plan's no-Astra rule, separate paid/free Ling profiles and $2 aggregate case ceiling. | The specialists worktree's approved specification. Do not silently replace these with the newer provisional Notion model proposal or its smaller example budget. Revalidate actual interfaces/prices before live qualification. |
| C08 | Keep editorial approval, human claim disposition and destination receipts independent. | Existing project policy. Notion read-back, GitHub publication and rendered GitBook verification are three different outcomes. |

## Proposed integration choices — review required

| ID | Proposal | Reason and review question |
| --- | --- | --- |
| P01 | Use refreshed `main` as the integration base, then integrate changes by component. | Main has newer archive/library work; the persona branch has newer operator-specific changes. Does this preserve every intended runtime behavior? |
| P02 | Prefer the persona branch's registry-backed `chamber_ask` over main's direct live question runner. | The newer change to this file uses the compiler, supervisor and broker; its direct predecessor bypasses the supervisor. **Consequential behavior change:** question/provider/viewer flags refuse execution. Confirm this is the intended next operator before merging. |
| P03 | Integrate specialist routing, evidence and support stores as offline components first. | Their modules exist, but the operator does not call them. Connecting them requires explicit contracts and tests; copying files is insufficient. |
| P04 | Connect support dispatch through a coordinator adapter that validates scoped tasks and preserves both journals. | `SupportStore` expects raw JSON text; `Dispatcher` returns a `DispatchResult`. Define task/receipt mapping, one reservation owner, accepted-result replay and unknown-outcome handling before implementation. Avoid duplicate inference or spend across independent journals. |
| P05 | Keep the fictional prototype separate from the immutable real-run reader until a read-only projection contract is reviewed. | The prototype has simulated audiences and synthetic mutations; those are unsuitable as real authorization. Reuse useful views only through filtered projections; never expose raw broker exports. |
| P06 | Version the new decision-head/rationale ballot protocol rather than changing historical ballot semantics. | The specialist design selects and freezes the vote first. Preserve sealing, denominator, author nomination and unsupported-rationale review. Broader Notion model designs do not resolve this protocol. |
| P07 | Add one offline next-run entry after component integration; leave live qualification and any substantive hearing separate. | A single command should exercise the connected journey and recovery. It must not claim that today's disconnected modules already meet that journey. |
| P08 | Retain older visualization decisions as historical design evidence; current research/security policy governs integration. | Newest source wins only within its authority. An older branch-local publication exception does not override the current review stop or authorize real-data exposure. |

## Unresolved decisions for the reviewer

1. Accept or revise P02: should the next operator deliberately refuse live question execution until the supervised provider path is qualified?
2. Accept or revise P04: how should support-store attempts and the supervisor/router ledger share dispatch identity and recovery ownership?
3. Accept or revise P05: keep a separate prototype and real-run reader, or authorize a new reviewed reader surface? No new product framework is proposed.
4. Confirm which provisional 19 November model-design roles, if any, should be adopted. Evidence examiner, cheap source triager and optional OCR are proposals, not deployed agents. The approved specialist plan remains the implementation baseline.
5. Resolve provider-specific model IDs, client compatibility, task interfaces, endpoint restrictions and qualification evidence before any live dispatch. Do not infer qualification from the names in a design document.

Record each review outcome below with decision ID, accept/revise/reject, reason, exact source/version and date. Do not silently turn a proposal into an adopted decision.

## Review outcomes

Pending Michael's reviewing agent. No proposals in this ledger have been newly adopted.

### 2026-11-19 — Michael: "merge all the branches"

- **Instruction:** On 2026-11-19 Michael instructed "merge all the branches." This lifts the plan-only stop (C03) for execution-sequence steps 1–3 of [the merge plan](docs/worktree-merge-plan-v0.1.md): freeze/preserve, persona-operator merge, and import of the standalone specialist and visualization components.
- **Accepted as executed:** P01 (refreshed `main` at `9b2b1e6` as base), P02 (persona branch's registry-backed `chamber_ask`), P03 (specialist routing, evidence and support stores imported as offline components only) and P08 (older visualization decisions retained as historical design evidence).
- **P02 consequence:** P02 retires main's live NON-SECURE question runner. The question, `--provider openrouter`, `--sources`, `--research-methods` and viewer routes now refuse execution with exit 2. This consequence was flagged to Michael; reversal remains his call.
- **Still pending:** P04–P07 remain pending review. Plan steps 4–6 (research/routing, support/ballot and review/archive-view connections) are new connection features and are **not** authorized by this instruction.

### 2026-11-24 — verify both existing web apps and reconcile main

Michael requested actual web-app launch/verification and publication of all active source on main, then explicitly selected both existing apps: archived-run reader and fictional interactive prototype. This verifies their current boundaries and fixes defects discovered in those journeys. It does not adopt P04–P07 or qualify live providers. Remote feature-branch histories are already included in main; machine-local generated proposal/session logs are preserved locally rather than adopted or newly published. See process/verification-2026-11-24-web-main.md for evidence and final repository status.

### 2026-11-24 — Michael: replace fictional data with a usable live app

Michael then explicitly requested real data and live web operation, chose NON-SECURE research mode, and supplied a new question about law-firm AI-stack proficiency as a client selection criterion, with open source selection. This authorizes the real read projection and supervised live web connection, superseding the earlier implementation stop for that scope. The new native subscription route uses existing v1 ballots and the nine adopted cards; P04 specialist/support integration and P06 decision-head ballots remain separate, unimplemented proposals. Secure admission remains blocked. Exact sources, actual qualification and browser/case results are recorded in process/setup-2026-11-24-live-web-research.md.
