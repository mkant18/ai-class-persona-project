# Polish note: disruptors, skill humanizer

Source: edited/disruptors/memo-v2.md (read only, not modified). Work copy: scratchpad work/disruptors-humanizer/memo.md. Skill: humanizer v2.5.1 (synced copy, read in full).

## (a) Word count

- Before (memo-v2.md, wc -w): 798
- After (humanizer.md, wc -w): 798

## (b) Patterns fixed

1. Arrow-chain wording (the brief's named pattern), in part (2), Causal chain. Before: "Ruling → firms buy private stacks or drop AI for sensitive work → stack cost becomes a new entry barrier (...), handing another firm the chokepoint (our inference) → small firms rent capacity from the same few hosts, or go without → hosts set price and terms for competent AI-assisted practice." After: "Under the assumed ruling, firms buy private stacks or drop AI for sensitive work. Stack cost becomes a new entry barrier (...), handing another firm the chokepoint (our inference). Small firms rent capacity from the same few hosts or go without, and hosts set price and terms for competent AI-assisted practice."
   - The assumed-ruling framing is kept (as "Under the assumed ruling" rather than "Ruling"). The chain's claims, card id C103, the designed-commitment label and both "our inference" tags are unchanged.
2. Checked and left alone: humanizer patterns 1 to 29 were scanned against the prose. No AI vocabulary words, promotional language, chatbot artifacts, hedging stacks, filler phrases, or em dashes in prose (the only em dash is in the H1 title, and headings are protected). The memo is already plain, so no other edits were made.

Pattern count fixed: 1 (one paragraph, four arrows).

Not done on purpose: humanizer's "soul" step (adding first-person opinions and reactions). It would add stance and voice the persona has not adopted, which the brief forbids.

## (c) Refused as protected

- None of the protected items were edited. Citations table, links, marks, the "—" cells, all quoted text ("could violate the duty...", "verified", "not merely because..."), "not established", "our inference", "designed commitment", the receipt sha256, command line, resolver names, checked_at, the disclosure sentence and the assumption sentence are byte-identical to v2 except where noted under (b).
- Observation for Michael, not changed (protected Claude-editor sentence): the Methods line reads "Audited by a Claude Sonnet editor, 10 Dec 2026, on Michael's instruction." This polish pass was run by a Haiku agent. Whether that sentence should name this editor is for Michael to decide.

## (d) Gate

Command: `python3 -m scripts.ars_portable check-memo --memo <edited/disruptors/polish/humanizer.md> --receipt <edited/disruptors/receipt-v1.json>`

Result: exit 0. All five checks passed: receipt_intact, pinned_skill (ARS commit 140a4d60ec04), resolver_calls (4 answered, need 2), required_sections (Citations and Methods present), citations_match_receipt (6 links, no problems).

Quiron-only aimeter/audit output: not applicable.
