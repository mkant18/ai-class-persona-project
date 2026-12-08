# Exploratory persona stress test, pre-freeze (8 Dec 2026)

**Status: EXPLORATORY. Not the paper's evidence run.** The v2.2 plan says Michael writes and freezes the world descriptions, evidence sheet and quote rule before any persona sees them. That has not happened yet. This packet was drafted by Claude from `writing/plan/what-to-submit-2026-12-08-v2.2.md` (world sketches, axes, duty statement) and sources already in the repo (`sources/legal-evidence-v0.1.md`, the hiring-cycle `sources.json`, the Crosby source check). Michael asked on 8 Dec to see what each persona says on the outline's questions. Do not quote these memos in the paper; rerun on the frozen packet for that.

- Packet: `packet.json` (three worlds about 150 to 170 words each, shorter than the planned 250; six-item evidence sheet; no inertia source).
- Tool: `python -m scripts.chamber_stress run --packet process/setup-2026-12-08-stress-exploratory/packet.json --output process/setup-2026-12-08-stress-exploratory/run-001` (PR 5).
- Model: local Ollama `qwen4-35b-a3b-abliterated:iq4_xs` on Michael's PC, `reasoning_effort` none; exact route and hashes in `run-001/manifest.json`.
- Protocol: v2.2 outline, one blind round, rotated world order, identical prompt, no voting, ranking or tally.
- Human verification: none. Every factual claim in the memos is unchecked.
