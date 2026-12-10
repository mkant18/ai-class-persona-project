# unslop polish note: disruptors, memo v2

Editor: unslop skill (/home/micha/.agents/skills/unslop/SKILL.md), applied by hand under brief C-polish. Wording only. Source: edited/disruptors/memo-v2.md (not modified). Candidate: edited/disruptors/polish/unslop.md.

## (a) Word count

- memo-v2.md: 798 (wc -w)
- unslop.md: 797 (wc -w), at or under the ceiling

## (b) Patterns fixed

1. Arrow chains (rule 33, over-compression), part (2). Before: "Ruling → firms buy private stacks or drop AI for sensitive work → stack cost becomes a new entry barrier ... → small firms rent capacity ... or go without → hosts set price ..." After: "The ruling sends firms to buy private stacks or drop AI for sensitive work. That makes stack cost a new entry barrier (...), handing another firm the chokepoint (our inference). Small firms rent capacity from the same few hosts or go without; hosts set price and terms ..." Four arrows removed; the chain's links and the "(our inference)" and "(card item C103 ...)" parentheticals are unchanged in meaning.

2. Mid-sentence colons used as connectors (rule 14), four instances:
   - Part (3). Before: "moves as the map tracks: checking can stay cheap" After: "moves as the map tracks. Checking can stay cheap"
   - Part (5). Before: "is the only professional-responsibility source found: ABA guidance," After: "is the only professional-responsibility source found; ABA guidance,"
   - Part (7). Before: "We now state the test: exit, not price." After: "We now state the test as exit, not price."
   - Part (7). Before: "We carry that split into 3b: the small client needs contract-level exit rights too," After: "We carry that split into 3b. The small client needs contract-level exit rights,"

3. Mannered figurative verb (rule 32), part (6). Before: "the ruling's pressure landed on shared, self-hostable commons" After: "the ruling's pressure reached shared, self-hostable commons"

4. Filler (rule 23), part (7). Removed "too" from "contract-level exit rights too" (the "as pass 1 urged" clause carries the attribution).

Not changed on purpose (kept, judgment): "Our inference:", "Assumption:", "Signpost:", "Editor addition (10 Dec 2026):", "Two tiers:" in part (4), and "Disclosure:" in Methods are labels that introduce a stated category or source status, not mid-sentence connectors. "explodes" in part (3) left as is because a softer verb would change the claim's strength. "usable agency" and "sheet" in parts (6) and (5) left as is; they are the persona's own wording and the claim turns on them.

## (c) Refused because protected or because of the word ceiling

- Part (1), "a company self-claim, no stated scope or limits, not covering private-stack hosts." This is a verbless fragment (rule 33). Completing it needed 4 to 6 more words, and the result had to stay at or under 798 words (1 word of room). Left unchanged.
- Parentheses throughout (rule 13 asks for none). Kept: they carry source IDs, card IDs and receipt references.
- Em dash inside the quoted Reliance passage in part (1) ("output—could violate"). Inside quotation marks, protected.
- Em dashes in the title line and in the Citations table placeholder cells ("General waiver ruling | — |"). Heading and table form protected.
- The phrases "not established", "our inference", "designed commitment", "not read or checked" and their meanings: unchanged.
- Citations table, all URLs, the receipt sha256, command line, resolver names, checked_at, the post-hoc disclosure, the Claude-editor sentence in Methods, the assume-the-ruling framing and "the professional duty stays with licensed lawyers": unchanged.
- Headings and their order: unchanged.
- Quotation text (the Heppner quote, the NALP quote, the Pass 2 quote, the Crosby quote): unchanged.

## Gate

Command: python3 -m scripts.ars_portable check-memo --memo E/polish/unslop.md --receipt E/receipt-v1.json
Exit code: 0 (passed: true; receipt_intact, pinned_skill ARS commit 140a4d60ec04, resolver_calls 4 answered, 2 needed, required_sections, citations_match_receipt 6 links, no problems).

## Quiron

Not applicable (skill is unslop).
