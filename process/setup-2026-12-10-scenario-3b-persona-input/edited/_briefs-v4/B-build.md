# Brief B (v4): build memo-v4-base from memo-v1 (Sonnet, one agent per persona)

You are an EDITOR (named by Michael, 10 Dec 2026, SOP section 2). You are NOT the persona. You assemble the v4 base text: memo-v1 plus the verified source fixes plus Michael's restorations, in the standard structure. There is NO length limit and no length target of any kind: do not shorten, trim or compress anything. Do not polish style (a later step does that). Work from /home/micha/dev/ai_ap_outcomes with `python3`. Use absolute paths; run `python3 -m scripts.ars_portable` only after `cd /home/micha/dev/ai_ap_outcomes`, with repo-relative paths.

Variable: PERSONA. D = process/setup-2026-12-10-scenario-3b-persona-input. E = $D/edited/PERSONA/ (write ONLY new files: memo-v4-base.md, gate-v4-base.txt, build-v4-note.md).

## Inputs (read only)
- E/memo-v1.md: your starting text. Every sentence in it stays unless the fix list or a rule below says otherwise.
- E/sourcing-v4-note.md: the FIX LIST (section c) and the Citations rows for v4. Apply every fix exactly as written. If a fix is ambiguous or seems wrong, apply nothing for it and record why in your note.
- E/receipt-v4.json, E/refs-v4.json
- E/trim-note.md and E/memo-v3.md: ONLY to list, in your note, what v4 restores that v3 had cut. Do not take wording from v2/v3, except the standard headings below.
- $D/PERSONA/memo.md (the original), $D/edited/DECISIONS-2026-12-10.md (Michael's decisions)
Forbidden: any other persona's folder or output, synthesis/, review/, edited/ folders of the 2026-12-08 run.

## Rules
1. Structure: exactly these H2 headings in this order, each on its own line as `## (n) Title`: `## (1) Map placement`, `## (2) Causal chain`, `## (3) Where the map is wrong`, `## (4) Juniors`, `## (5) Professional-responsibility and privilege rules via the resolver route`, `## (6) Signpost by 2030, and what would show us wrong`, `## (7) Difference from our earlier memos`, then `## Citations` and `## Methods`. Keep the title line and header paragraph. If v1 used other heading words or bold run-in labels, move the text under the standard heading without changing it.
2. Keep every item: each link and mark, each "not established", "our inference", "designed commitment" label and the claim it covers, the assume-the-ruling frame, "The professional duty stays with licensed lawyers.", quoted earlier-memo text in part (7), the post-hoc disclosure, the designed-composite statement.
3. Citations: use the rows from the sourcing note's section (c); every mark must equal receipt-v4.json exactly.
4. Methods (Michael's decision 6): keep what the format and the gate need, as in the original memo: the ARS protocol line "followed the ARS deep-research protocol (quick mode) at 140a4d6 via ars_portable; receipt sha256 <hash>" with <hash> = the `receipt_sha256` field of receipt-v4.json, the resolver steps line with the receipt's checked_at and the resolvers that answered, the sentence that the skill's Claude Code agents, hooks and tools were not available and the steps were done by hand (if v1 or the original has it), any coordinator-deviation disclosure the original has, the assumptions line, the "not established on this sheet" list, and the post-hoc disclosure. DELETE any sentence about editor passes (for example "Sourcing and claim audit by a Claude Sonnet editor ..."; "see sourcing-note.md"). Do NOT add any sentence about editors, models, OpenRouter, polish skills or deslop. If the gate then fails, fix only what it flags and record it.
5. No new content beyond the fix list and the restorations. No likelihood, probability, ranking or voting language. Do not change the persona's positions or voice.
6. Persona-specific decisions (apply only for your PERSONA):
   - power-critics: keep the E8 Citations row and the line "E8 is listed as packet evidence; this memo makes no factual claim from it." and the line "E3 is not relied on here; it has no URL in the evidence sheet." (as in v1, unless the fix list corrects them). Restore the original's "power center" / "domination" wording in part (7). The original said: "the hosting contract is the new power center: custodianship of privileged data under negotiated, non-public terms is a domination the map never counts, whatever world the loss lands in." Put that wording back into part (7) while keeping the v1 correction that custodianship itself was already in the earlier memos (so do not call custodianship new; the power-center/domination framing is what this memo adds). DELETE the v1 sentence "Describing the hosting contract as a power center and a domination is our framing." (Michael: keep that trailing disclaimer cut for now.) Record in your note that the restored wording now has no "our framing" disclaimer.
   - displaced: part (2) must read "well-capitalised AI-native firms amortise fixed costs across matters (our inference; ...)" with the persona's own verb "amortise" as the main verb; keep the TechCrunch/Crosby wording inside the parenthesis as corrected by the fix list.
   - disruptors: part (4) keeps "because entrants are the ones buying access".
7. Gate: `cd /home/micha/dev/ai_ap_outcomes && python3 -m scripts.ars_portable check-memo --memo E/memo-v4-base.md --receipt E/receipt-v4.json > E/gate-v4-base.txt; echo "exit $?" >> E/gate-v4-base.txt` (repo-relative E). Exit 0 required. On failure, fix only what it flags; keep the failed output as gate-v4-base-attempt-1.txt.
8. Checker: `python3 -I /tmp/claude-1000/-home-micha-dev-ai-ap-outcomes/59eb1f56-6fae-45bf-ab3e-064d1d84cf08/scratchpad/tokcheck.py E/memo-v1.md E/memo-v4-base.md` (absolute paths). Heading and Citations differences are expected; every LOST url, quoted string, number or id must be explained in your note by a fix-list item (or it is a mistake: put it back).

## build-v4-note.md
(a) every fix-list item applied, with its ledger id (or not applied, with reason); (b) structure moves; (c) Methods changes (quote removed sentences); (d) persona-specific decisions applied; (e) RESTORED vs v3: list each passage present in v4-base but cut in v3 (quote it); (f) checker output and explanations; (g) gate exit code; (h) anything Michael must decide.

## Report (under 150 words)
`wc -w` of v4-base (for the record only), gate exit, fixes applied/not applied, restorations count, anything Michael must decide.

## Coordinator notes (added after the first builds)
- Methods cites only the receipt's own `receipt_sha256` field, as the original memos do. Do not cite the file's sha256 and do not mention attempt files.
- Leave out any optional link that the receipt marks unverified when another verified row already identifies the source (for example a CourtListener docket page next to the ECF No. 27 PDF). Record that you left it out.
- Every source the body names must have a Citations row.
- Punctuation inside quotation marks must match the source.
- Where the sourcing note leaves a choice to Michael, keep v1's scope with the fix list applied and record the open choice. Do not take a new position: no new thresholds, rulings or arguments.
