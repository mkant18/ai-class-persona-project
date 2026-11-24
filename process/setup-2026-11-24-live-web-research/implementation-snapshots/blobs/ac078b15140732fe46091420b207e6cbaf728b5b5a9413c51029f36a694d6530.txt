"""File transport for a synthetic protocol fixture.

The coordinator owns the broker, the case store, and these files. Participants
never receive a session token, the coordinator key, or the repository.
This module does not start a model, a container, or a Cursor subagent, and it
does not admit a secure run. ``BrokerRuntime`` still accepts only ``protocol``.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
from pathlib import Path
from typing import Any

from scripts.chamber_forum import MAIN_CHAMBER
from scripts.chamber_runtime import BrokerRuntime
from scripts.chamber_schema import (
    SCHEMA_RUN_MANIFEST,
    SCHEMA_STAGE_RECEIPT,
    SCHEMA_VERSION,
    build_stage_receipt,
    validate_document,
)

REQUIRED_SECTIONS = (
    "Position",
    "Mechanism",
    "Strongest objection",
    "Evidence limits",
    "Methods",
)
MANIFEST_MODES = (
    "protocol",
    "instruction-only",
    "non-secure-authorized",
    "synthetic",
)
SUBMISSION_PHASES = ("initial", "memorandum", "argument")
ENVELOPE_KIND = "chamber-manual-stage"
NOTICE = (
    "MANUAL FILE TRANSPORT. This directory is not a Cursor subagent dispatch "
    "and not a secure chamber run. isolation_receipt is null. "
    "A returned text file does not prove isolation, tool denial, or authorship."
)


class ManualTransportError(ValueError):
    """The stage file failed a transport check and was not applied."""


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _read_utf8(path: Path) -> tuple[bytes, str]:
    data = Path(path).read_bytes()
    try:
        text = data.decode("utf-8")
    except UnicodeError as exc:
        raise ManualTransportError(f"{path} is not UTF-8 text") from exc
    return data, text


def _ref_ok(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def assert_mode_authorization(mode: str, authorization_ref: str | None) -> str | None:
    """Refuse instruction-only unless a non-blank authorization artifact id is present.

    Other manifest modes do not become secure. ``secure`` is never a manifest mode
    and is never written here.
    """
    if mode == "secure" or mode not in MANIFEST_MODES:
        raise ManualTransportError(
            f"Refusing mode {mode!r}. Manual transport cannot open secure mode, "
            "and BrokerRuntime remains protocol-only."
        )
    if mode != "instruction-only":
        if authorization_ref not in (None, ""):
            raise ManualTransportError(
                "authorization_ref is recorded only when mode is instruction-only"
            )
        return None
    if not _ref_ok(authorization_ref):
        raise ManualTransportError(
            "Refusing instruction-only without authorization_ref"
        )
    return authorization_ref.strip()


def advance_mode(manifest: dict, mode: str, authorization_ref: str | None = None) -> dict:
    """Return a new run manifest with ``mode`` set. Does not touch a broker store."""
    if not isinstance(manifest, dict):
        raise ManualTransportError("Run manifest must be a JSON object")
    ref = assert_mode_authorization(mode, authorization_ref)
    updated = dict(manifest)
    updated["mode"] = mode
    if ref is None:
        updated.pop("authorization_ref", None)
    else:
        updated["authorization_ref"] = ref
    errors = validate_document(SCHEMA_RUN_MANIFEST, updated)
    if errors:
        raise ManualTransportError("Run manifest invalid: " + "; ".join(errors))
    return updated


def expected_submission(forum, actor: str) -> tuple[str, str]:
    """Channel and post kind the broker will accept for this actor right now."""
    phase = forum.phase
    if phase not in SUBMISSION_PHASES:
        raise ManualTransportError(
            f"Phase barrier: manual import does not post during {phase}"
        )
    if actor in forum.clerks:
        if phase != "initial":
            raise ManualTransportError("Phase barrier: clerks submit only during initial")
        return forum.clerks[actor], "clerk-note"
    if actor not in forum.roster:
        raise ManualTransportError(f"Unknown actor {actor}")
    if phase == "initial":
        return actor, "initial"
    if phase == "memorandum":
        return actor, "memorandum"
    return MAIN_CHAMBER, "argument"


def default_request_id(run_id: str, phase: str, round_number: int, actor: str) -> str:
    request_id = f"manual:{run_id}:{phase}:{round_number}:{actor}"
    if not isinstance(request_id, str) or not 1 <= len(request_id) <= 128:
        raise ManualTransportError("request_id must be 1..128 characters")
    return request_id


def _prompt_text(
    *,
    run_id: str,
    actor: str,
    role: str,
    phase: str,
    round_number: int,
    request_id: str,
    question: str,
    card_text: str,
    packet_text: str,
) -> str:
    return (
        f"{NOTICE}\n\n"
        f"Run: {run_id}\n"
        f"Actor: {actor}\n"
        f"Role: {role}\n"
        f"Phase: {phase}\n"
        f"Round: {round_number}\n"
        f"Request ID: {request_id}\n\n"
        f"Question:\n{question}\n\n"
        f"Card:\n{card_text}\n\n"
        f"Packet:\n{packet_text}\n\n"
        "Return one text body containing these headings: "
        + ", ".join(REQUIRED_SECTIONS)
        + ".\n"
        "Methods must name the inputs actually seen, the tools actually used, "
        "and that isolation is unverified.\n"
    )


def export_stage(
    broker: BrokerRuntime,
    *,
    actor: str,
    out_dir: Path | str,
    packet_path: Path | str,
    card_path: Path | str,
    run_id: str,
    request_id: str | None = None,
    mode: str = "protocol",
    authorization_ref: str | None = None,
) -> dict:
    """Write a phase-authorized stage directory. Does not advance the broker."""
    if not isinstance(run_id, str) or not run_id.strip():
        raise ManualTransportError("run_id is required")
    ref = assert_mode_authorization(mode, authorization_ref)
    forum = broker.forum
    channel, submission_kind = expected_submission(forum, actor)
    role = "clerk" if actor in forum.clerks else "justice"
    packet_bytes, packet_text = _read_utf8(Path(packet_path))
    card_bytes, card_text = _read_utf8(Path(card_path))
    if not packet_text.strip() or not card_text.strip():
        raise ManualTransportError("Packet and card must be non-empty text")
    phase = forum.phase
    round_number = forum.round
    chosen_id = request_id or default_request_id(run_id, phase, round_number, actor)
    if not isinstance(chosen_id, str) or not 1 <= len(chosen_id) <= 128:
        raise ManualTransportError("request_id must be 1..128 characters")
    question = forum.events[0]["body"]
    prompt = _prompt_text(
        run_id=run_id,
        actor=actor,
        role=role,
        phase=phase,
        round_number=round_number,
        request_id=chosen_id,
        question=question,
        card_text=card_text,
        packet_text=packet_text,
    )
    prompt_bytes = prompt.encode("utf-8")
    envelope = {
        "schema_version": SCHEMA_VERSION,
        "kind": ENVELOPE_KIND,
        "run_id": run_id,
        "request_id": chosen_id,
        "phase": phase,
        "round": round_number,
        "stage": phase,
        "role": role,
        "actor": actor,
        "channel": channel,
        "submission_kind": submission_kind,
        "packet_hash": sha256_bytes(packet_bytes),
        "card_hash": sha256_bytes(card_bytes),
        "prompt_sha256": sha256_bytes(prompt_bytes),
        "prompt_path": "prompt.txt",
        "packet_path": "packet.txt",
        "card_path": "card.txt",
        "isolation_receipt": None,
        "mode": mode,
        "authorization_ref": ref,
        "secure_claim": False,
        "cursor_subagent": False,
        "transport": "manual-files",
    }
    target = Path(out_dir)
    target.mkdir(parents=True, exist_ok=False)
    (target / "packet.txt").write_bytes(packet_bytes)
    (target / "card.txt").write_bytes(card_bytes)
    (target / "prompt.txt").write_bytes(prompt_bytes)
    (target / "envelope.json").write_text(
        json.dumps(envelope, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    (target / "README.md").write_text(
        f"# {NOTICE}\n\n"
        "Hand `prompt.txt` to the operator who will produce the body. "
        "Return the body only to the coordinator for `import-stage`. "
        "Do not place broker credentials, session tokens, or a secure-start "
        "command in the body.\n",
        encoding="utf-8",
    )
    return envelope


def _load_envelope(stage_dir: Path) -> dict:
    path = stage_dir / "envelope.json"
    try:
        envelope = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ManualTransportError(f"Unreadable envelope: {exc}") from exc
    if not isinstance(envelope, dict) or envelope.get("kind") != ENVELOPE_KIND:
        raise ManualTransportError("Envelope kind must be chamber-manual-stage")
    return envelope


def _require_hash(envelope: dict, key: str, path: Path) -> None:
    expected = envelope.get(key)
    if not isinstance(expected, str) or len(expected) != 64:
        raise ManualTransportError(f"{key} missing from envelope")
    actual = sha256_bytes(path.read_bytes())
    if actual != expected:
        raise ManualTransportError(f"{key} mismatch")


def _missing_sections(body: str) -> list[str]:
    return [name for name in REQUIRED_SECTIONS if name not in body]


def _append_jsonl(path: Path, record: dict) -> None:
    data = (
        json.dumps(record, ensure_ascii=False, sort_keys=True, separators=(",", ":")) + "\n"
    ).encode("utf-8")
    with path.open("ab") as stream:
        stream.write(data)
        stream.flush()
        os.fsync(stream.fileno())


def _journal_lines(broker: BrokerRuntime) -> int:
    path = broker.journal_path
    if not path.exists():
        return 0
    raw = path.read_bytes()
    return raw.count(b"\n")


def import_stage(
    broker: BrokerRuntime,
    *,
    stage_dir: Path | str,
    body_path: Path | str,
) -> dict:
    """Validate a returned body, then post it through the broker.

    Checks that do not match the frozen stage fail before ``BrokerRuntime.call``,
    so a bad file does not consume the request id. A repeated import of the same
    body uses the envelope request id and returns the broker's stored result.
    """
    stage = Path(stage_dir)
    envelope = _load_envelope(stage)
    if envelope.get("schema_version") != SCHEMA_VERSION or envelope.get("transport") != "manual-files":
        raise ManualTransportError("Unknown envelope schema or transport")
    if not _ref_ok(envelope.get("run_id")):
        raise ManualTransportError("Envelope run_id is required")
    for field, expected in (("prompt_path", "prompt.txt"), ("packet_path", "packet.txt"),
                            ("card_path", "card.txt")):
        if envelope.get(field) != expected:
            raise ManualTransportError(f"Envelope {field} must be {expected}")
    if envelope.get("stage") != envelope.get("phase"):
        raise ManualTransportError("Phase barrier: envelope stage must match phase")
    if envelope.get("isolation_receipt") is not None or "isolation_receipt" not in envelope:
        raise ManualTransportError(
            "isolation_receipt must be null; manual transport makes no secure claim"
        )
    if envelope.get("secure_claim") is not False or envelope.get("cursor_subagent") is not False:
        raise ManualTransportError(
            "Manual transport is not a Cursor subagent and cannot carry a secure claim"
        )
    mode = envelope.get("mode")
    if not isinstance(mode, str):
        raise ManualTransportError("Envelope mode is required")
    assert_mode_authorization(mode, envelope.get("authorization_ref"))
    if type(envelope.get("round")) is not int:
        raise ManualTransportError("round must be an integer")
    actor = envelope.get("actor")
    if not isinstance(actor, str):
        raise ManualTransportError("Envelope actor is required")
    for key, name in (
        ("packet_hash", "packet.txt"),
        ("card_hash", "card.txt"),
        ("prompt_sha256", "prompt.txt"),
    ):
        _require_hash(envelope, key, stage / name)
    body_bytes, body = _read_utf8(Path(body_path))
    missing = _missing_sections(body)
    if missing:
        raise ManualTransportError("Missing required sections: " + ", ".join(missing))
    forum = broker.forum
    if forum.phase != envelope.get("phase") or forum.round != envelope["round"]:
        raise ManualTransportError(
            "Phase barrier: broker is "
            f"{forum.phase} round {forum.round}; "
            f"stage is {envelope.get('phase')} round {envelope['round']}"
        )
    channel, submission_kind = expected_submission(forum, actor)
    role = "clerk" if actor in forum.clerks else "justice"
    if envelope.get("role") != role:
        raise ManualTransportError("Envelope role does not match actor")
    if envelope.get("channel") != channel or envelope.get("submission_kind") != submission_kind:
        raise ManualTransportError(
            "Phase barrier: envelope channel or kind does not match the current phase"
        )
    request_id = envelope.get("request_id")
    if not isinstance(request_id, str) or not 1 <= len(request_id) <= 128:
        raise ManualTransportError("request_id must be 1..128 characters")
    stored = stage / "body.txt"
    if stored.exists():
        if stored.read_bytes() != body_bytes:
            raise ManualTransportError("Accepted body.txt does not match this import (different payload)")
    receipt = build_stage_receipt(
        run_id=envelope["run_id"],
        attempt_id=request_id,
        stage=envelope["stage"],
        role=role,
        actor=actor,
        prompt_path="prompt.txt",
        prompt_sha256=envelope["prompt_sha256"],
        completion_state="pass",
        filing_status="pending",
        output_path="body.txt",
        output_sha256=sha256_bytes(body_bytes),
        isolation_receipt=None,
        card_hash=envelope["card_hash"],
        packet_hash=envelope["packet_hash"],
    )
    errors = validate_document(SCHEMA_STAGE_RECEIPT, receipt)
    if errors:
        raise ManualTransportError("Stage receipt invalid: " + "; ".join(errors))
    params = {"channel": channel, "kind": submission_kind, "body": body}
    before = _journal_lines(broker)
    token = broker.issue_session(broker.coordinator_key, actor)
    try:
        event_id = broker.call(token, request_id, "post", **params)
    except (ValueError, PermissionError, TypeError) as exc:
        raise ManualTransportError(str(exc)) from exc
    replay = _journal_lines(broker) == before
    if not stored.exists():
        stored.write_bytes(body_bytes)
    (stage / "stage-receipt.json").write_text(
        json.dumps(receipt, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    _append_jsonl(
        broker.path / "manual-transport.jsonl",
        {
            "actor": actor,
            "event_id": event_id,
            "isolation_receipt": None,
            "phase": forum.phase,
            "replay": replay,
            "request_id": request_id,
            "round": forum.round,
            "secure_claim": False,
        },
    )
    return {"ok": True, "replay": replay, "event_id": event_id, "receipt": receipt}


def _open_store(store: str) -> BrokerRuntime:
    return BrokerRuntime(store, mode="protocol")


def _print_json(payload: dict) -> None:
    json.dump(payload, sys.stdout, ensure_ascii=False, indent=2)
    sys.stdout.write("\n")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description=(
            "Manual file transport for a protocol fixture. "
            "Not a Cursor subagent and not a secure chamber run."
        )
    )
    sub = parser.add_subparsers(dest="command", required=True)

    export_cmd = sub.add_parser("export-stage", help="Write one phase-authorized stage directory")
    export_cmd.add_argument("--store", required=True)
    export_cmd.add_argument("--out", required=True)
    export_cmd.add_argument("--actor", required=True)
    export_cmd.add_argument("--packet", required=True)
    export_cmd.add_argument("--card", required=True)
    export_cmd.add_argument("--run-id", required=True)
    export_cmd.add_argument("--request-id")
    export_cmd.add_argument("--mode", default="protocol", choices=MANIFEST_MODES)
    export_cmd.add_argument("--authorization-ref")

    import_cmd = sub.add_parser("import-stage", help="Validate and post one returned body")
    import_cmd.add_argument("--store", required=True)
    import_cmd.add_argument("--stage-dir", required=True)
    import_cmd.add_argument("--body", required=True)

    mode_cmd = sub.add_parser(
        "set-mode",
        help="Advance a run manifest mode. instruction-only requires --authorization-ref",
    )
    mode_cmd.add_argument("--manifest", required=True)
    mode_cmd.add_argument("--mode", required=True)
    mode_cmd.add_argument("--authorization-ref")

    args = parser.parse_args(argv)
    try:
        if args.command == "set-mode":
            path = Path(args.manifest)
            manifest = json.loads(path.read_text(encoding="utf-8"))
            updated = advance_mode(manifest, args.mode, args.authorization_ref)
            tmp = path.with_suffix(path.suffix + ".tmp")
            tmp.write_text(json.dumps(updated, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            tmp.replace(path)
            _print_json(updated)
            return 0
        broker = _open_store(args.store)
        try:
            if args.command == "export-stage":
                envelope = export_stage(
                    broker,
                    actor=args.actor,
                    out_dir=args.out,
                    packet_path=args.packet,
                    card_path=args.card,
                    run_id=args.run_id,
                    request_id=args.request_id,
                    mode=args.mode,
                    authorization_ref=args.authorization_ref,
                )
                _print_json(envelope)
            else:
                result = import_stage(broker, stage_dir=args.stage_dir, body_path=args.body)
                _print_json(result)
        finally:
            broker.close()
    except ManualTransportError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
