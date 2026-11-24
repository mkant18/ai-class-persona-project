# Manual chamber transport

Version 1.0.0, 19 October 2026. Michael is sole author. This is the Stage 2 file contract for a synthetic protocol fixture. Implementation: `python -m scripts.chamber_manual`. Broker: [`chamber-runtime.md`](chamber-runtime.md). Run-manifest field: [`chamber-artifacts.md`](chamber-artifacts.md).

## What this is

The coordinator exports one phase-authorized prompt as files, receives a text body back, checks it, and posts it through the existing `BrokerRuntime`. The coordinator owns the case store, the ledger, and every session token. Participants do not read or write the checkout.

Use it for preparation and transport checks with Python, Git, and text files. No host subagent API is required.

## What this is not

- **Not a Cursor subagent.** Shared-workspace subagents have the parent's tools. A stage directory is a file handoff. `cursor_subagent` is `false` on every envelope. Shipping or importing a stage does not isolate a persona.
- **Not a secure run.** `isolation_receipt` is JSON `null` on export and must stay `null` on import. `secure_claim` is `false`. This path does not call `secure-start`, does not change the `BrokerRuntime` fail-closed gate, and does not admit secure mode. `BrokerRuntime` still opens only with `mode="protocol"`.
- **Not an implicit instruction-only trial.** Moving a run manifest to `instruction-only` requires `authorization_ref`, a non-empty id for Michael's explicit choice. The field is not an isolation receipt.

## Commands

From the repository root, against an existing protocol store:

```bash
python -m scripts.chamber_manual export-stage \
  --store .chamber-runtime/manual-fixture/store \
  --out .chamber-runtime/manual-fixture/stages/initial-fixture-a \
  --actor fixture-a \
  --packet packet.txt \
  --card card.txt \
  --run-id synthetic-manual-001

python -m scripts.chamber_manual import-stage \
  --store .chamber-runtime/manual-fixture/store \
  --stage-dir .chamber-runtime/manual-fixture/stages/initial-fixture-a \
  --body returned-body.txt

python -m scripts.chamber_manual set-mode \
  --manifest run-manifest.json \
  --mode instruction-only \
  --authorization-ref michael-YYYY-MM-DD-choice
```

`export-stage` and `import-stage` reopen the store with `mode="protocol"`. `set-mode` edits only the run manifest. It does not open the broker.

Omit `--authorization-ref` except when `--mode instruction-only` is intentional. Other manifest modes (`protocol`, `synthetic`, `non-secure-authorized`) reject a stray ref so the field cannot be mistaken for a general approval stamp.

## Stage directory

`export-stage` creates a new directory and writes:

| File | Role |
| --- | --- |
| `envelope.json` | Frozen identity, phase, round, hashes, request id |
| `prompt.txt` | Text the operator may hand off |
| `packet.txt` | Exact packet bytes |
| `card.txt` | Exact card bytes |
| `README.md` | States that this is not a subagent and not a secure run |

The directory must not contain the coordinator key or a session bearer token. `import-stage` adds `body.txt` and `stage-receipt.json` after a successful post. The coordinator store gains `manual-transport.jsonl` (request id, actor, phase, round, event id, `replay`, `isolation_receipt: null`, `secure_claim: false`). That ledger is not a second protocol engine.

### Envelope

`kind` is `chamber-manual-stage`. `schema_version` matches `scripts.chamber_schema.SCHEMA_VERSION` (1.0.0). Required transport fields:

- `run_id`, `request_id` (1–128 characters), `actor`, `role` (`justice` or `clerk`)
- `phase`, `round` (integer), `stage`, `channel`, `submission_kind`
- `packet_hash`, `card_hash`, `prompt_sha256` (SHA-256 hex of the raw file bytes)
- `isolation_receipt`: `null`
- `mode`: a run-manifest mode
- `authorization_ref`: string only when `mode` is `instruction-only`; otherwise `null`
- `secure_claim`: `false`
- `cursor_subagent`: `false`
- `transport`: `manual-files`

Default `request_id` is `manual:{run_id}:{phase}:{round}:{actor}` so a retry names the same broker operation and a later phase does not reuse it.

Hashes are SHA-256 of the file bytes, not of a newline-normalized string. The prompt is UTF-8 and includes the notice, question, card, and packet.

## Checks before accept

Import rejects the file **before** `BrokerRuntime.call` when any of these fail. The request id stays unused, so a corrected file can still be imported.

1. Envelope kind and schema version, manual-files transport, nonblank run id, integer round, actor and matching role, stage equal to phase, and fixed prompt/card/packet filenames.
2. `isolation_receipt` is present and `null`. `secure_claim` and `cursor_subagent` are `false`.
3. `mode` is a manifest mode. `instruction-only` has a non-blank `authorization_ref`. `secure` is refused.
4. `packet.txt`, `card.txt`, and `prompt.txt` match the envelope hashes.
5. The body contains each of `Position`, `Mechanism`, `Strongest objection`, `Evidence limits`, and `Methods` as text (the same substring rule as `chamber_launch`). Methods must be able to name inputs seen, tools used, and that isolation is unverified. The checker does not score that prose; it requires the heading to be present.
6. Broker `phase` and `round` equal the envelope. Import does not call `advance`.
7. `channel` and `submission_kind` match what the current phase allows.
8. The complete prospective stage receipt passes its schema, and any existing `body.txt` exactly matches the returned bytes. These checks happen before issuing a session or consuming the request id.

Allowed posts:

| Broker phase | Justice | Clerk |
| --- | --- | --- |
| `initial` | kind `initial`, private chamber | kind `clerk-note`, owning justice's chamber |
| `memorandum` | kind `memorandum`, private chamber | refused |
| `argument` | kind `argument`, `MAIN_Chamber` | refused |

Ballot, tally, and briefs stay on the broker API. Manual import does not post during those phases.

Phase advance stays `coordinator_call(..., "advance")` on the broker. The broker already refuses to leave `initial` until every justice and clerk has submitted, and refuses to leave `memorandum` or `argument` until every justice has submitted for that round. Export only writes a stage for the phase the broker is in now, so a memorandum packet cannot be issued while the initial barrier is open.

After the file checks, the coordinator issues a phase-bound session inside the process and calls `post`. The bearer token is not written to the stage directory.

A passing import writes a schema-valid stage receipt (`schemas/chamber-stage-receipt.schema.json`) with `isolation_receipt: null`, `completion_state: pass`, and `filing_status: pending`. Pending is not synced filing.

## Idempotency

Import uses the envelope `request_id` as the broker request id. `BrokerRuntime._invoke` stores one outcome per `(actor, request_id)`:

- The same `post` operation and parameters return the stored event id and do not append a second accepted operation. Import reports `replay: true`. The payload fingerprint is SHA-256 of the UTF-8 JSON array `[operation, params]` with `sort_keys=True` (the broker's own fingerprint, not a second rule).
- The same request id with a different body raises `Request ID reused with different payload`. The stored success is kept. Importing the original body again replays it.
- A second request id for an actor who already submitted in that phase is a broker duplicate rejection. That rejection is stored under the new request id.

Retries of an identical body are safe. Editing the body and reusing the request id is not a revision channel; mint a new request id only for a new broker operation, which the phase rules may still reject as a duplicate submission.

An I/O failure while saving the accepted body or receipt can still follow a successful broker post. Preserve the files and broker journal; retry the identical envelope/body to recover the saved event id and finish the receipt without another post. A conflicting existing body is rejected before broker access.

## `authorization_ref`

`set-mode --mode instruction-only` writes `authorization_ref` onto the run manifest and then validates `chamber-run-manifest.schema.json`. Without the ref, the command exits nonzero and leaves the file unchanged. The schema lists the field as optional so existing `protocol` and `synthetic` manifests stay valid at `schema_version` 1.0.0. The cross-field rule (instruction-only requires the ref) lives in `advance_mode`, because a missing field is legal for every other mode.

Setting the manifest to `instruction-only` does not change `BrokerRuntime`, does not set `isolation_receipt`, and does not authorize a secure discussion. Michael's choice is the ref. This document does not supply one.

## Tests

`tests/test_chamber_manual.py` builds a three-justice synthetic store, exports and imports initial justice and clerk bodies through files, replays the same request id, rejects a changed body, rejects a forged next phase, a non-null `isolation_receipt`, a packet or card hash mismatch, and a missing Methods heading, then advances the broker and imports one memorandum. No OAuth and no Docker.

```bash
CHAMBER_SKIP_DOCKER=1 python3 -m unittest tests.test_chamber_manual -v
```

## Limits

Manual import shows that the coordinator accepted a file whose hashes and headings matched. It does not show who wrote the body, that a model lacked tools, or that a container boundary held. Cursor subagents remain collaborators with the parent tool surface. Secure admission stays blocked. Writer assignments, juror exposure, and a first-case question are unchanged (`TAP-CASE-PREREQS`).
