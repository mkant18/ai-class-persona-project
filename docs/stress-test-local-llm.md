# Non-voting stress test on a local model

This runs the persona step of paper plan v2.2 (`writing/plan/persona-outline-2026-12-08-v2.2.md`): one blind round, nine fresh single-message calls, rotated world order, the identical v2.2 prompt, and no ballots, tally, ranking, Round 2 or automatic retry. It is NON-SECURE research, like the live desk. It does not use or change the voting Chamber, its qualification receipts or the pinned `gpt-6-sol` route.

## Backends

- `local` (the default): any OpenAI-compatible server (Ollama, LM Studio, Lemonade, llama.cpp `llama-server`, vLLM). Give the base URL ending in `/v1` and the exact model name. Calls bypass any proxy and send no tools.
- `codex`: the native Codex route, pinned to `gpt-6-sol` (needs the usual Codex sign-in).
- `fake`: offline test double; writes placeholder memos only.

Switching backend never changes the cards, packet or prompt. The manifest records the route, settings and every hash, so section 2 and the appendix can state "same model and settings for all nine".

## Set your local model once

Put the address and exact model name in the gitignored `.chamber-runtime/local.json` (see `templates/chamber-local.example.json`):

```json
"local_llm_endpoint": "http://127.0.0.1:11434/v1",
"local_llm_model": "EXACT-MODEL-NAME",
"local_llm_reasoning_effort": "none"
```

Michael's setup (8 Dec 2026): Ollama 0.40.21 in WSL Ubuntu on the Windows PC, reachable only at `http://127.0.0.1:11434/v1` from that PC (LAN and Tailscale addresses refuse port 11434), model `qwen4-35b-a3b-abliterated:iq4_xs`, `num_ctx` 512,000, no auth. If it is down: `wsl -d Ubuntu -- sudo systemctl start ollama`. So the stress test must run on the PC itself.

`reasoning_effort` (`none`, `low`, `medium`, `high`) is passed through for thinking models; `none` matches the tested call. Any thinking text the server returns is saved to `reasoning/`, never in the memo. Whatever you choose, keep it the same for all nine and record it; the manifest does.

`CHAMBER_LOCAL_ENDPOINT` and `CHAMBER_LOCAL_MODEL` override the file, and `--endpoint`/`--model` override both. With none set, the built-in default is Michael's PC model below with `reasoning_effort` `none`. If that server or model is missing, the run stops with a clear error; it never falls back to gpt-6-sol. Use `--backend codex` to choose gpt-6-sol on purpose.

## Steps

```bash
python -m scripts.chamber_stress init-packet writing/stress-test/packet-v1.json   # then replace every TODO
python -m scripts.chamber_stress models                                           # exact model names
python -m scripts.chamber_stress run --packet writing/stress-test/packet-v1.json \
    --output writing/stress-test/round1-run-001 --temperature 0.7 --seed 1
```

Add `--prompts-only` first to freeze and read the nine prompts without calling a model; then run the same command with `--resume` instead. Each memo is saved untouched to `round1/<persona>.md`, with its exact prompt in `prompts/` and a receipt in `receipts/`. A failed persona is recorded in `failures/` and stops the run; start a new output directory rather than retrying silently. `--resume` refuses if the packet, cards, route or prompt changed.

## Checks the receipts carry

- `review_flags` lists missing headings and likelihood, percentage, vote/rank and comparison words, for your reading only. Nothing is rejected or edited.
- A `warning` appears when the server reports far fewer prompt tokens than the prompt's size suggests. Ollama cuts long prompts to its context window without an error; set `OLLAMA_CONTEXT_LENGTH=16384` (or more) before `ollama serve`, or the equivalent context setting in LM Studio or Lemonade.
- Local reasoning models that emit `<think>` text have it saved separately in `reasoning/`, not in the memo.
- A completion that stops at the token limit is refused rather than kept truncated; raise `--output-tokens`.
