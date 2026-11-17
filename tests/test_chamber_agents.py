import copy
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

from scripts.agent_contract import compile_request, fingerprint
from scripts.chamber_agents import ChamberAgents, InjectedStop, default_routes, run_chamber_agents


ROOT = Path(__file__).resolve().parents[1]


class ChamberAgentJourneyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory()
        cls.path = Path(cls.temp.name) / "journey"
        cls.journey = ChamberAgents(cls.path, fault="before-tally")
        try:
            try:
                cls.journey.run()
            except InjectedStop:
                pass
            else:
                raise AssertionError("Expected fault checkpoint")
            cls.before_events = copy.deepcopy(cls.journey.broker.forum.events)
        finally:
            cls.journey.close()
        cls.result = run_chamber_agents(cls.path, resume=True)

    @classmethod
    def tearDownClass(cls):
        cls.temp.cleanup()

    def dispatch(self, stage):
        return json.loads((self.path / "bundles" / stage / "dispatch.json").read_text(encoding="utf-8"))

    def test_complete_real_operator_recovery_has_nine_agents_and_no_duplicate_generation(self):
        self.assertEqual((self.result["phase"], self.result["agents"], self.result["stages"]), ("closed", 9, 90))
        self.assertEqual(self.result["reservations"]["generations"], 90)
        self.assertEqual(self.result["provider_inference_calls"], 0)
        reopened = ChamberAgents(self.path, resume=True)
        try:
            self.assertEqual(reopened.run(), self.result)
            self.assertEqual(reopened.adapter_calls, 0)
            self.assertEqual(reopened.broker.forum.events[:len(self.before_events)], self.before_events)
        finally:
            reopened.close()

    def test_all_adopted_runtime_definitions_routes_and_fresh_contexts_are_bound(self):
        definitions = set()
        routes = set()
        for path in (self.path / "bundles").glob("*/dispatch.json"):
            dispatch = json.loads(path.read_text(encoding="utf-8"))
            definitions.add(dispatch["agent"]["id"])
            routes.add(dispatch["route"]["route_id"])
            self.assertTrue(dispatch["fresh_context"])
            self.assertEqual(dispatch["broker_view"]["actor"], dispatch["actor_id"])
            self.assertEqual(dispatch["broker_view"]["sha256"], fingerprint(dispatch["broker_view"]["events"]))
            receipt = json.loads((path.parent / "loop-receipt.json").read_text(encoding="utf-8"))
            self.assertEqual(receipt["handoff"], "durable-broker-applied")
        self.assertEqual(len(definitions), 9)
        self.assertEqual(len(routes), 90)

    def test_private_canaries_and_current_submissions_do_not_cross_release_barriers(self):
        initial = self.dispatch("justice.initial.displaced")["broker_view"]["events"]
        clerk = self.dispatch("clerk.supporting.builders")["broker_view"]["events"]
        self.assertFalse(any(e["kind"] in {"initial", "clerk-note"} for e in initial + clerk))
        memo = self.dispatch("justice.memorandum.builders")["broker_view"]["events"]
        self.assertEqual({e["actor"] for e in memo if e["kind"] == "clerk-note"},
                         {"clerk-builders-supporting", "clerk-builders-opposing"})
        self.assertFalse(any(e["channel"] == "justice-displaced" for e in memo))
        for number in (1, 2, 3):
            view = self.dispatch("justice.argument-" + str(number) + ".truth-defenders")["broker_view"]["events"]
            self.assertFalse(any(e["kind"] == "argument" and e["round"] == number
                                 and e["actor"] != "justice-truth-defenders" for e in view))
        ballots = self.dispatch("justice.ballot.truth-defenders")["broker_view"]["events"]
        self.assertFalse(any(e["kind"] == "ballot" for e in ballots))
        separate = self.dispatch("justice.concurrence-brief.displaced")["broker_view"]["events"]
        self.assertTrue(any(e["kind"] == "brief" and e["body"]["kind"] == "winning" for e in separate))

    def test_cli_completed_recovery_uses_actual_entry_without_authentication(self):
        result = subprocess.run([sys.executable, "-m", "scripts.chamber_launch", "agent-recover",
                                 "--output", str(self.path)], cwd=ROOT, capture_output=True,
                                text=True, encoding="utf-8", timeout=60)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertEqual(json.loads(result.stdout), self.result)


class ChamberAgentFailureTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.path = Path(self.temp.name) / "run"

    def test_unknown_outcome_never_retries_after_operator_restart(self):
        run = ChamberAgents(self.path)
        try:
            with patch.object(run, "_adapter", side_effect=TimeoutError("synthetic unknown")):
                # Factory was bound at construction; replace the supervisor seam explicitly.
                run.supervisor.adapter_factory = lambda route: (_ for _ in ()).throw(TimeoutError())
                with self.assertRaises(TimeoutError):
                    run.stage(run.entries[0], "initial")
        finally:
            run.close()
        recovered = ChamberAgents(self.path, resume=True)
        try:
            with self.assertRaisesRegex(RuntimeError, "unknown"):
                recovered.run()
            self.assertEqual(recovered.adapter_calls, 0)
            self.assertEqual(len(recovered.supervisor._records), 1)
        finally:
            recovered.close()

    def test_prepared_and_broker_applied_interruptions_resume_without_duplicate_effect(self):
        run = ChamberAgents(self.path)
        try:
            with patch.object(run.supervisor, "_dispatch_prepared", side_effect=InjectedStop()):
                with self.assertRaises(InjectedStop):
                    run.stage(run.entries[0], "initial")
        finally:
            run.close()
        recovered = ChamberAgents(self.path, resume=True)
        try:
            row = recovered.stage(recovered.entries[0], "initial")
            self.assertEqual(row["state"], "broker-applied")
            self.assertEqual(len(recovered.supervisor._records), 1)
            self.assertEqual(recovered.adapter_calls, 1)
            acceptance = recovered.path / "supervisor" / "accepted-stage-001-1.json"
            acceptance.unlink()  # Simulate missing artifact after durable acceptance.
        finally:
            recovered.close()
        reopened = ChamberAgents(self.path, resume=True)
        try:
            reopened.stage(reopened.entries[0], "initial")
            self.assertEqual(reopened.adapter_calls, 0)
            self.assertTrue(acceptance.is_file())
            self.assertEqual(len(reopened.broker.forum.events), 2)
        finally:
            reopened.close()

    def test_budget_is_durable_and_cannot_be_raised_on_recovery(self):
        run = ChamberAgents(self.path, budget={"max_generations": 1, "max_output_tokens": 512, "max_cost_microusd": 0})
        try:
            run.stage(run.entries[0], "initial")
            with self.assertRaisesRegex(ValueError, "reservation exhausted"):
                run.stage(run.entries[1], "initial")
        finally:
            run.close()
        with self.assertRaisesRegex(ValueError, "frozen routes/budget"):
            ChamberAgents(self.path, resume=True, budget={})
        reopened = ChamberAgents(self.path, resume=True)
        try:
            with self.assertRaisesRegex(ValueError, "reservation exhausted"):
                reopened.run()
            self.assertEqual(reopened.adapter_calls, 0)
        finally:
            reopened.close()

    def test_live_routes_and_unknown_agent_stage_rejected_before_execution(self):
        routes = default_routes(ROOT)
        agent = next(iter(routes))
        stage = next(iter(routes[agent]))
        routes[agent][stage].update(adapter="codex", status="candidate", auth_class="chatgpt")
        with self.assertRaisesRegex(ValueError, "fake routes only"):
            ChamberAgents(self.path, routes=routes)
        self.assertFalse(self.path.exists())
        routes = default_routes(ROOT)
        routes[agent]["unknown"] = routes[agent][stage]
        with self.assertRaises(ValueError):
            ChamberAgents(self.path, routes=routes)

    def test_retired_cli_cannot_bypass_registry_or_start_a_provider(self):
        result = subprocess.run([sys.executable, "-m", "scripts.chamber_launch", "synthetic"],
                                cwd=ROOT, input="", capture_output=True, text=True, timeout=15)
        self.assertEqual(result.returncode, 1)
        self.assertIn("retired", json.loads(result.stdout)["reason"])

    def test_forged_authorized_view_and_actor_spoof_refused_before_adapter(self):
        run = ChamberAgents(self.path)
        try:
            entry = run.entries[0]
            with patch.object(run.supervisor, "execute", side_effect=InjectedStop()):
                with self.assertRaises(InjectedStop):
                    run.stage(entry, "initial")
            bundle = run.path / "bundles" / "justice.initial.builders"
            dispatch, prompt = run.supervisor.load_dispatch(bundle, ROOT)
            request = {
                "workflow": dispatch["definition_sources"]["workflow"], "workflow_version": "1.0.0",
                "stage": dispatch["stage"]["id"], "actor": dispatch["actor_id"],
                "agent_id": entry["id"], "agent_version": "1.0.0",
                "agents": dispatch["definition_sources"]["agents"], "routes": run.manifest["routes"],
                "packet": {key: dispatch["inputs"][0][key] for key in ("id", "text", "sha256")},
                "handoffs": [], "operation": dispatch["operation"], "broker_view": copy.deepcopy(dispatch["broker_view"]),
            }
            request["broker_view"]["events"].append({"actor": "justice-displaced", "body": "CANARY_FORBIDDEN"})
            request["broker_view"]["sha256"] = fingerprint(request["broker_view"]["events"])
            forged, encoded = compile_request(request, ROOT)
            with self.assertRaises(ValueError):
                run.supervisor.execute(forged, encoded.decode("utf-8"))
            self.assertEqual(run.adapter_calls, 0)
            request["actor"] = "justice-displaced"
            with self.assertRaises(ValueError):
                compile_request(request, ROOT)
        finally:
            run.close()


if __name__ == "__main__":
    unittest.main()
