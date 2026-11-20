"""Candidate specialist protocols for injected transport. No live qualification.

CandidateAdapter(route, opener)(task, payload) accepts text {"prompt": ...},
Decisions {"state": ..., "questions": ...}, Extract {"source": ..., "fields": ...},
or Summarize {"source": ...}. An opener receives a urllib Request and timeout.
This module constructs no network transport and reads no credential values.
"""

from decimal import Decimal, ROUND_CEILING
from dataclasses import asdict
import hashlib
import json
import math
import os
from pathlib import Path
from urllib.request import Request

from .specialist_routing import DispatchResult, RoutingError, _check_result, _json, _validate_task


OPENROUTER = "https://openrouter.ai"
LIMIT_BYTES = 512 * 1024
IDENTITIES = {
    "ling-paid": ("text", "inclusionai/ling-3.0-flash", "Novita", "novita"),
    "ling-free": ("text", "inclusionai/ling-3.2-flash:free", "Ant Digital", "ant-digital"),
    "jev": ("decisions", "typesafe/jev-1.14", "TypeSafe", "typesafe"),
    "classify": ("decisions", "scaledown/classify-1", "ScaleDown", "scaledown"),
    "extract": ("extract", "scaledown/extract", "ScaleDown", "scaledown"),
    "summarize": ("summarize", "scaledown/summarize", "ScaleDown", "scaledown"),
}


def qualification_status(route, environ=None):
    """Report presence and the digest a future reviewed qualification must bind."""
    environ = os.environ if environ is None else environ
    return {
        "route": route.id,
        "route_sha256": hashlib.sha256(_json(asdict(route)).encode()).hexdigest(),
        "adapter_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "credential_present": route.credential_env in environ if route.credential_env else None,
        "status": "local" if route.interface == "code" else "pending-live-qualification",
    }


def _require(condition, message):
    if not condition:
        raise RoutingError(message)


def _keys(value, expected):
    return isinstance(value, dict) and value.keys() == set(expected)


def _text(value, maximum):
    return isinstance(value, str) and bool(value.strip()) and len(value) <= maximum


def _bounded_number(value, maximum=1):
    return type(value) in (int, float) and 0 <= value <= maximum and math.isfinite(value)


def _unique_pairs(pairs):
    result = dict(pairs)
    _require(len(result) == len(pairs), "duplicate JSON member")
    return result


def _decode(raw, parse_float=float):
    return json.loads(raw, object_pairs_hook=_unique_pairs, parse_constant=_reject_constant, parse_float=parse_float)


def _reject_constant(_value):
    raise RoutingError("non-finite JSON constant")


def _check_definitions(questions, ballot):
    _require(isinstance(questions, dict) and 1 <= len(questions) <= 12, "invalid Decisions questions")
    for name, question in questions.items():
        _require(_text(name, 80) and isinstance(question, dict)
                 and set(question) <= {"type", "instructions", "criteria"}
                 and _text(question.get("instructions"), 2000), "invalid Decisions question definition")
        kind, criteria = question.get("type"), question.get("criteria")
        if kind == "choice":
            _require(isinstance(criteria, dict) and 1 <= len(criteria) <= 32
                     and all(_text(key, 120) and _text(value, 2000)
                             for key, value in criteria.items()), "invalid Decisions choices")
        elif kind == "score":
            _require(isinstance(criteria, list) and 2 <= len(criteria) <= 12
                     and all(_text(value, 2000) for value in criteria), "invalid Decisions scale")
        elif kind == "noul":
            _require(criteria is None or (_keys(criteria, ("true", "false"))
                     and all(_text(value, 2000) for value in criteria.values())), "invalid binary criteria")
        else:
            raise RoutingError("unsupported Decisions question type")
    if ballot:
        _require(len(questions) == 2 and all(question["type"] == "choice"
                                           for question in questions.values()),
                 "ballot requires exactly two frozen choice questions")


def _answers(answers, questions):
    _require(_keys(answers, questions), "missing or unexpected decision answers")
    for name, question in questions.items():
        answer = answers[name]
        kind = question["type"]
        _require(isinstance(answer, dict) and answer.get("type") == kind,
                 "decision refused or answer type mismatched")
        if "confidence" in answer:
            _require(_bounded_number(answer["confidence"]), "invalid decision confidence")
        if kind == "noul":
            _require(_bounded_number(answer.get(kind)), "invalid binary decision")
            continue
        criteria = question["criteria"]
        chosen = answer.get(kind)
        if kind == "choice":
            _require(isinstance(chosen, str) and chosen in criteria, "decision selected an unknown option")
            keys = set(criteria)
        else:
            _require(_bounded_number(chosen, len(criteria) - 1), "decision score outside scale")
            keys = {str(index) for index in range(len(criteria))}
        if "probabilities" in answer:
            probabilities = answer["probabilities"]
            _require(_keys(probabilities, keys) and all(_bounded_number(p) for p in probabilities.values())
                     and abs(sum(probabilities.values()) - 1) <= 0.002,
                     "invalid decision probability distribution")
            if kind == "choice":
                _require(probabilities[chosen] >= max(probabilities.values()) - 0.0001,
                         "selected option disagrees with its distribution")
    return answers


def _chat_content(response):
    choices = response.get("choices")
    _require(isinstance(choices, list) and len(choices) == 1
             and isinstance(choices[0], dict), "invalid completion choices")
    choice = choices[0]
    message = choice.get("message")
    _require(choice.get("finish_reason") == "stop" and isinstance(message, dict)
             and message.get("role") == "assistant" and not message.get("tool_calls")
             and not message.get("refusal") and _text(message.get("content"), LIMIT_BYTES),
             "completion truncated, refused, or malformed")
    return message["content"]


def _spans(content, source, fields):
    entities = _decode(content).get("entities")
    _require(isinstance(entities, list) and len(entities) <= 200, "invalid entity count")
    spans = []
    for item in entities:
        _require(isinstance(item, dict) and isinstance(item.get("type"), str)
                 and item["type"] in fields, "unknown extraction entity")
        start, end = item.get("start"), item.get("end")
        _require(type(start) is int and type(end) is int and 0 <= start < end <= len(source)
                 and item.get("text") == source[start:end] and _bounded_number(item.get("confidence")),
                 "extracted span does not match its source offsets")
        spans.append({key: item[key] for key in ("type", "text", "start", "end", "confidence")})
    return spans


class CandidateAdapter:
    def __init__(self, route, opener):
        identity = IDENTITIES.get(route.id)
        _require(identity is not None and identity[:3] == (route.interface, route.model, route.upstream),
                 "candidate route identity is unsupported")
        _require(callable(opener), "candidate requires an injected opener")
        self.route = route
        self.opener = opener
        self.upstream_slug = identity[3]

    def __call__(self, task, payload):
        _validate_task(task)
        route = self.route
        _require(task.kind in route.kinds and task.profile == route.profile
                 and task.access_scope.split(":", 1)[0] in route.scopes
                 and route.context_input(task, payload) + task.output_tokens <= route.context_tokens
                 and task.output_tokens <= route.output_tokens, "task outside candidate route bounds")
        interface = route.interface
        model = route.model
        request_body = self._body(task, payload, model)
        raw_request = _json(request_body).encode()
        _require(len(raw_request) <= LIMIT_BYTES, "candidate request exceeds byte bound")
        url = OPENROUTER + ("/api/alpha/decisions" if interface == "decisions" else "/api/v1/chat/completions")
        request = Request(url, data=raw_request, headers={"Content-Type": "application/json"}, method="POST")
        try:
            with self.opener(request, timeout=20) as reply:
                _require(getattr(reply, "status", None) == 200, "candidate HTTP failure")
                _require(reply.geturl() == url, "candidate redirected to a different endpoint")
                raw = reply.read(LIMIT_BYTES + 1)
            _require(len(raw) <= LIMIT_BYTES, "candidate response exceeds byte bound")
            response = _decode(raw)
            exact_usage = _decode(raw, Decimal).get("usage")
            return self._result(task, payload, response, model, exact_usage)
        except RoutingError:
            raise
        except Exception:
            raise RoutingError("candidate response unavailable or invalid; dispatch requires review") from None

    def _body(self, task, payload, model):
        interface = self.route.interface
        if interface == "decisions":
            _require(_keys(payload, ("state", "questions")) and _text(payload["state"], LIMIT_BYTES),
                     "invalid Decisions state")
            _check_definitions(payload["questions"], task.kind == "ballot-decision")
            body = {"model": model, **payload}
        elif interface == "text":
            _require(_keys(payload, ("prompt",)) and _text(payload["prompt"], LIMIT_BYTES),
                     "invalid helper prompt")
            body = {"model": model, "messages": [{"role": "user", "content": payload["prompt"]}],
                    "max_tokens": task.output_tokens}
        else:
            keys = ("source", "fields") if interface == "extract" else ("source",)
            _require(_keys(payload, keys) and _text(payload["source"], LIMIT_BYTES),
                     "invalid ScaleDown source")
            body = {"model": model, "messages": [{"role": "user", "content": payload["source"]}]}
            if interface == "extract":
                fields = payload["fields"]
                _require(isinstance(fields, dict) and 1 <= len(fields) <= 24
                         and all(_text(name, 80) and _text(description, 2000)
                                 for name, description in fields.items()), "invalid extraction fields")
            else:
                body["messages"].insert(0, {"role": "system",
                    "content": "Create a concise discovery preview with scope and material qualifications."})
                body["max_tokens"] = task.output_tokens
        body["provider"] = {"only": [self.upstream_slug], "allow_fallbacks": False}
        if interface == "extract":
            body["provider"]["options"] = {"scaledown": {"entities": fields}}
        return body

    def _result(self, task, payload, response, model, exact_usage):
        route = self.route
        interface = route.interface
        _require(isinstance(response, dict) and response.get("model") == model
                 and _text(response.get("id"), 200), "candidate response identity mismatch")
        _require(response.get("provider") == route.upstream, "candidate upstream mismatch")
        usage = response.get("usage")
        _require(isinstance(usage, dict), "candidate usage missing")
        keys = ("input_tokens", "output_tokens") if interface == "decisions" else ("prompt_tokens", "completion_tokens")
        tokens = [usage.get(key) for key in keys]
        _require(all(type(token) is int and token >= 0 for token in tokens), "invalid candidate token usage")
        cost = None
        if route.billing == "openrouter":
            amount = exact_usage.get("cost") if isinstance(exact_usage, dict) else None
            _require(type(amount) in (int, Decimal) and Decimal(amount).is_finite() and 0 <= amount <= 2,
                     "missing or invalid candidate charge")
            cost = int((Decimal(amount) * 1_000_000).to_integral_value(rounding=ROUND_CEILING))
        if interface == "decisions":
            value = _answers(response.get("answers"), payload["questions"])
        else:
            value = _chat_content(response)
            if interface == "extract":
                value = _spans(value, payload["source"], payload["fields"])
        result = DispatchResult(value, *tokens, cost)
        _check_result(result, task, route, route.billable_input(task, payload))
        return result
