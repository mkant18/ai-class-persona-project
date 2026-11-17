"""Strict resolver for the adopted v0.1 persona registry."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path


class PersonaRegistryError(ValueError):
    """Registry, adopted card, agent, or workflow does not match its frozen identity."""


REGISTRY_PATH = "agents/persona-registry-v1.json"
WORKFLOW_PATH = "workflows/chamber-personas-v1.json"
_LOOP_STATES = ["resolve", "validate-freeze", "reserve", "fresh-dispatch", "validate-result", "broker-apply", "accepted-handoff"]
_ADOPTED = {
    "builders": "Builders",
    "displaced": "Displaced",
    "disruptors": "Disruptors",
    "environmental-critics": "Environmental Critics",
    "geopolitical-hawks": "Geopolitical Hawks",
    "humanists": "Humanists",
    "power-critics": "Power Critics",
    "safety-community": "Safety Community",
    "truth-defenders": "Truth Defenders",
}


def canonical_card_bytes(raw: bytes) -> bytes:
    """Use Git's UTF-8 LF blob serialization across CRLF/LF worktrees."""
    return raw.replace(b"\r\n", b"\n")


def _read_json(path: Path):
    try:
        return _parse_json(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise PersonaRegistryError("invalid persona registry artifact") from exc


def _parse_json(text: str):
    def unique_pairs(items):
        result = {}
        for key, value in items:
            if key in result:
                raise PersonaRegistryError("duplicate JSON key")
            result[key] = value
        return result

    return json.loads(text, object_pairs_hook=unique_pairs)


def _inside(root: Path, relative: str) -> Path:
    rel = Path(relative)
    if rel.is_absolute() or rel.drive or ".." in rel.parts or ":" in relative:
        raise PersonaRegistryError("registry path escapes project")
    cur = root
    for part in rel.parts:
        cur = cur / part
        if cur.is_symlink():
            raise PersonaRegistryError("registry symlinks are forbidden")
    try:
        resolved = cur.resolve(strict=True)
    except OSError as exc:
        raise PersonaRegistryError("registry artifact missing") from exc
    if not resolved.is_relative_to(root):
        raise PersonaRegistryError("registry path escapes project")
    return resolved


def load_persona_registry(root: str | Path) -> dict:
    """Load and validate the exact nine-entry, adopted v0.1 mapping."""
    base = Path(root).resolve(strict=True)
    registry = _read_json(_inside(base, REGISTRY_PATH))
    if set(registry) != {"schema_version", "id", "version", "loop_policy", "personas"}:
        raise PersonaRegistryError("invalid registry fields")
    if registry["schema_version"] != 1 or registry["id"] != "adopted-persona-registry" or registry["version"] != "1.0.0":
        raise PersonaRegistryError("unsupported registry version")
    policy = registry["loop_policy"]
    if policy != {"states": _LOOP_STATES, "max_format_attempts": 2, "fresh_context": True, "tools_allowed": False}:
        raise PersonaRegistryError("unsupported loop policy")
    entries = registry["personas"]
    if not isinstance(entries, list) or len(entries) != 9:
        raise PersonaRegistryError("registry must contain exactly nine adopted personas")
    ids = set()
    for entry in entries:
        if set(entry) != {"id", "name", "version", "card", "agent_path", "agent_sha256"}:
            raise PersonaRegistryError("invalid persona entry")
        if entry["id"] in ids or entry["version"] != "0.1":
            raise PersonaRegistryError("duplicate persona or unsupported card version")
        ids.add(entry["id"])
        slug = entry["id"][len("persona-"):-len("-v0.1")] if entry["id"].startswith("persona-") else ""
        if slug not in _ADOPTED or entry["name"] != _ADOPTED[slug]:
            raise PersonaRegistryError("persona name or identity mismatch")
        card = entry["card"]
        if set(card) != {"path", "sha256", "serialization"}:
            raise PersonaRegistryError("invalid adopted card reference")
        if card["serialization"] != "utf-8-lf":
            raise PersonaRegistryError("unsupported adopted card serialization")
        if card["path"] != f"personas/nine-composites/{slug}/card-v0.1.md" or entry["agent_path"] != f"agents/{entry['id']}.json":
            raise PersonaRegistryError("adopted card or definition path mismatch")
        raw = canonical_card_bytes(_inside(base, card["path"]).read_bytes())
        if hashlib.sha256(raw).hexdigest() != card["sha256"]:
            raise PersonaRegistryError("adopted card bytes changed")
        agent_bytes = _inside(base, entry["agent_path"]).read_bytes()
        if hashlib.sha256(agent_bytes).hexdigest() != entry["agent_sha256"]:
            raise PersonaRegistryError("persona definition bytes changed")
        try:
            agent = _parse_json(agent_bytes.decode("utf-8"))
        except (UnicodeError, json.JSONDecodeError) as exc:
            raise PersonaRegistryError("invalid persona definition") from exc
        if agent.get("id") != entry["id"] or agent.get("version") != "1.0.0":
            raise PersonaRegistryError("persona agent identity mismatch")
        embedded = agent.get("card")
        if not isinstance(embedded, dict) or embedded.get("text", "").encode("utf-8") != raw:
            raise PersonaRegistryError("agent card differs from canonical adopted card bytes")
        if embedded.get("sha256") != card["sha256"] or embedded.get("id") != entry["id"] or embedded.get("version") != entry["version"]:
            raise PersonaRegistryError("agent card reference mismatch")
    if ids != {"persona-" + slug + "-v0.1" for slug in _ADOPTED}:
        raise PersonaRegistryError("unexpected adopted persona set")
    return registry


def resolve_persona(root: str | Path, persona_id: str, stage_id: str, actor_id: str) -> dict:
    """Return validated definition paths/data for one authorized workflow stage."""
    base = Path(root).resolve(strict=True)
    registry = load_persona_registry(base)
    entries = {item["id"]: item for item in registry["personas"]}
    entry = entries.get(persona_id)
    if entry is None:
        raise PersonaRegistryError("unknown adopted persona")
    workflow = _read_json(_inside(base, WORKFLOW_PATH))
    if workflow.get("id") != "chamber-personas" or workflow.get("version") != "1.0.0":
        raise PersonaRegistryError("unsupported persona workflow")
    stage_matches = [s for s in workflow.get("stages", []) if s.get("id") == stage_id]
    if len(stage_matches) != 1:
        raise PersonaRegistryError("unknown or duplicate workflow stage")
    stage = stage_matches[0]
    if stage.get("agent") != persona_id or stage.get("actor") != actor_id:
        raise PersonaRegistryError("stage actor or persona mismatch")
    if actor_id not in workflow.get("actors", []):
        raise PersonaRegistryError("actor is not authorized")
    agent_path = _inside(base, entry["agent_path"])
    agent = _read_json(agent_path)
    if stage_id not in agent.get("stages", []) or actor_id not in agent.get("actors", []):
        raise PersonaRegistryError("agent does not authorize stage and actor")
    return {"agent_path": entry["agent_path"], "agent": agent, "workflow_path": WORKFLOW_PATH, "workflow": workflow, "stage": stage}
