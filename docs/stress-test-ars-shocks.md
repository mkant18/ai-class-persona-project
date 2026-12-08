# Three-shock persona run with the mandatory research skill

This is the persona step of outline v3 (`writing/plan/outline-three-shocks-2026-12-08-v3.md`). It sits beside `docs/stress-test-local-llm.md` and replaces nothing: the single-message world-reaction run in `scripts/chamber_stress.py` is unchanged. NON-SECURE research. It does not use or change the voting Chamber or the pinned `gpt-6-sol` route.

## What differs from the single-message run

- Each persona is a fresh **Claude Code session** (`claude -p`, streamed JSON log) pointed at the local Ollama server through its Anthropic-compatible API, not one chat-completions call.
- The pinned **academic-research-skills** plugin ([repo](https://github.com/imbad0202/academic-research-skills), commit `140a4d60ec045f841b12718bf68f77cb14a1a4bc`, plugin 3.24.5, CC BY-NC 4.0, credit the author in the paper's disclosure) is loaded with `--plugin-dir`. The run refuses any other commit or a checkout with local edits.
- The prompt asks for three argued pieces (one per shock, two branches each, conditional wording, no likelihood) plus Citations and Methods.
- A **gate** reads each session log. It keeps a memo only if: the `deep-research` skill was invoked and answered without error, no more than about 150 words of argument came before it, at least two different bibliographic resolvers (Semantic Scholar, OpenAlex, Crossref, arXiv) answered a call without error, the session finished, the memo has Citations and Methods sections, and every link has `verified` or `unverified` on its row. The gate shows the skill ran. It does not show the content is right; check every kept quote and citation yourself.
- A failed gate keeps no memo. The log, the failed checks and the attempt number go to `logs/` and `failures/`, and nothing is deleted. Nothing retries automatically; `--resume` reruns only personas with no kept memo, as a new attempt. Failed attempts belong in the appendix.
- Blindness: each session runs in a fresh folder in the system temp directory, outside the repository and the run's output folder, with its own Claude Code config folder, and with CLAUDE.md and auto memory switched off (`CLAUDE_CODE_DISABLE_CLAUDE_MDS`, `CLAUDE_CODE_DISABLE_AUTO_MEMORY`). The receipt records the folder.
- A resolver call counts only if it returned some output. The pinned plugin's resolver clients (`scripts/crossref_client.py` and the rest) are Python modules with no command line entry point, so running one as a script prints nothing and does not count; the session has to import and call it, or query the API directly with `curl` or WebFetch.
- Likelihood words, percentages, ranking words and "closest to my card" are flagged in each receipt for your reading. They reject nothing.

## Setup on the PC (needs Michael's explicit go-ahead each task)

1. Ollama up (`wsl -d Ubuntu -- sudo systemctl start ollama`), model `qwen4-35b-a3b-abliterated:iq4_xs`, endpoint `http://127.0.0.1:11434/v1`. Run everything on the PC; the server answers only on its localhost. Set Ollama's context window to at least 64k tokens (for example `OLLAMA_CONTEXT_LENGTH=65536` in the service environment). Ollama's Claude Code guide asks for 64k or more; a smaller window silently truncates Claude Code's system prompt and the skill text.
2. Claude Code installed on the PC. The script finds `claude` on PATH (including `claude.cmd` from an npm install on Windows) or takes `--claude-bin`. On Windows Claude Code needs Git Bash; `CLAUDE_CODE_GIT_BASH_PATH` is passed through if set.
3. `git clone https://github.com/imbad0202/academic-research-skills ~/.ars/academic-research-skills`, then `git checkout 140a4d60ec045f841b12718bf68f77cb14a1a4bc` (on Windows use the matching user folder, or set `ARS_DIR` or pass `--ars-dir`).
4. `python -m scripts.chamber_shocks check-install` confirms the pin, a clean tree and the `claude` command.
5. Outbound internet must reach the four resolvers. Only reference titles, DOIs and author names leave the machine, not client material.

## Test run (one persona, one shock)

```bash
python -m scripts.chamber_shocks run --packet process/setup-2026-12-08-shocks-ars-exploratory/packet.json \
    --output .chamber-runtime/shocks-test-001 --only builders --shocks 1
```

Read `logs/builders-attempt-1.jsonl` and the receipt. If the gate failed, the failed check names say where. Then run all nine on all shocks with a new output directory (drop `--only` and `--shocks`).

## Not yet verified (no Qwen run has happened)

- Whether Claude Code's Skill tool and plugin subagents work when the model behind it is Qwen, and whether this quantised model calls tools reliably.
- The environment variables that redirect Claude Code's background and subagent models are all set to the local model. Claude Code's current docs name `ANTHROPIC_DEFAULT_HAIKU_MODEL` for background work and mark `ANTHROPIC_SMALL_FAST_MODEL` deprecated; both are set, plus `CLAUDE_CODE_SUBAGENT_MODEL`. Whether the installed version on the PC honours them is unverified.
- Allowed Bash commands must start with `python3`, `python`, `py` or `curl`. A command such as `cd plugin && python3 ...` is denied and its resolver call does not count. Whether Qwen writes commands in that shape is unverified.
- `Task` and `Agent` are allowed so the plugin's subagents can run; whether they work on Qwen, and whether their tool calls appear in the log in the same shape, is unverified.
- The gate reads Claude Code's documented stream-json shapes (`tool_use` with name, id and input; `tool_result` with `tool_use_id` and `is_error`). Tests use synthetic logs of that shape, not a live log. If the first real log differs, the gate fails closed.
- If the skill cannot load on Qwen, do not paste the protocol into the prompt silently. The paper would then have to say the persona followed the protocol, not that it used the skill. That is Michael's call.
