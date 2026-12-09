# Portable research skill: ARS deep-research for any model or provider

`scripts/ars_portable.py` lets any model, agent or provider use the same pinned academic-research-skills (ARS) `deep-research` skill that the Claude Code persona runs load as a plugin. It was added on 9 Dec 2026 at Michael's request, together with the looser SOP rule 1 (`docs/sop-three-shocks-multi-agent.md`). NON-SECURE research tooling. It changes nothing in `scripts/chamber_shocks.py` or its gate, and persona memos still come only from local Qwen 4.

## What stays the same as the plugin route

- **Same skill, same commit.** Every command refuses to run unless the checkout is commit `140a4d60ec045f841b12718bf68f77cb14a1a4bc` with no local edits (the same check `chamber_shocks` uses).
- **Same resolver code.** Lookups use the skill's own `crossref_client`, `openalex_client`, `semantic_scholar_client` and `arxiv_client`, imported from the pinned checkout and nowhere else. Their matching rules (DOI-with-title check, exact-title gate) are the skill's, not ours.
- **Same bar.** At least two different resolvers must answer, the memo needs Citations and Methods sections, and every link must carry `verified` or `unverified`.

## What the portable route adds

- **A hashed protocol bundle** for models that cannot load plugins. `protocol` writes the quick-mode files unedited (the skill file, the four agents quick mode uses, the brief template, the four resolver protocols and the source-quality rubric, about 196 KB), each with its sha256, plus a short preamble on what to do where the text names Claude-only tools.
- **A receipt** for each citation check. `verify` records, per reference, what each resolver answered (or its error, such as a Semantic Scholar 429), the link's HTTP status and page title, and a verdict: `verified` when at least one resolver matched or the link answered 2xx, else `unverified`. The receipt carries the commit and its own sha256.
- **A stricter memo gate.** `check-memo` fails if the receipt was edited, is from another commit, has fewer than two resolvers answering, if a link in the memo is missing from the receipt, or if the memo marks a link `verified` that the receipt calls `unverified`.

## How to use it (any agent)

```
python -m scripts.ars_portable check                                   # pin and clean tree
python -m scripts.ars_portable protocol --out ars-quick-protocol.txt   # give this to the model as instructions
# the model writes refs.json: [{"id": "E1", "title": "...", "year": 2024, "doi": "10....", "url": "https://..."}]
python -m scripts.ars_portable verify --refs refs.json --out receipt.json
# the model writes the memo, copying each verdict from receipt.json into its Citations table
python -m scripts.ars_portable check-memo --memo memo.md --receipt receipt.json   # exit 0 = passed, 2 = failed
```

Add `--ars-dir PATH` before the command if the checkout is not at `~/.ars/academic-research-skills`. Keep `receipt.json` and the `check-memo` output next to the memo, and cite the receipt hash in Methods: "followed the ARS deep-research protocol (quick mode) at 140a4d6 via ars_portable; receipt sha256 ...".

## Limits

- The protocol's multi-agent steps run inside whatever model you use; nothing checks that the model followed them. The receipt and gate check the citation work only.
- `verified` means indexed or reachable, not that the source says what the memo claims. Human checking is still required.
- Only titles, DOIs and URLs leave the machine. Semantic Scholar often rate-limits without a key; that is recorded as an error, not as "not found".
- Live check on 9 Dec 2026: four references gave Dahl et al. 2024 and Brynjolfsson et al. 2025 matched on all four resolvers, the Thoughtworks link live (200), and ABA Opinion 512 unverified (no index match; Semantic Scholar rate-limited). Tests: `tests/test_ars_portable.py`.
