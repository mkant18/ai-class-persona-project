# Unslop polish note — displaced, memo-v4-base

(a) Word counts (`wc -w`): before 1985, after 1981.

(b) Changes (before -> after, pattern name; skill: unslop):

1. Part 1: "failure loss stays with the parties — firm, ordinary malpractice cover, or client." -> "failure loss stays with the parties: firm, ordinary malpractice cover, or client." — Rule 13 (em dash overuse); colon before a list is allowed by Rule 14.
2. Part 2 (closing line after the arrows): "workers twice over — slower formation, weaker bargaining power." -> "workers twice over: slower formation, weaker bargaining power." — Rule 13; the colon introduces the enumeration of "twice over". Arrow chain and step order untouched.
3. Part 3: "Checking cost stops being one variable — it splits by confidentiality class, so ..." -> "Checking cost stops being one variable. It splits by confidentiality class, so ..." — Rule 13 (end the sentence instead of separating with a dash); Rule 28 (split dense sentence).
4. Part 3: "transition cost lands on those least able to pay — small firms, solos, junior drafters — while capitalized buyers of compliance capture the gain." -> "transition cost lands on small firms, solos, junior drafters, who are least able to pay, while capitalized buyers of compliance capture the gain." — Rule 13 (paired dashes); same claim, reordered so no dash is needed.

No other patterns fired: no AI vocabulary (Rule 7), no chatbot or sycophantic phrases, no hedge stacks beyond the sourcing-bearing "may" inside protected quotations, no curly quotes, no boldface or decorative-emoji tells in parts 1-7, no abstract metaphor nouns beyond plain business usage ("margin squeeze", "price-axis"). "Leverage" appears only inside a protected quotation in part 7.

(c) Changes wanted but refused (protected):

- Title heading em dash ("Displaced — Further input memo"): headings protected.
- Preamble sentence before part (1) ("Branch 3b is taken as premise"): editing scope is parts 1-7 only; also "assumed" framing protected.
- Part 5 quoted Opinion 512 text "output—without an appropriate degree ... output—could violate": text inside quotation marks protected.
- Part 7 quoted pass-2 line "Skipped: **3b** — the privilege split ...": text inside quotation marks protected.
- Part 2 arrow chain wording and step order, "our inference" parentheticals, and all "not established" claims: protected.
- Colon in "the decisive fact:" and "Who pays:": kept; Rule 14 allows colons that introduce a list or statement rather than acting as mid-sentence connectors.

(d) Gate: `python3 -m scripts.ars_portable check-memo --memo process/setup-2026-12-10-scenario-3b-persona-input/edited/displaced/polish-v4/unslop.md --receipt process/setup-2026-12-10-scenario-3b-persona-input/edited/displaced/receipt-v4.json` -> exit 0 (passed: true; all five checks ok). No change needed to be undone.
