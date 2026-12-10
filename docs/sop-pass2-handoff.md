# Handoff SOP: pass 2 (self-revision), for any agent or model

Status: v1, 9 Dec 2026. Read `docs/sop-three-shocks-multi-agent.md` first; it holds the standing rules (research step, Qwen-only persona text, no voting or likelihood, no gate loosening, nothing deleted, PC use needs Michael's go-ahead per task). This file only says how to start, run, check and hand off **pass 2**, so that a different agent or model can pick it up cold. Route A (section 2) runs pass 2 through Claude Code and the plugin; Route B (section 2b) lets any agent or harness run it through the portable research route. Where the two files differ, the standing SOP wins and the difference gets flagged to Michael.

## 0. What pass 2 is

Each persona gets its own kept pass-1 memo back and revises it once: re-check every source and figure against the research resolvers, correct or cut what the check does not support, mark gaps "not established", tighten each causal chain, and add the strongest objection to its own argument for each branch with an answer. It sees no other persona's output. It is **not** a debate, a vote or a ranking, and it produces no tally. The exact prompt is `REVISION_TEMPLATE` in `scripts/chamber_shocks.py` and is frozen into each run's `prompts/` folder.

## 0b. Where pass 1 stands (9 Dec 2026): nine kept memos, in two folders

Branch: `claude/project-thread-6xe0vv` (PR 7). Run root: `process/setup-2026-12-08-shocks-exploratory/`.

- In `pass1/round1/`: builders, displaced, disruptors, environmental-critics, geopolitical-hawks, humanists, power-critics, safety-community (eight memos).
- In `pass1-truth-defenders-100turns/round1/truth-defenders.md`: Truth Defenders (one memo). It failed twice in `pass1/` at the 60 tool call limit, then passed once in its own folder with a limit of 100 turns, Michael's choice, noted in the run README. Pass 2 for this persona must be a separate invocation with `--pass1 process/setup-2026-12-08-shocks-exploratory/pass1-truth-defenders-100turns --only truth-defenders` and its own pass 2 output folder, because the command reads one pass-1 folder.
- Failed attempts are kept in `pass1/failures/` (seven files) and are part of the appendix. Receipts are in each folder's `receipts/`, logs in `logs/`.
- Attempts that passed after a failure: builders (attempt 3), displaced (attempt 3), environmental-critics (attempt 2). The gate's lookup detection was widened twice during this run with Michael's approval; both changes are written up in the run README.
- Reading flags to check by hand: a percentage in displaced (16%, 80%), geopolitical-hawks (16%), truth-defenders (80%); one "likely" in humanists; "likelihood", "probability" and "ranking" once each in disruptors.
- Truth Defenders cites only 3 links, so it is thin on sources; the reviewer should say so, not fix it.

## 0c. Pass 1.5: verify pass 1 was done properly (before any pass 2)

Another agent or model does this, read-only. Write the result to `process/setup-2026-12-08-shocks-exploratory/review/pass1.5-<agent>.md` using the review record template in the standing SOP, with one line per item below. Do not edit a memo, a receipt or a gate file. Do not start pass 2 until Michael has seen the result and said go.

1. **Right files.** Nine memos present exactly as listed in section 0b; every persona slug in `packet.json` has one kept memo and no duplicate.
2. **Same packet.** `manifest.json` packet hash matches in `pass1/` and in `pass1-truth-defenders-100turns/`.
3. **Pinned skill.** `python -m scripts.chamber_shocks check-install` passes (commit 140a4d60ec045f841b12718bf68f77cb14a1a4bc, clean tree); `python -m unittest tests.test_chamber_shocks tests.test_ars_portable` passes.
4. **Gate replay.** Re-run the current `evaluate_gate` read-only over every kept memo's log. Each should show all checks passed, including `only_local_model`. Report any that do not, and do not alter the gate to fix them.
5. **Qwen only.** Each kept log names only `qwen4-35b-a3b-abliterated:iq4_xs`.
6. **Skill first.** In each log the deep-research skill is the first tool call, before any argument text.
7. **Two databases.** For each memo, name the two or more databases that answered and spot-check one printed lookup line per memo.
8. **Failures kept.** Seven failure files in `pass1/failures/`, none deleted or edited, each with its failed checks and log.
9. **Links and numbers.** Open every link in every memo, compare each claim to the source's own words, and check each flagged percentage and word in section 0b. Quote exact text. Mark anything unchecked "unverified".
10. **Prompt conformity.** Two branches per shock, skipped branch named, five parts per branch, signpost with a falsifier, stress question once, no ranking or likelihood estimates.
11. **Disclosure list.** Confirm the run README records: both gate widenings, the 90 minute cap and no stop-on-fail setting, the 100-turn rerun of Truth Defenders, and the skill author's credit (CC BY-NC 4.0).
12. **Verdict per memo:** usable as is, usable after flagged edits (list them), or rerun. Then give Michael a go/no-go for pass 2.

## 1. Start conditions (all must be true; if one is not, stop and report)

1. Michael has said "go" for pass 2 in the current task. A held pass 2 stays held. Running on the PC needs his go-ahead for that task too.
2. Pass 1.5 (section 0c) has been written up and Michael has said go. Pass 1 is finished enough: `process/setup-2026-12-08-shocks-exploratory/pass1/round1/` holds the kept memos you intend to revise. Pass 2 runs only for personas that have one. Missing personas are listed in the handoff note, not guessed.
3. Same packet as pass 1. The script refuses a packet whose hash differs from `pass1/manifest.json`.
4. The branch is current: fetch and merge `claude/project-thread-6xe0vv` (the shared checkpoint branch), run `python -m unittest tests.test_chamber_shocks`, and confirm `python -m scripts.chamber_shocks check-install` passes (pinned research skill, clean tree).
5. Ollama is up with the Qwen model (`qwen4-35b-a3b-abliterated:iq4_xs`), context window at least 64k, and nothing else is using the GPU. See section 8 of the standing SOP for the WSL address.

## 2. Command

```
python -m scripts.chamber_shocks run \
  --packet process/setup-2026-12-08-shocks-exploratory/packet.json \
  --output process/setup-2026-12-08-shocks-exploratory/pass2 \
  --pass 2 --pass1 process/setup-2026-12-08-shocks-exploratory/pass1 \
  --endpoint http://<wsl-ip>:11434/v1 --model qwen4-35b-a3b-abliterated:iq4_xs \
  --timeout 5400 --checkpoint-push claude/project-thread-6xe0vv
```

Add `--stop-on-fail` only if Michael wants the run to halt at the first failure. Add `--resume` to rerun only personas with no kept pass-2 memo. Run it detached so it survives a dropped session, a closed terminal or an agent swap. Record the process id and the log path in the handoff note. Edit no script, test or gate file while it runs.

## 2b. Route B: pass 2 from any agent or harness, without Claude Code

Use this when the agent picking up pass 2 is not Claude Code (Codex, Hermes, a script, a person) or Claude Code cannot run on the PC. The **operator** can be any agent or model. The **persona text** still comes only from Qwen 4 (standing SOP rule 2); using another model for persona text needs Michael's explicit yes for that run, recorded in the handoff note and the paper's disclosure. The research step uses the portable route of standing SOP rule 1 (`docs/ars-portable.md`).

1. Freeze the exact pass-2 prompts, calling no model:
   `python -m scripts.chamber_shocks run --pass 2 --pass1 process/setup-2026-12-08-shocks-exploratory/pass1 --packet process/setup-2026-12-08-shocks-exploratory/packet.json --output process/setup-2026-12-08-shocks-exploratory/pass2-portable --endpoint http://<wsl-ip>:11434/v1 --prompts-only`
   This writes `pass2-portable/manifest.json` and one prompt per persona with a kept pass-1 memo. Never use the Route A `pass2` folder for Route B.
2. Write the protocol bundle once: `python -m scripts.ars_portable protocol --out process/setup-2026-12-08-shocks-exploratory/pass2-portable/ars-protocol.txt` and keep the printed manifest (file hashes) beside it.
3. For each persona, in a fresh conversation with no other persona's text, send Qwen 4 (`POST http://<wsl-ip>:11434/v1/chat/completions`, model `qwen4-35b-a3b-abliterated:iq4_xs`, `"reasoning_effort": "none"`):
   - system message: the protocol bundle;
   - user message: that persona's frozen prompt, plus: "Before writing, list every source you will cite as JSON: [{\"id\", \"title\", \"year\", \"doi\", \"url\"}]."
4. Save Qwen's list as `pass2-portable/<persona>/refs.json` and run `python -m scripts.ars_portable verify --refs .../refs.json --out .../receipt.json`.
5. In the same conversation, give Qwen the receipt and ask for the revised memo, with each citation's verified or unverified mark copied from the receipt and the receipt hash in Methods.
6. Save the memo as `pass2-portable/<persona>/memo.md` and run `python -m scripts.ars_portable check-memo --memo .../memo.md --receipt .../receipt.json > .../gate.json`. Also confirm the memo has a "What changed" section. A failed check keeps the files but the memo is not used; rerun once at most, then tell Michael.
7. Keep every request and response verbatim in `pass2-portable/<persona>/transcript.json` (model name as the server returned it, timestamps). Commit and push the persona folder to the shared branch after each persona.

Route B evidence is weaker than Route A in one way: no session log proves the skill's steps ran in order, only that the lookups ran (receipt) and the memo matches them (gate). Say "followed the ARS deep-research protocol via ars_portable" in the paper, never "invoked the skill".

## 3. What to expect and watch

- Output: kept memos in `pass2/pass2/<persona>.md`, logs in `pass2/logs/`, failures in `pass2/failures/`, receipts in `pass2/receipts/`, and a checkpoint commit per persona.
- Time: about 20 to 90 minutes per persona on Qwen, so roughly 4 to 7 hours for nine. Pass 1 showed three failure causes: the 60 tool call limit used up before the memo was written, the time cap, and a gate detection gap. The first two are retried with `--resume`; the limit is frozen in the manifest, so changing it needs a new run folder and Michael's say. A detection gap is fixed only with Michael's approval and tests built from the real output (standing SOP section 7).
- The gate is the same as pass 1, except the memo must also contain a "What changed" section.
- Persona text must come from Qwen. If a memo's log shows another model, the `only_local_model` check fails and the memo is not kept.

## 4. Done criteria

Pass 2 is done when every persona with a kept pass-1 memo has either a kept pass-2 memo, or a failure file plus a one-line reason in the handoff note, and the last checkpoint is pushed. Do not retry a failed persona more than once without telling Michael.

## 5. Review of pass-2 memos (any model may do this)

Use the review record template in section 9 of the standing SOP, plus three pass-2 checks: (a) every change listed under "What changed" is real, (b) nothing was added that the research check does not support, (c) the added objection and answer for each branch is a real objection, not a restatement. Compare against the pass-1 memo and quote the exact text that changed. Reviewers do not edit persona memos. A reviewer who is not Claude Code may re-check sources through the portable route (`python -m scripts.ars_portable verify`, then `check-memo`; see `docs/ars-portable.md`). A passing receipt shows the lookups ran, not that a source says what the memo claims, so quote the source text yourself.

## 6. Handoff note (write it every time you stop, even mid-run)

Append to `process/setup-2026-12-08-shocks-exploratory/README.md` under a dated "Pass 2 log" heading, and commit it on the shared branch:

- Who and which model you are, date and time, what you did.
- Exact command used, process id, log path, and whether it is still running.
- Per persona: kept, failed (which checks), or not started.
- Anything flagged in receipts (likelihood words, percentages) and not yet reviewed.
- What the next agent should do first, in one sentence.
- Anything you could not verify, marked "unverified".

## 7. Taking over a run you did not start

1. Fetch and read the handoff note and `git log` of the shared branch.
2. Check whether the process is alive (process list on the PC, the log's last write time). A PC restart (5 AM Eastern, no auto-login) kills undetached work and leaves no log for the interrupted persona.
3. If alive, change nothing and report. If dead, start with `--resume`, same flags, and say so in the note.
4. Never start a second run into the same output folder while one is alive.

Persona text in pass 2 still comes only from Qwen through the plugin route above. The portable route is for review, new citation checks and writing support, not for generating persona memos.

## 8. Stop and ask Michael when

Neither research route works (plugin or portable), a gate check seems wrong, a persona fails twice, any non-Qwen model would be needed for persona text, or anything in this file conflicts with what you were told directly. Ask once, with your default plan attached.
