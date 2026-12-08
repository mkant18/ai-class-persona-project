# Exploratory three-shock persona run, pre-freeze (8 Dec 2026)

**Status: EXPLORATORY. Not the paper's evidence run.** Michael asked on 8 Dec (5:36 PM ET) to run the v3 three-shock outline through all nine personas on his local model, then a second pass, with the academic-research-skills `deep-research` skill mandatory, and periodic GitHub checkpoints. He has not yet written or frozen the shocks packet, so Claude assembled `packet.json` from `writing/plan/outline-three-shocks-2026-12-08-v3.md` (shock branches and sub-questions verbatim), the run-001 world map, and the run-001 evidence sheet plus the two links the outline names (Thoughtworks on Jev, TechCrunch on Crosby), neither read for this sheet.

- Tool: `scripts/chamber_shocks.py` (PR 6 plus the pass-2 and checkpoint additions in this branch).
- Pass 1: `run --packet process/setup-2026-12-08-shocks-exploratory/packet.json --output process/setup-2026-12-08-shocks-exploratory/pass1 --checkpoint-push <branch> --stop-on-fail`, Builders first as the gate test.
- Pass 2 is a **self-revision, not a Round 2**: each persona, in a fresh session, sees only its own pass-1 memo, reruns the skill to check its own citations and claims, and returns a corrected memo with "What changed". No persona sees another's output; nothing is ranked or compared.
- Gate: a memo is kept only if the session log shows the skill invoked before any argument and at least two bibliographic resolvers answering. If the skill fails on Qwen, the run stops and is reported; the gate is not loosened.
- Model: local Ollama `qwen4-35b-a3b-abliterated:iq4_xs` on Michael's PC; exact settings in each `manifest.json`.
- Human verification: none. Every claim and citation in the memos is unchecked.
