# Fidelity note: safety-community, memo-v2 to memo-v3 (Brief D, merge)

Editor: Claude Opus, editor-in-chief for this memo under Brief D, on Michael's instruction, 10 Dec 2026. Not the persona. Inputs read: memo-v1.md, memo-v2.md, the three polish candidates and the quiron note, trim-note.md, the original `safety-community/memo.md` (for fidelity only; not modified). No other persona's folder was read. Not committed.

Words (`wc -w`, whole file): v2 788, v3 799. Gate: `gate-v3.txt` passed, exit 0.

## (a) Per-candidate decisions

### quiron (2 changes)
1. Part (5) "inspect; the opinion does not say" to "inspect. The opinion does not say": **accepted**. Plain semicolon join; same claim, "our inference" label still governs the sentence before it and the disclaimer follows directly.
2. Part (7) "conditional on the ruling: firm-controlled ... (no source read supports this), so for firms that can fund it the ruling may improve ..." to "conditional on the ruling, that ... (no source read supports this). For firms that can fund it, the ruling may improve ...": **rejected**. Splitting at "so" detaches the "may improve" conclusion from the "as our inference conditional on the ruling" frame and drops the "so" that marks it as following from the premise. The colon-label form matches the memo's other labels.

Accepted from quiron: 1.

### humanizer (1 change, the part (2) chain)
1. Arrows replaced by a mix of ", so", ", and" and full stops; "are harder" changed to "become harder": **rejected**. The persona was asked for a causal chain (Brief D step 2). Full stops break the step-to-step order; ", and" loses the dependency; ", so" in some links but not others makes some steps look more causal than others; "become" adds a change-over-time claim. Arrows kept.

Accepted from humanizer: 0.

### unslop (14 changes)
1. Part (1) "Lawyers still do" to "Lawyers do": **rejected**. "still" carries meaning (the human role persists after the shock; the original memo says "still").
2. Part (1) "lands" to "falls": **rejected**. Synonym swap, no tell.
3. Part (1) colon/semicolon to full stops: **rejected**. The colon introduces the two-group split the sentence makes; no tell.
4. Part (2) arrows to sentences: **rejected** (same reason as humanizer).
5. Part (2) "(Every link: our inference; ...)" to a sentence: **rejected**. Keeps the label attached to the chain as a bracketed tag.
6. Part (5) "Opinion 512 (R3): lawyers" to "(R3) says lawyers": **rejected**. Not a tell; label form is consistent across the memo.
7. Part (5) "exists: United States v. Heppner (R4), a criminal defendant's own use" to "exists in ... (R4), concerning a criminal defendant's own use": **modified**. Real slip: the appositive equated a case with a use. Fixed with one word, "on", instead of "in ... concerning".
8. "in part" to "partly": **rejected**. Synonym; no tell.
9. "Our reading, not the holding:" to "On our reading, not the holding,": **rejected**. Label form parallels "Our inference:"; keeping it keeps the label visible.
10. "third-party AI: not established" to "AI are not established": **rejected**. Protected phrase kept in its label form.
11. Part (6) "Wrong-me test:" to "We are wrong if": **rejected**. Persona's own term (in the original memo) and heading-aligned; "me" vs "we" would also shift voice.
12. Part (7) "firms that self-host" to "self-hosting firms": **rejected**. Breaks the parallel with "firms that buy"; no tell.
13. Part (7) split into three sentences with the parenthesis turned into "No source read supports this.": **rejected**. Same reason as quiron 2; also detaches the disclaimer.
14. Methods "R2–R8" to "R2 to R8": **rejected**. Protected id range.

Accepted from unslop: 0 as written, 1 modified.

## (b) My own cold-read changes
- Methods disclosure rewritten to name every pass (Brief D step 4): "Edits on Michael's instruction, 10 Dec 2026, persona argument unchanged: sourcing audit and structure/trim by Claude Sonnet editor passes; polish candidates by Claude Haiku editors (quiron, humanizer, unslop skills); merge by a Claude Opus editor." 34 words. Replaces "Sourcing audit by a Claude Sonnet editor, 10 Dec 2026, on Michael's instruction." The exact words "Claude Sonnet editor" are kept. "Editor read R1 ..." became "Sourcing pass read R1 ..." so the reader is not attributed to the Opus merge.
- deslop: code-only, not applicable, not run. Left out of the memo for length; recorded here.
- "Claude Code agents, hooks and tools were not available, steps done by hand" sentence: not in memo-v1 (checked by grep; trim-note also records its absence), so nothing to restore.
- Room for the disclosure: Citations note "Not established: the assumed broad ruling; privilege rules for a lawyer's use of third-party AI; E3's policy terms." shortened to "Not established: E3's policy terms." Reason: both removed items carry the same "not established" label, with the same scope, at their claims (header: "that broad ruling is not established on the sheet"; part (5): "Privilege rules for lawyers' use of third-party AI: not established."). The phrase count is unchanged (3 in v2, 3 in v3). This is a protected-phrase scope change in the Citations note only; see (e).
- No other cold-read tells found that were clearly tells. The remaining parentheses and semicolons are locators, labels or sourcing qualifiers.

## (c) Checker and word count
`python3 -I $SCRATCH/tokcheck_b.py memo-v2.md memo-v3.md receipt-v1.json`: **HARD CHECKS PASS**, exit 0. URLs dropped/added: none. Counts A/B: not established 3/3, our inference 5/5, designed composite 1/1, verified 9/9, Heppner 3/3. Quoted strings lost: none. Numeric tokens fewer: none. Ids lost: none. Citations table rows: identical (no "rows differ" note). Memo URLs not in receipt: none. Banned-word hits: none.
- "MUST receipt sha A=False B=False": the checker hashes the receipt file's bytes, while the memo carries the receipt's recorded sha256 (414d4c5e...). Both v2 and v3 show False, so it is not a hard fail; the gate's receipt_intact check passed and the sha256 string is unchanged.
- `wc -w`: 799 (limit 800; the 790 aim was not met because the full Methods disclosure adds 22 words net).
- Banned-word grep (probability, likelihood, odds, vote, voting, rank, ranking, percent chance): no hits. No probability, ranking or voting language added.

## (d) Claims whose meaning or hedge strength moved
- Heppner description. Before: "United States v. Heppner (R4), a criminal defendant's own use of a public AI platform." After: "United States v. Heppner (R4), on a criminal defendant's own use of a public AI platform." Grammar fix only; scope unchanged.
- Citations note "not established" list (see (b)). Before: "Not established: the assumed broad ruling; privilege rules for a lawyer's use of third-party AI; E3's policy terms." After: "Not established: E3's policy terms." Each removed item is still labelled "not established" elsewhere in the memo.
- No persona claim, chain step, "our inference" label or hedge moved.

## (e) For Michael to decide
1. Accept the Citations-note shortening, or restore the two items and cut words elsewhere (the file would then be about 813 words).
2. Methods says "Claude Sonnet editor passes" for the sourcing audit and the structure/trim; whether these were one or two editor instances is not stated. Say if you want it explicit.
3. deslop is not mentioned in the memo (only here).
4. Carried over from trim-note: the "done by hand" sentence was never in v1; decide whether Methods needs it.
