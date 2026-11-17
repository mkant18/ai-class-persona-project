# Registry worker output v0.3

## Position

Made adopted card identity and portable agent definitions stable across LF and CRLF worktrees. Adopted card source files were not modified.

## Mechanism

- `canonical_card_bytes()` normalizes CRLF pairs to LF before hashing or comparing a card with its embedded agent text. Registry cards declare `serialization: "utf-8-lf"`.
- Rewrote the nine portable agent JSON definitions as UTF-8/LF bytes, embedded canonical LF card text, and refreshed each registry `agent_sha256` over exact LF definition bytes.
- Added a test that resolves all nine personas against copied card sets using LF and CRLF line endings and requires identical embedded cards and hashes. Existing content tampering remains rejected.
- The new Builders card SHA-256 is `87b028f4084b7490a4eeec2ed2d3a34196072648212e3d68a0ff2d6f3d87272f`.

## Strongest objection

The JSON definition hashes require the repository to preserve LF bytes across checkout. The current `.gitattributes` now pins `agents/persona-*.json` and `workflows/chamber-personas-v1.json` to LF; effective attributes were confirmed with `git check-attr`.

## Evidence limits

The test used local exported copies and confirmed LF/CRLF equivalence. Effective Git attributes were checked, but a fresh Git checkout was not tested.

## Methods and filing handoff

- Previous records v0.1 and v0.2 remain preserved.
- Changed owned artifacts: `scripts/persona_agents.py`, `agents/persona-registry-v1.json`, nine `agents/persona-*-v0.1.json` definitions, and `tests/test_persona_agents.py`.
- Verification: `python -m unittest tests.test_persona_agents -v` — 5 tests passed. Independent check confirms every exact agent file hash matches `agent_sha256` and each portable definition has LF line endings.
- No adopted persona card files changed. Registry card digest is over UTF-8 bytes after CRLF-to-LF normalization.
- Filing remains coordinator-owned. Publish this v0.3 update as a separate versioned record in Notion and GitBook Process records through the existing Git Sync route. Verify Notion read-back, GitBook repository publication, and live GitBook rendering separately. No destination writes or live verification were performed by this worker.
