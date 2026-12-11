# Fidelity note: environmental-critics, memo-v2 to memo-v3 (merge, Claude Opus editor, 10 Dec 2026)

Inputs: memo-v2.md (base), polish/quiron.md, polish/humanizer.md, polish/unslop.md and their notes, memo-v1.md, trim-note.md, sourcing-note.md. The original memo ($D/environmental-critics/memo.md) was read only to check the "demand" wording. Nothing outside this folder was edited. Not committed.

## (a) Per-candidate decisions

### quiron (1 change: 0 accepted, 1 superseded)
- Opening em-dash pair to ", that courts hold ...,": rejected in favour of humanizer's parentheses. Both remove the dash pair, but "the ruling happens, that courts hold" reads awkwardly.

### humanizer (3 changes: 1 accepted, 2 rejected)
- Opening em-dash pair to parentheses: **accepted**. It removes the tell, keeps the assume-the-ruling frame, and drops two dash tokens from the count.
- Part 2 arrow chain turned into prose ("leads vendors to", "so", "then forms tiers", "and unit footprints rise"): **rejected**. Brief item 2 keeps the arrows. "leads ... to" and "so" also state causation more firmly than the arrows of a chain the memo labels "Our inference, unsourced".
- Part 4 "in the text we read" to "in our reading": **rejected**. "in the text we read" limits the claim to the text read; "in our reading" can be heard as interpretation. The hedge would shift.

### unslop (11 listed changes plus the deleted label: 4 accepted, 1 modified, rest rejected)
- Opening split into three sentences: **rejected**. "Courts hold third-party AI use waives privilege or work product." as a sentence of its own reads as a statement of current law, which breaks the assume-the-ruling frame.
- Part 1 "owe the checks" to "owe checks", and the colon/parenthesis on E1 made into separate sentences: **rejected**. "owe checks" is ambiguous. The colon and parenthesis are not tells here, and the split adds nothing.
- Part 1 quote "have yet to be estimated" with the period moved inside: **rejected**. Kept as in v2. The L1 source text does have a period after "estimated" (L1 text: "...have yet to be estimated. According to AWS..."), but that period ends L1's sentence, not ours. Keeping v2 placement leaves the quoted string identical and satisfies the checker.
- Part 2 arrows turned into sentences, "Courts' acceptance is not established" etc.: **rejected** (brief item 2). It also detached the "Our inference, unsourced" label from the later steps, because those became free-standing sentences.
- Part 2 quote "sited by cost, not consent" with period moved inside: **rejected**. Kept as in v2. The original supplement wording was not cheaply checkable here (the persona memo paraphrases it; sourcing-note quotes "private infrastructure sited by cost, not consent" with no terminal period), so v2 is kept.
- Part 2 "not tested by L1, which compares model types; private versus shared: not established" split into three sentences: **rejected**. The "X: not established" label format is deliberate and used throughout; changing it in some places only would be inconsistent.
- Part 3 colon/semicolon splits and "which dominates is not established": **rejected** (same reason).
- Part 4 "saw the largest gains" to "gained most": **accepted**. Plainer and the same meaning; the numbers are unchanged.
- Part 4 "AI-caused training effects are not established": **rejected** (label format).
- Part 5 "We found nothing in E1 on" to "Nothing in E1 says": **rejected**. That would turn a report of our search into a flat statement about E1, which is a stronger claim.
- Part 5 "Privilege doctrine specific to" to "for": **accepted**. One word shorter, same scope.
- Part 5 "one real ruling found and read" to "We found and read one ruling": **rejected**. It drops "real", which separates Heppner from the ruling we assume.
- Part 5 "In the pages we read (...) it does not address" to "The pages we read (...) do not address": **accepted** (−2 words, same scope: limited to the pages read). The second half (", whether they would fare differently is not established") was rejected because of the label format.
- Part 5 "We keep the assume-the-ruling frame. Whether ...": **rejected** (protected frame sentence, label format).
- Part 7 "We add a test, from" to "We add a test from" and the colon to a full stop: **rejected**. These are not tells.
- Part 7 deletion of "And a demand:": **rejected; kept as in v2.** This is a claim, not a label. "demand" states the force of the persona's position: consent extending to model siting is put forward as a demand, not an observation. The original memo says "The consent demand extends to model siting", and sourcing-note records it as "The consent demand". Without the label the last sentence reads as a description. (The candidate note quotes the deleted text as "We also make a demand."; in v2 the text is "And a demand:".)
- Part 7 insertion of "and" before "the supplement said": **modified/accepted**. It fixes a real comma splice ("...cares about," the supplement said ...). I kept "And a demand:" and the semicolon before "consent now extends", and added only "and".

## (b) Own cold-read and disclosure changes
- Methods: the editor line now names every pass in one ~26-word sentence: "Claude Sonnet editors (sourcing audit, structure/trim); Haiku editors (polish: quiron, humanizer, unslop skills); Opus editor (merge); on Michael's instruction, 10 Dec 2026; persona argument unchanged." It replaces "Sourcing and claim audit by a Claude Sonnet editor, 10 Dec 2026, on Michael's instruction." "persona argument unchanged" was in v1 and dropped in v2; it is now restored. deslop was not run (code-only tool) and is not named in the memo, to save words; see (e).
- The by-hand deviation sentence was already in v2. It is shortened to "The skill's agents, hooks and tools were unavailable; those steps were done by hand." ("Claude Code" dropped, and "not available" changed to "unavailable") to make room.
- No other cold-read changes. The remaining "X: not established" labels and the arrow chain are deliberate formats, not tells. Further rewording would have overshot.

## (c) Checker and counts
- `tokcheck_b.py memo-v2.md memo-v3.md receipt-v1.json`: **HARD CHECKS PASS**. URLs dropped/added: none. Quoted strings lost: none. Numeric tokens lost: none. IDs lost: none. Counts are equal in v2 and v3: not established 10/10, our inference 5/5, designed commitment 1/1, verified 7/7, Heppner 3/3. Headings are unchanged and in order. No "dropped" or "Citations table differ" lines were printed.
- Two MUST lines read False in **both** v2 and v3, so nothing was lost: "receipt sha" (the checker hashes the receipt file's bytes, while the memo quotes the receipt's recorded sha256 63cc7941..., which is unchanged and present once) and "assume ruling" (the checker looks for the literal "assume the privilege ruling"; the memo says "We assume the ruling happens" and "assume-the-ruling frame", both kept).
- An intermediate draft failed "lost editor sentence" because it lacked the literal "Claude Sonnet editor". This was fixed in the final version.
- `wc -w memo-v3.md`: **799** (v2: 798). The 790 aim was not reached without cutting protected items or meaning-bearing hedges.
- Gate: `check-memo` passed, exit 0 (gate-v3.txt).
- Banned words (probability, likelihood, odds, vote/voting, rank/ranking, percent chance): no hits. No probability, ranking or voting language was added.

## (d) Meaning or hedge shifts (even slight)
- Part 4: "firms of 250 or fewer lawyers saw the largest gains (nearly 44%)" to "firms of 250 or fewer lawyers gained most (nearly 44%)". Same meaning; noted because it is the wording of a sourced figure (it is not quoted).
- Part 5: "Privilege doctrine specific to third-party AI hosting: not established" to "Privilege doctrine for third-party AI hosting: not established". The scope is marginally broader in wording; the hedge is unchanged.
- Part 5: "In the pages we read (1, 6–8, 11–12) it does not address" to "The pages we read (1, 6–8, 11–12) do not address". Same limit to the pages read.
- Methods: "The skill's Claude Code agents, hooks and tools were not available" to "The skill's agents, hooks and tools were unavailable". "Claude Code" was removed; the deviation is still stated.

## (e) For Michael to decide
- deslop is not mentioned in the memo (word budget). Add "(deslop: code-only, not run)" only if you want it on the page; that would put the count at about 804, so something else would need to go.
- Whether to keep "Claude Code" in the by-hand sentence (+2 words, to 801, over the cap unless another cut is made).
- "And a demand:" is kept as a claim (see (a)). Confirm that reading.
