# Specialist, evidence, provider and gateway review

Reviewed commit: 3905e48. Date: 2026-11-23 America/New_York. Read-only implementation review; only review artifacts were created. No external retrieval, credential reads, model calls, or production-state edits were performed.

## Findings

### P2 — Reject local-address aliases before fetching research articles

Location: `scripts/chamber_research.py:66-69` (and default redirect transport at lines 53-58).

The safety predicate compares the hostname only to the literal `localhost` and a digit/punctuation regex. It accepts `http://localhost./secret`, `http://[::ffff:127.0.0.1]/secret`, and `http://0x7f000001/secret`. `_article` consequently calls `_get` for these addresses and labels the returned body `page-text`. A search/feed result can therefore cause coordinator-side reads from local services; any matching text can enter the shared research packet. In addition, the default `urllib.request.urlopen` follows redirects without applying this predicate to their targets. Normalize hostnames, reject non-public resolved destinations, and validate every redirect before opening it (or refuse redirects). This is a retained research module; the current registry-backed `chamber_ask` refuses live research, so this is not a demonstrated exploit through today's active chamber command.

Evidence: `specialist-repro.py` uses only a patched `_get`; `specialist-repro-output.json` confirms all three aliases pass and `_article` attempts the localhost-dot fetch. No actual local service was contacted. Existing `tests/test_chamber_ask.py:145-148` covers only straightforward localhost/IP literals.

### P2 — Require the editorial ledger to account for the complete text change

Location: `scripts/support_agents.py:132-140`.

A changed edition needs only a nonempty ledger whose before/after strings appear somewhere in their respective texts. The ledger is never applied or compared against the complete difference. A completion changing `sample` to `study` can also replace `The hiring outlook is unclear.` with `Hiring will double by 2027.` while documenting only the first word substitution; `SupportStore.edit` saves this as an accepted edition. Protected passages and citation checks still pass. The reader's edit record can therefore hide material changes from an author or human reviewer. Generate an authoritative complete diff from the two exact strings, or require an unambiguous patch whose application reconstructs the entire returned edition. Approval remains separate, so the reproduction does not claim automatic publication.

Evidence: `specialist-repro.py` drives the public SupportStore entry point in a temporary directory. `specialist-repro-output.json` records the accepted unsupported text and incomplete ledger.

## Coverage and limits

Inspected complete `specialist_routing.py`, `specialist_adapters.py`, `support_agents.py`, `evidence_index.py`, `provider_adapters.py`, and `chamber_gateway.py`; inspected research orchestration, retrieval guards, excerpt construction and canonicalization in `chamber_research.py`. Read associated support/evidence/provider tests, specialist plan and handoff, role definitions and editorial workflow. Existing research methods were inventoried; external API compatibility was not qualified. No full-suite run in this subtask (coordinator owns it).

Candidate adapters and specialist routes remain unqualified injection seams. The lack of operator integration is explicitly recorded as pending P04-P07 in CORE_DECISIONS and was not misreported as a newly discovered defect. No secure isolation or account qualification is inferred from source inspection.
