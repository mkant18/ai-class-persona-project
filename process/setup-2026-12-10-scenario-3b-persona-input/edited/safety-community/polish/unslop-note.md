# Polish note: safety-community, skill unslop

Source: edited/safety-community/memo-v2.md (not modified). Candidate: edited/safety-community/polish/unslop.md. Working copy: scratchpad work/safety-community-unslop/memo.md (same content as the candidate).

## (a) Word count (wc -w)

Before: 788. After: 788. Ceiling met (not above v2).

## (b) Patterns fixed

- Rule 13, em dash: none removed in scope. The em dashes that remain are in the H1 heading (out of scope and protected as a heading), in the preamble (out of scope), and inside quotation marks in part (7) (protected). One en dash in the line after the Citations table, "R5–R8", is outside parts (1) to (7) and Methods, so it was left alone.
- Rule 14, mid-sentence colons: "The loss lands first on the client's case, then on firms: those that..." rewritten to "The loss falls first on the client's case, then on firms. Those that can fund private inference keep AI on sensitive matters." Also "Our reading, not the holding: who can disclose..." to "On our reading, not the holding, who can disclose...", and "Privilege rules ...: not established." to "... are not established." "Opinion 512 (R3): lawyers" to "Opinion 512 (R3) says lawyers" (quote unchanged).
- Rule 32, figurative verb: "The loss lands first" to "The loss falls first".
- Rule 33, arrow-chain compression: the part (2) chain of seven arrows became sentences. Example: "The ruling lands → privileged work cannot travel through third-party APIs →" became "The ruling happens. Privileged work cannot travel through third-party APIs." "happens" follows the preamble's "Assume the privilege ruling happens". The parenthetical "(Every link: our inference; no source read tests it.)" became "Every link is our inference; no source read tests it."
- Rule 26/32 in part (2): "lands" (see above). No other rule 26 nouns found.
- Rule 28, dense sentence in part (7): "I add, as our inference conditional on the ruling: firm-controlled ... (no source read supports this), so for firms ... " split into "...that firm-controlled private infrastructure can in principle be auditable and revocable. No source read supports this. For firms that can fund it, the ruling may improve the control properties my card values."
- Filler and wording: "in part because" to "partly because" (Heppner paragraph). "It did not separate firms that self-host from firms that buy" to "It did not separate self-hosting firms from firms that buy."
- Rule 16-style label: "Wrong-me test: courts decline waiver, or vendors obtain protection by contract." to "We are wrong if courts decline waiver, or vendors obtain protection by contract." (keeps the heading's "what would show us wrong").
- Methods: "Card: a designed composite, not endorsed positions." kept as is. "R2–R8" to "R2 to R8" (range wording, card ids unchanged).

Deliberately kept despite the skill: "Pass 1:" and "pass 2:" colons (quote introduction, label-like), "Our inference:" (protected phrase, label-like sentence opener), and "R5–R8" en dash (outside scope).

Added words were offset by removing arrow tokens (wc counts "→" as a word), so the rewrite stayed within the v2 count.

## (c) Refused as protected or out of scope

- Heading H1 "Memo — Safety Community ... — further input, branch 3b": heading text, protected. Keeps its two em dashes.
- Preamble (lines 1 to 3, "Assume the privilege ruling happens ... not established ... our inference"): outside parts (1) to (7) and Methods. Left unchanged.
- Part (7) quoted text, including "Skipped: 3b (privilege ruling) — that is a market-segmentation and data-control question" and the "→" chain inside quotes: protected quote content, kept.
- Part (5) quote "may not abdicate their responsibilities" and the Heppner quote: protected quote content, kept.
- Citations table, all rows and link text: protected, unchanged.
- Line after Citations table ("R5–R8: background only ... E5 correction ...") : outside scope, unchanged.
- Methods protected items: receipt sha256, command line, resolver names, 140a4d6, post-hoc disclosure sentence, Claude-editor sentence: content unchanged.

Automated protected-element check (v2 vs candidate): quoted strings, numbers, URLs, card ids (R/C/E/L/X + digits), the phrases "not established", "our inference", "not read or checked", "sha256", and all headings are identical in both files.

## (d) Gate

Command: `python3 -m scripts.ars_portable check-memo --memo process/setup-2026-12-10-scenario-3b-persona-input/edited/safety-community/polish/unslop.md --receipt process/setup-2026-12-10-scenario-3b-persona-input/edited/safety-community/receipt-v1.json`
Exit code: 0. All five checks passed (receipt_intact, pinned_skill, resolver_calls, required_sections, citations_match_receipt). The same gate passes on memo-v2.md.
