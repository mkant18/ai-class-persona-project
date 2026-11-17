import json
import unittest
from pathlib import Path

from scripts.chamber_schema import (
    SCHEMA_CAPABILITY_REPORT,
    SCHEMA_RUN_MANIFEST,
    SCHEMA_STAGE_RECEIPT,
    build_run_manifest,
    build_stage_receipt,
    load_schema,
    validate_document,
    validate_instance,
)

FIXTURES = Path(__file__).resolve().parent / "fixtures" / "schemas"


class ChamberSchemaTests(unittest.TestCase):
    def test_load_all_schemas(self):
        for name in (
            SCHEMA_RUN_MANIFEST,
            "chamber-stage-receipt.schema.json",
            SCHEMA_CAPABILITY_REPORT,
        ):
            schema = load_schema(name)
            self.assertEqual(schema["type"], "object")

    def test_valid_run_manifest_fixture(self):
        data = json.loads((FIXTURES / "valid-run-manifest.json").read_text(encoding="utf-8"))
        errors = validate_document(SCHEMA_RUN_MANIFEST, data)
        self.assertEqual(errors, [])

    def test_invalid_run_manifest_fixture(self):
        data = json.loads((FIXTURES / "invalid-run-manifest.json").read_text(encoding="utf-8"))
        errors = validate_document(SCHEMA_RUN_MANIFEST, data)
        self.assertTrue(errors)

    def test_valid_capability_report_fixture(self):
        data = json.loads((FIXTURES / "valid-capability-report.json").read_text(encoding="utf-8"))
        errors = validate_document(SCHEMA_CAPABILITY_REPORT, data)
        self.assertEqual(errors, [])

    def test_build_run_manifest_validates(self):
        manifest = build_run_manifest(
            run_id="self-test",
            mode="protocol",
            question="SYNTHETIC",
            software_test=True,
        )
        errors = validate_document(SCHEMA_RUN_MANIFEST, manifest)
        self.assertEqual(errors, [])

    def test_additional_properties_allowed_on_run_manifest(self):
        manifest = build_run_manifest(
            run_id="x",
            mode="synthetic",
            question="Q",
            extra={"driver_sha256": "b" * 64, "clerks": {"clerk-a": "justice-a"}},
        )
        errors = validate_document(SCHEMA_RUN_MANIFEST, manifest)
        self.assertEqual(errors, [])

    def test_default_stage_receipt_validates_and_pass_requires_hash(self):
        receipt = build_stage_receipt(
            run_id="r",
            attempt_id="a1",
            stage="initial",
            role="fixture",
            actor="coordinator",
            prompt_path="prompts/example.md",
            prompt_sha256="a" * 64,
            completion_state="pending",
        )
        self.assertIsNone(receipt["output_sha256"])
        self.assertEqual(validate_document(SCHEMA_STAGE_RECEIPT, receipt), [])
        receipt["completion_state"] = "pass"
        self.assertTrue(validate_document(SCHEMA_STAGE_RECEIPT, receipt))
        receipt["output_sha256"] = "not-a-hash"
        self.assertTrue(validate_document(SCHEMA_STAGE_RECEIPT, receipt))
        receipt["output_sha256"] = "b" * 64
        self.assertEqual(validate_document(SCHEMA_STAGE_RECEIPT, receipt), [])

    def test_tier_commands_value_must_be_array(self):
        data = json.loads((FIXTURES / "valid-capability-report.json").read_text(encoding="utf-8"))
        data["tier_commands"] = {"0": "not-an-array"}
        errors = validate_document(SCHEMA_CAPABILITY_REPORT, data)
        self.assertTrue(errors)

    def test_capability_report_schema_accepts_quick(self):
        data = json.loads((FIXTURES / "valid-capability-report.json").read_text(encoding="utf-8"))
        for quick in (True, False):
            data["quick"] = quick
            self.assertEqual(validate_document(SCHEMA_CAPABILITY_REPORT, data), [])

    def test_security_claim_keys_fail_validation(self):
        base = build_run_manifest(run_id="x", mode="protocol", question="Q", software_test=True)
        for key, value in (("secure", True), ("isolated_end_to_end", "passed")):
            manifest = dict(base)
            manifest[key] = value
            self.assertTrue(validate_document(SCHEMA_RUN_MANIFEST, manifest), key)
        with self.assertRaises(ValueError):
            build_run_manifest(
                run_id="x",
                mode="protocol",
                question="Q",
                extra={"secure": True},
            )

    def test_instruction_only_requires_authorization_reference(self):
        missing = build_run_manifest(run_id="x", mode="protocol", question="Q")
        missing["mode"] = "instruction-only"
        self.assertTrue(validate_document(SCHEMA_RUN_MANIFEST, missing))
        allowed = build_run_manifest(
            run_id="x",
            mode="instruction-only",
            question="Q",
            instruction_only_authorization="process/decisions/michael-2026-10-19-instruction-only.md",
        )
        self.assertEqual(validate_document(SCHEMA_RUN_MANIFEST, allowed), [])

    def test_instruction_only_accepts_authorization_ref_alias(self):
        via_extra = build_run_manifest(
            run_id="x",
            mode="instruction-only",
            question="Q",
            extra={"authorization_ref": "michael-2026-10-19-instruction-only-synthetic"},
        )
        self.assertEqual(validate_document(SCHEMA_RUN_MANIFEST, via_extra), [])
        via_advance = dict(via_extra)
        via_advance.pop("authorization_ref")
        via_advance["authorization_ref"] = ""
        self.assertTrue(validate_document(SCHEMA_RUN_MANIFEST, via_advance))

    def test_synced_filing_requires_receipts(self):
        manifest = build_run_manifest(run_id="x", mode="protocol", question="Q")
        manifest["filing_status"] = "synced"
        self.assertTrue(validate_document(SCHEMA_RUN_MANIFEST, manifest))
        manifest["filing_receipts"] = {}
        self.assertTrue(validate_document(SCHEMA_RUN_MANIFEST, manifest))
        synced = build_run_manifest(
            run_id="x",
            mode="protocol",
            question="Q",
            filing_status="synced",
            filing_receipts={
                "notion_readback": "https://app.notion.com/p/example read 2026-10-19",
                "git_publication": "origin/main abcdef",
            },
        )
        self.assertEqual(synced["filing_status"], "synced")
        self.assertEqual(validate_document(SCHEMA_RUN_MANIFEST, synced), [])

    def test_run004_manifest_is_legacy_pre_schema(self):
        path = Path(__file__).resolve().parents[1] / "process" / "chamber01" / "run-004" / "manifest.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        self.assertNotIn("schema_version", data)
        self.assertEqual(data["mode"], "Explicitly approved NON-SECURE simulation")
        errors = validate_document(SCHEMA_RUN_MANIFEST, data)
        self.assertTrue(errors)

    def test_capability_report_rejects_extra_top_level(self):
        schema = load_schema(SCHEMA_CAPABILITY_REPORT)
        data = json.loads((FIXTURES / "valid-capability-report.json").read_text(encoding="utf-8"))
        data["unexpected"] = True
        errors = validate_instance(data, schema)
        self.assertTrue(errors)


if __name__ == "__main__":
    unittest.main()
