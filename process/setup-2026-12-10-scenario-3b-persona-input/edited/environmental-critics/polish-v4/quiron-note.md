# Polish note — environmental-critics, skill quiron, v4

## (a) Word counts (wc -w, record only)

- before (`memo-v4-base.md`): 1772
- after (`polish-v4/quiron.md`): 1767

## (b) Changes made

1. Pattern 8 (em-dash replacement, part 1):
   "the physical burdens of new private inference — water, energy, land, grid load — land on host communities" -> "the physical burdens of new private inference (water, energy, land, grid load) land on host communities"
2. Lexicon / plain-word choice (B1, part 5; paraphrase of E1, not inside quotation marks):
   "configured to preserve confidentiality and security" -> "configured to protect confidentiality and security"
3. Pattern 8 (em-dash replacement, part 6):
   "local-model handling of privileged work — above all, prices showing protected use splitting into tiers." -> "local-model handling of privileged work, above all prices showing protected use splitting into tiers."
4. Pattern 8 (em-dash replacement, part 6):
   "keep protection without rerouting — no new footprint, no tier split — and our material objection has no trigger." -> "keep protection without rerouting (no new footprint, no tier split), and our material objection has no trigger."

Rulings on the remaining audit READ items (skill convergence steps, applied by judgment since the bands are tuned for blog prose):

- A6a triads: each is a real list of three (E1's three duties; land/grid load/who bears them; the three verified resolver-answered items in Methods) — meaning has three, keep. The Methods ones are protected regardless.
- A25 structural uniformity: sections open differently and run different lengths; a memo of this density is uniform by design. Ruled: no change.
- A30 showing-then-explaining: no instance found in the prose; the flagged detail is source paraphrase, kept.
- A31 generic-where-specific: the memo is already specific (named sources, page locators, figures); no specifics were dropped that I could restore without adding facts.
- V1 voice: "we"/"my" usage kept exactly as in the base memo; no voice additions.
- V2 no fact added or lost: verified by diff — only the four wording changes above; every number, date, case name, card id, quote, URL and protected phrase byte-identical.

## (c) Changes wanted but refused because protected

- A1b ", not Y" tails: "designed commitments, not real-person endorsement" (protected "designed commitment" phrase) and "Our inference, not a sourced finding" (protected "our inference" phrase and its claim) — left untouched. "depends on vendor tooling and procurement, not doctrine" — a real contrast carrying sourcing meaning; kept.
- A9 stacked qualifier "might arguably": inside the quoted Heppner language ("might arguably be said to have functioned...") — protected quotation.
- A8 remaining em/en dashes: the heading dash (headings protected), the dash pair in the "We assume the ruling happens — ... —" sentence ("assume" framing of the ruling, protected), and "sited by cost — power, water, permitting — not consent" inside the part (2) arrow chain (arrows and step order protected; the dash carries the step's parenthetical). Citations-row and Methods dashes are protected sections.
- A2b fragment rows near "503 (JSR), ECF No.": the fragments are the Citations table rows — protected.
- B1 "preserving" in "confidentiality-preserving shared arrangements" (part 6): the term is fixed by the quoted supplement language in part 7 ("confidentiality-preserving shared deployments"); changing it would break the memo's quoted vocabulary. Kept.
- C1 rates on the AI side (long words, nominalizations, plain words): these are inherent to a dense legal memo with figures and locators; the skill's bands are tuned for blog prose and the brief says to apply its patterns by judgment. Rewriting vocabulary to move these rates would change wording beyond polish and risk protected content. Not acted on.
- T1 tells-together FAIL: composed entirely of the protected items above (A1b protected phrases, A2b Citations row, A8 protected dashes, A9 quoted qualifier, B1 quoted-term compound); no unprotected member remains to fix.

## (d) Gate exit code

`python3 -m scripts.ars_portable check-memo --memo .../environmental-critics/polish-v4/quiron.md --receipt .../environmental-critics/receipt-v4.json` -> exit 0 (passed: true; all five checks ok).
