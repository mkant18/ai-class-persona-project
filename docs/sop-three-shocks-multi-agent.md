# SOP: three-shock persona work, for any model or agent

Status: v1, 9 Dec 2026. Applies to every person, model and agent that contributes to, reviews or edits the three-shock persona step of the paper (outline v3, `writing/plan/outline-three-shocks-2026-12-08-v3.md`). It sits above `docs/stress-test-ars-shocks.md` (how the runner works) and `docs/stress-test-local-llm.md` (the local backend). If this file and a script disagree, stop and flag it; do not pick one silently.

## 1. Rules that never bend

1. **The research skill is mandatory for every agent, every model.** All persona writing, and any new claim that needs an outside source, goes through the pinned academic-research-skills (ARS) deep-research skill, quick mode (github.com/imbad0202/academic-research-skills, commit `140a4d60ec045f841b12718bf68f77cb14a1a4bc`). Two routes count, and nothing else does (looser rule, Michael, 9 Dec 2026):
   - **Plugin route** (Claude Code, any backing model): load the pinned checkout with `--plugin-dir` and invoke the skill. Methods says "invoked the ARS deep-research skill".
   - **Portable route** (any model or provider: Codex, GPT, Gemini, Hermes, a local model, a person): `scripts/ars_portable.py`. Give the model the hashed protocol bundle (`protocol`), run every citation through the pinned skill's own resolver clients (`verify`), and pass the memo through the portable gate (`check-memo`). Methods says "followed the ARS deep-research protocol via ars_portable" and gives the receipt hash. See `docs/ars-portable.md`.
   A source may be called verified only if a plugin-route log or a portable receipt says so. A protocol pasted into a prompt with no `verify` receipt, a different commit, an edited checkout, or a re-implementation of the resolvers does not count. If neither route works, stop and report.
2. **Persona runs use the local Qwen model only** (`qwen4-35b-a3b-abliterated:iq4_xs` on the PC's Ollama). No persona memo may come from another model. Other models may review, edit or write the plumbing, never the persona text.
3. **No voting, no tally, no ranking, no likelihood estimates, no "closest to my card".** Personas argue conditionally ("assume the shock happens") and do not say whether it will.
4. **The gate is not loosened by an agent.** Only Michael can change a gate check, and every change is written up in the run's README (the "Gate change" notes) with the reason and what stayed the same.
5. **Nothing is overwritten or deleted.** Kept memos, failed attempts, logs and receipts all stay. A new attempt is a new file with the attempt number.
6. **Running on the PC needs Michael's explicit go-ahead for each task.** An old note does not carry over.
7. **Drafts only.** No agent sends email or messages for Michael. Finance accounts are read-only. No client material is ever put in a prompt.

## 2. Roles

- **Runner** (an agent on the PC, or Michael): starts Ollama, runs `scripts/chamber_shocks`, pushes checkpoints. Edits no script, test or gate file during a run.
- **Maintainer** (any coding agent): changes `scripts/` and `tests/`. Every change has tests, the full shock tests pass, and the change goes to a branch and a PR. Michael merges.
- **Reviewer** (any model): reads kept memos and the receipts, and writes a review note. Reviews check sources, not style. May not edit a persona memo.
- **Editor** (Michael, or an agent he names): edits over the top of a copy with flagged edits (section 5). Judges which argument is most compelling.
- **Writer** (any agent): drafts paper text from kept memos. Every outside claim in the draft must come from a kept memo row marked verified, or go through the skill again (rule 1).

## 3. Pipeline

1. **Check the install.** `python -m scripts.chamber_shocks check-install` (pin, clean tree, `claude` on PATH). Ollama up with a context window of at least 64k.
2. **Pass 1.** `python -m scripts.chamber_shocks run --packet process/setup-2026-12-08-shocks-exploratory/packet.json --output process/setup-2026-12-08-shocks-exploratory/pass1 --checkpoint-push <branch> --timeout 5400`, plus `--stop-on-fail` when nobody is watching and Michael wants a halt, and `--resume` to rerun only personas with no kept memo. Run it detached so it survives a dropped session.
3. **Gate.** The runner reads each session log. A memo is kept only if the skill ran first, at least two different bibliographic databases answered with their own result, the session finished, Citations and Methods sections exist, and every link is marked `verified` or `unverified`. Details in `docs/stress-test-ars-shocks.md`.
4. **Pass 2 (self-revision, no voting).** Each persona revises its own kept pass-1 memo once, same gate. `--pass 2 --pass1 <pass1 folder>`. Start it only when Michael says so.
5. **Review.** A reviewer opens each kept memo and works the checklist in section 4. Output: one review note per memo or one per run, in `process/<run>/review/`.
6. **Edit and choose.** Michael edits a copy (section 5) and picks the most compelling argument per shock.
7. **Write.** Writers draft from the edited copies. The paper's disclosure credits the skill's author (CC BY-NC 4.0), names the model, and lists failed attempts in the appendix.

## 4. Review checklist (every reviewer, every memo)

- Open every link. Compare the claim to the source's own words, and quote the exact text in the review note instead of a page number.
- Check every percentage and number against its source. A figure with no source is "not established" or is cut.
- Look at each flagged word in the receipt (likelihood, probability, ranking, "likely", "closest to my card"). Is the memo refusing to estimate (allowed) or estimating (not allowed)?
- Check the memo against the prompt: two branches per shock, the skipped branch named, five parts per branch, one signpost with a falsifier, the stress question once.
- Check sources through rule 1 (plugin or portable route) and keep the log or `verify` receipt next to the review note. A reviewer on any model may use the portable route.
- Mark anything unchecked as "unverified". Do not fill gaps from memory.
- Never change a memo to make it pass. A bad memo is rerun, not repaired.

## 5. Files, names and flagged edits

- Runs live in `process/setup-<date>-<name>/`. Within a run: `pass1/round1/<persona>.md` (kept memos), `pass1/logs/`, `pass1/failures/`, `pass1/receipts/`, and `pass2/` the same way.
- Edited copies go in `process/<run>/edited/<persona>-<shock>-v<N>.md` and never replace the original.
- Flagged edits: every change is wrapped so a reader can see it, `[[edit: <who or which model>, <date>, <reason>]] new text [[/edit]]`, with the removed text kept in a comment line above it. Unflagged edits are treated as errors and reverted.
- Writing under `writing/` follows the repo convention: versioned dated filenames plus a `SUMMARY.md` entry.

## 6. Hand-offs between agents and models

- Work only on your own branch (`claude/<topic>`), push often. The one shared exception is the run's checkpoint branch (`claude/project-thread-6xe0vv` for the Dec 2026 run): the runner pushes memos, logs and receipts there, so fetch and merge before you push to it, never force-push, never rewrite history, merge by PR only.
- Start each session by reading this file, the run's README, and `git log` for the last checkpoint. End by adding one line to the run's README log: who, what, which files, what is unfinished.
- A second agent that finds a problem writes it into a review note and tells Michael. It does not silently fix another agent's memo or loosen a check.
- If two agents touch the same file, the later one fetches, merges and re-runs the tests before pushing.

## 7. When something fails

- **Gate failure:** read `failures/<persona>-attempt-N.json`. The failed check names say where. Common causes seen so far: the 60 tool call limit used up on citation hunting before the memo was written; the 1 hour or 90 minute cap; the gate missing a lookup shape. A detector gap is fixed only with Michael's approval, with tests built from the real output, and the change is logged.
- **The plugin will not load on the model:** use the portable route (rule 1, `docs/ars-portable.md`). If that fails too, stop and report; do not work around it.
- **The PC goes offline:** the run may die partway. Everything already pushed is safe; restart with `--resume`.
- **Unsure:** mark "unverified" and ask Michael once, with a default plan attached.

## 8. Operator notes for the PC (as of 9 Dec 2026, check before relying on them)

- Ollama runs inside WSL. Start it with `wsl -d Ubuntu -- sudo systemctl start ollama`. The old Windows port forward on 11434 is gone, so the runner passes the WSL address as `--endpoint http://<wsl-ip>:11434/v1` (it was 172.17.197.146 and can change after a restart; get it with `wsl -d Ubuntu hostname -I`). Never expose Ollama beyond Tailscale: WSL's own Tailscale node is the only outside route, and the LAN address must keep refusing.
- The PC restarts at 5 AM Eastern and does not auto-login, so a run that was not started detached dies with the restart. Start runs detached, and after any restart check the worktree and `git status` before assuming anything survived. Work done in a dead attempt leaves no log, so rerun it with `--resume`.
- The plugin's resolver clients have no command line. Personas call them from a short script they write, and the gate reads lines like `crossref -> {...}` from the output. A line ending in `None`, an error or `matched: false` never counts. Semantic Scholar HTTP 429 means "unavailable", not "no match"; the gate needs two other databases to answer.
- `--max-turns` (60) is frozen into the run's manifest, so `--resume` cannot change it. Changing it means a new run folder, and that is Michael's call.
- Non-Claude agents use the portable route (rule 1, `docs/ars-portable.md`) and say so in their record as "followed the ARS deep-research protocol via ars_portable" with the receipt hash, never "invoked the skill". With a passing `check-memo` they may do new citation work; they never produce persona text (rule 2).

## 9. Review record template

Save as `process/<run>/review/<persona>-<reviewer>.md`.

- Memo reviewed (path and commit), reviewer (model and version), date.
- Links opened: count, count dead, count where the claim does not match the source. For each mismatch, quote the exact source text beside the memo's claim.
- Numbers checked: each percentage or figure, its source, matches or not.
- Flagged words from the receipt and a ruling on each: refuses to estimate, or estimates.
- Prompt conformity: two branches per shock, skipped branch named, five parts, signpost with falsifier, stress question once.
- Verdict: usable as is, usable after flagged edits (list them), or rerun.
- Anything not checked, marked "unverified".
