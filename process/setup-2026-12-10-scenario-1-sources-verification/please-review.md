# Please review — source content not confirmed (Scenario 1 v0.9)

Date: 2026-12-10. Companion to `process/setup-2026-12-10-scenario-1-sources-verification.md`.

**Bottom line.** The content check was run, but only by model-run auditors (four Claude Sonnet 5.5 sub-agents, reports `audit-A.md`–`audit-D.md`). No human has read any source. The ARS resolver "verified" status means only that a resolver matched or the link answered; it does not show that a source says what a memo claimed. Items below are where publishers blocked access or the read was partial, so the claim-versus-source check is **not confirmed**.

## A. Abstract-only reads (full text never seen; body claims unconfirmed)

| S-id | Source | What blocked / was read | What to confirm |
|---|---|---|---|
| S11 | Masanet et al., Science | Science returned 403. Read Crossref and Semantic Scholar abstract only. | Body figures and the "measured policy object" gloss. |
| S12 | Strubell et al., ACL | ACL Anthology abstract only (as summarised by the fetcher). | Figures and numbers cited in the memo. |
| S13 | Li et al., "Thirsty" | arXiv abstract only. | Water-use figures in the body. |
| S15 | Amoore, SAGE | SAGE returned 403. Crossref/Semantic Scholar abstract only. Year in refs.json is 2016; print issue is 2018. | Body argument; the year; the "reorders sovereignty" gloss. |
| S19 | Detection-tools test, Int'l J. Educational Integrity | Springer/BMC blocked. Only the arXiv abstract page (2306.15666) read. | Whether a peer-reviewed version exists and matches the preprint. |
| S20 | Detection tools, Current Med. Res. Opin. | tandfonline 403, PubMed cookie wall. Europe PMC (PMID 38265047) abstract only, paraphrased by the fetcher, not quoted. Full text is subscription-only. | The numbers in the memo against the full paper. |

## B. Blocked at the official source; read through a substitute

| S-id | Source | Substitute used | What to confirm |
|---|---|---|---|
| S01 | ABA Formal Opinion 512 | americanbar.org returned 403. Full text (56,844 chars) read from the ACC-hosted PDF (S21). | That the ACC copy is identical to the ABA original. |
| S14 | Power Hungry Processing (FAccT) | ACM DOI page 403. Full arXiv PDF 2311.16863 read. | That the FAccT version matches the arXiv text. Authors (Luccioni, Jernite, Strubell) were added from my own knowledge, not from a receipt. Please confirm. |
| S05 | NALP lateral research (Bulletin page) | WebFetch 403. Page read via curl; PDF read. | Low risk; confirm the +44% / +11% split by firm size. |
| S09, S10 | National Jurist articles | WebFetch 403. Read via curl as stripped HTML. | Low risk; confirm quotes in context. |

## C. Read only through a model-processed extract

| S-id | Source | Limit |
|---|---|---|
| S02 | Dahl et al., OUP | Article page read as an extract. Author list and volume/issue formatting not separately confirmed. |
| S03 | Crosby blog | Extract only. crosbylegal.com 301-redirects to crosby.ai. The NYT article it refers to was not read. $5M policy is the company's own claim. |
| S06 | Thomson Reuters Q3 2026 index | Extractor only. PDF and figures not inspected. |
| S07 | Thoughtworks, Jev | Extract only (run three times, consistent). |
| S08 | Thomson Reuters Aug 2025 release | Two WebFetch extractions, not a raw page read. |

## D. Other gaps

- **S17:** the LawNext article was read in full. The underlying study ("The Invisible Clerk", Liu, Liao, Saebo, Henderson; blog post, paper forthcoming) was **not** read.
- **S04–S06 and S21** are locators I found during the audit; they are not in the personas' original receipts. Please confirm they are the intended documents.
- **Three reworded sentences in v0.9** (E7 sentence; E1/E3–E6 status sentence; L1 "energy and carbon"). See `v0.8-to-v0.9-text-diff.txt`. Please confirm or revert.
- **Overstated claims in the memos** are flagged in the v0.9 footnotes (S01, S02, S03, S05, S06, S07, S08, S10, S11, S14–S17). The analysis text still repeats some persona phrasing; your disposition is pending.
- **Coverage tiers.** Full-text reads: S01 (via mirror), S04, S05, S09, S10, S14, S16, S17 article, S18. Extractor-level: S02, S03, S06, S07, S08. Abstract-only: S11, S12, S13, S15, S19, S20.

## E. Disposition (Michael)

Nothing is dispositioned. Each retained claim still needs your retain / revise / reject decision per AGENTS.md.
