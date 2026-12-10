# Polish note: builders, skill unslop

Editor: Claude Haiku 5.5 (brief C). Input: `edited/builders/memo-v2.md`, not modified. Working copy in scratch, final candidate `unslop.md` in this folder. No commit.

## (a) Word count (wc -w)

- Before (memo-v2.md): 795
- After (unslop.md): 795

## (b) Patterns fixed

1. Arrow chain (rule 33, over-compression). Part (2) had five "→" symbols inside one sentence, and wc counted them as words. Now separate sentences with the causal link stated in words.
   - Before: "The court holds third-party AI use waives protection → clients treat hosted systems as unusable ..."
   - After: "The court holds third-party AI use waives protection. Clients treat hosted systems as unusable ..."
2. Dense sentence (rule 28). Part (4) packed two lateral-hiring figures into one parenthesis with a semicolon.
   - Before: "... E5 (lateral hiring up about 16% at the 305 offices ...; largest gains, nearly 44%, at firms ...) show no AI cause ..."
   - After: "E4 (...) and E5 show no AI cause and no future hiring. Neither source discusses AI. E5 reports lateral hiring up about 16% at the 305 offices ... Gains were largest, nearly 44%, at firms ..."
3. Colon as label (rule 14). "E2:" became a sentence subject.
   - Before: "E2: tested models hallucinated ..."
   - After: "E2 reports that tested models hallucinated ..."
4. Colon before an explanation (rule 14). The Heppner citation ended in a colon before the holding description.
   - Before: "... (S.D.N.Y., 17 Feb 2026): a defendant's exchanges ..."
   - After: "... (S.D.N.Y., 17 Feb 2026). A defendant's exchanges ..."
5. Dense clause (rule 28). "binding force ... not established" was a comma-spliced clause.
   - Before: "It is ABA ethics guidance, binding force across jurisdictions not established, and does not discuss privilege waiver; ..."
   - After: "It is ABA ethics guidance. Binding force across jurisdictions is not established. It does not discuss privilege waiver; ..."
6. Minor tightening: "instead of rules" to ", not rules"; "carry waiver risk" to "carrying waiver risk"; "on the evidence sheet" to "on the sheet" (matches the wording used elsewhere in the memo); "The loss still lands with the firm or the client" to "on the firm or client"; "and, if none fund it" comma-clause kept in its original "New here:" form.

Patterns not fixed, by choice: "Privilege rulings on third-party AI: not established on the sheet" and "Arizona and Utah regulatory reforms: not established" keep their label colons, because each is a short label followed by the protected phrase. Part (3)'s "Neither axis captures this shock" and the quoted "shock" in part (7) are left as the persona's own term. The Methods paragraph is not edited.

## (c) Wanted to change but refused (protected)

- "not established" in parts (5) and (5)'s second clause: kept, including the verb form used for "Binding force ... is not established", since the protected phrase must keep its meaning.
- "our inference" in parts (3), (4) and (5): kept, since it is protected.
- "I am wrong if courts ..." in part (6): first person kept, since the persona voice and the claim are protected.
- Quoted text in parts (3), (5), (7) and the Heppner quotation: not touched.
- Citations table, URLs, the "—" in the heading and table cells, [builders-C105], Methods (receipt sha256, resolver names, post-hoc disclosure, Claude-editor sentence): not touched.

## (d) Quiron loop output

Not applicable (SKILL is unslop, not quiron).

## Gate

`python3 -m scripts.ars_portable check-memo --memo process/setup-2026-12-10-scenario-3b-persona-input/edited/builders/polish/unslop.md --receipt process/setup-2026-12-10-scenario-3b-persona-input/edited/builders/receipt-v1.json` gave exit 0 on the first run. All five checks passed: receipt_intact, pinned_skill (ARS commit 140a4d60ec04), resolver_calls (arxiv, crossref, openalex, semantic-scholar, need 2), required_sections, citations_match_receipt (5 links, no problems).
