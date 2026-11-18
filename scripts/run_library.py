"""Strict read-only chamber run inventory and corrected Markdown edition.

This module reads archived bytes only. It constructs no model/provider, reads
no credentials, opens no transport, and does not certify isolation or claims.
Usage: ``python -m scripts.run_library [--source PATH] [--output PATH]``
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path
from typing import Any

DEFAULT_SOURCE = Path(__file__).resolve().parents[1] / "process" / "runs" / "ask-002"
EDITION_ID = "ask-002/v1"
_R_HEADER = re.compile(r"(?m)^\[(R\d{2,})\] ([^\n]+)\n")
_SAFE_ID = re.compile(r"[A-Za-z0-9][A-Za-z0-9_-]{0,95}\Z")
_RETRY_PREFIX = ("\nFORMATTING RETRY ONLY: the prior response failed structural/length validation; no operation was applied. "
                 "Use the identical evidence and context. ")
_RETRY_BRIEF = re.compile(r"Body must be between \d+ and \d+ characters and contain Position, Mechanism, Strongest objection, Evidence limits and Methods\. Do not add facts\. Return the declared JSON object\.")
_RETRY_OTHER = re.compile(r"Target at most \d+ words TOTAL\. Do not add facts\. Return the declared JSON object under the hard character bound\.")


def _sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _fail(locator: str, reason: str) -> ValueError:
    return ValueError(f"{locator}: {reason}")


def _safe_rel(raw: str, locator: str) -> str:
    if not isinstance(raw, str) or not raw or "\\" in raw:
        raise _fail(locator, f"invalid archive path {raw!r}")
    p = Path(raw)
    if p.is_absolute() or any(part in ("", ".", "..") for part in raw.split("/")) or ":" in raw:
        raise _fail(locator, f"unsafe archive path {raw!r}")
    return p.as_posix()


def _is_link(path: Path) -> bool:
    return path.is_symlink() or (hasattr(path, "is_junction") and path.is_junction())


def _validate_identifier(value: Any, locator: str) -> str:
    if not isinstance(value, str) or not _SAFE_ID.fullmatch(value):
        raise _fail(locator, f"unsafe identifier {value!r}")
    return value


def _read_bytes(root: Path, rel: str, source_bytes: dict[str, bytes] | None = None) -> bytes:
    if source_bytes is not None and rel in source_bytes:
        return source_bytes[rel]
    path = root.joinpath(*rel.split("/"))
    cursor = root
    for part in rel.split("/"):
        cursor = cursor / part
        if _is_link(cursor):
            raise _fail(rel, "symlink/reparse-point source is not accepted")
    try:
        if not path.is_file():
            raise _fail(rel, "required regular file is missing")
        return path.read_bytes()
    except OSError as exc:
        raise _fail(rel, f"cannot read source: {exc}") from exc


def _json(root: Path, rel: str, source_bytes: dict[str, bytes] | None = None) -> Any:
    try:
        return _loads(_read_bytes(root, rel, source_bytes).decode("utf-8"), rel)
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise _fail(rel, f"invalid UTF-8 JSON: {exc}") from exc


def _loads(text: str, locator: str) -> Any:
    def unique_object(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
        obj: dict[str, Any] = {}
        for key, value in pairs:
            if key in obj:
                raise _fail(locator, f"duplicate JSON object key {key!r}")
            obj[key] = value
        return obj

    return json.loads(text, object_pairs_hook=unique_object)


def _require(condition: bool, locator: str, reason: str) -> None:
    if not condition:
        raise _fail(locator, reason)


def _dispatch_matches_frozen(prompt: str, dispatched: Any, attempt_id: str) -> bool:
    if dispatched == prompt:
        return True
    if attempt_id != "attempt-02" or not isinstance(dispatched, str) or not dispatched.startswith(prompt):
        return False
    suffix = dispatched[len(prompt):]
    if not suffix.startswith(_RETRY_PREFIX):
        return False
    instruction = suffix[len(_RETRY_PREFIX):]
    return _RETRY_BRIEF.fullmatch(instruction) is not None or _RETRY_OTHER.fullmatch(instruction) is not None


def _event_text(event: dict[str, Any], field: str, locator: str) -> str:
    body = event.get("body")
    if not isinstance(body, dict) or not isinstance(body.get(field), str):
        raise _fail(locator, f"event body.{field} must be text")
    return body[field]


def _packet_entries(packet: str, admitted: list[dict[str, Any]]) -> dict[str, dict[str, Any]]:
    headers = list(_R_HEADER.finditer(packet))
    spans: dict[str, dict[str, Any]] = {}
    for i, match in enumerate(headers):
        rid = match.group(1)
        if rid in spans:
            raise _fail("research/packet.json", f"duplicate packet ID {rid}")
        end = headers[i + 1].start() if i + 1 < len(headers) else len(packet)
        spans[rid] = {"text": packet[match.start():end], "offset": match.start(), "end": end}
    meta: dict[str, dict[str, Any]] = {}
    for row in admitted:
        if not isinstance(row, dict) or not isinstance(row.get("id"), str):
            raise _fail("research/log.json admitted", "entry missing string id")
        rid = row["id"]
        if rid in meta:
            raise _fail("research/log.json admitted", f"duplicate ID {rid}")
        meta[rid] = row
    if set(spans) != set(meta):
        raise _fail("research", f"packet/log ID mismatch; packet-only={sorted(set(spans)-set(meta))}, log-only={sorted(set(meta)-set(spans))}")
    return {rid: {**spans[rid], "metadata": meta[rid]} for rid in spans}


def _stage_actor(name: str, roster: list[str], clerk_actors: set[str]) -> tuple[str, str]:
    for actor in sorted(clerk_actors | set(roster), key=len, reverse=True):
        suffix = "-" + actor
        if name.endswith(suffix):
            return name[:-len(suffix)], actor
    raise _fail(f"stages/{name}", "cannot map directory name to manifest roster/clerk actor")


_STAGE_PHASE = {
    "initial": "initial", "memoranda": "memorandum", "argument-1": "argument",
    "argument-2": "argument", "argument-3": "argument", "final-candidates": "candidate",
    "sealed-ballots": "ballot", "separate-briefs": "brief",
    "research-plan": "research-plan", "jury-review": "jury-review", "clerks": "clerk-note",
    "winning": "brief",
}


def _collect_stages(root: Path, roster: list[str], clerks: dict[str, str], events: list[dict[str, Any]],
                    result_author: str, winning_answer: str, run_id: str, question: str,
                    source_bytes: dict[str, bytes]) -> dict[str, dict[str, Any]]:
    stages_root = root / "stages"
    _require(stages_root.is_dir() and not _is_link(stages_root), "stages", "stage directory missing or unsafe")
    clerk_actors = set(clerks)
    event_by_actor_phase: dict[tuple[str, str], list[int]] = {}
    for ev in events:
        event_by_actor_phase.setdefault((ev["actor"], ev["kind"]), []).append(ev["id"])
    out: dict[str, dict[str, Any]] = {}
    for folder in sorted(stages_root.iterdir()):
        if _is_link(folder) or not folder.is_dir():
            raise _fail(str(folder), "stage entries must be directories, not links")
        name = folder.name
        _validate_identifier(name, f"stages/{name}")
        prefix, actor = _stage_actor(name, roster, clerk_actors)
        phase = next((p for key, p in sorted(_STAGE_PHASE.items(), key=lambda x: len(x[0]), reverse=True) if prefix == key or prefix.startswith(key + "-")), None)
        if phase is None:
            raise _fail(f"stages/{name}", "unrecognized stage family")
        pjson = _json(root, f"stages/{name}/prompt.json", source_bytes)
        if not isinstance(pjson, dict) or not isinstance(pjson.get("prompt"), str) or not isinstance(pjson.get("prompt_sha256"), str):
            raise _fail(f"stages/{name}/prompt.json", "prompt and prompt_sha256 required")
        prompt = pjson["prompt"]
        prompt_hash = _sha(prompt.encode("utf-8"))
        if prompt_hash != pjson["prompt_sha256"]:
            raise _fail(f"stages/{name}/prompt.json", "prompt hash mismatch")
        prompt_packet = _loads(prompt, f"stages/{name}/prompt.json prompt")
        if not isinstance(prompt_packet, dict) or prompt_packet != pjson.get("packet"):
            raise _fail(f"stages/{name}/prompt.json", "exact prompt string does not parse to recorded packet")
        expected_owner = actor if actor in roster else clerks.get(actor)
        if prompt_packet.get("owner") != expected_owner or prompt_packet.get("case") != run_id or prompt_packet.get("question") != question:
            raise _fail(f"stages/{name}/prompt.json", "prompt owner/case/question identity mismatch")
        attempts: dict[str, dict[str, Any]] = {}
        accepted = _json(root, f"stages/{name}/accepted.json", source_bytes) if (folder / "accepted.json").is_file() else None
        if accepted is not None and not isinstance(accepted, dict):
            raise _fail(f"stages/{name}/accepted.json", "accepted artifact must be an object")
        completion_matches: list[str] = []
        for attempt_dir in sorted(folder.glob("attempt-*")):
            if _is_link(attempt_dir) or not attempt_dir.is_dir():
                raise _fail(str(attempt_dir), "attempt entries must be directories, not links")
            aid = attempt_dir.name
            dispatch = _json(root, f"stages/{name}/{aid}/dispatch.json", source_bytes)
            completion = _json(root, f"stages/{name}/{aid}/completion.json", source_bytes) if (attempt_dir / "completion.json").is_file() else None
            if aid not in {"attempt-01", "attempt-02"}:
                raise _fail(f"stages/{name}/{aid}", "only the existing two-attempt format-repair bound is accepted")
            if not isinstance(dispatch, dict):
                raise _fail(f"stages/{name}/{aid}/dispatch.json", "dispatch object required")
            dispatched_prompt = dispatch.get("prompt")
            if not isinstance(dispatched_prompt, str) or _sha(dispatched_prompt.encode("utf-8")) != dispatch.get("prompt_sha256"):
                raise _fail(f"stages/{name}/{aid}/dispatch.json", "dispatch prompt/hash invalid")
            if not _dispatch_matches_frozen(prompt, dispatched_prompt, aid):
                raise _fail(f"stages/{name}/{aid}/dispatch.json", "dispatch differs from frozen prompt outside bounded formatting retry")
            if completion is not None:
                if not isinstance(completion, dict):
                    raise _fail(f"stages/{name}/{aid}/completion.json", "completion artifact must be an object")
                if accepted is not None and isinstance(completion.get("text"), str):
                    try:
                        parsed_completion = _loads(completion["text"], f"stages/{name}/{aid}/completion.json text")
                    except (ValueError, json.JSONDecodeError):
                        parsed_completion = None
                    if parsed_completion == accepted.get("value"):
                        completion_matches.append(aid)
            attempts[aid] = {"dispatch": dispatch, "completion": completion}
        if accepted is not None and not completion_matches:
            raise _fail(f"stages/{name}/accepted.json", "accepted value has no exact parsed completion.text match")
        if accepted is not None and accepted.get("actor") != actor:
            raise _fail(f"stages/{name}/accepted.json", "accepted actor differs from stage directory identity")
        event_kind = {"initial": "initial", "memorandum": "memorandum", "argument": "argument", "candidate": "candidate", "ballot": "ballot", "brief": "brief", "clerk-note": "clerk-note"}.get(phase)
        event_ids = event_by_actor_phase.get((actor, event_kind), []) if event_kind else []
        # Disambiguate actor stages with phase-qualified event kinds using stage text when possible.
        if len(event_ids) > 1 and phase == "argument":
            round_no = int(prefix[-1])
            event_ids = [ev["id"] for ev in events if ev["actor"] == actor and ev["kind"] == "argument" and ev["round"] == round_no]
        join_rule = f"actor+kind:{event_kind}" if event_kind else "none: no matching broker event kind for this stage family"
        if phase == "argument":
            join_rule += f"+round:{int(prefix[-1])}"
        if phase == "ballot":
            join_rule += "; accepted.value.body -> broker.body.rationale"
        if phase == "brief":
            join_rule += "; accepted.value.body -> broker.body.text; accepted.stage -> broker.body.kind"
        if phase in {"ballot", "brief"}:
            expected_kind = "ballot" if phase == "ballot" else "brief"
            matches = [ev for ev in events if ev["id"] in event_ids]
            if accepted is None or accepted.get("actor") != actor or len(matches) != 1:
                raise _fail(f"stages/{name}", "ballot/brief accepted artifact and unique broker event required")
            if phase == "ballot":
                value = accepted.get("value")
                linked_ballot = {"answer": value.get("answer"), "rationale": value.get("body"), "nomination": value.get("nomination")} if isinstance(value, dict) else None
                if linked_ballot != matches[0].get("body"):
                    raise _fail(f"stages/{name}/accepted.json", "accepted ballot differs from broker event body")
            else:
                value = accepted.get("value")
                if not isinstance(value, dict) or value.get("body") != matches[0].get("body", {}).get("text") or accepted.get("stage") != matches[0].get("body", {}).get("kind"):
                    raise _fail(f"stages/{name}/accepted.json", "accepted brief differs from broker event body/kind")
                ballot = next((e for e in events if e["kind"] == "ballot" and e["actor"] == actor), None)
                if ballot is None:
                    raise _fail(f"stages/{name}", "matching ballot missing for brief")
                if actor == result_author:
                    allowed_kinds = {"winning"}
                elif ballot["body"].get("answer") is None:
                    allowed_kinds = {"abstention"}
                elif ballot["body"].get("answer") == winning_answer:
                    allowed_kinds = {"concurrence", "mixed"}
                else:
                    allowed_kinds = {"dissent", "mixed"}
                if matches[0]["body"].get("kind") not in allowed_kinds:
                    raise _fail(f"brief S{matches[0]['id']}", "brief kind conflicts with actor ballot/selected author")
        elif phase in {"initial", "memorandum", "argument", "clerk-note"}:
            matches = [ev for ev in events if ev["id"] in event_ids]
            if accepted is None or accepted.get("actor") != actor or len(matches) != 1:
                raise _fail(f"stages/{name}", "accepted operation and unique broker event required")
            event = matches[0]
            value = accepted.get("value")
            params = accepted.get("params")
            if accepted.get("result") != event["id"] or not isinstance(value, dict) or value.get("body") != event.get("body"):
                raise _fail(f"stages/{name}/accepted.json", "accepted value/result does not match broker event")
            if not isinstance(params, dict) or params.get("body") != event.get("body") or params.get("kind") != event.get("kind") or params.get("channel") != event.get("channel"):
                raise _fail(f"stages/{name}/accepted.json", "accepted operation params do not match broker event")
            if accepted.get("stage") != phase:
                raise _fail(f"stages/{name}/accepted.json", "accepted stage differs from broker event kind")
            join_rule += "; accepted.result -> event.id and accepted.value/params.body -> event.body"
        elif phase == "candidate":
            if accepted is None or accepted.get("actor") != actor:
                raise _fail(f"stages/{name}", "accepted candidate artifact required")
            value, params = accepted.get("value"), accepted.get("params")
            candidate_id = params.get("answer_id") if isinstance(params, dict) else None
            event = next((ev for ev in events if ev["kind"] == "candidate" and ev.get("body", {}).get("id") == candidate_id), None)
            if event is None or event["actor"] != actor or not isinstance(value, dict) or value.get("body") != event["body"].get("answer"):
                raise _fail(f"stages/{name}/accepted.json", "accepted candidate does not match broker candidate event")
            event_ids = [event["id"]]
            join_rule = "candidate body.id/actor and accepted.params.answer_id; accepted.value.body -> event.body.answer"
        out[name] = {"actor": actor, "family": phase, "prompt": prompt, "prompt_sha256": prompt_hash,
                     "prompt_record": pjson, "attempts": attempts, "accepted": accepted,
                     "event_ids": event_ids, "event_join_rule": join_rule,
                     "completion_match_attempts": completion_matches}
    return out


def load_run(path: str | Path = DEFAULT_SOURCE, *, source_commit: str | None = None) -> dict[str, Any]:
    """Validate and load a complete frozen run; never repairs or edits source."""
    raw_root = Path(path).absolute()
    cursor = Path(raw_root.anchor)
    for part in raw_root.parts[1:]:
        cursor = cursor / part
        if _is_link(cursor):
            raise _fail(str(cursor), "run root path must not contain symlink/junction components")
    root = raw_root.resolve(strict=True)
    if not root.is_dir():
        raise _fail(str(root), "run root must be a real directory")
    archive_bytes = _read_bytes(root, "ARCHIVE.json")
    archive = _loads(archive_bytes.decode("utf-8"), "ARCHIVE.json")
    if not isinstance(archive, dict):
        raise _fail("ARCHIVE.json", "top-level value must be an object")
    run_id = _validate_identifier(archive.get("run_id"), "ARCHIVE.json.run_id")
    files = archive.get("files")
    generated = archive.get("generated")
    if not isinstance(files, dict) or not isinstance(generated, dict):
        raise _fail("ARCHIVE.json", "files and generated maps required")
    source_paths: set[str] = set()
    source_bytes: dict[str, bytes] = {}
    for rel, digest in files.items():
        safe = _safe_rel(rel, "ARCHIVE.json.files")
        if safe in source_paths or not re.fullmatch(r"[0-9a-f]{64}", str(digest)):
            raise _fail(f"ARCHIVE.json.files[{rel!r}]", "duplicate path or malformed SHA-256")
        source_paths.add(safe)
        content = _read_bytes(root, safe)
        if _sha(content) != digest:
            raise _fail(safe, "source SHA-256 differs from ARCHIVE.json")
        source_bytes[safe] = content
    generated_paths: set[str] = set()
    for rel, digest in generated.items():
        safe = _safe_rel(rel, "ARCHIVE.json.generated")
        if safe in source_paths or safe in generated_paths or not re.fullmatch(r"[0-9a-f]{64}", str(digest)):
            raise _fail(f"ARCHIVE.json.generated[{rel!r}]", "duplicate path or malformed SHA-256")
        generated_paths.add(safe)
        content = _read_bytes(root, safe)
        if _sha(content) != digest:
            raise _fail(safe, "generated SHA-256 differs from ARCHIVE.json")
        source_bytes[safe] = content
    actual: set[str] = set()
    for p in root.rglob("*"):
        if _is_link(p):
            raise _fail(p.relative_to(root).as_posix(), "symlink/junction is not accepted in source tree")
        rel = p.relative_to(root).as_posix()
        if p.is_file() and rel != "ARCHIVE.json":
            actual.add(rel)
    if actual != source_paths | generated_paths:
        raise _fail("run inventory", f"path set mismatch; unlisted={sorted(actual-(source_paths|generated_paths))}, missing={sorted((source_paths|generated_paths)-actual)}")

    manifest = _json(root, "manifest.json", source_bytes)
    status = _json(root, "status.json", source_bytes)
    result = _json(root, "result.json", source_bytes)
    for value, locator in ((manifest, "manifest.json"), (status, "status.json"), (result, "result.json")):
        if not isinstance(value, dict):
            raise _fail(locator, "top-level value must be an object")
    for value, locator in ((manifest.get("run_id"), "manifest.json.run_id"),
                           (manifest.get("case"), "manifest.json.case"),
                           (status.get("run_id"), "status.json.run_id"),
                           (result.get("case"), "result.json.case")):
        if _validate_identifier(value, locator) != run_id:
            raise _fail(locator, f"does not match archived run id {run_id!r}")
    if root.name != run_id:
        raise _fail(str(root), f"directory name does not match archived run id {run_id!r}")
    forum = _json(root, "forum/events.json", source_bytes)
    if not isinstance(forum, dict):
        raise _fail("forum/events.json", "top-level value must be an object")
    forum_bytes_hash = _sha(source_bytes["forum/events.json"])
    _require(result.get("forum_sha256") == forum_bytes_hash, "result.json.forum_sha256", "does not match exact forum/events.json bytes")
    events = forum.get("events")
    roster = manifest.get("roster")
    if not isinstance(events, list) or not isinstance(roster, list):
        raise _fail("manifest/forum", "events and unique ordered roster required")
    for actor in roster:
        _validate_identifier(actor, "manifest.json.roster")
    if len(set(roster)) != len(roster):
        raise _fail("manifest.json.roster", "duplicate actor")
    clerks = manifest.get("clerks")
    if not isinstance(clerks, dict):
        raise _fail("manifest.json.clerks", "must be an object")
    for actor, owner in clerks.items():
        _validate_identifier(actor, "manifest.json.clerks actor")
        _validate_identifier(owner, f"manifest.json.clerks[{actor}]")
        if owner not in roster:
            raise _fail(f"manifest.json.clerks[{actor}]", "owner outside roster")
    ids: set[int] = set()
    for i, ev in enumerate(events):
        loc = f"forum/events.json events[{i}]"
        if not isinstance(ev, dict) or not isinstance(ev.get("id"), int) or isinstance(ev.get("id"), bool) or ev["id"] in ids:
            raise _fail(loc, "event must have unique integer id")
        ids.add(ev["id"])
        for field in ("actor", "kind", "phase"):
            _validate_identifier(ev.get(field), f"{loc}.{field}")
        expected_body_type = dict if ev["kind"] in {"candidate", "ballot", "brief", "tally"} else str
        if not isinstance(ev.get("body"), expected_body_type):
            raise _fail(f"{loc}.body", f"must be {expected_body_type.__name__}")
        if ev["kind"] == "ballot":
            body = ev["body"]
            if not isinstance(body.get("rationale"), str) or (body.get("answer") is not None and not isinstance(body.get("answer"), str)):
                raise _fail(f"{loc}.body", "ballot answer/rationale malformed")
            if body.get("answer") is not None:
                _validate_identifier(body["answer"], f"{loc}.body.answer")
            if body.get("nomination") is not None:
                _validate_identifier(body.get("nomination"), f"{loc}.body.nomination")
        elif ev["kind"] == "brief":
            _validate_identifier(ev["body"].get("kind"), f"{loc}.body.kind")
            if not isinstance(ev["body"].get("text"), str):
                raise _fail(f"{loc}.body.text", "must be text")
        elif ev["kind"] == "candidate":
            _validate_identifier(ev["body"].get("id"), f"{loc}.body.id")
            if not isinstance(ev["body"].get("answer"), str):
                raise _fail(f"{loc}.body.answer", "must be text")
    _require([e["id"] for e in events] == list(range(1, len(events) + 1)), "forum/events.json", "event IDs must be complete and ordered")
    _require(forum.get("roster") == roster, "forum/events.json roster", "order/content differs from manifest roster")
    question_events = [e for e in events if e["kind"] == "question"]
    if len(question_events) != 1:
        raise _fail("forum/events.json", f"expected one question event; found {len(question_events)}")
    question = question_events[0]
    _require(question is not None and question["body"] == status.get("question"), "question", "question event/status mismatch")
    _require(_sha(question["body"].encode("utf-8")) == manifest.get("question_sha256"), "manifest.question_sha256", "question hash mismatch")
    ballots_list = [e for e in events if e["kind"] == "ballot"]
    briefs_list = [e for e in events if e["kind"] == "brief"]
    if len(ballots_list) != len(roster) or len(briefs_list) != len(roster):
        raise _fail("forum/events.json", "complete run must have one ballot and brief per roster actor")
    ballot_events = {e["actor"]: e for e in ballots_list}
    brief_events = {e["actor"]: e for e in briefs_list}
    if set(ballot_events) != set(roster) or len(ballot_events) != len(ballots_list) or set(brief_events) != set(roster) or len(brief_events) != len(briefs_list):
        raise _fail("forum/events.json", "duplicate or missing ballot/brief actor")
    ballots = {actor: ballot_events[actor] for actor in roster}
    briefs = {actor: brief_events[actor] for actor in roster}
    tally_events = [e for e in events if e["kind"] == "tally"]
    if len(tally_events) != 1:
        raise _fail("forum/events.json", f"expected one tally event; found {len(tally_events)}")
    tally = tally_events[0]
    _require(tally is not None and tally["body"] == result.get("tally"), "tally", "event/result tally mismatch")
    counts: dict[str, int] = {}
    for actor, event in ballots.items():
        body = event.get("body")
        if not isinstance(body, dict) or not isinstance(body.get("answer"), str) or not isinstance(body.get("rationale"), str):
            raise _fail(f"ballot {actor}", "answer/rationale missing")
        counts[body["answer"]] = counts.get(body["answer"], 0) + 1
    _require(counts == result["tally"].get("counts") and result["tally"].get("denominator") == len(roster), "result.tally", "ballots/counts/denominator mismatch")
    recorded_ballots = result["tally"].get("ballots")
    if recorded_ballots != {actor: event["body"] for actor, event in ballots.items()}:
        raise _fail("result.tally.ballots", "tally ballot payloads differ from individual broker ballot events")
    winner = next((answer for answer, count in counts.items() if count > len(roster) / 2), None)
    if result["tally"].get("answer") != winner:
        raise _fail("result.tally.answer", "winner does not satisfy broker majority rule")
    supporters = [actor for actor in roster if winner is not None and ballots[actor]["body"]["answer"] == winner]
    nominations: dict[str, int] = {}
    for actor in supporters:
        nomination = ballots[actor]["body"].get("nomination")
        if nomination in supporters:
            nominations[nomination] = nominations.get(nomination, 0) + 1
    author = max(supporters, key=lambda actor: nominations.get(actor, 0), default=None)
    _require(result["tally"].get("nominations") == nominations and result["tally"].get("author") == author,
             "result.tally", "author nomination tally differs from broker rule")
    status_tally = status.get("tally")
    _require(isinstance(status_tally, dict) and all(status_tally.get(k) == result["tally"].get(k) for k in ("answer", "author", "counts", "denominator")),
             "status.json.tally", "summary differs from broker tally")
    candidates = {e.get("body", {}).get("id"): e for e in events if e["kind"] == "candidate"}
    if len(candidates) != len([e for e in events if e["kind"] == "candidate"]) or None in candidates:
        raise _fail("forum/events.json candidates", "candidate IDs missing or duplicated")
    for actor, ballot in ballots.items():
        body = ballot["body"]
        nomination = body.get("nomination")
        _require(nomination in roster, f"ballot {actor}", "nomination outside roster")
        _require(body["answer"] in candidates, f"ballot {actor}", "answer has no candidate event")
    if sum(1 for e in briefs_list if e["body"].get("kind") == "winning") != 1 or briefs.get(author, {}).get("body", {}).get("kind") != "winning":
        raise _fail("forum/events.json briefs", "winning brief kind does not match computed author")
    for event in briefs_list:
        if event["body"].get("kind") not in {"winning", "concurrence", "dissent"}:
            raise _fail(f"brief S{event['id']}", "unknown brief kind")
    research_packet = _json(root, "research/packet.json", source_bytes)
    if not isinstance(research_packet, dict) or not isinstance(research_packet.get("packet"), str):
        raise _fail("research/packet.json", "packet text required")
    packet_bytes = research_packet["packet"].encode("utf-8")
    _require(_sha(packet_bytes) == research_packet.get("sha256"), "research/packet.json", "packet hash mismatch")
    research_log = _json(root, "research/log.json", source_bytes)
    if not isinstance(research_log, dict) or not isinstance(research_log.get("admitted"), list):
        raise _fail("research/log.json", "object with admitted list required")
    research = _packet_entries(research_packet["packet"], research_log.get("admitted", []))
    stages = _collect_stages(root, roster, manifest.get("clerks", {}), events, author, winner, run_id, status["question"], source_bytes)
    try:
        process_record_text = source_bytes["process-record.md"].decode("utf-8")
    except (KeyError, UnicodeDecodeError) as exc:
        raise _fail("process-record.md", "missing or invalid UTF-8") from exc
    process_record_lines = process_record_text.splitlines()
    if len(process_record_lines) < 3:
        raise _fail("process-record.md", "missing recorded timestamp line")
    for rel, digest in {**files, **generated}.items():
        if _sha(_read_bytes(root, rel)) != digest:
            raise _fail(rel, "source changed during model load; re-run against a stable archive")
    if _read_bytes(root, "ARCHIVE.json") != archive_bytes:
        raise _fail("ARCHIVE.json", "archive metadata changed during model load")
    integrity = {"source_file_count": len(source_paths), "generated_file_count": len(generated_paths),
                 "event_count": len(events), "event_ids": sorted(ids), "event_sha256": files.get("forum/events.json"),
                 "ballot_count": len(ballots), "brief_count": len(briefs), "candidate_count": len(candidates),
                 "research_count": len(research), "stage_count": len(stages), "all_listed_hashes_verified": True}
    integrity["archive_sha256"] = _sha(archive_bytes)
    integrity["research_packet_file_sha256"] = _sha(source_bytes["research/packet.json"])
    integrity["process_record_timestamp"] = process_record_lines[2]
    return {"run_id": archive.get("run_id"), "root": root, "archive": archive, "manifest": manifest,
            "status": status, "result": result, "events": events, "roster": roster,
            "ballots": ballots, "briefs": briefs, "candidates": candidates, "research": research,
            "research_log": research_log, "stages": stages, "integrity": integrity,
            "source_commit": source_commit}


def render_markdown(model: dict[str, Any]) -> str:
    """Render a lossless-by-content Markdown reading edition from validated model."""
    status, result = model["status"], model["result"]
    tally = result["tally"]
    winner = tally["author"]
    ballots, briefs = model["ballots"], model["briefs"]
    out = [f"# {model['run_id']} — corrected reading edition v1", "",
           "**NON-SECURE simulation — not a finding.** Model-generated text; claims remain unverified and human disposition is pending.", "",
           f"Edition: `{EDITION_ID}`  ",
           f"Source archive commit: `{model['source_commit'] or 'not supplied'}` (not inferred)  ",
           f"Source ARCHIVE.json timestamp: `{model['archive'].get('archived_utc')}`  ",
           f"Process-record timestamp: `{model['integrity']['process_record_timestamp']}`", "",
           "## Provenance and correction", "",
           "This is a derived reading edition generated from the byte-verified archived files listed in `ARCHIVE.json`. The original `report.md` is preserved unchanged. Its filing table says ballots and briefs were not recorded because `result.json` has no `filings` field; this edition derives their presence from `forum/events.json`. The original report's assertion that the run predates a full-brief policy is unsupported by the archived data and is not repeated as fact.", "",
           f"Source file hashes verified: {model['integrity']['source_file_count']}; generated archive documents verified: {model['integrity']['generated_file_count']}; forum event SHA-256: `{model['integrity']['event_sha256']}`.", "",
           "## Question", "", status["question"], "",
           "## Recorded selection", "",
           f"Recorded selection: **{tally['counts'].get(tally['answer'], 0)} of {tally['denominator']}** for `{tally['answer']}`; selected author: **{winner}**. This records a model-panel vote, not a probability, finding, forecast, or human verification.", "",
           "## Paired ballots and briefs", ""]
    order = [winner] + [a for a in model["roster"] if a != winner]
    for actor in order:
        ballot, brief = ballots[actor], briefs[actor]
        rationale = ballot["body"]["rationale"]
        text = brief["body"]["text"]
        out.extend([f"### {actor} — {brief['body']['kind']}", "",
                    f"Ballot event [S{ballot['id']}](#s{ballot['id']}); brief event [S{brief['id']}](#s{brief['id']}).", "",
                    f'<a id="s{ballot["id"]}"></a>', "#### Complete ballot rationale", "", rationale, "",
                    f'<a id="s{brief["id"]}"></a>', "#### Complete brief", "", text, ""])
    out.extend(["## Evidence and limitations", "", status.get("limitation", "No limitation recorded."), "",
                f"Research packet file SHA-256: `{model['integrity']['research_packet_file_sha256']}`. Excerpts are raw captured material, not full text, not verified, and not human-dispositioned.", "",
                "## Filing status", "",
                "Archive-time flags remain as recorded: GitHub repository, Notion read-back, and live GitBook rendering are each pending in `ARCHIVE.json`. Local hash verification is not a filing receipt.", "",
                "## Exact source files", "",
                "This edition does not replace or alter source bytes. Consult `forum/events.json`, each source prompt/dispatch/attempt/accepted file under `stages/`, and `research/packet.json` / `research/log.json` for exact provenance. See `edition-manifest.json` for transformation hashes.", ""])
    return "\n".join(out)


def _verify_model_source(model: dict[str, Any]) -> None:
    """Ensure edition generation still corresponds to the validated snapshot."""
    root = model["root"]
    archive_bytes = _read_bytes(root, "ARCHIVE.json")
    if _sha(archive_bytes) != model["integrity"].get("archive_sha256"):
        raise _fail("ARCHIVE.json", "changed after model validation")
    expected = {**model["archive"]["files"], **model["archive"]["generated"]}
    for rel, digest in expected.items():
        if _sha(_read_bytes(root, rel)) != digest:
            raise _fail(rel, "changed after model validation")
    actual: set[str] = set()
    for path in root.rglob("*"):
        if _is_link(path):
            raise _fail(path.relative_to(root).as_posix(), "symlink/junction appeared after model validation")
        rel = path.relative_to(root).as_posix()
        if path.is_file() and rel != "ARCHIVE.json":
            actual.add(rel)
    if actual != set(expected):
        raise _fail("run inventory", "path set changed after model validation")


def write_edition(model: dict[str, Any], destination: str | Path) -> Path:
    """Write a fresh edition directory; existing destinations are rejected."""
    dest = Path(destination)
    if dest.exists():
        raise ValueError(f"{dest}: destination must not already exist")
    _verify_model_source(model)
    dest.mkdir(parents=True)
    content = render_markdown(model)
    (dest / "report.md").write_text(content, encoding="utf-8", newline="\n")
    manifest = {"edition_id": EDITION_ID, "run_id": model["run_id"], "generated_from": "ARCHIVE.json-verified source files",
                "source_commit": model["source_commit"], "source_archive_sha256": model["integrity"]["archive_sha256"],
                "source_manifest_sha256": model["archive"]["files"]["manifest.json"],
                "source_status_sha256": model["archive"]["files"]["status.json"],
                "source_events_sha256": model["integrity"]["event_sha256"],
                "source_packet_sha256": model["integrity"]["research_packet_file_sha256"],
                "generator": "scripts.run_library", "generator_sha256": _sha(Path(__file__).read_bytes()),
                "report_sha256": _sha((dest / "report.md").read_bytes()), "integrity": model["integrity"]}
    (dest / "edition-manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    return dest


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--source", type=Path, default=DEFAULT_SOURCE)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--source-commit")
    args = parser.parse_args(argv)
    model = load_run(args.source, source_commit=args.source_commit)
    if args.output:
        write_edition(model, args.output)
    else:
        print(json.dumps(model["integrity"], indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
