# Chamber artifact schemas

Version 1.0.0, 19 October 2026. Machine-readable contracts live in [`schemas/`](../schemas/). Validation: `python -m scripts.chamber_schema` is internal; use `scripts/chamber_schema.validate_document` from tests and emitters.

## Files

| Schema | Purpose |
| --- | --- |
| `chamber-run-manifest.schema.json` | Case/run level: protocol ID, mode, question hash, backend slots, filing status |
| `chamber-stage-receipt.schema.json` | Per dispatch: paths, SHA-256, attempt ID, completion state |
| `coordinator-capability-report.schema.json` | `project_doctor` JSON output |

Current `schema_version` for all three: **1.0.0** (`scripts/chamber_schema.SCHEMA_VERSION`).

New offline agent-stage bundles and supervisor journals are separate versioned contracts described in [agent infrastructure](agent-infrastructure.md). `agent-qualification.schema.json` version **1.0.0** applies only to the new diagnostic receipt, validated at write time. It requires separate relay/gateway/provider evidence and `secure_admission: blocked`; it cannot migrate old receipts or authorize execution. Historical chamber schemas/archives remain unchanged.

## Versioning policy

- Bump **patch** (1.0.x) for optional fields and tighter checks on new emits.
- Bump **minor** (1.x.0) for new required fields on **new** runs only.
- Bump **major** (x.0.0) only when breaking required fields or enum semantics; never auto-migrate historical `process/` bytes.

Pre-schema archives are `legacy_pre_schema`. They are not re-validated. `process/chamber01/run-004/manifest.json` is one of those archives and stays byte-for-byte. `additionalProperties: true` keeps ordinary legacy keys on **new** manifests (`clerks`, `driver_sha256`, limits). That allowance does not make a pre-schema file a valid current manifest.

Validate **new** emits at write time with `validate_document`. Do not re-validate completed historical archives unless reproducing a run.

## Modes (`chamber-run-manifest`)

| Value | Meaning |
| --- | --- |
| `protocol` | Broker/software tests without secure worker claim |
| `instruction-only` | Michael explicitly authorized non-isolated persona trial. New manifests require a non-empty authorization reference: `instruction_only_authorization` (a path or decision id) or `authorization_ref` (recorded by `scripts.chamber_manual.advance_mode`). The subset validator has no if/then; `validate_document` enforces this. |
| `non-secure-authorized` | Authorized simulation (e.g. chamber01) |
| `synthetic` | Infrastructure synthetic fixture |

`legacy_mode_label` preserves human-readable strings from earlier manifests.

`authorization_ref` is an optional run-manifest string recorded by `scripts.chamber_manual.advance_mode` when a manifest is advanced to instruction-only; it satisfies the same authorization requirement as `instruction_only_authorization`. It is not an isolation receipt and does not open secure mode.

## Filing status

`pending` | `partial` | `synced` — coordinator sets. Default is `pending`. `synced` is valid only when `filing_receipts` is a non-empty object with non-empty `notion_readback` and `git_publication` strings (Notion read-back and Git publication). Live GitBook stays a separate check. See [`notion-process.md`](notion-process.md).

New manifests must not include security-claim keys: `secure`, `isolated`, `isolated_end_to_end`, `isolation_verified`.

Stage receipts may set `output_sha256` to null when there is no output. `completion_state: pass` requires a 64-character hex `output_sha256`.

## Credentials

Never place tokens, session capabilities, or OAuth material in manifests, prompts archived for publication, or stdout bundles.
