# Fidelity note: geopolitical-hawks memo-v3 (merge)

Editor: Claude Opus, merge and fidelity audit only, 10 Dec 2026, on Michael's instruction (brief D). Base: memo-v2.md. Candidates: polish/quiron.md, polish/humanizer.md, polish/unslop.md. No claim, source, figure, example or argument added.

## (a) Per-candidate decisions

### quiron (0 accepted, 3 rejected)
- Part (2) arrows to sentences ("The ruling makes ... risk. Firms then ban ... stacks. Firms without ... work. Compute control then shapes dependency."): REJECTED. The persona was asked for a causal chain; the arrows are the explicit order. "The ruling makes X" also states the first link as a fact-like sentence, where the arrow sits under the lead-in "Our inference throughout". Arrows kept.
- Part (2) added "then" (twice): REJECTED with the above.
- Part (4) "rather than adding new ones" to "and do not add new ones": REJECTED. Not a tell; no gain.

### humanizer (1 accepted in modified form, 3 rejected)
- Part (2) arrows to sentences, dropping "Ruling →" and adding "then": REJECTED. Drops the first link (the ruling itself) from the chain and loses the explicit order. Arrows kept.
- Part (7) "We add: we favor ... and reject a protectionist compute nationalism excusing" to "We add that we favor ... and we reject protectionist compute nationalism that excuses": REJECTED. Adds words; drops the article "a", which narrows "a protectionist compute nationalism" to the whole category. Colon is not a tell here.
- Methods: remove bold inline labels "**Resolver steps:**" / "**Disclosure:**": ACCEPTED, MODIFIED. Bold inline-header bullets are a listed tell. I went further: the three Methods bullets became plain paragraphs; "Resolver steps:" label dropped (the sentence starts with `verify` run and is self-explanatory); "Disclosure:" kept as plain text because it introduces the protected post-hoc disclosure.

### unslop (2 accepted, 1 modified, 10 rejected)
- Part (1) "Our inference, no outside source:" to "Our inference, with no outside source, is that": REJECTED. Adds words; changes the label's form used throughout the memo.
- Part (1) "not loss: who can" to "not loss; it decides who can": REJECTED. Adds words; "decides" is stronger than the v2 gloss.
- Part (2) arrows to sentences ("After the ruling, ... risk. Firms ... "): REJECTED. Same reason as above; "After the ruling" turns a causal step into a time sequence.
- Part (3) "cheap checking; but if" to "cheap checking. If": MODIFIED to "cheap checking, but if". The "; but" punctuation was awkward; dropping "but" would lose the contrast that is the point of the sentence.
- Part (3) drop "itself" in "the checking toolchain is itself a capacity good": REJECTED. "itself" carries the claim that the checking tool, not only the work, becomes a capacity good (original memo wording).
- Parts (4), (5) "Our inference:" to "Our inference is that" (three places): REJECTED. Protected label; colon form is consistent; adds words.
- Part (5) "LawSites-hosted copy of the PDF" to "LawSites-hosted PDF copy": ACCEPTED. Same meaning and sourcing status, two words shorter.
- Part (5) "Our inference: as conduct guidance it is ... whatever a court does" to "Our inference is that, as conduct guidance, it is ... whatever courts do": REJECTED, including "whatever a court does" to "whatever courts do". Ruling: "a court" points at the court issuing the assumed ruling, which is the scenario under test; "courts do" widens the inference to all courts' actions in general. That is a scope change in an "our inference" claim, not a tell. The original memo (memo.md) and v1 both read "whatever a court does". Kept.
- Part (5) "A narrower real ruling" to "A narrower ruling": REJECTED. "real" distinguishes Heppner, an actual decision, from the assumed hypothetical ruling; dropping it blurs exactly the line the memo is drawing.
- Part (5) "relied in part" to "partly relied": REJECTED. Not a tell.
- Part (7) "We add: we favor" to "We also favor": REJECTED. "We add" marks the new position in the section on differences from earlier memos; "also" weakens that signal.
- Methods "the editor also read" to "the editor read": ACCEPTED. One word; "Verified means indexed or reachable;" already sets up the contrast.

## (b) Own cold-read changes
- Methods: replaced the one-line Sonnet editor sentence with the full editor disclosure (32 words): "On Michael's instruction, 10 Dec 2026: Claude Sonnet editors (sourcing audit, structure/trim); Claude Haiku editors (polish candidates; quiron, humanizer, unslop skills); Claude Opus editor (merge); deslop (code-only) not run; persona argument unchanged." Contains "Claude Sonnet editor" verbatim (as part of "Claude Sonnet editors").
- Methods bullets to paragraphs (see humanizer item); saves three list-marker tokens.
- By-hand sentence: memo-v1.md has no sentence saying the skill's Claude Code agents, hooks and tools were unavailable and steps were done by hand (grep for "by hand", "hooks", "not available": no hits; trim-note.md says the same). Nothing to restore.
- No other tells clear enough to fix. Part (7)'s "Earlier memos did not apply it to legal stacks" has a slightly loose "it" (the inspectability condition); fixing it would add words, so left as v2.

## (c) Checker and counts
- tokcheck_b.py v2 to v3: HARD CHECKS PASS. urls dropped/added: none. "not established" 5/5, "our inference" 5/5, "verified" 7/7, Heppner 3/3. Quoted strings lost: none. Numeric tokens fewer: none. Ids lost: none. No "Citations table differ" line (table unchanged). Banned-word hits: none.
- "MUST receipt sha A=False B=False": not a loss. The checker hashes the receipt file's bytes; the memo cites the receipt's internal content sha256 (be47238a...), which the gate's receipt_intact check confirms. Same in v2.
- Word count (`wc -w`, whole file): v2 794, v3 800 (at the cap; the 790 aim was not reached without cutting sourcing-status or pointer text).
- Gate: gate-v3.txt, passed true, exit 0.
- Banned-word grep (probability, likelihood, odds, vote, voting, rank, ranking, percent chance): no hits. No probability, ranking or voting language added.

## (d) Meaning or hedge movement
- Part (3): before "World A assumes cheap checking; but if privileged work runs only on private stacks"; after "World A assumes cheap checking, but if privileged work runs only on private stacks". Punctuation only; contrast and hedge unchanged.
- Part (5): before "(E1, read in a LawSites-hosted copy of the PDF)"; after "(E1, read in a LawSites-hosted PDF copy)". No change in sourcing status.
- Methods: before "the editor also read E1, E4, E5 and H1"; after "the editor read E1, E4, E5 and H1". No change in what was read.
- No claim's meaning or hedge strength moved.

## (e) For Michael
- Word count is exactly 800 (cap). Reaching 790 would need cutting "see sourcing-note.md", "read in" (E1 sourcing status) or the deslop clause; I kept them. Your call whether any of those can go.
- The trim-note's open items still stand: no "designed commitment" labels or designed-composite line exist in v1/v2, and the dropped Opinion 512 informed-consent and Heppner lawyer's-agent quotes were not restored (restoring would exceed the cap).
