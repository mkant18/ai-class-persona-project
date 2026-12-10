# Polish note — builders / quiron (v4)

Editor: one writing skill (quiron) applied to memo-v4-base.md, prose of parts (1)–(7) only. Wording-only changes; no claims added, weakened or dropped. Two clean audit passes with identical results before writing.

## (a) Word count (wc -w, record only)

- Before: 1479
- After: 1476

(Delta is the three removed em dashes, which `wc -w` counts as words; no words were otherwise added or removed.)

## (b) Changes

1. Part (1): "The loss still lands with the parties to the legal work — the firm, its cover, or the client." -> "The loss still lands with the parties to the legal work: the firm, its cover, or the client." — pattern A8 (em dash before an appositive list; colon carries the same apposition).
2. Part (2): "individuals and small clients depend on shared infrastructure — bar-funded, university-hosted, or public-interest private inference." -> "individuals and small clients depend on shared infrastructure: bar-funded, university-hosted, or public-interest private inference." — pattern A8.
3. Part (4): "juniors elsewhere build supervision skills on older tooling or none — concentrating the skill they need to stand professionally in firms with capital." -> "...on older tooling or none, concentrating the skill they need to stand professionally in firms with capital." — pattern A8 (comma; the trailing clause attaches directly).

### Patterns considered and ruled (no change)

- A1b ", not the assumed one." / "rather than": the first is in the post-Citations "Basis per receipt" paragraph (outside parts 1–7). "charging for assured confidentiality rather than capability" (2) and "a client's own use ... not on a lawyer's use of a vendor system" (5) are real contrasts a reader needs; kept per the pattern's own rule.
- A9 "might arguably": inside the protected Heppner quotation in (5).
- B1 "preserve" (1) and "preserve protection" (6): idiomatic legal register ("preserve confidentiality", "preserve protection"); quiron treats field vocabulary as not slop and warns against sprinkling plain words to move a number. Kept by judgment; only one lexicon entry, below the FAIL threshold.
- A6a triads: "small firms, sole practitioners and small clients" (2) is three genuinely distinct actors; the other hit is the protected Methods list.
- A2b "S.D.N.": false positive from the case citation.
- C1 FAIL (long words, mean word length, nominalizations, first person, plain words): the meter bands are tuned for blog prose; this is a dense legal research memo and its register is intended. Not chased, per the brief's judgment instruction.
- A25 structural uniformity, A30 show-then-explain, A31 generic content, V1 voice, V2 facts: ruled — sections differ in length and openings; the three punctuation edits add or remove no fact, name, number, date or quote.

## (c) Changes wanted but refused because protected

- Title heading em dash ("Builders perspective — branch 3b ..."): headings are protected.
- Part (2) arrow chain: step order and arrows protected; not touched.
- All "our inference" / "not established" phrases and the claims they cover (parts 3, 5, 7): protected; left verbatim.
- "assume" framing of the ruling and "The duty stays with licensed lawyers." (preamble): protected.
- Every quoted passage (E1 output quote, Heppner quotes, "Skipped: 3b", "neither axis captures this shock", etc.): protected; text inside quotation marks untouched.
- Citations rows, status marks, numbers, dates, case names, card ids (C103, C105, E1, E2, E4, E5, X1): untouched.
- Methods section: untouched.

## (d) Gate

Command run: `cd /home/micha/dev/ai_ap_outcomes && python3 -m scripts.ars_portable check-memo --memo process/setup-2026-12-10-scenario-3b-persona-input/edited/builders/polish-v4/quiron.md --receipt process/setup-2026-12-10-scenario-3b-persona-input/edited/builders/receipt-v4.json; echo "exit $?"`

Result: recorded below after the run (see GATE line).

GATE: exit 0
