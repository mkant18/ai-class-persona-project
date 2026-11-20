# Final frozen review: `chamber_ask`

Review date: 2026-11-18  
Checkout: `M:/Coding_Projects/ai_ap_outcomes/.worktrees/persona-agent-loops`, branch `codex/persona-agent-loops`, HEAD `e96639b1caa123976abb4e0d4a9d224882d3039d`.  
Review scope: frozen `final-review-brief-v0.1.txt`; read-only inspection of current CLI, retained `Case`, agent runner, launcher, and focused tests. No tests rerun; no source edits, provider calls, credentials, destination writes, or commits.

## Disposition

The CLI migration is correctly wired to existing `ChamberAgents`: synthetic execution and recovery call `run_chamber_agents`; recovery is constrained to its frozen manifest; self-test uses the same deterministic runtime. Mixed/question/live flags are rejected before the patched provider selection, OpenRouter construction, input/source read, viewer, browser, or prompt seams. With no recognized mode, the former question-driven path errors before those effects. The deterministic execution result reports zero inference and secure/production admission blocked. The new CLI tests exercise interrupted execution plus recovery and assert zero calls across the former live and mixed-option paths (`scripts/chamber_ask.py:396-463`; `tests/test_chamber_ask.py:95-129`).

**Concrete blocker — retained `Case` is not software-only at its callable boundary.** `Case.__init__` rejects only falsey `software_test` (`scripts/chamber_ask.py:121-131`), then stores caller-supplied `gateway` and `researcher` (`:133-145`). `generate` calls `self.gateway.complete` (`:194-212`) and `research` calls `self.researcher` (`:289-293`). Passing `software_test=True` with a live gateway/researcher (or a truthy non-boolean marker) therefore enables those calls through the retained class, despite its docstring and the module’s “software-only regression seams” claim. Current test coverage checks that `software_test=False` rejects before directory creation (`tests/test_chamber_ask.py:84-93`), but does not attempt a non-fake gateway/researcher with `True`.

Disposition: close this blocker by removing the callable legacy `Case` path from the operator module, or constrain it to the deterministic `Fake` gateway and `fake_research` implementation before filesystem/broker setup. A boolean identity check alone is insufficient because literal `True` still permits arbitrary injected callables. Keep the current CLI’s fail-closed behavior and the existing ChamberAgents recovery path.

No other concrete blocker found in the frozen scope. The directly inspected tests cover the requested routing and recovery behavior at the CLI seam; no additional verification was run per instruction.

## Exact inspected file hashes

SHA-256 values captured from the current worktree after source inspection:

| File | SHA-256 |
| --- | --- |
| `scripts/chamber_ask.py` | `3AA924910849307A0B67A7CE7D44854312E6405B10054A603B438E52A3C55D70` |
| `tests/test_chamber_ask.py` | `0B9B9C87FDDA6B5265BA2653CD8D9700CB20F02C2B67652E3ED4221CE7250424` |
| `scripts/chamber_agents.py` | `42AD7E8A9208B3F87A25F7C182CD4B609B8B62708673606EB2D1D534C23D9FAC` |
| `scripts/chamber_launch.py` | `4CB94DE6D7D1FF0BD100F48D8B2F53FB216EA70CF233B092E12CE73EBA6E6478` |

## Coordinator filing handoff

File the exact frozen input `process/revision-2026-11-18-persona-agent-revalidation/final-review-brief-v0.1.txt` with this exact output `process/revision-2026-11-18-persona-agent-revalidation/final-review-output-v0.1.md` through the required Notion archive and repository GitBook route. Coordinator owns destination writes and separate receipts for Notion read-back, repository/GitBook publication, and live GitBook rendering. None was performed by this review.
