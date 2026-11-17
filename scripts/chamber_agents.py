"""Registry-driven deterministic chamber operator. No model or secure admission."""
from __future__ import annotations

import copy
import json
from pathlib import Path

from scripts.agent_contract import canonical_bytes, fingerprint, load_json, prepare_bundle, sha256_bytes
from scripts.agent_supervisor import FORMAT_FAILURES, Supervisor, _write_acceptance
from scripts.chamber_runtime import BrokerRuntime
from scripts.persona_agents import REGISTRY_PATH, WORKFLOW_PATH, load_persona_registry, resolve_persona
from scripts.provider_adapters import FakeAdapter, canonical_route


QUESTION = "SYNTHETIC SOFTWARE TEST ONLY: select fictional marker x or y. No legal or research finding."
SOURCE = "S1 (invented): marker x passed a checksum; marker y is unchecked. No external facts."
SCENARIOS = ("majority", "abstention", "deadlock")


class InjectedStop(RuntimeError):
    pass


def _save(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    _write_acceptance(path, value)


def _slug(entry):
    return entry["id"][len("persona-"):-len("-v0.1")]


def default_routes(root):
    registry = load_persona_registry(root)
    workflow = load_json((root / WORKFLOW_PATH).read_text(encoding="utf-8"))
    routes = {entry["id"]: {} for entry in registry["personas"]}
    for stage in workflow["stages"]:
        routes[stage["agent"]][stage["id"]] = {
            "route_id": stage["agent"] + ":" + stage["id"], "adapter": "fake",
            "model": "deterministic-chamber-v1", "auth_class": "none", "status": "test-double",
            "limits": {"input_bytes": 262144, "output_bytes": 4096, "output_tokens": 512,
                       "context_tokens": 131072, "timeout_seconds": 120, "max_cost_microusd": 0},
        }
    return routes


def _validate_routes(root, routes):
    expected = default_routes(root)
    if not isinstance(routes, dict) or set(routes) != set(expected):
        raise ValueError("Routes must name the exact adopted agent registry")
    for agent, stages in expected.items():
        if not isinstance(routes[agent], dict) or set(routes[agent]) != set(stages):
            raise ValueError("Routes must name every declared stage exactly")
        for value in routes[agent].values():
            route, _ = canonical_route(value)
            if route["adapter"] != "fake" or route["status"] != "test-double":
                raise ValueError("Operator accepts deterministic fake routes only; live qualification blocked")


def _source_hashes(root, registry):
    refs = {REGISTRY_PATH, WORKFLOW_PATH, "personas/roster-adoption-2026-10-15.md"}
    refs.update(item["agent_path"] for item in registry["personas"])
    refs.update(item["card"]["path"] for item in registry["personas"])
    refs.update(path.relative_to(root).as_posix() for path in (root / "scripts").glob("*.py"))
    # Git text content is canonical LF; CRLF checkout conversion changes no code/card.
    return {ref: sha256_bytes((root / ref).read_bytes().replace(b"\r\n", b"\n")) for ref in sorted(refs)}


class ChamberAgents:
    """Coordinator loops over declared agents; Forum owns protocol permissions."""

    def __init__(self, output, *, root=None, resume=False, scenario="majority", routes=None,
                 budget=None, fault=None):
        self.root = Path(root or Path(__file__).resolve().parents[1]).resolve(strict=True)
        self.registry = load_persona_registry(self.root)
        self.entries = self.registry["personas"]
        self.path = Path(output).resolve()
        self.fault = fault
        self.adapter_calls = 0
        self.serial = 0
        self._completion = None
        if resume:
            if routes is not None or budget is not None:
                raise ValueError("Recovery uses frozen routes/budget only")
            self.manifest = load_json((self.path / "agent-run.json").read_text(encoding="utf-8"))
            if (self.manifest.get("schema_version") != "1.0.0"
                    or self.manifest.get("mode") != "deterministic-synthetic"
                    or self.manifest.get("source_hashes") != _source_hashes(self.root, self.registry)
                    or self.manifest.get("registry_sha256") != fingerprint(self.registry)
                    or self.manifest.get("scenario") not in SCENARIOS):
                raise ValueError("Recovery source/registry/manifest changed; preserve artifacts")
        else:
            if scenario not in SCENARIOS:
                raise ValueError("Unknown deterministic scenario")
            chosen_routes = default_routes(self.root) if routes is None else copy.deepcopy(routes)
            _validate_routes(self.root, chosen_routes)
            self.manifest = {
                "schema_version": "1.0.0", "mode": "deterministic-synthetic", "scenario": scenario,
                "registry_sha256": fingerprint(self.registry),
                "source_hashes": _source_hashes(self.root, self.registry), "routes": chosen_routes,
                "budget": budget if budget is not None else {
                    "max_generations": 200, "max_output_tokens": 102400, "max_cost_microusd": 0},
                "limitations": "Offline software only. No persona inference, production or isolation qualification.",
            }
            self.path.mkdir(parents=True, exist_ok=False)
            _save(self.path / "agent-run.json", self.manifest)
        _validate_routes(self.root, self.manifest["routes"])
        self.scenario = self.manifest["scenario"]
        roster = ["justice-" + _slug(entry) for entry in self.entries]
        clerks = {"clerk-" + _slug(entry) + "-" + specialty: "justice-" + _slug(entry)
                  for entry in self.entries for specialty in ("supporting", "opposing")}
        if resume:
            self.broker = BrokerRuntime(self.path / "broker", mode="protocol")
        else:
            self.broker = BrokerRuntime(self.path / "broker", roster, clerks, QUESTION, mode="protocol", rounds=3)
        try:
            if (list(self.broker.forum.roster) != roster or self.broker.forum.clerks != clerks
                    or self.broker.forum.rounds != 3 or self.broker.forum.events[0]["body"] != QUESTION):
                raise ValueError("Broker does not match frozen synthetic case")
            self.supervisor = Supervisor(self.path / "supervisor", self.broker, self._adapter,
                                         budget=self.manifest["budget"])
        except Exception:
            self.broker.close()
            raise

    def close(self):
        self.supervisor.close()
        self.broker.close()

    def _adapter(self, route):
        # Construct a distinct local adapter for every invocation, including repairs.
        self.adapter_calls += 1
        return FakeAdapter(route, completion=self._completion)

    def admin(self, label, operation, **params):
        # Broker deduplication replays the captured result even after phase advance.
        return self.broker.coordinator_call(self.broker.coordinator_key, "agent-run-" + label,
                                            operation, **params)

    def _response(self, entry, stage_id):
        slug = _slug(entry)
        body = ("Position: SYNTHETIC " + stage_id + ". Mechanism: deterministic S1 fixture. "
                "Strongest objection: no empirical support. Evidence limits: invented S1 only; "
                "external claims not in source. Methods: " + entry["id"] + " card v0.1; "
                "CANARY_" + stage_id + "; no tools or model; only frozen packet and authorized broker handoff. "
                "Coordinator saves exact inputs/outputs and files Notion/GitBook. Not Michael's conclusion.")
        if ".ballot." not in stage_id:
            return {"body": body}
        index = self.entries.index(entry)
        if self.scenario != "majority" and index == 8:
            return {"answer": None, "nomination": None, "rationale": body}
        split = 4 if self.scenario == "deadlock" else 5
        chosen = _slug(self.entries[0 if index < split else 1])
        return {"answer": "candidate-" + chosen, "nomination": "justice-" + chosen, "rationale": body}

    def stage(self, entry, phase):
        slug = _slug(entry)
        clerk = phase.startswith("clerk.")
        stage_id = (phase if clerk else "justice." + phase) + "." + slug
        actor = "clerk-" + slug + "-" + phase.split(".")[1] if clerk else "justice-" + slug
        resolved = resolve_persona(self.root, entry["id"], stage_id, actor)
        stage = resolved["stage"]
        self.serial += 1
        bundle = self.path / "bundles" / stage_id
        response = self._response(entry, stage_id)
        packet_text = json.dumps({"case_id": "agent-synthetic-v1", "question": QUESTION,
                                  "sources": {"S1": SOURCE}, "scenario": self.scenario,
                                  "synthetic_expected_response": response}, ensure_ascii=False, sort_keys=True)
        if not bundle.exists():
            view = self.broker.snapshot_view(self.broker.coordinator_key, actor)
            request = {
                "workflow": resolved["workflow_path"], "workflow_version": resolved["workflow"]["version"],
                "stage": stage_id, "actor": actor, "agent_id": entry["id"],
                "agent_version": resolved["agent"]["version"],
                "agents": {item["id"]: item["agent_path"] for item in self.entries},
                "routes": self.manifest["routes"],
                "packet": {"id": "agent-synthetic-v1", "text": packet_text,
                           "sha256": sha256_bytes(packet_text.encode("utf-8"))},
                "handoffs": [], "broker_view": view, "operation": stage["operation"],
            }
            prepare_bundle(request, self.root, bundle)
        dispatch, prompt = Supervisor.load_dispatch(bundle, self.root)
        if (dispatch["agent"]["id"] != entry["id"] or dispatch["stage"]["id"] != stage_id
                or dispatch["actor_id"] != actor or dispatch["operation"] != stage["operation"]
                or dispatch["route"] != self.manifest["routes"][entry["id"]][stage_id]
                or next(item for item in dispatch["inputs"] if item["type"] == "packet")["text"] != packet_text):
            raise ValueError("Frozen stage differs from operator assignment")
        self._completion = canonical_bytes(response).decode("utf-8")
        limit = self.registry["loop_policy"]["max_format_attempts"]
        for number in range(1, limit + 1):
            attempt_id = "stage-" + str(self.serial).zfill(3) + "-" + str(number)
            prior = self.supervisor._records.get(attempt_id)
            if prior is not None:
                if prior["dispatch"] != dispatch:
                    raise ValueError("Attempt identity differs from frozen stage")
                row = self.supervisor.recover_local(attempt_id)
                if row["state"] == "prepared":
                    row = self.supervisor.resume_prepared(attempt_id, prompt)
            else:
                row = self.supervisor.execute(dispatch, prompt, attempt_id=attempt_id)
            if row["state"] == "broker-applied":
                _save(bundle / "loop-receipt.json", {
                    "agent_id": entry["id"], "stage": stage_id, "actor": actor,
                    "registry_sha256": self.manifest["registry_sha256"],
                    "loop_policy": self.registry["loop_policy"], "attempt_id": attempt_id,
                    "dispatch_sha256": fingerprint(dispatch), "output_sha256": row["output_sha256"],
                    "handoff": "durable-broker-applied", "inference": "none: deterministic fixture",
                })
                return row
            if row["state"] != "failed" or row.get("failure") not in FORMAT_FAILURES:
                raise RuntimeError("Stage blocked at " + row["state"] + "; no automatic resubmission")
        raise RuntimeError("Declared format repair budget exhausted")

    def _checkpoint(self, label):
        if self.fault == label:
            raise InjectedStop("Injected coordinator stop at " + label + "; recover existing output")

    def run(self):
        for phase in ("initial", "clerk.supporting", "clerk.opposing"):
            for entry in self.entries:
                self.stage(entry, phase)
        self.admin("release-initial", "advance")
        self._checkpoint("after-initial")
        for entry in self.entries:
            self.stage(entry, "memorandum")
        self.admin("release-memoranda", "advance")
        self.admin("supplement", "supplement", supplement_id="synthetic-s2",
                   body="S2 invented common supplement: unchecked does not mean defective.")
        for number in range(1, 4):
            if number == 1:
                for entry in self.entries:
                    self.stage(entry, "candidate")
            for entry in self.entries:
                self.stage(entry, "argument-" + str(number))
            self.admin("release-argument-" + str(number), "advance")
            self._checkpoint("after-argument-" + str(number))
        if self.scenario != "majority":
            self.admin("approve-fixture-abstention", "approve_abstention", actor="justice-" + _slug(self.entries[-1]),
                       decision="SYNTHETIC simulated decision only, not Michael: indispensable fictional evidence absent; conditional vote cannot cure. Cure: supply fixture evidence.")
        for entry in self.entries:
            self.stage(entry, "ballot")
        self._checkpoint("before-tally")
        tally = self.admin("tally", "tally")
        if tally["answer"] is not None:
            author_entry = next(entry for entry in self.entries if "justice-" + _slug(entry) == tally["author"])
            self.stage(author_entry, "winning-brief")
            self._checkpoint("after-winning")
            for entry in self.entries:
                actor = "justice-" + _slug(entry)
                if actor == tally["author"]:
                    continue
                answer = tally["ballots"][actor]["answer"]
                kind = "abstention" if answer is None else "concurrence" if answer == tally["answer"] else "dissent"
                self.stage(entry, kind + "-brief")
        phase = self.broker.forum.phase
        if phase != ("deadlocked" if self.scenario == "deadlock" else "closed"):
            raise RuntimeError("Complete deterministic chamber did not reach its terminal phase")
        result = {
            "mode": "deterministic-synthetic", "phase": phase, "scenario": self.scenario,
            "agents": len(self.entries), "stages": self.serial, "tally": tally,
            "reservations": {key: sum(row["reservation"][key] for row in self.supervisor._records.values())
                             for key in ("generations", "output_tokens", "cost_microusd")},
            "events_sha256": fingerprint(self.broker.forum.events), "secure_admission": "blocked",
            "production_routes": "blocked", "provider_inference_calls": 0,
        }
        _save(self.path / "result.json", result)
        return result


def run_chamber_agents(output, **kwargs):
    run = ChamberAgents(output, **kwargs)
    try:
        return run.run()
    finally:
        run.close()
