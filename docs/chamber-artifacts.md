# Chamber artifact schemas

Version 1.0.0, 19 October 2026. Machine-readable contracts live in [`schemas/`](../schemas/). Validation: `python -m scripts.chamber_schema` is internal; use `scripts/chamber_schema.validate_document` from tests and emitters.

## Files

| Schema | Purpose |
| --- | --- |
| `chamber-run-manifest.schema.json` | Case/run level: protocol ID, mode, question hash, backend slots, filing status |
| `chamber-stage-receipt.schema.json` | Per dispatch: paths, SHA-256, attempt ID, completion state |
| `coordinator-capability-report.schema.json` | `project_doctor` JSON output |

Current `schema_version` for all three: **1.0.0** (`scripts/chamber_schema.SCHEMA_VERSION`).

## Versioning policy

- Bump **patch** (1.0.x) for optional fields with defaults; old manifests remain valid if `additionalProperties` allows legacy keys.
- Bump **minor** (1.x.0) for new required fields on **new** runs only; label pre-change directories `legacy_pre_schema` in process records.
- Bump **major** (x.0.0) only when breaking required fields or enum semantics; never auto-migrate historical `process/` bytes.

Validate **new** emits at write time. Do not re-validate completed historical archives unless reproducing a run.

## Modes (`chamber-run-manifest`)

| Value | Meaning |
| --- | --- |
| `protocol` | Broker/software tests without secure worker claim |
| `instruction-only` | Michael explicitly authorized non-isolated persona trial. `authorization_ref` must be a non-empty string. `scripts.chamber_manual.advance_mode` refuses the mode without that field. |
| `non-secure-authorized` | Authorized simulation (e.g. chamber01) |
| `synthetic` | Infrastructure synthetic fixture |

`legacy_mode_label` preserves human-readable strings from earlier manifests.

`authorization_ref` is an optional run-manifest string (patch addition, 2026-10-19). `schema_version` stays **1.0.0** because the field is not required and older manifests remain valid. It records Michael's instruction-only authorization artifact. It is not an isolation receipt and does not open secure mode.

## Filing status

`pending` | `partial` | `synced` — coordinator sets; synced only after Notion read-back **and** Git publication receipts per [`notion-process.md`](notion-process.md).

## Credentials

Never place tokens, session capabilities, or OAuth material in manifests, prompts archived for publication, or stdout bundles.
