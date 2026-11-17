import copy
import hashlib
import tempfile
import unittest
from pathlib import Path

from scripts.agent_qualification import (
    REQUIRED, blank_receipt, evaluate_receipt, implementation_fingerprint, probe_host,
)


class QualificationTests(unittest.TestCase):
    def test_each_policy_component_invalidates(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for folder in ("scripts", "schemas", "agents", "workflows", "runtime"):
                (root / folder).mkdir()
                (root / folder / "policy.json").write_text('{}', encoding="utf-8")
            original = implementation_fingerprint(root)
            for path in root.glob("*/policy.json"):
                path.write_text('{"changed":true}', encoding="utf-8")
                self.assertNotEqual(original["sha256"], implementation_fingerprint(root)["sha256"])
                path.write_text('{}', encoding="utf-8")
            for kwargs in ({"dependencies": {"client": "2"}}, {"image": "sha256:new"}, {"policy": {"egress": "deny"}}):
                self.assertNotEqual(original["sha256"], implementation_fingerprint(root, **kwargs)["sha256"])

    def test_missing_forged_partial_stale_and_changed_evidence_cannot_admit(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            fingerprint = implementation_fingerprint(root, dependencies={"fake": "1"}, image="sha256:fixture", policy={"scope": "test-only"})
            route = {"adapter": "fake"}
            receipt = blank_receipt(fingerprint, route)
            self.assertTrue(evaluate_receipt(receipt, fingerprint, route, root))
            evidence = root / "probe.json"
            evidence.write_text('{"synthetic":"test-only"}', encoding="utf-8")
            ref = {"path": "probe.json", "sha256": hashlib.sha256(evidence.read_bytes()).hexdigest(), "probe_version": "fixture-1"}
            for boundary, controls in REQUIRED.items():
                receipt["boundaries"][boundary] = {control: {"status": "observed-pass", "evidence": [ref]} for control in controls}
            self.assertTrue(any("No current boundary probe suite" in problem
                                for problem in evaluate_receipt(receipt, fingerprint, route, root)))
            self.assertEqual(receipt["secure_admission"], "blocked")
            for key, value in (("secure_admission", True), ("implementation_sha256", "0" * 64), ("route_sha256", "0" * 64)):
                forged = copy.deepcopy(receipt)
                forged[key] = value
                self.assertTrue(evaluate_receipt(forged, fingerprint, route, root))
            forged = copy.deepcopy(receipt)
            forged["verified"] = True
            self.assertTrue(evaluate_receipt(forged, fingerprint, route, root))
            self.assertTrue(evaluate_receipt(receipt, fingerprint, {"adapter": "different"}, root))
            evidence.write_text("changed", encoding="utf-8")
            self.assertTrue(evaluate_receipt(receipt, fingerprint, route, root))

    def test_boundary_evidence_cannot_substitute_other_boundary_or_self_report(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            fingerprint = implementation_fingerprint(root)
            receipt = blank_receipt(fingerprint, {})
            receipt["boundaries"]["relay"] = {"all_verified": True}
            receipt["boundaries"]["inference_gateway"]["filesystem_read"]["status"] = "configured"
            problems = evaluate_receipt(receipt, fingerprint, {}, root)
            self.assertTrue(any("inference_gateway.filesystem_read" in problem for problem in problems))
            self.assertTrue(any("provider.privacy_policy" in problem for problem in problems))

    def test_actual_host_probe_is_synthetic_and_does_not_claim_confinement(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "fresh"
            report = probe_host(output)
            self.assertTrue(report["observed"]["outside_cwd_read_allowed"])
            self.assertTrue(report["observed"]["outside_cwd_write_allowed"])
            self.assertEqual(report["secure_admission"], "blocked")
            self.assertIn("not native", report["scope"])
            with self.assertRaises(FileExistsError):
                probe_host(output)


if __name__ == "__main__":
    unittest.main()
