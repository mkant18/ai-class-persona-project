import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts.agent_contract import (
    ContractError,
    compile_request,
    load_json,
    prepare_bundle,
    validate_frozen_dispatch,
    validate_bundle,
    validate_definitions,
)

ROOT = Path(__file__).resolve().parents[1]
FIX = ROOT / "tests" / "fixtures" / "agent-contract"


def request(stage="a1"):
    return load_json((FIX / f"request-{stage}.json").read_text(encoding="utf-8"))


class AgentContractTests(unittest.TestCase):
    def test_packet_has_fixed_utf8_byte_bound_and_complete_prompt_route_bound(self):
        value = request()
        route = value["routes"]["synthetic-a1"]["A1"]
        route["limits"]["input_bytes"] = 65536
        # Multibyte text exercises byte bounds, not Python character counts.
        value["packet"]["text"] = "é" * 16384
        value["packet"]["sha256"] = hashlib.sha256(value["packet"]["text"].encode("utf-8")).hexdigest()
        dispatch, prompt = compile_request(value, ROOT)
        self.assertEqual(dispatch["inputs"][0]["byte_count"], 32768)
        self.assertGreater(len(prompt), 32768)
        self.assertEqual(validate_frozen_dispatch(dispatch, prompt, ROOT), dispatch)
        route["limits"]["input_bytes"] = 32768
        with self.assertRaisesRegex(ContractError, "prompt exceeds route input limit"):
            compile_request(value, ROOT)
        route["limits"]["input_bytes"] = 65536
        value["packet"]["text"] += "x"
        value["packet"]["sha256"] = hashlib.sha256(value["packet"]["text"].encode("utf-8")).hexdigest()
        with self.assertRaisesRegex(ContractError, "packet exceeds input limit"):
            compile_request(value, ROOT)

    def test_vote_without_override_is_rejected_before_creating_bundle(self):
        value = request()
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for ref in value["agents"].values():
                destination = root / ref
                destination.parent.mkdir(parents=True, exist_ok=True)
                destination.write_bytes((ROOT / ref).read_bytes())
            workflow = load_json((ROOT / value["workflow"]).read_text(encoding="utf-8"))
            operation = {"id": "ballot", "broker_operation": "vote", "params": {}}
            workflow["stages"][0]["operation"] = operation
            value["operation"] = operation
            destination = root / value["workflow"]
            destination.parent.mkdir(parents=True)
            destination.write_text(json.dumps(workflow), encoding="utf-8")
            out = root / "invalid-bundle"
            with self.assertRaisesRegex(ContractError, "output contract does not match operation"):
                prepare_bundle(value, root, out)
            self.assertFalse(out.exists())

    def test_legacy_frozen_vote_with_inherited_body_contract_is_rejected(self):
        from scripts.agent_contract import _compile_request
        value = request()
        definitions = {ref: load_json((ROOT / ref).read_text(encoding="utf-8"))
                       for ref in [value["workflow"], *value["agents"].values()]}
        workflow = definitions[value["workflow"]]
        operation = {"id": "ballot", "broker_operation": "vote", "params": {}}
        workflow["stages"][0]["operation"] = operation
        value["operation"] = operation
        # Reproduce a previously accepted bundle with internally matching hashes.
        with patch("scripts.agent_contract.validate_definitions",
                   return_value={stage["id"]: stage for stage in workflow["stages"]}):
            dispatch, prompt = _compile_request(value, definitions.__getitem__)
        with self.assertRaisesRegex(ContractError, "output contract does not match operation"):
            validate_frozen_dispatch(dispatch, prompt)

    def test_original_schema_v1_dispatch_without_broker_view_remains_valid(self):
        dispatch,prompt=compile_request(request(),ROOT)
        self.assertNotIn("broker_view",dispatch)
        self.assertEqual(validate_frozen_dispatch(dispatch,prompt,ROOT),dispatch)

    def test_candidate_route_must_match_shared_adapter_policy_before_dispatch(self):
        value = request()
        route = value["routes"]["synthetic-a1"]["A1"]
        route.update(adapter="openrouter", status="candidate", auth_class="api-key", model="auto")
        with self.assertRaises(ContractError):
            compile_request(value, ROOT)
        route.update(upstream="provider", model="org/model-latest")
        with self.assertRaises(ContractError):
            compile_request(value, ROOT)
        route["model"] = "org/exact-model"
        dispatch, _ = compile_request(value, ROOT)
        self.assertEqual(dispatch["route"]["status"], "candidate")

    def test_existing_empty_output_and_racing_creator_are_preserved(self):
        import scripts.agent_contract as contract
        original = contract.compile_request
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "bundle"

            def race(*args):
                result = original(*args)
                out.mkdir()
                return result

            with patch("scripts.agent_contract.compile_request", side_effect=race):
                with self.assertRaises(ContractError):
                    prepare_bundle(request(), ROOT, out)
            self.assertEqual(list(out.iterdir()), [])

    def test_failed_durable_write_retains_incomplete_directory_and_cannot_be_reused(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "bundle"
            with patch("scripts.agent_contract.os.fsync", side_effect=OSError("disk full")):
                with self.assertRaises(OSError):
                    prepare_bundle(request(), ROOT, out)
            self.assertTrue(out.is_dir())
            with self.assertRaises(ContractError):
                validate_bundle(out, ROOT)
            with self.assertRaises(ContractError):
                prepare_bundle(request(), ROOT, out)

    def test_nonfinite_json_and_duplicate_handoff_barrier_rejected(self):
        with self.assertRaises(ContractError):
            load_json('{"limit":NaN}')
        value = request("a2")
        duplicate = dict(value["handoffs"][0])
        duplicate["id"] += "-duplicate"
        value["handoffs"].append(duplicate)
        with self.assertRaises(ContractError):
            compile_request(value, ROOT)

    def run_cli(self, stage, output):
        return subprocess.run(
            [sys.executable, "-m", "scripts.prepare_agent_stage", "--request",
             str(FIX / f"request-{stage}.json"), "--artifact-root", str(ROOT),
             "--output", str(output)], capture_output=True, text=True,
        )

    def test_cli_creates_exact_offline_bundle(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "dispatch"
            result = self.run_cli("a1", out)
            self.assertEqual(result.returncode, 0, result.stderr)
            dispatch = validate_bundle(out, ROOT)
            prompt = (out / "prompt.txt").read_text(encoding="utf-8")
            self.assertIn("CANARY_PACKET_A1_ONLY", prompt)
            self.assertNotIn("CANARY_PACKET_B1_ONLY", prompt)
            self.assertEqual(dispatch["route"]["adapter"], "fake")
            self.assertTrue(dispatch["fresh_context"])
            self.assertTrue((out / "dispatch.json").read_bytes().endswith(b"\n"))

    def test_cli_runs_b1_and_a2_without_peer_or_prior_content(self):
        for stage, allowed, forbidden in (
            ("b1", "CANARY_PACKET_B1_ONLY", "CANARY_PACKET_A1_ONLY"),
            ("a2", "CANARY_HANDOFF_B1_ONLY", "CANARY_PACKET_B1_ONLY"),
        ):
            with self.subTest(stage=stage), tempfile.TemporaryDirectory() as tmp:
                out = Path(tmp) / stage
                result = self.run_cli(stage, out)
                self.assertEqual(result.returncode, 0, result.stderr)
                validate_bundle(out, ROOT)
                prompt = (out / "prompt.txt").read_text(encoding="utf-8")
                self.assertIn(allowed, prompt)
                self.assertNotIn(forbidden, prompt)
                if stage == "b1": self.assertEqual(validate_bundle(out)["route"]["route_id"], "fake-clerk")

    def test_route_change_does_not_change_authorization(self):
        req = request()
        first, _ = compile_request(req, ROOT)
        req["routes"]["synthetic-a1"]["A1"]["model"] = "different-candidate"
        second, _ = compile_request(req, ROOT)
        self.assertEqual(first["authorization_sha256"], second["authorization_sha256"])
        self.assertNotEqual(first["route_sha256"], second["route_sha256"])

    def test_rejects_unknown_keys_bad_hash_actor_and_boolean_limits(self):
        req = request(); req["ambient_memory"] = "no"
        with self.assertRaises(ContractError): compile_request(req, ROOT)
        req = request(); req["packet"]["sha256"] = "0" * 64
        with self.assertRaises(ContractError): compile_request(req, ROOT)
        req = request(); req["actor"] = "fixture-a-clerk"
        with self.assertRaises(ContractError): compile_request(req, ROOT)
        req = request(); req["routes"]["synthetic-a1"]["A1"]["limits"]["output_tokens"] = True
        with self.assertRaises(ContractError): compile_request(req, ROOT)

    def test_cli_failure_is_sanitized_and_leaves_no_partial_bundle(self):
        with tempfile.TemporaryDirectory() as tmp:
            req = request(); req["packet"]["text"] = "PRIVATE_SECRET_CANARY"
            req["packet"]["sha256"] = "0" * 64
            req_file = Path(tmp) / "request.json"
            req_file.write_text(json.dumps(req), encoding="utf-8")
            out = Path(tmp) / "out"
            result = subprocess.run(
                [sys.executable, "-m", "scripts.prepare_agent_stage", "--request", str(req_file),
                 "--artifact-root", str(ROOT), "--output", str(out)], capture_output=True, text=True,
            )
            self.assertNotEqual(result.returncode, 0)
            self.assertNotIn("PRIVATE_SECRET_CANARY", result.stderr)
            self.assertFalse(out.exists())

    def test_rejects_card_hash_mismatch_and_duplicate_json_keys(self):
        agents = {
            "synthetic-a1": load_json((ROOT / "agents/synthetic-a1-v1.json").read_text()),
            "synthetic-b1": load_json((ROOT / "agents/synthetic-b1-v1.json").read_text()),
        }
        workflow = load_json((ROOT / "workflows/synthetic-two-stage-v1.json").read_text())
        agents["synthetic-a1"]["card"]["sha256"] = "f" * 64
        with self.assertRaises(ContractError): validate_definitions(agents, workflow)
        with self.assertRaises(ContractError): load_json('{"x":1,"x":2}')

    def test_rejects_unsatisfied_cycle_and_duplicate_barrier(self):
        agents = {
            "synthetic-a1": load_json((ROOT / "agents/synthetic-a1-v1.json").read_text()),
            "synthetic-b1": load_json((ROOT / "agents/synthetic-b1-v1.json").read_text()),
        }
        base = load_json((ROOT / "workflows/synthetic-two-stage-v1.json").read_text())
        workflow = json.loads(json.dumps(base)); workflow["stages"][0]["requires"] = ["missing"]
        with self.assertRaises(ContractError): validate_definitions(agents, workflow)
        workflow = json.loads(json.dumps(base)); workflow["stages"][0]["requires"] = ["A1_complete"]
        workflow["stages"][0]["handoffs"] = [{"recipient":"synthetic-b1","channel":"handoff","barrier":"A1_complete"}]
        with self.assertRaises(ContractError): validate_definitions(agents, workflow)

    def test_rejects_handoff_recipient_and_corrupted_bundle(self):
        req = request("a2")
        req["handoffs"][0]["recipient"] = "synthetic-b1"
        with self.assertRaises(ContractError): compile_request(req, ROOT)
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "bundle"
            dispatch, prompt = compile_request(request(), ROOT)
            out.mkdir(); (out / "prompt.txt").write_bytes(prompt)
            (out / "dispatch.json").write_text(json.dumps(dispatch), encoding="utf-8")
            forged = json.loads((out / "dispatch.json").read_text())
            forged["operation"]["params"]["kind"] = "memorandum"
            (out / "dispatch.json").write_text(json.dumps(forged), encoding="utf-8")
            with self.assertRaises(ContractError): validate_bundle(out, ROOT)

    def test_rejects_traversal_and_symlinked_definitions(self):
        req = request(); req["agents"]["synthetic-a1"] = "../outside.json"
        with self.assertRaises(ContractError): compile_request(req, ROOT)
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp); (root / "agents").mkdir(); (root / "workflows").mkdir()
            target = root / "agents" / "real.json"
            target.write_text((ROOT / "agents/synthetic-a1-v1.json").read_text())
            link = root / "agents" / "link.json"
            try:
                link.symlink_to(target)
            except (OSError, NotImplementedError):
                self.skipTest("symlinks unavailable")
            req = request(); req["agents"]["synthetic-a1"] = "agents/link.json"
            with self.assertRaises(ContractError): compile_request(req, root)

    def test_handoff_stage_does_not_receive_unlisted_prior_or_peer_input(self):
        req = request("a2")
        dispatch, prompt = compile_request(req, ROOT)
        self.assertIn(b"CANARY_HANDOFF_B1_ONLY", prompt)
        self.assertNotIn(b"CANARY_PACKET_B1_ONLY", prompt)
        self.assertNotIn(b"CANARY_PACKET_A1_ONLY", prompt)
        self.assertEqual([i["source_stage"] for i in dispatch["inputs"] if i["type"] == "handoff"], ["B1"])


if __name__ == "__main__":
    unittest.main()
