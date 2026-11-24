"""Durable, coordinator-owned supervisor for frozen agent-stage dispatches.

This module does not provide isolation. Secure dispatch remains blocked.
"""

from __future__ import annotations

import argparse
import copy
import hashlib
import json
import math
import os
import re
import secrets
import time
import threading
from pathlib import Path
from typing import Any, Callable

from scripts.chamber_runtime import BrokerRuntime
from scripts.agent_contract import validate_frozen_dispatch, validate_bundle, prepare_bundle, load_json
from scripts.provider_adapters import create_adapter


STATES = {"prepared", "dispatched", "completed", "failed", "unknown", "validated", "broker-applied"}
MODEL_FIELDS = {
    "post": {"body"}, "brief": {"body"}, "candidate": {"body"},
    "vote": {"answer", "nomination", "rationale"},
}
BROKER_OPERATIONS = set(MODEL_FIELDS)
FORMAT_FAILURES = {"invalid-output-json", "output-fields-mismatch", "output-body-must-be-text", "output-byte-limit", "agent-output-byte-limit", "output-vote-fields-invalid"}


def canonical_hash(value: Any) -> str:
    data = json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False).encode("utf-8")
    return hashlib.sha256(data).hexdigest()


def _append(path: Path, record: dict) -> None:
    data = (json.dumps(record, ensure_ascii=False, sort_keys=True, separators=(",", ":")) + "\n").encode()
    with path.open("ab") as stream:
        written = stream.write(data)
        if written != len(data):
            raise OSError("short supervisor journal write")
        stream.flush()
        os.fsync(stream.fileno())


def _write_acceptance(path: Path, value: dict) -> None:
    encoded = (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2) + "\n").encode()
    if path.exists():
        if path.read_bytes() != encoded:
            raise RuntimeError("Acceptance artifact exists with different content; manual recovery required")
        return
    with path.open("xb") as stream:
        if stream.write(encoded) != len(encoded):
            raise OSError("short acceptance artifact write")
        stream.flush()
        os.fsync(stream.fileno())


def _read_journal(path: Path) -> dict[str, dict]:
    if not path.exists():
        return {}
    raw = path.read_bytes()
    if raw and not raw.endswith(b"\n"):
        raise RuntimeError("Incomplete supervisor journal; manual recovery required")
    records: dict[str, dict] = {}
    for line in raw.splitlines():
        row = load_json(line.decode("utf-8"))
        _validate_attempt(row)
        attempt = row.get("attempt_id")
        if not isinstance(attempt, str) or not re.fullmatch(r"[A-Za-z0-9_-]{1,100}", attempt):
            raise RuntimeError("Invalid supervisor journal record")
        previous = records.get(attempt)
        if previous and (row.get("state") not in _ALLOWED_NEXT.get(previous["state"], set())
                         or any(row.get(key) != previous.get(key) for key in _IMMUTABLE_FIELDS)):
            raise RuntimeError("Invalid supervisor state transition")
        if not previous and row.get("state") != "prepared":
            raise RuntimeError("Attempt journal must begin with prepared")
        if row.get("state") not in STATES:
            raise RuntimeError("Unknown supervisor state")
        records[attempt] = row
    return records


def _validate_attempt(row):
    """Validate each new emit and replay before trusting durable reservations."""
    try:
        if row["schema_version"] != "1.0.0":
            raise ValueError()
        dispatch = row["dispatch"]
        validate_frozen_dispatch(dispatch)
        if (row["dispatch_sha256"] != canonical_hash(dispatch)
                or row["prompt_sha256"] != dispatch["prompt"]["sha256"]
                or row["route_sha256"] != dispatch["route_sha256"]
                or row["operation_id"] != dispatch["dispatch_id"]
                or row["broker_request_id"] != row["operation_id"]
                or row["session_actor"] != dispatch["actor_id"]
                or row["reservation"] != {"generations": 1,
                    "output_tokens": dispatch["limits"]["output_tokens"],
                    "cost_microusd": dispatch["limits"]["max_cost_microusd"]}):
            raise ValueError()
        if any(type(row[key]) not in (int, float) or not math.isfinite(row[key])
               for key in ("created_at", "deadline")):
            raise ValueError()
        if row["deadline"] != row["created_at"] + dispatch["limits"]["timeout_seconds"]:
            raise ValueError()
        if "completion" in row:
            text = row["completion"]
            if not isinstance(text, str) or len(text.encode("utf-8")) > dispatch["limits"]["output_bytes"]:
                raise ValueError()
        if row["state"] in {"validated", "broker-applied"}:
            output = load_json(row["completion"])
            operation = dispatch["operation"]
            expected_params = {**operation["params"], **({"channel":operation["channel"]} if "channel" in operation else {}), **output}
            if (row["output_sha256"] != hashlib.sha256(row["completion"].encode("utf-8")).hexdigest()
                    or row["operation"] != operation["broker_operation"] or row["params"] != expected_params):
                raise ValueError()
    except (ValueError, TypeError, KeyError, AttributeError) as exc:
        raise RuntimeError("Invalid supervisor binding; preserve journal for manual recovery") from exc


_ALLOWED_NEXT = {
    "prepared": {"dispatched", "failed"},
    "dispatched": {"completed", "failed", "unknown"},
    "completed": {"validated", "failed"},
    "validated": {"broker-applied", "failed"},
    "failed": set(), "unknown": set(), "broker-applied": set(),
}
_IMMUTABLE_FIELDS = ("schema_version", "created_at", "dispatch", "dispatch_sha256", "prompt_sha256", "route_sha256", "operation_id",
                     "broker_request_id", "deadline", "reservation", "session_actor", "phase", "round", "attempt_id")


class Supervisor:
    """Executes one frozen dispatch through an injected adapter and broker."""

    def __init__(self, directory: str | Path, broker: BrokerRuntime,
                 adapter_factory: Callable[[dict], Any], *, clock: Callable[[], float] = time.time,
                 budget: dict | None = None):
        self.path = Path(directory).resolve()
        self._lock = threading.RLock()
        self._owner_file = None
        self._lifecycle_file = None
        from scripts.runtime_ownership import acquire_lifecycle
        try:
            try:
                self._lifecycle_file = acquire_lifecycle(self.path / "supervisor.lock")
            except OSError as exc:
                raise RuntimeError("Supervisor attempt store already owned or undergoing retention") from exc
            self.path.mkdir(parents=True, exist_ok=True)
            self._owner_file = (self.path / "supervisor.lock").open("a+b")
            if os.name == "nt":
                import msvcrt
                self._owner_file.seek(0, os.SEEK_END)
                if self._owner_file.tell() == 0:
                    self._owner_file.write(b"\0")
                    self._owner_file.flush()
                self._owner_file.seek(0)
                try:
                    msvcrt.locking(self._owner_file.fileno(), msvcrt.LK_NBLCK, 1)
                except OSError as exc:
                    raise RuntimeError("Supervisor attempt store already owned") from exc
            else:
                import fcntl
                try:
                    fcntl.flock(self._owner_file.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
                except OSError as exc:
                    raise RuntimeError("Supervisor attempt store already owned") from exc
        except BaseException:
            try:
                self.close()
            except OSError:
                pass  # Preserve the original ownership/initialization failure.
            raise
        self.broker = broker
        self.adapter_factory = adapter_factory
        self.clock = clock
        self._poisoned = False
        try:
            selected = ({"max_generations": 10, "max_output_tokens": 100000, "max_cost_microusd": 0}
                        if budget is None else copy.deepcopy(budget))
            if (not isinstance(selected, dict)
                    or set(selected) != {"max_generations", "max_output_tokens", "max_cost_microusd"}
                    or any(type(value) is not int or value < 0 for value in selected.values())):
                raise ValueError("Invalid immutable supervisor budget")
            self.budget = selected
            self.budget_path = self.path / "budget.json"
            if self.budget_path.exists():
                if json.loads(self.budget_path.read_text(encoding="utf-8")) != self.budget:
                    raise RuntimeError("Supervisor budget changed; use a new attempt directory")
            else:
                with self.budget_path.open("x", encoding="utf-8") as stream:
                    json.dump(self.budget, stream, sort_keys=True)
                    stream.write("\n")
                    stream.flush()
                    os.fsync(stream.fileno())
            self.journal = self.path / "attempts.jsonl"
            self._records = _read_journal(self.journal)
        except BaseException:
            try:
                self.close()
            except OSError:
                pass  # Preserve the original configuration/replay failure.
            raise

    def close(self) -> None:
        with self._lock:
            try:
                if self._owner_file is not None:
                    self._owner_file.close()
            finally:
                if self._lifecycle_file is not None:
                    self._lifecycle_file.close()

    def _record(self, attempt_id: str) -> dict:
        try:
            return self._records[attempt_id]
        except KeyError:
            raise KeyError("Unknown attempt") from None

    def _require_healthy(self) -> None:
        if self._owner_file.closed:
            raise RuntimeError("Supervisor store is closed")
        if self._poisoned:
            raise RuntimeError("Supervisor journal write failed; reopen before further work")

    def _transition(self, current: dict, state: str, **updates) -> dict:
        if self._poisoned:
            raise RuntimeError("Supervisor journal write failed; reopen before further work")
        if state not in _ALLOWED_NEXT.get(current["state"], set()):
            raise RuntimeError(f"Invalid transition {current['state']} -> {state}")
        row = {**current, **updates, "state": state, "updated_at": self.clock()}
        self._durable_append(row)
        self._records[row["attempt_id"]] = row
        return row

    def _durable_append(self, row: dict) -> None:
        if self._poisoned:
            raise RuntimeError("Supervisor journal write failed; reopen before further work")
        try:
            _validate_attempt(row)
            _append(self.journal, row)
        except OSError:
            self._poisoned = True
            raise

    @staticmethod
    def load_dispatch(bundle: str | Path, artifact_root: str | Path | None = None) -> tuple[dict, str]:
        root = Path(bundle).resolve(strict=True)
        if not root.is_dir():
            raise ValueError("dispatch bundle directory required")
        dispatch = validate_bundle(root, artifact_root)
        prompt_path = root / "prompt.txt"
        prompt_bytes = prompt_path.read_bytes()
        prompt = prompt_bytes.decode("utf-8")
        expected = dispatch.get("prompt", {})
        if (expected.get("file") != "prompt.txt"
                or expected.get("sha256") != hashlib.sha256(prompt_bytes).hexdigest()
                or expected.get("byte_count") != len(prompt_bytes)):
            raise ValueError("Prompt bytes do not match frozen dispatch")
        return dispatch, prompt

    @staticmethod
    def validate_dispatch(dispatch: dict) -> None:
        validate_frozen_dispatch(dispatch)
        if dispatch["route"]["adapter"] != "fake" or dispatch["route"]["status"] != "test-double":
            raise ValueError("Current supervisor supports fake test-double routes only")

    def _verify_handoffs(self, dispatch: dict) -> None:
        for item in dispatch["inputs"]:
            if item.get("type") != "handoff":
                continue
            stage_snapshot = dispatch["definition_snapshot"]["stage"]
            workflow_snapshot = dispatch["definition_snapshot"]["workflow"]
            source_definition = next((stage for stage in workflow_snapshot["stages"]
                                     if stage.get("id") == item.get("source_stage")), None)
            if (item.get("channel") != "handoff"
                    or item.get("recipient") != dispatch["agent"].get("id")
                    or item.get("barrier") not in stage_snapshot.get("requires", [])
                    or source_definition is None
                    or not any(handoff == {"recipient": item.get("recipient"), "channel": "handoff",
                                           "barrier": item.get("barrier")}
                               for handoff in source_definition.get("handoffs", []))
                    or item.get("acceptance") != {"mode": "synthetic-fixture", "status": "accepted",
                                                   "source_output_sha256": item.get("source_output_sha256")}):
                raise ValueError("Handoff is not authorized by the frozen workflow")
            digest = item.get("source_output_sha256")
            candidates = [row for row in self._records.values()
                          if row["state"] == "broker-applied"
                          and row["dispatch"]["workflow"] == dispatch["workflow"]
                          and row["dispatch"]["stage"]["sha256"] == canonical_hash(source_definition)
                          and row["dispatch"]["agent"]["definition_sha256"] == canonical_hash(
                              dispatch["definition_snapshot"]["agents"].get(item.get("sender")))
                          and row["dispatch"].get("stage", {}).get("id") == item.get("source_stage")
                          and row.get("output_sha256") == digest
                          and row["dispatch"].get("agent", {}).get("id") == item.get("sender")]
            if len(candidates) != 1:
                raise ValueError("Handoff lacks one exact prior broker-applied source")
            source = candidates[0]
            if source.get("params", {}).get("body") != item.get("text"):
                raise ValueError("Handoff text differs from accepted source body")
            outcome = self.broker.lookup_request(self.broker.coordinator_key, source["session_actor"],
                                                 source["broker_request_id"], source["operation"], source["params"])
            if outcome is None or outcome.get("status") != "accepted" or outcome.get("value") != source.get("broker_result"):
                raise ValueError("Handoff source broker acceptance is unavailable")

    def _verify_broker_view(self, view: dict, dispatch: dict) -> None:
        if view is None:
            return
        actor=dispatch["actor_id"]
        if view != self.broker.snapshot_view(self.broker.coordinator_key, actor):
            raise ValueError("Broker view is stale or differs from current actor authorization")
        workflow=dispatch["definition_snapshot"]["workflow"]
        current_stages={stage["id"]:stage for stage in workflow["stages"]}
        agents=dispatch["definition_snapshot"]["agents"]
        model_kinds={"initial","clerk-note","memorandum","argument","candidate","ballot","brief"}
        for event in view["events"]:
            if event.get("kind") not in model_kinds:
                continue
            matches=[]
            for row in self._records.values():
                if (row["state"] != "broker-applied" or row.get("session_actor") != event.get("actor")
                        or (row.get("phase"),row.get("round")) != (event.get("phase"),event.get("round"))
                        or row["dispatch"].get("workflow") != dispatch.get("workflow")):
                    continue
                op=row.get("operation"); params=row.get("params",{})
                source_stage=current_stages.get(row["dispatch"].get("stage",{}).get("id"))
                source_agent=agents.get(row["dispatch"].get("agent",{}).get("id"))
                if (source_stage is None or source_agent is None
                        or source_stage.get("actor") != event.get("actor")
                        or source_stage.get("agent") != row["dispatch"].get("agent",{}).get("id")
                        or row["dispatch"].get("stage",{}).get("sha256") != canonical_hash(source_stage)
                        or row["dispatch"].get("agent",{}).get("definition_sha256") != canonical_hash(source_agent)
                        or row["dispatch"].get("operation") != source_stage.get("operation")):
                    continue
                if event["kind"] in {"initial","clerk-note","memorandum","argument"}:
                    match=(op=="post" and params.get("kind")==event["kind"]
                           and params.get("body")==event.get("body") and params.get("channel")==event.get("channel"))
                elif event["kind"]=="candidate":
                    body=event.get("body",{})
                    match=(op=="candidate" and params.get("answer_id")==body.get("id")
                           and params.get("body")==body.get("answer"))
                elif event["kind"]=="ballot":
                    match=(op=="vote" and {k:params.get(k) for k in ("answer","nomination","rationale")}==event.get("body"))
                else:
                    body=event.get("body",{})
                    match=(op=="brief" and params.get("kind")==body.get("kind")
                           and params.get("body")==body.get("text"))
                if match:
                    outcome=self.broker.lookup_request(self.broker.coordinator_key,row["session_actor"],
                                                       row["broker_request_id"],row["operation"],row["params"])
                    expected_result=event["id"] if op=="post" else None
                    if (outcome is not None and outcome.get("status")=="accepted"
                            and outcome.get("value")==row.get("broker_result")==expected_result):
                        matches.append(row)
            if len(matches)!=1:
                raise ValueError("Broker view contains a model event without one durable supervisor acceptance")

    def prepare(self, dispatch: dict, prompt: str, *, attempt_id: str | None = None) -> dict:
        with self._lock:
            self._require_healthy()
            return self._prepare(copy.deepcopy(dispatch), prompt, attempt_id=attempt_id)

    def _prepare(self, dispatch: dict, prompt: str, *, attempt_id: str | None = None) -> dict:
        self.validate_dispatch(dispatch)
        self._verify_handoffs(dispatch)
        operation = dispatch["operation"]
        actor=dispatch["actor_id"]
        preflight_params=dict(operation["params"])
        if "channel" in operation: preflight_params["channel"]=operation["channel"]
        self.broker.preflight_operation(self.broker.coordinator_key, actor,
                                        operation["broker_operation"], preflight_params)
        view=dispatch.get("broker_view")
        self._verify_broker_view(view,dispatch)
        if not isinstance(prompt, str):
            raise ValueError("Exact prompt text required")
        encoded = prompt.encode("utf-8")
        if len(encoded) > dispatch["limits"]["input_bytes"]:
            raise ValueError("Prompt exceeds reserved input bytes")
        if dispatch["prompt"].get("sha256") != hashlib.sha256(encoded).hexdigest():
            raise ValueError("Prompt hash mismatch")
        attempt_id = attempt_id or secrets.token_hex(16)
        if not re.fullmatch(r"[A-Za-z0-9_-]{1,100}", attempt_id):
            raise ValueError("Invalid attempt ID")
        if attempt_id in self._records:
            raise ValueError("Attempt ID already exists")
        prior = [row for row in self._records.values() if row["dispatch"]["dispatch_id"] == dispatch["dispatch_id"]]
        # Preserve the existing two fresh-context format attempts. An explicit
        # coordinator call may repair known schema rejection, never UNKNOWN or
        # changed route/input. Both reservations survive restart; no auto retry.
        if prior and (len(prior) >= 2 or any(
                row["state"] != "failed" or row.get("failure") not in FORMAT_FAILURES
                or row["dispatch_sha256"] != canonical_hash(dispatch) for row in prior)):
            raise ValueError("Dispatch cannot be retried; inspect durable outcome")
        reservation = {"generations": 1, "output_tokens": dispatch["limits"]["output_tokens"],
                       "cost_microusd": dispatch["limits"].get("max_cost_microusd", 0)}
        reserved = {key: sum(row.get("reservation", {}).get(key, 0) for row in self._records.values())
                    for key in reservation}
        if (reserved["generations"] + reservation["generations"] > self.budget["max_generations"]
                or reserved["output_tokens"] + reservation["output_tokens"] > self.budget["max_output_tokens"]
                or reserved["cost_microusd"] + reservation["cost_microusd"] > self.budget["max_cost_microusd"]):
            raise ValueError("Durable supervisor reservation exhausted")
        operation_id = dispatch["dispatch_id"]
        now = self.clock()
        row = {"schema_version": "1.0.0", "attempt_id": attempt_id, "state": "prepared", "dispatch": dispatch,
               "dispatch_sha256": canonical_hash(dispatch), "prompt_sha256": hashlib.sha256(encoded).hexdigest(),
               "route_sha256": dispatch["route_sha256"], "operation_id": operation_id,
               "broker_request_id": operation_id, "deadline": now + dispatch["limits"]["timeout_seconds"],
               "reservation": reservation, "created_at": now,
               "session_actor": dispatch["actor_id"], "phase": self.broker.forum.phase,
               "round": self.broker.forum.round}
        self._durable_append(row)
        self._records[attempt_id] = row
        return row

    def execute(self, dispatch: dict, prompt: str, *, attempt_id: str | None = None) -> dict:
        with self._lock:
            self._require_healthy()
            frozen = copy.deepcopy(dispatch)
            return self._execute(frozen, prompt, attempt_id=attempt_id)

    def resume_prepared(self, attempt_id: str, prompt: str) -> dict:
        """Resume a durable reservation only when no provider dispatch began."""
        with self._lock:
            self._require_healthy()
            row=self._record(attempt_id)
            if row["state"] != "prepared":
                raise ValueError("Only a prepared, undispatched attempt can resume")
            dispatch=row["dispatch"]
            self.validate_dispatch(dispatch)
            self._verify_handoffs(dispatch)
            actor=dispatch["actor_id"]
            operation=dispatch["operation"]
            preflight_params=dict(operation["params"])
            if "channel" in operation: preflight_params["channel"]=operation["channel"]
            self.broker.preflight_operation(self.broker.coordinator_key,actor,
                                            operation["broker_operation"],preflight_params)
            view=dispatch.get("broker_view")
            self._verify_broker_view(view,dispatch)
            if (not isinstance(prompt,str) or hashlib.sha256(prompt.encode("utf-8")).hexdigest()!=row["prompt_sha256"]
                    or len(prompt.encode("utf-8")) > dispatch["limits"]["input_bytes"]):
                raise ValueError("Exact reserved prompt required")
            if self.clock() >= row["deadline"]:
                return self._transition(row,"failed",failure="deadline-before-dispatch")
            return self._dispatch_prepared(row,prompt)

    def _execute(self, dispatch: dict, prompt: str, *, attempt_id: str | None = None) -> dict:
        row = self.prepare(dispatch, prompt, attempt_id=attempt_id)
        return self._dispatch_prepared(row,prompt)

    def _dispatch_prepared(self,row:dict,prompt:str)->dict:
        dispatch=row["dispatch"]
        try:
            view=dispatch.get("broker_view")
            try:
                self._verify_broker_view(view,dispatch)
            except ValueError:
                return self._transition(row,"failed",failure="broker-view-invalid-before-dispatch")
            if self.clock() >= row["deadline"]:
                return self._transition(row, "failed", failure="deadline-before-dispatch")
            row = self._transition(row, "dispatched", dispatched_at=self.clock())
            adapter = self.adapter_factory(copy.deepcopy(dispatch["route"]))
            result = adapter.complete(prompt)
            if (not isinstance(result, tuple) or len(result) != 2
                    or not isinstance(result[0], str) or not isinstance(result[1], dict)):
                return self._transition(row, "failed", failure="invalid-adapter-result")
            text, receipt = result
            if self.clock() >= row["deadline"]:
                return self._transition(row, "unknown", failure="deadline-after-dispatch")
            if len(text.encode("utf-8")) > dispatch["limits"]["output_bytes"]:
                return self._transition(row, "failed", failure="output-byte-limit")
            if len(text.encode("utf-8")) > dispatch["agent"]["output_contract"]["max_bytes"]:
                return self._transition(row, "failed", failure="agent-output-byte-limit")
            row = self._transition(row, "completed", completion=text, receipt=self._sanitize_receipt(receipt))
            return self._validate_and_apply(row, text, row["receipt"])
        except Exception as exc:
            current = self._records.get(row["attempt_id"], row)
            if self._poisoned:
                raise
            from scripts.chamber_gateway import gateway_failure
            diagnostic = gateway_failure(exc)
            details = {"gateway_failure": diagnostic} if diagnostic else {}
            if current["state"] == "dispatched":
                try:
                    self._transition(current, "unknown", failure=type(exc).__name__, **details)
                except Exception:
                    pass
            elif current["state"] == "prepared":
                try:
                    self._transition(current, "failed", failure=type(exc).__name__, **details)
                except Exception:
                    pass
            raise

    @staticmethod
    def _sanitize_receipt(receipt: dict) -> dict:
        allowed = {"route_id", "route_sha256", "model", "provider", "auth_class", "termination", "usage", "adapter_version", "output_schema_sha256"}
        sanitized = {key: receipt.get(key) for key in allowed if key in receipt}
        for key in ("route_id", "route_sha256", "model", "provider", "auth_class", "termination", "adapter_version"):
            if key in sanitized and (not isinstance(sanitized[key], str) or len(sanitized[key]) > 256):
                sanitized[key] = "invalid"
        if 'output_schema_sha256' in sanitized and (not isinstance(sanitized['output_schema_sha256'], str)
                or not re.fullmatch(r'[0-9a-f]{64}', sanitized['output_schema_sha256'])):
            sanitized['output_schema_sha256'] = 'invalid'
        usage = sanitized.get("usage")
        sanitized["usage"] = ({key: (usage[key] if type(usage.get(key)) is int and 0 <= usage[key] <= 10**12 else None)
                               for key in ("input_tokens", "output_tokens", "cost_microusd") if key in usage}
                              if isinstance(usage, dict) else None)
        return sanitized

    def _validate_and_apply(self, row: dict, text: str, receipt: dict) -> dict:
        dispatch = row["dispatch"]
        route = dispatch["route"]
        if (receipt.get("route_id") != route["route_id"]
                or receipt.get("route_sha256") != row["route_sha256"]
                or receipt.get("model") != route["model"]
                or receipt.get("auth_class") != route["auth_class"]
                or receipt.get("termination") != "stop"):
            return self._transition(row, "failed", failure="route-or-termination-mismatch")
        usage = receipt.get("usage")
        if not isinstance(usage, dict):
            return self._transition(row, "failed", failure="usage-missing")
        for key in ("output_tokens", "cost_microusd"):
            value = usage.get(key)
            limit = dispatch["limits"].get(key if key != "cost_microusd" else "max_cost_microusd")
            if type(value) is not int or value < 0 or (limit is not None and value > limit):
                return self._transition(row, "failed", failure=f"{key}-reservation-exceeded")
        try:
            output = load_json(text)
        except (TypeError, ValueError):
            return self._transition(row, "failed", failure="invalid-output-json")
        operation = dispatch["operation"]
        op = operation["broker_operation"]
        fields = set(dispatch["agent"]["output_contract"]["exact_keys"])
        if not isinstance(output, dict) or set(output) != fields:
            return self._transition(row, "failed", failure="output-fields-mismatch")
        if "body" in fields and not isinstance(output["body"], str):
            return self._transition(row, "failed", failure="output-body-must-be-text")
        if op == "vote" and (output["answer"] is not None and not isinstance(output["answer"],str)
                              or output["nomination"] is not None and not isinstance(output["nomination"],str)
                              or not isinstance(output["rationale"],str)):
            return self._transition(row, "failed", failure="output-vote-fields-invalid")
        params = dict(operation["params"])
        if "channel" in operation:
            params.setdefault("channel", operation["channel"])
        if set(params) & fields:
            return self._transition(row, "failed", failure="model-field-authority-collision")
        params.update(output)
        row = self._transition(row, "validated", output_sha256=hashlib.sha256(text.encode()).hexdigest(),
                                operation=op, params=params)
        return self._apply_validated(row)

    def recover_local(self, attempt_id: str) -> dict:
        with self._lock:
            self._require_healthy()
            return self._recover_local(attempt_id)

    def _recover_local(self, attempt_id: str) -> dict:
        row = self._record(attempt_id)
        if row["state"] == "dispatched":
            return self._transition(row, "unknown", failure="restart-after-dispatch-without-durable-completion")
        if row["state"] == "completed":
            return self._validate_and_apply(row, row["completion"], row["receipt"])
        if row["state"] == "validated":
            return self._apply_validated(row)
        if row["state"] == "broker-applied":
            artifact = self.path / f"accepted-{attempt_id}.json"
            outcome = self.broker.lookup_request(self.broker.coordinator_key, row["session_actor"],
                                                 row["broker_request_id"], row["operation"], row["params"])
            if outcome is None or outcome.get("status") != "accepted" or outcome.get("value") != row.get("broker_result"):
                raise RuntimeError("Durable broker outcome differs; manual recovery required")
            _write_acceptance(artifact, {"attempt_id": attempt_id, "dispatch_sha256": row["dispatch_sha256"],
                                        "prompt_sha256": row["prompt_sha256"], "route_sha256": row["route_sha256"],
                                        "operation_id": row["operation_id"], "operation": row["operation"],
                                        "params": row["params"], "result": row["broker_result"],
                                        "output": row["completion"], "output_sha256": row["output_sha256"]})
            return row
        return row

    def _apply_validated(self, row: dict) -> dict:
        dispatch = row["dispatch"]
        prior = self.broker.lookup_request(self.broker.coordinator_key, dispatch["actor_id"],
                                           row["broker_request_id"], row["operation"], row["params"])
        if prior is None:
            if (self.broker.forum.phase, self.broker.forum.round) != (row["phase"], row["round"]):
                raise RuntimeError("Broker phase changed after stage preparation; refusing stale application")
            self._verify_broker_view(dispatch.get("broker_view"), dispatch)
            token = self.broker.issue_session(self.broker.coordinator_key, dispatch["actor_id"])
            try:
                result = self.broker.call(token, row["broker_request_id"], row["operation"], **row["params"])
            except Exception:
                rejected = self.broker.lookup_request(self.broker.coordinator_key, dispatch["actor_id"],
                                                      row["broker_request_id"], row["operation"], row["params"])
                if rejected is not None and rejected.get("status") == "rejected":
                    return self._transition(row, "failed", failure="broker-rejected")
                raise
        elif prior["status"] == "accepted":
            result = prior["value"]
        else:
            return self._transition(row, "failed", failure="broker-rejected")
        applied = self._transition(row, "broker-applied", broker_result=result)
        _write_acceptance(self.path / f"accepted-{applied['attempt_id']}.json", {
            "attempt_id": applied["attempt_id"], "dispatch_sha256": applied["dispatch_sha256"],
            "prompt_sha256": applied["prompt_sha256"], "route_sha256": applied["route_sha256"],
            "operation_id": applied["operation_id"], "operation": applied["operation"],
            "params": applied["params"], "result": result, "output": applied["completion"],
            "output_sha256": applied["output_sha256"]})
        return applied


def _write_bundle(directory: Path, request: dict, artifact_root: Path) -> Path:
    prepare_bundle(request, artifact_root, directory)
    return directory


def run_fake_fixture(output: str | Path, artifact_root: str | Path | None = None) -> dict:
    """Run frozen WP1 A1/B1/A2 bundles against local fake adapters and protocol broker."""
    output = Path(output).resolve()
    if output.exists():
        raise ValueError("Fixture output directory must be new")
    root = Path(artifact_root or Path(__file__).resolve().parents[1]).resolve(strict=True)
    fixtures = root / "tests" / "fixtures" / "agent-contract"
    requests = {stage: json.loads((fixtures / f"request-{stage.lower()}.json").read_text(encoding="utf-8"))
                for stage in ("A1", "B1", "A2")}
    output.mkdir(parents=True)
    broker = BrokerRuntime(output / "broker", ["fixture-a"], {"fixture-a-clerk": "fixture-a"},
                           "Synthetic supervisor fixture only.", mode="protocol")
    supervisor = None
    try:
        supervisor = Supervisor(output / "supervisor", broker, create_adapter)
        a1_bundle = _write_bundle(output / "bundles" / "A1", requests["A1"], root)
        a1_dispatch, a1_prompt = Supervisor.load_dispatch(a1_bundle, root)
        a1 = supervisor.execute(a1_dispatch, a1_prompt)
        if a1["state"] != "broker-applied":
            raise RuntimeError("A1 did not reach broker-applied")

        b1_bundle = _write_bundle(output / "bundles" / "B1", requests["B1"], root)
        b1_dispatch, b1_prompt = Supervisor.load_dispatch(b1_bundle, root)
        a1_text = json.loads(a1["completion"])["body"]
        if "CANARY_PACKET_A1_ONLY" in b1_prompt or a1_text in b1_prompt:
            raise RuntimeError("B1 prompt contains forbidden prior-stage material")
        if "CANARY_PACKET_B1_ONLY" not in b1_prompt:
            raise RuntimeError("B1 prompt lost its authorized canary")
        b1 = supervisor.execute(b1_dispatch, b1_prompt)
        if b1["state"] != "broker-applied":
            raise RuntimeError("B1 did not reach broker-applied")

        broker.coordinator_call(broker.coordinator_key, "fixture-advance-A1", "advance")
        b1_output = json.loads(b1["completion"])
        b1_text = b1_output["body"]
        output_digest = hashlib.sha256(b1["completion"].encode("utf-8")).hexdigest()
        broker_outcome = broker.lookup_request(broker.coordinator_key, b1["session_actor"],
                                               b1["broker_request_id"], b1["operation"], b1["params"])
        if (broker_outcome is None or broker_outcome["status"] != "accepted"
                or broker_outcome["value"] != b1["broker_result"]):
            raise RuntimeError("B1 handoff lacks an exact durable broker acceptance")
        requests["A2"]["handoffs"] = [{
            "id": "fixture-handoff-B1-A2", "sender": "synthetic-b1", "recipient": "synthetic-a1",
            "source_stage": "B1", "channel": "handoff", "barrier": "B1_complete", "text": b1_text,
            "sha256": hashlib.sha256(b1_text.encode("utf-8")).hexdigest(),
            "source_output_sha256": output_digest,
            "acceptance": {"mode": "synthetic-fixture", "status": "accepted",
                           "source_output_sha256": output_digest},
        }]
        a2_bundle = _write_bundle(output / "bundles" / "A2", requests["A2"], root)
        a2_dispatch, a2_prompt = Supervisor.load_dispatch(a2_bundle, root)
        if "CANARY_PACKET_A1_ONLY" in a2_prompt or a1_text in a2_prompt or b1_text not in a2_prompt:
            raise RuntimeError("A2 prompt does not contain the exact authorized handoff boundary")
        a2 = supervisor.execute(a2_dispatch, a2_prompt)
        if a2["state"] != "broker-applied":
            raise RuntimeError("A2 did not reach broker-applied")
        return {"stages": {"A1": a1["state"], "B1": b1["state"], "A2": a2["state"]},
                "route_ids": {"A1": a1_dispatch["route"]["route_id"],
                              "B1": b1_dispatch["route"]["route_id"],
                              "A2": a2_dispatch["route"]["route_id"]},
                "canary_checks": {"B1_excludes_A1": True, "A2_excludes_A1": True,
                                  "A2_includes_B1_handoff": True},
                "handoff_provenance": {"B1_output_sha256": output_digest,
                                        "handoff_text_sha256": hashlib.sha256(b1_text.encode("utf-8")).hexdigest(),
                                        "broker_acceptance": "exact durable lookup matched"},
                "accepted": {stage: str(output / "supervisor" / f"accepted-{row['attempt_id']}.json")
                             for stage, row in (("A1", a1), ("B1", b1), ("A2", a2))}}
    finally:
        if supervisor is not None:
            supervisor.close()
        broker.close()


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Run the local fake-only A1/B1/A2 supervisor fixture")
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--artifact-root", type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args(argv)
    try:
        result = run_fake_fixture(args.output, args.artifact_root)
        print(json.dumps(result, sort_keys=True))
        return 0
    except Exception as exc:
        print(json.dumps({"error": type(exc).__name__, "detail": "Fake-only supervisor fixture failed."}, sort_keys=True))
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
