# Build note v4-base — safety-community, branch 3b

Editor: Claude Sonnet, build step only (Brief B v4). Input: memo-v1.md plus the fix list in sourcing-v4-note.md section (c). Output: memo-v4-base.md, gate-v4-base.txt, this note. No length limit applied; nothing shortened or polished.

## (a) Fix-list items

| Fix | Ledger | Applied | Where |
|---|---|---|---|
| F1 | C1 | applied | header: "(one narrower, related ruling, R4, is read closely here; see 5)" |
| F2 | C1, C25 | applied | part (5), last sentences: "Other 2026 trial-level orders on AI chats exist ... no appellate ruling was found." precedes "Privilege rules specific to a lawyer's use of third-party AI: not established." Option B (Warner as R9) NOT taken, see (h). |
| F2b | C1 | applied | part (6): "beyond Heppner (R4) and the other trial-level orders noted in 5, applying waiver" |
| F3 | C7, C8, C9 | applied | part (2): quote replaced by the journal's section 1 wording (R1, section 1) plus abstract "trends across jurisdictions, courts, time periods, and cases"; "R1 tests public-facing models and does not address privately hosted deployments". The v1 closing clause "that the same verification need holds on private routes is our inference" is kept. |
| F4 | C11, C12 | applied | part (5): ellipsis after "agents," and "in Part II.A it adds that" |
| F5 | C21 | applied | part (5): n. 3 as alternative ground, plus the sentence on the court's main grounds |
| F6 | C22 | applied | part (5): quote extended with "within the protection of the attorney-client privilege" (p. 7), plus "the court called this a hypothetical and did not rest on it" |
| F7 | C37 | applied | part (7): chain quote ends "... harder for outsiders to inspect → ..." |
| F8 | C20 | NOT applied | Marked optional by the fix list; v1's partial quote is accurate. Left as in v1. |
| F9 | C14 | NOT applied | Optional, Michael's choice (D2). Open, see (h). |
| F10 | C17, C26, C43 | applied | Citations rows R1-R8 copied exactly from section (c); marks equal receipt-v4.json (all "verified"). The plain sentence under the table was added, but without the trailing "see sourcing-v4-note.md" (a file pointer; the brief removes editor/note references from the memo). Methods items replaced, see (c). |

R1 (Michael's instruction for this run): F3 applied so the quotation matches the journal source that the DOI link points to. The arXiv v2 alternative (D3) was not taken.

## (b) Structure moves

Headings only. "1. Work, check, loss" became "(1) Map placement"; "2. Chain" became "(2) Causal chain"; "3. Where the map is wrong" became "(3) Where the map is wrong"; "4. Juniors" became "(4) Juniors"; "5. Existing rules on this branch" became "(5) Professional-responsibility and privilege rules via the resolver route"; "6. Signpost by 2030" became "(6) Signpost by 2030, and what would show us wrong"; "7. What changes from my earlier memos" became "(7) Difference from our earlier memos". Body text under each heading unchanged except for the fixes. Title line and header paragraph kept. No bold run-in labels in v1.

## (c) Methods changes

- Removed: "Sourcing and claim audit by a Claude Sonnet editor, 10 Dec 2026, on Michael's instruction; persona argument unchanged; see sourcing-note.md."
- Removed from the v1 Methods paragraph: "Resolver steps (original run): ... refs.json (checked 2026-12-10T20:20:18Z); arxiv, crossref and openalex answered for R1; for R2 the link answered 200." and "Resolver steps (editor audit): the same command on refs-v1.json (checked 2026-12-10T20:59:51Z) ...", and "the editor read R1 (abstract), R3, R4 and R5-R8 and compared them to the memo, as sourcing-note.md records."
- Replaced by one resolver-steps sentence for receipt-v4: command on refs-v4.json, checked_at 2026-12-10T23:00:23Z, resolvers that answered (arxiv, crossref, openalex, semantic-scholar), R1 matched on crossref, openalex and arxiv (semantic-scholar HTTP 429 for R1), R2-R8 "verified" on link status 200 only, per-resolver outcomes as in receipt-v4.json. "All eight marks copied verbatim from receipt-v4.json."
- Receipt hash: the receipt's `receipt_sha256` field, ff74e6abc1e334d27785917b8b9dba13633f18e1a7e021982ad38b581cae5a7f (not the file sha). No attempt files mentioned.
- Kept: ARS line with "(quick mode)", round/card/packet line, "Verified means reachable or indexed ..." sentence, assumptions, peer-outputs-seen, post-hoc disclosure, isolation, no destination writes/delegation/stress question.
- Not in v1 or the original, so not added: the sentence that the skill's Claude Code agents, hooks and tools were unavailable.

## (d) Persona-specific decisions

Michael's decision 2: the two "Not established" repeats under Citations (the Not established list and the E5 note) are kept as in v1, unchanged. Warner (R9) and the Opinion 512 "same firm" sentence left to Michael; v1 scope kept with the fix list applied (see (h)). Rules for power-critics, displaced and disruptors do not apply.

Omitted optional link: none needed (receipt-v4 marks no row unverified; no CourtListener docket row in v1 or the fix list).

Every source named in the body has a Citations row (R1-R4; the body names no other source; Warner is not named).

## (e) Restored vs v3 (present in v4-base, cut in v3)

- "World A's assumption that loss stays with parties and ordinary cover holds only for the second group; for the first, the loss is a capital outlay for infrastructure, invisible to the map's insurance and indemnity channels."
- "World B's premise that outsiders can price measured work does not reach waived privilege."
- "The judgment apprenticeship narrows on one side and widens on the other."
- Part (1): "need not become GAI experts" and "must have a reasonable understanding of the capabilities and limitations of the specific GAI technology" quotes, and "independent verification or review of output".
- Part (2): "Verification pressure does not disappear with the routing" framing (now with the F3 wording), and the "(Every link in this chain is our inference; no source we read tests it.)" form; chain wording "paid by firm capital, vendor pricing, or client billing", "exactly where stakes are highest".
- Part (5): Opinion 512 duties quote (with F4 ellipsis), the outsourcing quote "also apply to GAI providers and tools", "The opinion does not discuss privilege waiver: its only reference to privilege is that e-discovery review can "segregate privileged documents"."
- Part (5) Heppner: "of his own volition", the full p. 6 policy quote, the n. 3 quote (with F5), the full p. 7 quote (with F6), "which is why the private-route premise above is the live question".
- Part (7): the full pass 1 quote ("...it bears less directly on the card's correction-pathway concern"), the longer supplement chain quote (with F7), "My pass 1 stress answer already named "permission scoping, revocation, logged evaluation" ...", "I keep the vendor-gatekeeping concern for the segment that outsources rather than self-hosts.", and the clause on harm concentrating on firms that cannot fund it.
- Citations: full source titles; the two "Not established" repeats: "E3's policy scope, exclusions, limits and paid claims (R5 gives none)", "the inertia rival"; E5 detail "(nearly 44%)" and "firms of more than 1,000 least (+10.6%)".
- Methods: "(quick mode)", the resolver check timestamp, per-resolver names, peer-outputs-seen, isolation, no-destination-writes disclosures.
- Header: "Statements below that carry no source tag are our inference from the assumed ruling."
- Not restored (not in v1): "designed commitment" label; the unavailable-skill-tools sentence.

## (f) Checker output

`tokcheck.py memo-v1.md memo-v4-base.md`: urls ok; ids ok; labels all ok ("not established" 3/3, "our inference" 5/5, assume 7/7, professional duty 1/1, post-hoc 1/1). Exit 1 from "HARD CHECKS FAIL (4)", explained as follows:
- LOST quote "Had counsel directed ... who may act as a lawyer's agent": F6 extends it (new quote ends "...agent within the protection of the attorney-client privilege"); the old string is a prefix.
- LOST "across jurisdictions, courts, time periods, and cases": F3; now inside the longer quote "trends across jurisdictions, courts, time periods, and cases".
- LOST "between 58% of the time with ChatGPT 4 and 88% with Llama 2, ...": F3 replaces it with the journal wording.
- LOST "must fully consider ... supervise their employees and agents": F4 adds ", ..." inside the quote; old string is a prefix.
- LOST supplement chain quote ending "...inspect": F7 adds " → ..." before the closing quote mark.
- LOST numbers (0, 20, 305, 35, 394, 414, 43, 494095, 51, 59, 820351, 90): fragments of the old receipt hash (414d4c5e...ec35) and the old timestamps (20:20:18Z, 20:59:51Z), removed with the Methods replacement (F10). No body number lost.
- Citations table differences: F10 rows (R2, R3, R4, R6, R8 retitled).
- Headings differ: the standard headings.

## (g) Gate

`check-memo --memo memo-v4-base.md --receipt receipt-v4.json`: passed, exit 0 (8 links, no problems). No retry needed; no attempt file. Word count (`wc -w`, record only): 1875.

## (h) Michael must decide

- D1: cite Warner v. Gilbarco (E.D. Mich., 10 Feb 2026, ECF No. 94) as R9? Default kept: no (F2 text). Open.
- D2: add Opinion 512 "exclusively by lawyers at the same firm" sentence (F9)? Default kept: no. Open.
- F8 (government disclosure in the p. 6 quote): optional, not applied.
- D3: R1 quote now follows the journal wording (F3); arXiv v2 alternative not taken.
- D4: retain/revise/reject disposition of each claim remains Michael's.
- Minor: I dropped "see sourcing-v4-note.md" from the plain sentence under the Citations table (a file pointer). Restore it if wanted.
