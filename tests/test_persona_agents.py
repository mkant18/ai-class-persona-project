import json
import shutil
import tempfile
import unittest
from pathlib import Path

from scripts.chamber_forum import Forum
from scripts.persona_agents import PersonaRegistryError, load_persona_registry, resolve_persona

ROOT = Path(__file__).resolve().parents[1]
SLUGS = (
    "builders", "displaced", "disruptors", "environmental-critics",
    "geopolitical-hawks", "humanists", "power-critics", "safety-community",
    "truth-defenders",
)


class PersonaAgentRegistryTests(unittest.TestCase):
    def test_all_nine_personas_resolve_exact_adopted_card_and_workflow(self):
        registry = load_persona_registry(ROOT)
        self.assertEqual(len(registry["personas"]), 9)
        for slug in SLUGS:
            persona_id = f"persona-{slug}-v0.1"
            result = resolve_persona(ROOT, persona_id, f"justice.initial.{slug}", f"justice-{slug}")
            self.assertEqual(result["agent"]["id"], persona_id)
            self.assertEqual(result["agent"]["card"]["version"], "0.1")
            self.assertEqual(result["stage"]["agent"], persona_id)
            self.assertEqual(result["stage"]["actor"], f"justice-{slug}")
            self.assertTrue(result["agent"]["card"]["text"].endswith("\n"))

    def test_lf_and_crlf_card_exports_resolve_to_identical_git_serialization(self):
        resolved = []
        for newline in (b"\n", b"\r\n"):
            with tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp)
                shutil.copytree(ROOT / "agents", root / "agents")
                shutil.copytree(ROOT / "workflows", root / "workflows")
                shutil.copytree(ROOT / "personas", root / "personas")
                for slug in SLUGS:
                    card = root / f"personas/nine-composites/{slug}/card-v0.1.md"
                    canonical = card.read_bytes().replace(b"\r\n", b"\n")
                    card.write_bytes(canonical if newline == b"\n" else canonical.replace(b"\n", b"\r\n"))
                registry = load_persona_registry(root)
                resolved.append([
                    resolve_persona(root, f"persona-{slug}-v0.1", f"justice.initial.{slug}", f"justice-{slug}")["agent"]["card"]
                    for slug in SLUGS
                ])
        self.assertEqual(resolved[0], resolved[1])
        self.assertEqual(resolved[0][0]["sha256"], "87b028f4084b7490a4eeec2ed2d3a34196072648212e3d68a0ff2d6f3d87272f")

    def test_forum_preflight_accepts_every_initial_and_clerk_stage(self):
        registry = load_persona_registry(ROOT)
        roster = [f"justice-{slug}" for slug in SLUGS]
        clerks = {f"clerk-{slug}-{role}": f"justice-{slug}"
                  for slug in SLUGS for role in ("supporting", "opposing")}
        forum = Forum(roster, clerks, "Synthetic protocol preflight", mode="protocol")
        for slug in SLUGS:
            justice = f"justice-{slug}"
            justice_stage = resolve_persona(ROOT, f"persona-{slug}-v0.1", f"justice.initial.{slug}", justice)["stage"]
            forum.post(forum.credentials[justice], justice_stage["operation"]["channel"],
                       justice_stage["operation"]["params"]["kind"], "synthetic initial")
            for role in ("supporting", "opposing"):
                actor = f"clerk-{slug}-{role}"
                clerk_stage = resolve_persona(ROOT, f"persona-{slug}-v0.1", f"clerk.{role}.{slug}", actor)["stage"]
                forum.post(forum.credentials[actor], clerk_stage["operation"]["channel"],
                           clerk_stage["operation"]["params"]["kind"], "synthetic clerk note")
        self.assertEqual(len(forum.events), 1 + len(roster) + len(clerks))

    def test_unknown_persona_stage_actor_and_version_fail_closed(self):
        with self.assertRaises(PersonaRegistryError):
            resolve_persona(ROOT, "persona-unadopted-v0.1", "justice.initial.builders", "justice-builders")
        with self.assertRaises(PersonaRegistryError):
            resolve_persona(ROOT, "persona-builders-v0.1", "unknown", "justice-builders")
        with self.assertRaises(PersonaRegistryError):
            resolve_persona(ROOT, "persona-builders-v0.1", "justice.initial.builders", "clerk-builders-supporting")
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            shutil.copytree(ROOT / "agents", root / "agents")
            shutil.copytree(ROOT / "workflows", root / "workflows")
            shutil.copytree(ROOT / "personas", root / "personas")
            workflow_path = root / "workflows/chamber-personas-v1.json"
            workflow = json.loads(workflow_path.read_text(encoding="utf-8"))
            workflow["version"] = "2.0.0"
            workflow_path.write_text(json.dumps(workflow), encoding="utf-8")
            with self.assertRaises(PersonaRegistryError):
                resolve_persona(root, "persona-builders-v0.1", "justice.initial.builders", "justice-builders")

    def test_card_tampering_and_invalid_loop_policy_fail_closed(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            shutil.copytree(ROOT / "agents", root / "agents")
            shutil.copytree(ROOT / "workflows", root / "workflows")
            shutil.copytree(ROOT / "personas", root / "personas")
            card = root / "personas/nine-composites/builders/card-v0.1.md"
            card.write_text(card.read_text(encoding="utf-8") + "tampered\n", encoding="utf-8")
            with self.assertRaises(PersonaRegistryError):
                load_persona_registry(root)
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            shutil.copytree(ROOT / "agents", root / "agents")
            shutil.copytree(ROOT / "workflows", root / "workflows")
            shutil.copytree(ROOT / "personas", root / "personas")
            agent = root / "agents/persona-builders-v0.1.json"
            agent.write_text(agent.read_text(encoding="utf-8") + " ", encoding="utf-8")
            with self.assertRaises(PersonaRegistryError):
                load_persona_registry(root)
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            shutil.copytree(ROOT / "agents", root / "agents")
            shutil.copytree(ROOT / "workflows", root / "workflows")
            shutil.copytree(ROOT / "personas", root / "personas")
            path = root / "agents/persona-registry-v1.json"
            registry = json.loads(path.read_text(encoding="utf-8"))
            registry["personas"][0]["card"]["path"] = "personas/nine-composites/displaced/card-v0.1.md"
            path.write_text(json.dumps(registry), encoding="utf-8")
            with self.assertRaises(PersonaRegistryError):
                load_persona_registry(root)
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            shutil.copytree(ROOT / "agents", root / "agents")
            shutil.copytree(ROOT / "workflows", root / "workflows")
            shutil.copytree(ROOT / "personas", root / "personas")
            path = root / "agents/persona-registry-v1.json"
            registry = json.loads(path.read_text(encoding="utf-8"))
            registry["loop_policy"]["max_format_attempts"] = 3
            path.write_text(json.dumps(registry), encoding="utf-8")
            with self.assertRaises(PersonaRegistryError):
                load_persona_registry(root)


if __name__ == "__main__":
    unittest.main()
