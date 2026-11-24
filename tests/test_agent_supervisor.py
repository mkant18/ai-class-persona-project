import hashlib
import json
import subprocess
import sys
import threading
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts.agent_contract import prepare_bundle
from scripts.agent_supervisor import Supervisor, canonical_hash, run_fake_fixture
from scripts.chamber_runtime import BrokerRuntime


PROJECT = Path(__file__).resolve().parents[1]
FIXTURES = PROJECT / "tests" / "fixtures" / "agent-contract"


def request_for(stage):
    return json.loads((FIXTURES / f"request-{stage.lower()}.json").read_text(encoding="utf-8"))


def bundle_for(stage, directory):
    return prepare_bundle(request_for(stage), PROJECT, directory)


class RecordingAdapter:
    def __init__(self, route, output=None, callback=None):
        self.route, self.output, self.callback = route, output, callback

    def complete(self, prompt):
        if self.callback:
            self.callback()
        text = self.output or json.dumps({"body": "Synthetic output."}, separators=(",", ":"))
        return text, {"route_id": self.route["route_id"], "route_sha256": canonical_hash(self.route),
                      "model": self.route["model"], "provider": "synthetic",
                      "auth_class": self.route["auth_class"], "termination": "stop",
                      "usage": {"output_tokens": 4, "cost_microusd": 0}}


class SupervisorTests(unittest.TestCase):
    def test_agent_size_failure_allows_one_fresh_repair_after_restart(self):
        request = request_for("A1")
        request["routes"]["synthetic-a1"]["A1"]["limits"]["output_bytes"] = 8192
        dispatch, prompt = prepare_bundle(request, PROJECT, self.root / "larger-route")
        self.supervisor.adapter_factory = lambda route: RecordingAdapter(
            route, output=json.dumps({"body": "x" * 3000}))
        first = self.supervisor.execute(dispatch, prompt.decode(), attempt_id="agent-size-first")
        self.assertEqual(first["failure"], "agent-output-byte-limit")
        self.supervisor.close()
        reopened = Supervisor(self.root / "supervisor", self.broker, RecordingAdapter)
        self.addCleanup(reopened.close)
        second = reopened.execute(dispatch, prompt.decode(), attempt_id="agent-size-repair")
        self.assertEqual(second["state"], "broker-applied")
        self.assertEqual(first["operation_id"], second["operation_id"])
        self.assertEqual(sum(row["reservation"]["generations"] for row in reopened._records.values()), 2)
        self.assertEqual(sum(e["kind"] == "initial" for e in self.broker.forum.events), 1)

    def test_repeated_agent_size_failure_cannot_reset_repair_limit(self):
        request = request_for("A1")
        request["routes"]["synthetic-a1"]["A1"]["limits"]["output_bytes"] = 8192
        dispatch, prompt = prepare_bundle(request, PROJECT, self.root / "larger-route")
        calls = []
        def oversize(route):
            calls.append(route)
            return RecordingAdapter(route, output=json.dumps({"body": "x" * 3000}))
        self.supervisor.adapter_factory = oversize
        for attempt in ("agent-size-first", "agent-size-second"):
            row = self.supervisor.execute(dispatch, prompt.decode(), attempt_id=attempt)
            self.assertEqual(row["failure"], "agent-output-byte-limit")
        self.supervisor.close()
        reopened = Supervisor(self.root / "supervisor", self.broker, oversize)
        self.addCleanup(reopened.close)
        with self.assertRaisesRegex(ValueError, "cannot be retried"):
            reopened.execute(dispatch, prompt.decode(), attempt_id="agent-size-third")
        self.assertEqual(len(calls), 2)
        self.assertEqual(sum(e["kind"] == "initial" for e in self.broker.forum.events), 0)

    def test_known_format_failure_has_one_explicit_fresh_repair_after_restart(self):
        self.supervisor.adapter_factory = lambda route: RecordingAdapter(route, output="invalid JSON")
        first = self.supervisor.execute(self.dispatch, self.prompt, attempt_id="format-first")
        self.assertEqual(first["state"], "failed")
        self.supervisor.close()
        reopened = Supervisor(self.root / "supervisor", self.broker, RecordingAdapter)
        self.addCleanup(reopened.close)
        second = reopened.execute(self.dispatch, self.prompt, attempt_id="format-second")
        self.assertEqual(second["state"], "broker-applied")
        self.assertEqual(first["operation_id"], second["operation_id"])
        self.assertEqual(sum(row["reservation"]["generations"] for row in reopened._records.values()), 2)

    def test_two_failed_format_attempts_cannot_reset_the_repair_limit(self):
        self.supervisor.adapter_factory = lambda route: RecordingAdapter(route, output="invalid JSON")
        for attempt in ("bad-format-1", "bad-format-2"):
            self.assertEqual(self.supervisor.execute(self.dispatch, self.prompt, attempt_id=attempt)["state"], "failed")
        with self.assertRaises(ValueError):
            self.supervisor.execute(self.dispatch, self.prompt, attempt_id="bad-format-3")

    def test_handoff_from_different_workflow_version_cannot_release_stage(self):
        self.supervisor.execute(self.dispatch, self.prompt, attempt_id="source-a1")
        b1_dispatch, b1_prompt = bundle_for("B1", self.root / "source-b1-bundle")
        source = self.supervisor.execute(b1_dispatch, b1_prompt.decode("utf-8"), attempt_id="source-b1")
        self.broker.coordinator_call(self.broker.coordinator_key, "next-phase", "advance")
        request = request_for("A2")
        revised_root = self.root / "revised-inputs"
        for ref in request["agents"].values():
            destination = revised_root / ref
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_bytes((PROJECT / ref).read_bytes())
        workflow = json.loads((PROJECT / request["workflow"]).read_text(encoding="utf-8"))
        workflow["version"] = "2.0.0"
        destination = revised_root / request["workflow"]
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(json.dumps(workflow), encoding="utf-8")
        request["workflow_version"] = "2.0.0"
        handoff = request["handoffs"][0]
        handoff.update(text=source["params"]["body"], source_output_sha256=source["output_sha256"])
        handoff["sha256"] = hashlib.sha256(handoff["text"].encode("utf-8")).hexdigest()
        handoff["acceptance"]["source_output_sha256"] = source["output_sha256"]
        revised, prompt = prepare_bundle(request, revised_root, self.root / "revised-a2-bundle")
        with self.assertRaises(ValueError):
            self.supervisor.prepare(revised, prompt.decode("utf-8"), attempt_id="revised-a2")

    def test_phase_and_duplicate_permissions_are_checked_before_adapter_creation(self):
        self.supervisor.execute(self.dispatch, self.prompt, attempt_id="already-posted")
        another = Supervisor(self.root / "other-supervisor", self.broker,
                             lambda route: self.fail("unauthorized generation"))
        self.addCleanup(another.close)
        with self.assertRaises(PermissionError):
            another.execute(self.dispatch, self.prompt, attempt_id="duplicate-stage")
        clerk = self.broker.issue_session(self.broker.coordinator_key, "fixture-a-clerk")
        self.broker.call(clerk, "initial-clerk", "post", channel="fixture-a", kind="clerk-note", body="SYNTHETIC")
        self.broker.coordinator_call(self.broker.coordinator_key, "advance", "advance")
        with self.assertRaises(PermissionError):
            another.execute(self.dispatch, self.prompt, attempt_id="old-phase-stage")
        self.assertFalse(another.journal.exists())

    def test_corrupt_initial_reservation_is_rejected_before_recovery(self):
        self.supervisor.prepare(self.dispatch, self.prompt, attempt_id="corrupt-binding")
        self.supervisor.close()
        journal = self.root / "supervisor" / "attempts.jsonl"
        row = json.loads(journal.read_text(encoding="utf-8"))
        row["reservation"]["output_tokens"] = -1
        journal.write_text(json.dumps(row) + "\n", encoding="utf-8")
        with self.assertRaises(RuntimeError):
            Supervisor(self.root / "supervisor", self.broker, RecordingAdapter)

    def test_corrupt_existing_acceptance_is_preserved_and_rejected(self):
        self.supervisor.execute(self.dispatch, self.prompt, attempt_id="corrupt-acceptance")
        accepted = self.root / "supervisor" / "accepted-corrupt-acceptance.json"
        accepted.write_text('{"corrupt":"preserve"}', encoding="utf-8")
        before = accepted.read_bytes()
        with self.assertRaises(RuntimeError):
            self.supervisor.recover_local("corrupt-acceptance")
        self.assertEqual(accepted.read_bytes(), before)

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.broker = BrokerRuntime(self.root / "broker", ["fixture-a"], {"fixture-a-clerk": "fixture-a"},
                                    "Synthetic fixture only.", mode="protocol")
        self.addCleanup(self.broker.close)
        self.dispatch, prompt = bundle_for("A1", self.root / "bundle-A1")
        self.prompt = prompt.decode("utf-8")
        self.supervisor = Supervisor(self.root / "supervisor", self.broker, RecordingAdapter)
        self.addCleanup(self.supervisor.close)

    def test_execute_uses_frozen_actor_operation_and_persists_acceptance(self):
        row = self.supervisor.execute(self.dispatch, self.prompt, attempt_id="attempt-1")
        self.assertEqual(row["state"], "broker-applied")
        accepted = json.loads((self.root / "supervisor" / "accepted-attempt-1.json").read_text())
        self.assertEqual(accepted["params"], {"kind": "initial", "channel": "fixture-a", "body": "Synthetic output."})
        self.assertEqual(hashlib.sha256(accepted["output"].encode()).hexdigest(), accepted["output_sha256"])
        self.assertNotIn("session", accepted)

    def test_prepared_reservation_resumes_without_reallocating_or_repreparing(self):
        row=self.supervisor.prepare(self.dispatch,self.prompt,attempt_id="resume-prepared")
        self.assertEqual(row["state"],"prepared")
        completed=self.supervisor.resume_prepared("resume-prepared",self.prompt)
        self.assertEqual(completed["state"],"broker-applied")
        self.assertEqual(sum(r["reservation"]["generations"] for r in self.supervisor._records.values()),1)

    def test_broker_view_is_bound_and_checked_before_inference(self):
        from scripts.agent_contract import compile_request
        request=request_for("A1")
        request["broker_view"]=self.broker.snapshot_view(self.broker.coordinator_key,"fixture-a")
        dispatch,prompt=compile_request(request,PROJECT)
        self.assertIn("AUTHORIZED BROKER HANDOFF",prompt.decode("utf-8"))
        self.broker.coordinator_call(self.broker.coordinator_key,"view-change","post",
                                     channel="MAIN_Chamber",kind="notice",body="Synthetic phase notice.")
        called=[]
        self.supervisor.adapter_factory=lambda route: called.append(route)
        with self.assertRaises(ValueError):
            self.supervisor.prepare(dispatch,prompt.decode("utf-8"),attempt_id="stale-view")
        self.assertEqual(called,[])

    def test_broker_view_rejects_model_event_without_durable_supervisor_acceptance(self):
        from scripts.agent_contract import compile_request
        from scripts.chamber_forum import MAIN_CHAMBER
        self.broker.forum._event("fixture-a",MAIN_CHAMBER,"candidate",{"id":"foreign","answer":"unaccepted"})
        request=request_for("A1")
        request["broker_view"]=self.broker.snapshot_view(self.broker.coordinator_key,"fixture-a")
        dispatch,prompt=compile_request(request,PROJECT)
        called=[]
        self.supervisor.adapter_factory=lambda route: called.append(route)
        with self.assertRaisesRegex(ValueError,"durable supervisor acceptance"):
            self.supervisor.prepare(dispatch,prompt.decode("utf-8"),attempt_id="foreign-view-event")
        self.assertEqual(called,[])

    def test_same_phase_view_change_after_generation_retains_validated_output_only(self):
        from scripts.agent_contract import prepare_bundle
        request=request_for("A1")
        request["broker_view"]=self.broker.snapshot_view(self.broker.coordinator_key,"fixture-a")
        dispatch,prompt=prepare_bundle(request,PROJECT,self.root/"view-race-bundle")
        def add_notice():
            self.broker.coordinator_call(self.broker.coordinator_key,"same-phase-notice","post",
                                         channel="MAIN_Chamber",kind="notice",body="Synthetic same-phase notice.")
        adapter=RecordingAdapter(dispatch["route"],callback=add_notice)
        self.supervisor.adapter_factory=lambda route: adapter
        with self.assertRaisesRegex(ValueError,"stale or differs"):
            self.supervisor.execute(dispatch,prompt.decode("utf-8"),attempt_id="same-phase-view-race")
        row=self.supervisor._record("same-phase-view-race")
        self.assertEqual(row["state"],"validated")
        self.assertEqual(row["params"]["body"],"Synthetic output.")
        self.assertEqual([event["kind"] for event in self.broker.forum.events], ["question","notice"])

    def test_bundle_loader_revalidates_wp1_prompt_and_source_snapshot(self):
        dispatch, prompt = bundle_for("A1", self.root / "bundle-load")
        loaded_dispatch, loaded_prompt = Supervisor.load_dispatch(self.root / "bundle-load", PROJECT)
        self.assertEqual(loaded_dispatch, dispatch)
        self.assertEqual(loaded_prompt, prompt.decode("utf-8"))
        (self.root / "bundle-load" / "prompt.txt").write_text("tampered", encoding="utf-8")
        with self.assertRaises(ValueError):
            Supervisor.load_dispatch(self.root / "bundle-load", PROJECT)

    def test_dispatch_mismatch_fails_before_adapter_construction(self):
        called = []
        self.supervisor.adapter_factory = lambda route: called.append(route)
        changed = json.loads(json.dumps(self.dispatch))
        changed["route"]["model"] = "changed"
        with self.assertRaises(ValueError):
            self.supervisor.execute(changed, self.prompt)
        self.assertEqual(called, [])

    def test_dispatched_restart_becomes_unknown_without_provider_retry(self):
        row = self.supervisor.prepare(self.dispatch, self.prompt, attempt_id="dispatched-1")
        row = self.supervisor._transition(row, "dispatched", dispatched_at=1)
        self.supervisor.close()
        reopened = Supervisor(self.root / "supervisor", self.broker, RecordingAdapter)
        self.addCleanup(reopened.close)
        self.assertEqual(reopened.recover_local("dispatched-1")["state"], "unknown")

    def test_provider_exception_is_unknown_and_never_retried_on_recovery(self):
        calls = []
        class Timeout:
            def complete(self, prompt):
                calls.append(prompt)
                raise TimeoutError("ambiguous outcome")
        self.supervisor.adapter_factory = lambda route: Timeout()
        with self.assertRaises(TimeoutError):
            self.supervisor.execute(self.dispatch, self.prompt, attempt_id="unknown-1")
        self.assertEqual(self.supervisor.recover_local("unknown-1")["state"], "unknown")
        self.assertEqual(len(calls), 1)

    def test_completed_restart_applies_locally_without_adapter(self):
        adapter = RecordingAdapter(self.dispatch["route"])
        text, receipt = adapter.complete(self.prompt)
        row = self.supervisor.prepare(self.dispatch, self.prompt, attempt_id="completed-1")
        row = self.supervisor._transition(row, "dispatched", dispatched_at=1)
        row = self.supervisor._transition(row, "completed", completion=text,
                                          receipt=self.supervisor._sanitize_receipt(receipt))
        self.supervisor.close()
        reopened = Supervisor(self.root / "supervisor", self.broker, lambda route: self.fail("provider invoked"))
        self.addCleanup(reopened.close)
        self.assertEqual(reopened.recover_local("completed-1")["state"], "broker-applied")

    def test_broker_acceptance_crash_repairs_after_phase_advance(self):
        old_transition = self.supervisor._transition
        def crash_before_state(row, state, **updates):
            if state == "broker-applied":
                raise OSError("simulated crash")
            return old_transition(row, state, **updates)
        self.supervisor._transition = crash_before_state
        with self.assertRaises(OSError):
            self.supervisor.execute(self.dispatch, self.prompt, attempt_id="accept-crash")
        self.assertEqual(len(self.broker.forum.events), 2)
        clerk = self.broker.issue_session(self.broker.coordinator_key, "fixture-a-clerk")
        self.broker.call(clerk, "fill-clerk", "post", channel="fixture-a", kind="clerk-note", body="Synthetic clerk note.")
        self.broker.coordinator_call(self.broker.coordinator_key, "advance-after-accept", "advance")
        self.supervisor._transition = old_transition
        row = self.supervisor._record("accept-crash")
        repaired = self.supervisor._apply_validated(row)
        self.assertEqual(repaired["state"], "broker-applied")
        accepted_path = self.root / "supervisor" / "accepted-accept-crash.json"
        accepted_path.unlink()
        self.assertEqual(self.supervisor.recover_local("accept-crash")["state"], "broker-applied")
        self.assertTrue(accepted_path.exists())

    def test_broker_applied_fsync_before_artifact_is_repaired_without_reapply(self):
        from scripts.agent_supervisor import _append as actual_append
        def append_then_crash(path, record):
            actual_append(path, record)
            if record.get("state") == "broker-applied":
                raise OSError("crash after supervisor fsync")
        with patch("scripts.agent_supervisor._append", side_effect=append_then_crash):
            with self.assertRaises(OSError):
                self.supervisor.execute(self.dispatch, self.prompt, attempt_id="artifact-crash")
        self.supervisor.close()
        reopened = Supervisor(self.root / "supervisor", self.broker, RecordingAdapter)
        self.addCleanup(reopened.close)
        accepted = self.root / "supervisor" / "accepted-artifact-crash.json"
        self.assertFalse(accepted.exists())
        reopened.recover_local("artifact-crash")
        self.assertTrue(accepted.exists())
        self.assertEqual(len(self.broker.forum.events), 2)

    def test_forged_handoff_without_prior_durable_source_is_rejected(self):
        dispatch, prompt = bundle_for("A2", self.root / "bundle-A2-forged")
        called = []
        self.supervisor.adapter_factory = lambda route: called.append(route)
        with self.assertRaises(ValueError):
            self.supervisor.prepare(dispatch, prompt.decode("utf-8"), attempt_id="forged-handoff")
        self.assertEqual(called, [])

    def test_output_limit_type_and_tool_termination_are_enforced(self):
        too_large = RecordingAdapter(self.dispatch["route"], output=json.dumps({"body": "x" * 2100}))
        oversize_supervisor = Supervisor(self.root / "oversize-supervisor", self.broker, lambda route: too_large)
        self.addCleanup(oversize_supervisor.close)
        oversized = oversize_supervisor.execute(self.dispatch, self.prompt, attempt_id="large-output")
        self.assertEqual(oversized["state"], "failed")
        self.assertEqual(len(self.broker.forum.events), 1)

        bad_type = RecordingAdapter(self.dispatch["route"], output='{"body":[]}')
        type_supervisor = Supervisor(self.root / "type-supervisor", self.broker, lambda route: bad_type)
        self.addCleanup(type_supervisor.close)
        typed = type_supervisor.execute(self.dispatch, self.prompt, attempt_id="bad-type")
        self.assertEqual(typed["state"], "failed")

        tool_result = RecordingAdapter(self.dispatch["route"])
        tool_result.complete = lambda prompt: ('{"body":"x"}', {"route_id": self.dispatch["route"]["route_id"],
            "route_sha256": self.dispatch["route_sha256"], "model": self.dispatch["route"]["model"],
            "auth_class": "none", "termination": "tool", "usage": {"output_tokens": 1, "cost_microusd": 0}})
        tool_supervisor = Supervisor(self.root / "tool-supervisor", self.broker, lambda route: tool_result)
        self.addCleanup(tool_supervisor.close)
        stopped = tool_supervisor.execute(self.dispatch, self.prompt, attempt_id="tool-output")
        self.assertEqual(stopped["state"], "failed")

    def test_durable_dispatched_append_then_crash_reopens_as_unknown(self):
        from scripts.agent_supervisor import _append as actual_append
        row = self.supervisor.prepare(self.dispatch, self.prompt, attempt_id="fsynced-dispatch")
        def append_then_crash(path, record):
            actual_append(path, record)
            if record.get("state") == "dispatched":
                raise OSError("crash after dispatch fsync")
        with patch("scripts.agent_supervisor._append", side_effect=append_then_crash):
            with self.assertRaises(OSError):
                self.supervisor._transition(row, "dispatched", dispatched_at=1)
        self.supervisor.close()
        reopened = Supervisor(self.root / "supervisor", self.broker, RecordingAdapter)
        self.addCleanup(reopened.close)
        self.assertEqual(reopened.recover_local("fsynced-dispatch")["state"], "unknown")

    def test_stale_phase_after_provider_call_does_not_apply(self):
        clerk = self.broker.issue_session(self.broker.coordinator_key, "fixture-a-clerk")
        self.broker.call(clerk, "pre-clerk", "post", channel="fixture-a", kind="clerk-note", body="Synthetic clerk note.")
        def advance_during_provider():
            justice = self.broker.issue_session(self.broker.coordinator_key, "fixture-a")
            self.broker.call(justice, "pre-initial", "post", channel="fixture-a", kind="initial", body="Synthetic initial.")
            self.broker.coordinator_call(self.broker.coordinator_key, "during-provider", "advance")
        adapter = RecordingAdapter(self.dispatch["route"], callback=advance_during_provider)
        self.supervisor.adapter_factory = lambda route: adapter
        with self.assertRaises(RuntimeError):
            self.supervisor.execute(self.dispatch, self.prompt, attempt_id="stale-phase")
        self.assertEqual(len(self.broker.forum.events), 4)

    def test_route_mismatch_stops_before_broker(self):
        bad = RecordingAdapter(self.dispatch["route"], output='{"body":"x"}')
        bad.complete = lambda prompt: ('{"body":"x"}', {"route_id": "other"})
        self.supervisor.adapter_factory = lambda route: bad
        row = self.supervisor.execute(self.dispatch, self.prompt, attempt_id="bad-route")
        self.assertEqual(row["state"], "failed")
        self.assertEqual(len(self.broker.forum.events), 1)

    def test_same_dispatch_id_and_changed_payload_is_rejected_by_broker_lookup(self):
        row = self.supervisor.execute(self.dispatch, self.prompt, attempt_id="lookup-1")
        self.assertEqual(row["state"], "broker-applied")
        params = row["params"]
        changed = {**params, "body": "changed"}
        with self.assertRaises(ValueError):
            self.broker.lookup_request(self.broker.coordinator_key, "fixture-a", row["broker_request_id"],
                                       row["operation"], changed)

    def test_budget_reservation_survives_restart_and_unknown_consumes_it(self):
        budget_path = self.root / "limited-supervisor"
        budget = {"max_generations": 1, "max_output_tokens": 512, "max_cost_microusd": 0}
        limited = Supervisor(budget_path, self.broker, RecordingAdapter, budget=budget)
        class Timeout:
            def complete(self, prompt):
                raise TimeoutError()
        limited.adapter_factory = lambda route: Timeout()
        with self.assertRaises(TimeoutError):
            limited.execute(self.dispatch, self.prompt, attempt_id="budget-unknown")
        limited.close()
        reopened = Supervisor(budget_path, self.broker, RecordingAdapter, budget=budget)
        self.addCleanup(reopened.close)
        b1, b1_prompt = bundle_for("B1", self.root / "bundle-B1")
        with self.assertRaises(ValueError):
            reopened.prepare(b1, b1_prompt.decode("utf-8"), attempt_id="budget-second")

    def test_same_object_threads_cannot_overreserve_budget(self):
        budget = {"max_generations": 1, "max_output_tokens": 512, "max_cost_microusd": 0}
        limited = Supervisor(self.root / "threaded-supervisor", self.broker, RecordingAdapter, budget=budget)
        self.addCleanup(limited.close)
        started, release = threading.Event(), threading.Event()
        calls, errors = [], []
        class Blocking:
            def __init__(self, route):
                self.route = route
            def complete(self, prompt):
                calls.append("first")
                started.set()
                if not release.wait(5):
                    raise TimeoutError()
                return RecordingAdapter(self.route).complete(prompt)
        limited.adapter_factory = Blocking
        first = threading.Thread(target=lambda: limited.execute(self.dispatch, self.prompt, attempt_id="thread-first"))
        first.start()
        self.assertTrue(started.wait(2))
        b1, b1_prompt = bundle_for("B1", self.root / "thread-bundle-B1")
        def second_call():
            try:
                limited.execute(b1, b1_prompt.decode("utf-8"), attempt_id="thread-second")
            except Exception as exc:
                errors.append(type(exc).__name__)
        second = threading.Thread(target=second_call)
        second.start()
        release.set()
        first.join(5)
        second.join(5)
        self.assertFalse(first.is_alive() or second.is_alive())
        self.assertEqual(errors, ["ValueError"])
        self.assertEqual(calls, ["first"])

    def test_store_lock_prevents_second_writer(self):
        with self.assertRaises(RuntimeError):
            Supervisor(self.root / "supervisor", self.broker, RecordingAdapter)

    def test_short_or_failed_append_poisons_current_supervisor(self):
        with patch("scripts.agent_supervisor._append", side_effect=OSError("disk full")):
            with self.assertRaises(OSError):
                self.supervisor.prepare(self.dispatch, self.prompt, attempt_id="disk-fail")
        with self.assertRaises(RuntimeError):
            self.supervisor.prepare(self.dispatch, self.prompt, attempt_id="after-fail")

    def test_incomplete_supervisor_tail_requires_manual_recovery(self):
        self.supervisor.close()
        with (self.root / "supervisor" / "attempts.jsonl").open("ab") as stream:
            stream.write(b"{")
        with self.assertRaises(RuntimeError):
            Supervisor(self.root / "supervisor", self.broker, RecordingAdapter)

    def test_real_wp1_three_stage_fake_cli_executes_distinct_routes_and_canaries(self):
        result = run_fake_fixture(self.root / "e2e", PROJECT)
        self.assertEqual(set(result["stages"].values()), {"broker-applied"})
        self.assertEqual(result["canary_checks"], {"B1_excludes_A1": True,
                                                    "A2_excludes_A1": True,
                                                    "A2_includes_B1_handoff": True})
        self.assertNotEqual(result["route_ids"]["A1"], result["route_ids"]["B1"])
        self.assertEqual(result["handoff_provenance"]["B1_output_sha256"],
                         json.loads(Path(result["accepted"]["B1"]).read_text())["output_sha256"])
        for accepted in result["accepted"].values():
            record = json.loads(Path(accepted).read_text(encoding="utf-8"))
            self.assertEqual(hashlib.sha256(record["output"].encode()).hexdigest(), record["output_sha256"])

    def test_real_cli_entry_is_fake_only_and_returns_three_accepted_stages(self):
        output = self.root / "cli-run"
        completed = subprocess.run([sys.executable, "-m", "scripts.agent_supervisor", "--output", str(output),
                                    "--artifact-root", str(PROJECT)], cwd=PROJECT,
                                   capture_output=True, text=True, check=False, timeout=60)
        self.assertEqual(completed.returncode, 0, completed.stderr)
        report = json.loads(completed.stdout)
        self.assertEqual(set(report["stages"].values()), {"broker-applied"})


if __name__ == "__main__":
    unittest.main()
