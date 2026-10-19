import io
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from scripts.bootstrap_codex import AFTER_INSTALL_LINES
from scripts.project_config import operator_config
from scripts.project_doctor import (
    REPOSITORY_DOC_PATHS,
    check_artifact_schemas,
    check_docker,
    check_git,
    check_node,
    check_repository_docs,
    evaluate_tier,
    operator_path_next,
    print_human,
)

ROOT = Path(__file__).resolve().parents[1]


def _tier0_checks(**overrides):
    checks = [
        {"name": "python", "status": "pass", "required": True},
        {"name": "python_imports", "status": "pass", "required": True},
        {"name": "repository_docs", "status": "pass", "required": True},
        {"name": "artifact_schemas", "status": "pass", "required": True},
        {"name": "unittest", "status": "pass", "required": True},
        {"name": "chamber_verify", "status": "pass", "required": True},
        {"name": "chamber01_self_test", "status": "pass", "required": True},
        {"name": "node", "status": "fail", "required": False},
        {"name": "docker", "status": "fail", "required": False},
        {"name": "oauth_codex", "status": "fail", "required": False},
        {"name": "oauth_pi", "status": "fail", "required": False},
        {"name": "operator_paths", "status": "fail", "required": False},
    ]
    by_name = {check["name"]: dict(check) for check in checks}
    for name, fields in overrides.items():
        by_name[name].update(fields)
    return list(by_name.values())


class ProjectDoctorTests(unittest.TestCase):
    def test_missing_docker_is_a_failed_check(self):
        with patch("scripts.project_doctor.shutil.which", return_value=None):
            result = check_docker()
        self.assertEqual(result["status"], "fail")
        self.assertFalse(result["required"])

    def test_tier0_passes_when_node_codex_pi_and_docker_fail(self):
        self.assertTrue(evaluate_tier(_tier0_checks(), 0, profile="coordinator"))
        node = check_node()
        self.assertFalse(node["required"])

    def test_tier0_fails_when_coordinator_gates_fail(self):
        for name in (
            "repository_docs",
            "artifact_schemas",
            "unittest",
            "chamber_verify",
            "chamber01_self_test",
        ):
            checks = _tier0_checks(**{name: {"status": "fail", "required": True}})
            self.assertFalse(evaluate_tier(checks, 0, profile="coordinator"), name)

    def test_tier2_requires_both_oauth_probes(self):
        checks = _tier0_checks(
            docker={"status": "pass", "required": False},
            operator_paths={"status": "pass", "required": False},
            oauth_codex={"status": "pass", "required": False},
            oauth_pi={"status": "fail", "required": False},
        )
        self.assertFalse(evaluate_tier(checks, 2, profile="coordinator"))

    def test_missing_pi_package_names_pi_not_only_codex_bootstrap(self):
        steps = operator_path_next(["pi_package"])
        self.assertNotEqual(steps, ["python -m scripts.bootstrap_codex"])
        self.assertTrue(any("pi_package" in step for step in steps))
        self.assertFalse(any(step == "python -m scripts.bootstrap_codex" for step in steps))

    def test_operator_config_stays_inside_repository(self):
        config = operator_config()
        root = Path(config["repo_root"]).resolve()
        self.assertEqual(root, ROOT)
        self.assertTrue(str(config["codex_install"]).startswith(str(root)))

    def test_git_fails_when_fetch_fails(self):
        def side_effect(cmd, **kwargs):
            completed = unittest.mock.Mock()
            completed.returncode = 0
            completed.stdout = "main\n"
            completed.stderr = ""
            if cmd[:3] == ["git", "fetch", "origin"]:
                completed.returncode = 128
                completed.stderr = "origin unreachable"
            elif cmd[:2] == ["git", "status"]:
                completed.stdout = " M docs/orchestration/kanban.md\n"
            return completed

        with patch("scripts.project_doctor.shutil.which", return_value="/usr/bin/git"), patch(
            "scripts.project_doctor.subprocess.run", side_effect=side_effect
        ):
            result = check_git(ROOT)
        self.assertEqual(result["status"], "fail")
        self.assertEqual(result["detail"]["fetch"], "failed")
        self.assertGreater(result["detail"]["dirty_files"], 0)

    def test_human_summary_marks_nonblocking_failures_and_dirty_tree(self):
        report = {
            "tier": 0,
            "overall": "pass",
            "quick": False,
            "tier_commands": {0: []},
            "checks": [
                {"name": "node", "status": "fail", "detail": "node not on PATH", "required": False},
                {
                    "name": "git",
                    "status": "fail",
                    "required": False,
                    "detail": {"branch": "cursor/cross-platform-operator-setup", "dirty_files": 2, "fetch": "failed"},
                },
            ],
        }
        buffer = io.StringIO()
        with redirect_stdout(buffer):
            print_human(report)
        text = buffer.getvalue()
        self.assertIn("non-blocking", text)
        self.assertIn("Working tree is dirty (2 files).", text)

    def test_repository_docs_require_coordinator_entry(self):
        for relative in (
            "docs/chamber-artifacts.md",
            "prompts/coordinator.md",
            "prompts/coordinator-bootstrap.md",
            "prompts/coordinator-codex.md",
            "prompts/coordinator-claude.md",
        ):
            self.assertIn(relative, REPOSITORY_DOC_PATHS)
        self.assertEqual(check_repository_docs(ROOT)["status"], "pass")

    def test_artifact_schemas_parse_json(self):
        self.assertEqual(check_artifact_schemas(ROOT)["status"], "pass")
        with tempfile.TemporaryDirectory() as tmp:
            schema_dir = Path(tmp) / "schemas"
            schema_dir.mkdir()
            (schema_dir / "chamber-run-manifest.schema.json").write_text("{", encoding="utf-8")
            (schema_dir / "chamber-stage-receipt.schema.json").write_text("{}", encoding="utf-8")
            (schema_dir / "coordinator-capability-report.schema.json").write_text(
                "{}", encoding="utf-8"
            )
            result = check_artifact_schemas(Path(tmp))
        self.assertEqual(result["status"], "fail")
        self.assertTrue(result["detail"]["invalid"])

    def test_codex_bootstrap_points_at_tier0_and_codex_oauth_only(self):
        text = "\n".join(AFTER_INSTALL_LINES)
        self.assertIn("--tier 0", text)
        self.assertIn("oauth-check --provider codex", text)
        self.assertNotIn("--tier 2", text)
        self.assertNotIn("--provider codex --json --tier", text)


if __name__ == "__main__":
    unittest.main()
