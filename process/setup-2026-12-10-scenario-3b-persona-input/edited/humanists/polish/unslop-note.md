# Polish note: humanists, unslop (brief C)

Editor: Claude Haiku 5.5, acting as editor only (not the persona). Source: edited/humanists/memo-v2.md (not modified). Working copy in scratch only.

## (a) Word count (wc -w)
- Before (memo-v2.md): 799
- After (polish/unslop.md): 799

## (b) Patterns fixed
Pattern 1, rule 33 (over-compression, arrow chains). Part (2) used four arrows as connectors.
- Before: "Ruling → firms choose between waiver and infrastructure → large firms fund private or local deployments (...)"
- After: "The ruling leaves firms to choose between waiver and infrastructure. Large firms choosing infrastructure fund private or local deployments (...)"
- The "(whether firm capital or client fees bear the transition cost is not established)" clause is unchanged. The chain's last two steps were split into sentences with their verbs, and "so tooling capability splits along firm resources" carries the outcome.

Pattern 2, rule 13 (em dash). One em dash in prose, part (7).
- Before: "conditions of practice — juniors at firms"
- After: "conditions of practice. Juniors at firms"

No other edits. The remaining prose was already plain and sourced, so I left it alone (for example, the part (6) signpost fragment and the part (4) parentheses).

## (c) Changes refused as protected
- The em dash in the H1 title line ("Humanists perspective — further input, branch 3b ..."). Headings are protected, so it stays.
- Quoted text in parts (4), (7) and the Citations, including the quoted "Skipped: **3b** (privilege ruling)" and "the protection itself. Waiver falls on clients and matters," lines. Left exactly as in v2.
- Preface design note, the Citations table, and the Methods paragraph (receipt sha256, resolver names, disclosure, Claude-editor sentence). Not edited.
- The phrases "not established", "our inference" and "the professional duty stays with licensed lawyers" are unchanged.

## (d) Quiron
Not applicable (SKILL = unslop).

## Gate
Command: `python3 -m scripts.ars_portable check-memo --memo process/setup-2026-12-10-scenario-3b-persona-input/edited/humanists/polish/unslop.md --receipt process/setup-2026-12-10-scenario-3b-persona-input/edited/humanists/receipt-v1.json; echo "exit $?"`
Result: passed (receipt intact, pinned skill ARS 140a4d60ec04, resolvers arxiv/crossref/openalex, Citations and Methods present, 5 links match receipt). Exit 0.
