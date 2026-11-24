"""Stdlib JSON Schema validation for chamber artifact manifests (subset)."""

from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path
from typing import Any

SCHEMA_VERSION = "1.0.0"
PROTOCOL_ID = "chamber-v0.2"
SHA256_HEX = re.compile(r"^[a-f0-9]{64}$")
SECURITY_CLAIM_KEYS = (
    "secure",
    "isolated",
    "isolated_end_to_end",
    "isolation_verified",
)
INSTRUCTION_ONLY_AUTHORIZATION = "instruction_only_authorization"
FILING_RECEIPTS = "filing_receipts"
FILING_RECEIPT_FIELDS = ("notion_readback", "git_publication")

SCHEMA_RUN_MANIFEST = "chamber-run-manifest.schema.json"
SCHEMA_STAGE_RECEIPT = "chamber-stage-receipt.schema.json"
SCHEMA_CAPABILITY_REPORT = "coordinator-capability-report.schema.json"


def schemas_dir(root: Path | None = None) -> Path:
    base = root if root is not None else Path(__file__).resolve().parents[1]
    return Path(base) / "schemas"


def load_schema(name: str, root: Path | None = None) -> dict:
    path = schemas_dir(root) / name
    if not path.is_file():
        raise FileNotFoundError(f"Schema not found: {path}")
    return json.loads(path.read_text(encoding="utf-8"))


def _type_matches(value: Any, expected: str) -> bool:
    if expected == "string":
        return isinstance(value, str)
    if expected == "integer":
        return isinstance(value, int) and not isinstance(value, bool)
    if expected == "number":
        return isinstance(value, (int, float)) and not isinstance(value, bool)
    if expected == "boolean":
        return isinstance(value, bool)
    if expected == "object":
        return isinstance(value, dict)
    if expected == "array":
        return isinstance(value, list)
    if expected == "null":
        return value is None
    return False


def _validate(value: Any, schema: dict, path: str, errors: list[str]) -> None:
    if "const" in schema and value != schema["const"]:
        errors.append(f"{path}: expected const {schema['const']!r}")
        return

    if "enum" in schema and value not in schema["enum"]:
        errors.append(f"{path}: value not in enum")
        return

    if "type" in schema:
        types = schema["type"] if isinstance(schema["type"], list) else [schema["type"]]
        if not any(_type_matches(value, t) for t in types):
            errors.append(f"{path}: expected type {types}, got {type(value).__name__}")
            return

    if isinstance(value, str):
        if "minLength" in schema and len(value) < schema["minLength"]:
            errors.append(f"{path}: string shorter than minLength")
        if "maxLength" in schema and len(value) > schema["maxLength"]:
            errors.append(f"{path}: string longer than maxLength")
        if "pattern" in schema and not re.fullmatch(schema["pattern"], value):
            errors.append(f"{path}: pattern mismatch")

    if isinstance(value, (int, float)) and not isinstance(value, bool):
        if "minimum" in schema and value < schema["minimum"]:
            errors.append(f"{path}: below minimum")
        if "maximum" in schema and value > schema["maximum"]:
            errors.append(f"{path}: above maximum")

    if isinstance(value, dict):
        properties = schema.get("properties", {})
        additional = schema.get("additionalProperties", True)
        if additional is False:
            extra = set(value) - set(properties)
            if extra:
                errors.append(f"{path}: additional properties not allowed: {sorted(extra)}")
        elif isinstance(additional, dict):
            for key, item in value.items():
                if key not in properties:
                    _validate(item, additional, f"{path}.{key}", errors)
        for key in schema.get("required", []):
            if key not in value:
                errors.append(f"{path}: missing required property {key!r}")
        for key, subschema in schema.get("properties", {}).items():
            if key in value:
                _validate(value[key], subschema, f"{path}.{key}", errors)

    if isinstance(value, list):
        if "minItems" in schema and len(value) < schema["minItems"]:
            errors.append(f"{path}: fewer than minItems")
        item_schema = schema.get("items")
        if item_schema:
            for index, item in enumerate(value):
                _validate(item, item_schema, f"{path}[{index}]", errors)


def validate_instance(instance: Any, schema: dict) -> list[str]:
    errors: list[str] = []
    _validate(instance, schema, "$", errors)
    return errors


def _nonempty_str(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _filing_receipts_complete(receipts: Any) -> bool:
    if not isinstance(receipts, dict) or not receipts:
        return False
    return all(_nonempty_str(receipts.get(key)) for key in FILING_RECEIPT_FIELDS)


def _instruction_only_authorized(instance: dict) -> bool:
    return _nonempty_str(instance.get(INSTRUCTION_ONLY_AUTHORIZATION)) or _nonempty_str(
        instance.get("authorization_ref")
    )


def _run_manifest_contract_errors(instance: Any) -> list[str]:
    if not isinstance(instance, dict):
        return []
    errors: list[str] = []
    claimed = sorted(key for key in SECURITY_CLAIM_KEYS if key in instance)
    if claimed:
        errors.append(f"$: security-claim keys are not allowed: {claimed}")
    if instance.get("mode") == "instruction-only" and not _instruction_only_authorized(
        instance
    ):
        errors.append(
            "$: mode instruction-only requires non-empty "
            "instruction_only_authorization or authorization_ref"
        )
    if instance.get("filing_status") == "synced" and not _filing_receipts_complete(
        instance.get(FILING_RECEIPTS)
    ):
        errors.append(
            "$: filing_status synced requires filing_receipts with non-empty "
            "notion_readback and git_publication"
        )
    return errors


def _stage_receipt_contract_errors(instance: Any) -> list[str]:
    if not isinstance(instance, dict):
        return []
    if instance.get("completion_state") != "pass":
        return []
    digest = instance.get("output_sha256")
    if isinstance(digest, str) and SHA256_HEX.fullmatch(digest):
        return []
    return ["$: completion_state pass requires output_sha256 to be a 64-character hex digest"]


def validate_document(schema_name: str, instance: Any, root: Path | None = None) -> list[str]:
    schema = load_schema(schema_name, root)
    errors = validate_instance(instance, schema)
    if schema_name == SCHEMA_RUN_MANIFEST:
        errors.extend(_run_manifest_contract_errors(instance))
    elif schema_name == SCHEMA_STAGE_RECEIPT:
        errors.extend(_stage_receipt_contract_errors(instance))
    return errors


def question_sha256(question: str) -> str:
    return hashlib.sha256(question.encode("utf-8")).hexdigest()


def implementation_sha256(digest: dict[str, str]) -> str:
    payload = json.dumps(digest, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def build_run_manifest(
    *,
    run_id: str,
    mode: str,
    question: str,
    filing_status: str = "pending",
    case: str | None = None,
    roster: list[str] | None = None,
    roster_card_version: str | None = None,
    software_test: bool = False,
    provider: str | None = None,
    model: str | None = None,
    host_version: str | None = None,
    evidence_sha256: str | None = None,
    implementation: dict[str, str] | None = None,
    legacy_mode_label: str | None = None,
    instruction_only_authorization: str | None = None,
    filing_receipts: dict | None = None,
    extra: dict | None = None,
) -> dict:
    if extra:
        claimed = sorted(set(extra) & set(SECURITY_CLAIM_KEYS))
        if claimed:
            raise ValueError(f"run manifest must not claim security via keys {claimed}")
    if mode == "instruction-only" and not _nonempty_str(
        instruction_only_authorization
    ) and not (extra and _nonempty_str(extra.get("authorization_ref"))):
        raise ValueError(
            "mode instruction-only requires instruction_only_authorization or authorization_ref"
        )
    if filing_status == "synced" and not _filing_receipts_complete(filing_receipts):
        raise ValueError(
            "filing_status synced requires filing_receipts with notion_readback and git_publication"
        )
    manifest: dict = {
        "schema_version": SCHEMA_VERSION,
        "run_id": run_id,
        "protocol_id": PROTOCOL_ID,
        "mode": mode,
        "question_sha256": question_sha256(question),
        "filing_status": filing_status,
        "software_test": software_test,
        "provider": provider,
        "model": model,
    }
    if case:
        manifest["case"] = case
    if roster is not None:
        manifest["roster"] = roster
    if roster_card_version:
        manifest["roster_card_version"] = roster_card_version
    if host_version:
        manifest["host_version"] = host_version
    if evidence_sha256:
        manifest["evidence_sha256"] = evidence_sha256
    if implementation:
        manifest["implementation_sha256"] = implementation_sha256(implementation)
    if legacy_mode_label:
        manifest["legacy_mode_label"] = legacy_mode_label
    if instruction_only_authorization:
        manifest[INSTRUCTION_ONLY_AUTHORIZATION] = instruction_only_authorization
    if filing_receipts is not None:
        manifest[FILING_RECEIPTS] = filing_receipts
    if extra:
        manifest.update(extra)
    return manifest


def build_stage_receipt(
    *,
    run_id: str,
    attempt_id: str,
    stage: str,
    role: str,
    actor: str,
    prompt_path: str,
    prompt_sha256: str,
    completion_state: str,
    filing_status: str = "pending",
    output_path: str | None = None,
    output_sha256: str | None = None,
    provider: str | None = None,
    model: str | None = None,
    host_version: str | None = None,
    isolation_receipt: str | None = None,
    error_class: str | None = None,
    card_hash: str | None = None,
    packet_hash: str | None = None,
    transcript_hash: str | None = None,
) -> dict:
    return {
        "schema_version": SCHEMA_VERSION,
        "run_id": run_id,
        "attempt_id": attempt_id,
        "stage": stage,
        "role": role,
        "actor": actor,
        "prompt_path": prompt_path,
        "prompt_sha256": prompt_sha256,
        "output_path": output_path,
        "output_sha256": output_sha256,
        "card_hash": card_hash,
        "packet_hash": packet_hash,
        "transcript_hash": transcript_hash,
        "provider": provider,
        "model": model,
        "host_version": host_version,
        "isolation_receipt": isolation_receipt,
        "completion_state": completion_state,
        "error_class": error_class,
        "filing_status": filing_status,
    }
