"""Trusted coordinator specialist dispatcher and spend ledger. No worker isolation.

Use load_routes(), BudgetLedger(path), and Dispatcher.dispatch(Task(...), payload).
The bundled model routes await live qualification. Fixture mode uses injected handlers.
"""

from dataclasses import asdict, dataclass
import hashlib
import json
from pathlib import Path
import re
import sqlite3
from contextlib import closing
from time import monotonic


CASE_CAP_MICROS = 2_000_000
ROUTE_FILE = Path(__file__).resolve().parents[1] / "agents" / "support-routes-v1.json"
SCOPES = ("public", "case-common", "case-private")
RESEARCH = ("research", "round-1", "round-2")
QUESTIONS = ("before", "round-1", "round-2", "after")
EDITORIAL = ("after", "editorial")
TASK_POLICY = {
    "deterministic": {"coordinator": (*RESEARCH, *EDITORIAL, "before", "ballot", "archive")},
    "extract": {"coordinator": RESEARCH, "cleaning-crew": EDITORIAL},
    "relevance": {"coordinator": RESEARCH},
    "suitability": {"coordinator": (*RESEARCH, "before", "after", "archive")},
    "semantic-flag": {"cleaning-crew": EDITORIAL},
    "candidate-score": {"potential-questions": QUESTIONS},
    "archive-preview": {"coordinator": ("archive",)},
    "query-expansion": {"coordinator": RESEARCH},
    "question-candidates": {"potential-questions": QUESTIONS},
    "clerk-prose": {"clerk": ("initial", "memorandum", "argument", "round-1", "round-2", "briefs", "after")},
    "edit": {"cleaning-crew": EDITORIAL},
    "question-development": {"potential-questions": QUESTIONS},
    "final-agenda": {"potential-questions": ("after",)},
    "ballot-decision": {"justice": ("ballot",)},
    "ballot-rationale": {"justice": ("ballot",), "ballot-rationale": ("ballot",)},
}


class RoutingError(RuntimeError):
    """No authorized dispatch or an unresolved dispatch outcome."""


class QualityFailure(RoutingError):
    """A completed, measured response failed a known quality check."""

    def __init__(self, reason, result):
        super().__init__(reason)
        self.result = result


@dataclass(frozen=True)
class Task:
    case_id: str
    task_id: str
    role: str
    phase: str
    kind: str
    access_scope: str
    input_hashes: tuple[str, ...]
    output_contract: str
    input_tokens: int
    output_tokens: int
    profile: str = "default"
    actor: str | None = None


@dataclass(frozen=True)
class Route:
    id: str
    model: str
    upstream: str
    interface: str
    billing: str
    profile: str
    tier: int
    kinds: tuple[str, ...]
    scopes: tuple[str, ...]
    context_tokens: int
    output_tokens: int
    input_micros_per_million_tokens: int | None
    output_micros_per_million_tokens: int | None
    credential_env: str | None = None
    effort: str | None = None
    escalates_to: str | None = None

    def reservation(self, task, billable_input=None):
        if self.billing != "openrouter":
            return 0
        inputs = task.input_tokens if billable_input is None else billable_input
        total = (inputs * self.input_micros_per_million_tokens
                 + task.output_tokens * self.output_micros_per_million_tokens)
        return (total + 999_999) // 1_000_000

    def context_input(self, task, payload):
        if self.billing != "openrouter":
            return task.input_tokens
        return max(task.input_tokens, len(_json(payload).encode("utf-8")) + 256)

    def billable_input(self, task, payload):
        bound = self.context_input(task, payload)
        if self.interface == "decisions" and isinstance(payload, dict):
            questions = payload.get("questions")
            if isinstance(questions, dict):
                bound *= max(len(questions), 1)
        return bound


@dataclass(frozen=True)
class DispatchResult:
    value: object
    input_tokens: int | None = None
    output_tokens: int | None = None
    charge_micros: int | None = None
    latency_ms: int | None = None


def _integer(value, lower=0):
    return type(value) is int and value >= lower


def _json(value):
    return json.dumps(value, allow_nan=False, sort_keys=True, ensure_ascii=False, separators=(",", ":"))


def _validate_routes(routes):
    by_id = {route.id: route for route in routes}
    if len(by_id) != len(routes):
        raise RoutingError("duplicate route")
    for route in routes:
        if any(not isinstance(value, str) or not value.strip() or "astra" in value.casefold()
               for value in (route.id, route.model, route.upstream, route.profile, route.interface)):
            raise RoutingError("invalid or prohibited route identity")
        if (not route.kinds or set(route.kinds) - TASK_POLICY.keys() or not route.scopes
                or set(route.scopes) - set(SCOPES)
                or not _integer(route.output_tokens, 1)
                or not _integer(route.context_tokens, route.output_tokens)):
            raise RoutingError("invalid route capability")
        if route.billing == "openrouter":
            prices = (route.input_micros_per_million_tokens, route.output_micros_per_million_tokens)
            if (any(not _integer(price) or price > 2_000_000 for price in prices)
                    or (route.profile == "ling-free") != (not any(prices))):
                raise RoutingError("OpenRouter price outside inexpensive or free policy")
        elif (route.billing not in ("local", "subscription")
              or route.input_micros_per_million_tokens is not None
              or route.output_micros_per_million_tokens is not None):
            raise RoutingError("invalid billing policy")
        if route.billing == "local" and (route.interface != "code" or route.model != "deterministic"
                                          or route.kinds != ("deterministic",)):
            raise RoutingError("local dispatch requires a deterministic code route")
        if route.escalates_to:
            target = by_id.get(route.escalates_to)
            if (target is None or target.tier <= route.tier or target.profile != route.profile
                    or "ballot-decision" in route.kinds):
                raise RoutingError("invalid escalation path")
    return by_id


def load_routes(path=None):
    data = json.loads(Path(path or ROUTE_FILE).read_text(encoding="utf-8"))
    if data["version"] != 1:
        raise RoutingError("unsupported route version")
    routes = tuple(Route(**{**row, "kinds": tuple(row["kinds"]), "scopes": tuple(row["scopes"])})
                   for row in data["routes"])
    _validate_routes(routes)
    return routes


class BudgetLedger:
    """Atomic reservations shared by coordinators opening the same case ledger."""

    def __init__(self, path):
        self.path = Path(path)
        with closing(self._connect()) as db:
            db.execute("""CREATE TABLE IF NOT EXISTS specialist_attempt (
                case_id TEXT NOT NULL, task_id TEXT NOT NULL, attempt INTEGER NOT NULL,
                route_id TEXT NOT NULL, status TEXT NOT NULL,
                reserved INTEGER NOT NULL, charged INTEGER, request_json TEXT NOT NULL,
                outcome_json TEXT, PRIMARY KEY(case_id, task_id, attempt))""")

    def _connect(self):
        return sqlite3.connect(self.path, isolation_level=None)

    def reserve(self, task, route, attempt, request, billable_input=None):
        reserved = route.reservation(task, billable_input)
        with closing(self._connect()) as db:
            db.execute("BEGIN IMMEDIATE")
            prior = db.execute(
                """SELECT attempt, status FROM specialist_attempt WHERE case_id=? AND task_id=?
                   ORDER BY attempt DESC LIMIT 1""", (task.case_id, task.task_id)
            ).fetchone()
            if ((attempt == 1 and prior is not None)
                    or (attempt > 1 and prior != (attempt - 1, "quality-failure"))):
                raise RoutingError("task already dispatched or requires manual recovery")
            committed = self._committed(db, task.case_id)
            if committed + reserved > CASE_CAP_MICROS:
                raise RoutingError("case OpenRouter budget exhausted")
            db.execute("INSERT INTO specialist_attempt VALUES (?,?,?,?,'pending',?,NULL,?,NULL)",
                       (task.case_id, task.task_id, attempt, route.id, reserved, _json(request)))
            db.commit()

    @staticmethod
    def _committed(db, case_id):
        return db.execute(
            "SELECT COALESCE(SUM(COALESCE(charged,reserved)),0) FROM specialist_attempt WHERE case_id=?",
            (case_id,),
        ).fetchone()[0]

    def remaining(self, case_id):
        with closing(self._connect()) as db:
            return CASE_CAP_MICROS - self._committed(db, case_id)

    def finish(self, task, attempt, status, outcome, charged=None):
        with closing(self._connect()) as db:
            updated = db.execute(
                """UPDATE specialist_attempt SET status=?, charged=?, outcome_json=?
                   WHERE case_id=? AND task_id=? AND attempt=? AND status='pending'""",
                (status, charged, _json(outcome), task.case_id, task.task_id, attempt),
            )
            if updated.rowcount != 1:
                raise RoutingError("reservation missing or already resolved")

    def records(self, case_id):
        with closing(self._connect()) as db:
            db.row_factory = sqlite3.Row
            rows = db.execute(
                "SELECT * FROM specialist_attempt WHERE case_id=? ORDER BY rowid", (case_id,)
            ).fetchall()
        return [{**dict(row), "request": json.loads(row["request_json"]),
                 "outcome": json.loads(row["outcome_json"]) if row["outcome_json"] else None}
                for row in rows]


def _validate_task(task):
    if task.phase not in TASK_POLICY.get(task.kind, {}).get(task.role, ()):
        raise RoutingError("task role and phase are outside adaptive routing policy")
    if (not _integer(task.input_tokens, 1)
            or not _integer(task.output_tokens, 1)
            or not all(isinstance(value, str) and value.strip()
                       for value in (task.case_id, task.task_id, task.output_contract, task.profile))
            or not task.input_hashes
            or any(not isinstance(digest, str) or not re.fullmatch("[0-9a-f]{64}", digest)
                   for digest in task.input_hashes)):
        raise RoutingError("invalid task contract")
    if not re.fullmatch(r"[a-zA-Z0-9_.-]+", task.case_id):
        raise RoutingError("invalid case identity")
    scopes = {"public", f"case-common:{task.case_id}"}
    if isinstance(task.actor, str) and re.fullmatch(r"[a-zA-Z0-9_.-]+", task.actor):
        scopes.add(f"case-private:{task.case_id}:{task.actor}")
    if task.access_scope not in scopes:
        raise RoutingError("scope must bind to the task case and private actor")


def _check_result(result, task, route, billable_input=None):
    if not isinstance(result, DispatchResult):
        raise RoutingError("handler returned no dispatch receipt")
    max_input = task.input_tokens if billable_input is None else billable_input
    for actual, maximum in ((result.input_tokens, max_input), (result.output_tokens, task.output_tokens)):
        if actual is not None and (not _integer(actual) or actual > maximum):
            raise RoutingError("reported usage exceeds reserved bounds")
    if result.latency_ms is not None and not _integer(result.latency_ms):
        raise RoutingError("invalid latency")
    charge = result.charge_micros
    if route.billing == "openrouter":
        if not _integer(charge) or charge > route.reservation(task, billable_input):
            raise RoutingError("missing or out-of-policy charge")
    elif charge is not None:
        raise RoutingError("unexpected OpenRouter charge for local or subscription route")


class Dispatcher:
    def __init__(self, routes, ledger, handlers, *, fixture=False, validators=None):
        self.routes = _validate_routes(tuple(routes))
        self.ledger = ledger
        self.handlers = handlers
        self.fixture = fixture
        self.validators = validators or {}

    def eligible_routes(self, task, payload=None):
        """Report matching routes; supply payload for the conservative spend estimate."""
        _validate_task(task)
        remaining = self.ledger.remaining(task.case_id)
        rows = []
        for route in self.routes.values():
            if (task.kind not in route.kinds or task.profile != route.profile
                    or task.access_scope.split(":", 1)[0] not in route.scopes
                    or task.output_tokens > route.output_tokens
                    or route.context_input(task, payload) + task.output_tokens > route.context_tokens):
                continue
            status = "ready"
            if route.billing != "local" and self.fixture is not True:
                status = "pending-live-qualification"
            elif route.id not in self.handlers:
                status = "handler-unavailable"
            elif route.reservation(task, route.billable_input(task, payload)) > remaining:
                status = "budget-exhausted"
            rows.append((route, status))
        return tuple(rows)

    def dispatch(self, task, payload, *, assessment=None):
        _validate_task(task)
        if assessment is not None and assessment not in ("suitable", "insufficient", "review"):
            raise RoutingError("assessment must use an authorized disposition")
        if assessment in ("insufficient", "review"):
            raise RoutingError("routing assessment requires coordinator review")
        eligible = [route for route, status in self.eligible_routes(task, payload) if status == "ready"]
        if not eligible:
            raise RoutingError("no eligible route; model candidates remain pending live qualification")
        route = min(eligible, key=lambda item: (item.tier, item.reservation(task, item.billable_input(task, payload)),
                                                item.id))
        request = {
            "task": asdict(task), "assessment": assessment, "mode": "fixture" if self.fixture else "local",
            "payload_sha256": hashlib.sha256(_json(payload).encode()).hexdigest(),
        }
        attempt = 1
        while True:
            billable_input = route.billable_input(task, payload)
            self.ledger.reserve(task, route, attempt, {**request, "route": asdict(route),
                                                       "billable_input_tokens": billable_input}, billable_input)
            started = monotonic()
            try:
                try:
                    result = self.handlers[route.id](task, payload)
                    _check_result(result, task, route, billable_input)
                    _json(result.value)
                    validator = self.validators.get(task.output_contract)
                    if validator is not None:
                        validator(task, result)
                except QualityFailure as failure:
                    _check_result(failure.result, task, route, billable_input)
                    result = failure.result
                    status = "quality-failure"
                    outcome = {"reason": str(failure), "result": asdict(result)}
                else:
                    status = "accepted"
                    outcome = {"result": asdict(result)}
                outcome["elapsed_ms"] = round((monotonic() - started) * 1000)
                self.ledger.finish(task, attempt, status, outcome, result.charge_micros)
            except Exception as error:
                self.ledger.finish(task, attempt, "paused", {"error_type": type(error).__name__})
                raise
            if status == "accepted":
                return result
            target = self.routes.get(route.escalates_to)
            if target is None or target not in eligible:
                raise RoutingError("quality failure requires coordinator review")
            route = target
            attempt += 1
