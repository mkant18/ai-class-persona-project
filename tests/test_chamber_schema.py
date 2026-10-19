import json
import unittest
from pathlib import Path

from scripts.chamber_schema import (
    SCHEMA_CAPABILITY_REPORT,
    SCHEMA_RUN_MANIFEST,
    build_run_manifest,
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
            extra={"driver_sha256": "b" * 64},
        )
        errors = validate_document(SCHEMA_RUN_MANIFEST, manifest)
        self.assertEqual(errors, [])

    def test_capability_report_rejects_extra_top_level(self):
        schema = load_schema(SCHEMA_CAPABILITY_REPORT)
        data = json.loads((FIXTURES / "valid-capability-report.json").read_text(encoding="utf-8"))
        data["unexpected"] = True
        errors = validate_instance(data, schema)
        self.assertTrue(errors)


if __name__ == "__main__":
    unittest.main()
