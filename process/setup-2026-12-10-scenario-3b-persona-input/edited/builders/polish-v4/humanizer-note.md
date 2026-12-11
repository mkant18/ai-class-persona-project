# Polish note — builders / humanizer (v4)

## (a) Word count (`wc -w`)

- Before (memo-v4-base.md): 1479
- After (humanizer.md): 1474

Record only; no length target applies.

## (b) Changes

1. Part (1): "the parties to the legal work — the firm, its cover, or the client" -> "the parties to the legal work, the firm, its cover, or the client" — em dash overuse (pattern 14): appositive dash replaced with a comma.
2. Part (2): "depend on shared infrastructure — bar-funded, university-hosted, or public-interest private inference" -> "depend on shared infrastructure: bar-funded, university-hosted, or public-interest private inference" — em dash overuse (pattern 14): list-introducing dash replaced with a colon.
3. Part (4): "older tooling or none — concentrating the skill they need to stand professionally in firms with capital" -> "older tooling or none, which concentrates the skill they need to stand professionally in firms with capital" — superficial -ing analysis (pattern 3) plus em dash (pattern 14): clipped participle turned into a real clause; claim unchanged.
4. Part (5): "it was read directly from a scanned copy with no text layer (the text was read by OCR checked against the page images)" -> "the editor read it directly from a scanned copy with no text layer (OCR text checked against the page images)" — passive voice (pattern 13): actor named as the editor, matching the preceding sentence.

## (c) Changes wanted but refused because protected

- The em dash in the title heading ("Builders perspective — branch 3b further input"): headings are protected.
- The em dash in each Citations row ("E1 — ABA Formal Opinion 512, ..."): Citations rows are protected.
- "third-party", "per-firm deployments" etc.: hyphenation kept; these are technical compounds and part of the claim wording, not uniform stock hyphenation.
- The "First / Second / Third" enumeration in part (7): a rule of three, but it enumerates three real refinements, so forcing it flat would drop content.

No other patterns found in parts (1)-(7) on a second pass: no AI vocabulary words, no hedging stacks, no curly quotes, no filler phrases, no boldface lists, no vague attributions.

## (d) Gate

`python3 -m scripts.ars_portable check-memo --memo .../builders/polish-v4/humanizer.md --receipt .../builders/receipt-v4.json` -> passed: true (all 5 checks ok).

exit 0

No change was undone; nothing broke the gate.
