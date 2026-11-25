# Q5 interruption and explicit recovery review

25 November 2026. The original HTTP queue stopped with PermissionError after 54 accepted stages and 57 attempts. The original q5-terminal-http.json, queue-result.json, mechanical audit and partial transcript remain unchanged. There was no ballot, tally or brief at that stop. Do not treat the partial discussion as a completed hearing.

The durable journal contains 54 broker-applied attempts and three missing-section failures, each followed by its accepted second attempt. No unknown, dispatched, prepared or unpaired failed attempt exists. Stage 54's loop receipt exists. The broker journal ends at its accepted argument post, before the next phase-advance intent, and has no denial entry at the boundary. A transient Windows status-file replacement collision is plausible but unconfirmed: only the exception class was retained. It is not an observed provider failure or a deliberative deadlock.

The web recovery flag rejects every historical failed attempt, including these already repaired ones. No flag, failed record, reservation, retry bound, runtime source or qualification was changed. Independent code review confirmed that the existing explicit coordinator recovery path reuses accepted outputs after checking durable broker outcomes, revisits repaired format failures without new calls, and deduplicates prior administrative operations by request ID. A valid current qualification and unchanged frozen implementation remain required.

`recover-q5.py` first freezes every stopped-run file except locks plus the original job in q5-interrupted-store.tar.xz, verifies every archived member against its source, and writes q5-interrupted-manifest.json. It then opens the existing LiveChamber with resume=True and the normal QualifiedProvider callbacks. A provider-factory guard refuses any new model call below stage serial 55. New calls and the final outcome are recorded in q5-recovery-receipt.json; progress is separate from the original queue. The recovery is an explicit inspected coordinator action within Michael's instruction to complete all five hearings, not an automatic retry of an unknown call.

The server's retained original job error may remain visible after manual recovery. The final HTTP state, saved export and recovery receipt must be checked separately; never erase the interrupted record to make the run appear uninterrupted. Final evidence is versioned as q5-recovery-* alongside the original q5-* interruption evidence.

## Exact independent recovery-review dispatch

Tool: collaboration.followup_task to /root/hiring_question_review, outside-chamber reviewer, read-only.

```text
Concrete recovery review, read-only; you remain outside-chamber reviewer. Q5 blocked after54 accepted stages/57attempts, PermissionError, status argument round1 stage null. All57 durable attempts are54 broker-applied plus3 missing-section failures, each followed by same-stage accepted format repair; NO unknown/dispatched/prepared attempts. Stage54 loop-receipt exists; broker journal ends at accepted stage54 post, before release-argument-1 intent; no denied journal row. Likely Windows atomic status replace collision, exact exception text lost. HTTP can_resume=false because any historical failed attempt blocks, including repaired ones. Review scripts/chamber_live.py run_live(resume=True), supervisor recovery and tests: can explicit inspected recovery safely reuse all54 accepted outputs and continue only new stages without overriding failure policy or new qualification/code changes? Need concise verdict / hazards. Do not mutate runtime or source files, no model calls; no requirement to inspect output text. Root is preparing immutable interrupted-store snapshot before any recovery. User explicitly requested allfive completed results, normal bounded recovery authorized.
```

## Reviewer response

Yes, conditionally. The existing explicit run_live(..., resume=True) path can reuse all 54 accepted outputs and continue without resetting failure history or changing code, provided the durable-state audit is accurate and current qualification still passes. Stage recovery revisits deterministic attempt IDs; accepted attempts undergo broker-outcome verification without provider calls. Each known format failure leads to its already accepted second attempt; the two-attempt bound remains intact. Earlier administrative operations return cached request-ID outcomes. The first new effect should be release-argument-1 and the first new model stage 55.

Remaining hazards: ensure the old writer has stopped; preserve the interrupted snapshot; use the same frozen route, packet and implementation with normal qualified callbacks. An expired receipt or any hash/journal mismatch must stop recovery. Tests cover accepted-output reuse, unknown-call refusal and bounded repair; reviewer inspected but did not execute them. The specific Windows collision remains unconfirmed. No reviewer files or runtime state changed during that review.

## Exact resumed editorial dispatch

```text
Explicit unchanged-code Q5 recovery is now running via process/setup-2026-11-25-hiring-cycle/recover-q5.py, session77530. Interrupted store snapshot/member read-back preserved. Guard prohibits provider factory calls below serial55; all historical accepted receipts replayed normally. Resume terminal-only editorial QA: wait for q5-recovery-terminal-http.json (root will fetch from actual desk only AFTER recovery process stops; no live HTTP polling to avoid suspected status-file collision). Confirm statecomplete, read that file plus original q5-packet.json, all9candidates/ballots/fullbriefs. Own ONLY q5-editorial-review.md as previously specified. No live store or recovery mutation. If terminalnoncomplete report and stop. Continue same source-fidelity/limits review. Expected terminal in~10min; no guaranteed outcome.
```
