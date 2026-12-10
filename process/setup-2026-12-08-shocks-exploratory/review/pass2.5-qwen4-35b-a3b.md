# Pass 2.5 Review — Exploratory Three-Shock Run (Route B / `ars_portable`)

- **Date:** 2026-12-10
- **Coordinator:** Gemini 4 Hydrogen (`antigravity/gemini-4-hydrogen`)
- **Reviewers:** 3 parallel `pi/openrouter/qwen/qwen4-35b-a3b` (`thinking: high`) sub-agents (Batch 1: `builders`, `displaced`, `disruptors`; Batch 2: `environmental-critics`, `geopolitical-hawks`, `humanists`; Batch 3: `power-critics`, `safety-community`, `truth-defenders`), read-only per `docs/sop-pass2-handoff.md` §5.
- **Method:** Full Pass 1 vs Pass 2 text diffs, `receipt.json` / `gate.json` cross-checks, exact `receipt_sha256` verification in `Methods`, and likelihood/ranking word scans. External source URLs were not re-fetched in this review pass beyond the Pass 2 `ars_portable verify` receipts (status: unverified for source-content claims beyond Pass 1.5 HTTP checks).

---

## Gate & Receipt Summary

All 9 Pass 2 memos passed `python3 -m scripts.ars_portable check-memo` (`passed: true`, all 5 checks `ok: true`):

| Persona | Run Dir | Receipt `sha256` | Resolvers Answered | Verified / Total Refs | Gate |
|---|---|---|---|---|---|
| `builders` | `pass2-portable/builders/` | `dc8cd711ebdab396df0799d97b100e5bbbf3c93566ffd5298948547165a06d31` | `arxiv`, `crossref`, `openalex` | 3 / 8 | `passed: true` |
| `displaced` | `pass2-portable/displaced/` | `e59fc4cf4eb08a376b2753a328bca34d26b8d45e5f842e22670b613a9a1324de` | `arxiv`, `crossref`, `openalex`, `semantic-scholar` | 3 / 8 | `passed: true` |
| `disruptors` | `pass2-portable/disruptors/` | `6203ca4273ee09eb65d967d20086a4b472b62d2d6473eeff1f2ffaed9116182d` | `arxiv`, `crossref`, `openalex`, `semantic-scholar` | 3 / 8 | `passed: true` |
| `environmental-critics` | `pass2-portable/environmental-critics/` | `9f24288fd5f973510d1ecc4fcd1f769b0b7eb801263f038877eb662a98191843` | `arxiv`, `crossref`, `openalex`, `semantic-scholar` | 3 / 8 | `passed: true` |
| `geopolitical-hawks` | `pass2-portable/geopolitical-hawks/` | `defb2f03200b98efbb4b2a4f34eeb9927d18aa45561a345caad96853bcc068d5` | `arxiv`, `crossref`, `openalex`, `semantic-scholar` | 3 / 8 | `passed: true` (attempt 2; attempt 1 kept as `memo.attempt1.md` / `gate.attempt1.json`) |
| `humanists` | `pass2-portable/humanists/` | `faf796c9fd146a288040f5bdf6e082d8db7dacd244b7f7ffb36e89e83c0b9c55` | `arxiv`, `crossref`, `openalex` | 3 / 8 | `passed: true` |
| `power-critics` | `pass2-portable/power-critics/` | `c7884fe90f210dc72d4187f489fa5c0e2a4ee8d3b7ccdd91a4f04011c6b87ca6` | `arxiv`, `crossref`, `openalex`, `semantic-scholar` | 3 / 6 | `passed: true` (1-char hash truncation in `Methods` fixed & re-gated) |
| `safety-community` | `pass2-portable/safety-community/` | `c15659b6e741c0928f8224618bad41afcf9068df3e11efff8f475fe0c07ad420` | `arxiv`, `crossref`, `openalex`, `semantic-scholar` | 4 / 4 | `passed: true` |
| `truth-defenders` | `pass2-portable-truth-defenders/truth-defenders/` | `0461842631eb2f306d8fcd31ae0aba399f89cafa5687b2e8df5f15b1811b4929` | `arxiv`, `crossref`, `openalex` | 3 / 6 | `passed: true` |

---

## Cross-Batch Checks (§5)

1. **Prompt & Pass 1.5 conformity:**
   - All 9 memos retain all 5 required parts, 2030 signposts with explicit falsifiers, a single stress question, and substantive per-branch objection/answer pairs.
   - No shock/world rankings or ungrounded likelihood estimates appear in any memo body (`humanists` mentions `"likely"` only inside `"What changed"` quoting the removed Pass 1 word).
   - All Pass 1.5 flags were addressed: `builders` (Shock 2 `2a` added, stray preamble trimmed, E6 `~3.2%` qualified), `displaced` (TechCrunch URL fixed byte-for-byte to `2025/06/17`), `disruptors` (stray preamble trimmed), `geopolitical-hawks` (causal bridge to `2b` rubber-stamping step added), `humanists` (`"likely"` removed in `2a`), `power-critics` (E1 kept `unverified` and not relied on as verified; part-(1) world lines expanded), `truth-defenders` (card-recitation header softened; E7/E8 verified via HTTP 200 in receipt, E3 kept `unverified`).
2. **Unsupported additions:** None added beyond the frozen packet and `receipt.json` across any of the 9 memos.

---

## Per-Persona Verdicts & Flagged Notes

| Persona | Verdict | Key Findings / Minor Notes (No Analytical Edits Needed) |
|---|---|---|
| `builders` | **Usable as is** | All 3 Pass 1.5 flags addressed; minor unlisted conservative cuts (Pass 1 E4/E5 stat refs and Position priority clause). |
| `displaced` | **Usable as is** | TechCrunch `2025/06/17` fix byte-confirmed; frozen receipt's E8 `title` field contains a cosmetic self-contradictory note (`2025-06-17 -> 2025-06-17`) while its `url` field is correct (`2025/06/17`). |
| `disruptors` | **Usable as is** | All flags addressed; minor cosmetic `Methods` phrasing conflating `resolvers_answered` with Semantic Scholar 429s on other refs. |
| `environmental-critics` | **Usable after flagged edits** | Non-substantive `Methods`/`What changed` wording notes only: (1) `Methods` states Semantic Scholar returned 429 "for every reference", whereas E6 answered (`match: null`); (2) two conservative Pass 1 figure cuts (`3.2%`, `eight in 2025 vs nine in 2024`) are not listed under `"What changed"`. |
| `geopolitical-hawks` | **Usable as is** | `2b` causal bridge added; attempt-1 gate failure (`2025-06-17` vs `2025/06/17`) preserved in `memo.attempt1.md`/`gate.attempt1.json` and fixed within the 1-rerun limit. |
| `humanists` | **Usable after flagged edits** | Non-substantive `"What changed"` wording note only: bullet claims two `'map error'` sentences (`1b, 1c`) were reworded, whereas only `1b` changed. |
| `power-critics` | **Usable as is** | Pass 1.5 flags addressed; `"What changed"` item 4 inaccurately says OpenAlex id was "not in the receipt" (E2 `W4400047099` is present; arXiv id is absent). |
| `safety-community` | **Usable after flagged edits** | Non-substantive `"What changed"` wording note only: item 3 claims Pass 1 cited the JLA DOI in body text without a mark, whereas Pass 1 had it only in Citations. Also note R4 (LawSites) verifies link/title only and E3 `unverified` is a conservative packet mark (absent from `receipt.json`). |
| `truth-defenders` | **Usable as is** | All 9 `"What changed"` items verified; non-blocking recommendation to restore an explicit `"designed, not endorsed"` line near the header (currently only in `Methods`). |

**Overall Verdict:** All 9 Pass 2 memos passed `check-memo` and are **usable without rerunning**. Three personas (`environmental-critics`, `humanists`, `safety-community`) have minor wording discrepancies confined strictly to `"What changed"` / `"Methods"` metadata (zero analytical or citation-gate issues).
