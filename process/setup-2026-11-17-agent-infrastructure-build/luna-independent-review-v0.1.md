# Independent implementation review v0.1

Date: 2026-11-17 (America/New_York)

Scope: read-only review of `agent_contract.py`, `prepare_agent_stage.py`, `agent_qualification.py`, the qualification schema, and agent contract/supervisor/broker/qualification tests. No source edits. No provider, credential, discussion, paid call, or secure admission operation.

## Findings

### 1. Contract compilation accepts provider routes that the adapter contract rejects

Severity: medium; no current inference path because the supervisor and factory remain fake-only.

`scripts/agent_contract.py:170-175` checks the adapter name/status and generic fields, but does not apply adapter-specific route validation. A safe offline repro modified the A1 fixture route to `adapter="openrouter"`, `status="candidate"`, `model="auto"`, omitted `upstream`, and retained well-formed common limits. `prepare_bundle` completed and `validate_bundle(bundle, artifact_root)` accepted it. `scripts/provider_adapters.py:canonical_route` rejects the same route because OpenRouter requires an explicit upstream (and separately rejects the ambiguous model alias). This lets the compiler mark an unusable candidate route as a complete frozen bundle; route validation differs between compilation and adapter construction.

Repro output:

```text
compile_adapter= openrouter model= auto upstream_present= False
validate_bundle= openrouter accepted=True
provider_adapter_validation= OpenRouter route requires an explicit upstream
```

### 2. Qualification evaluator treats declared `observed-pass` status plus any hashed file as evidence

Severity: medium; `secure_admission` remains hard-coded to `blocked` and no admission path was found.

`scripts/agent_qualification.py:141-159` checks that every control is labeled `observed-pass` and that each referenced file exists and matches its hash. It does not parse or validate probe output, bind a probe result to the named boundary/control, or require an expected probe version. The same arbitrary file can therefore satisfy every required control.

The existing `tests/test_agent_qualification.py::QualificationTests.test_missing_forged_partial_stale_and_changed_evidence_cannot_admit` demonstrates this: it writes `{"synthetic":"test-only"}`, uses that one reference for every boundary control, and asserts `evaluate_receipt(...) == []`. The evaluator's empty blocker list can be mistaken for completed observation despite only verifying the receipt's declarations and file integrity. It does not open secure admission, but it does not establish that the evidence demonstrates the claims either.

## Resolved in the current source

- `prepare_bundle` now creates the output directory exclusively, so a racing or pre-existing empty destination is not replaced. A completion marker is written after the bundle files are fsynced; validation requires matching marker hashes.
- `validate_bundle` now recompiles from its frozen snapshot and compares the complete dispatch and prompt. When `artifact_root` is supplied, it also checks those definitions against current sources. Omitting `artifact_root` is documented as validating only the historical frozen snapshot, not current qualification.
- Supervisor handoff application verifies a unique prior `broker-applied` attempt and exact durable broker acceptance; compile-time synthetic fixture acceptance alone is not used as durable proof.
- Malformed contract errors are sanitized by the CLI; traversal/symlink definition tests pass.

## Verification

Command:

```text
python -m unittest discover -s tests -p 'test_agent*.py' -v
```

Result: 38 tests passed. This included synthetic supervisor/broker recovery cases and a same-user host-boundary probe using only synthetic files and loopback HTTP. No inference or credential access occurred.

Additional route repro used only the fixture request and a temporary bundle directory; it made no network call and edited no source or fixture.

## Limits and handoff

This review does not establish security readiness or a provider/host qualification. The supervisor still refuses live routes and secure admission remains blocked. Coordinator owns any fixes, final verification, and separate Notion/GitBook filing. This review file is the exact result for coordinator archival; no external destination was written.
