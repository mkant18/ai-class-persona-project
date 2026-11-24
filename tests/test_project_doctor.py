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
    check_worktree_clean,
    evaluate_tier,
    main,
    operator_path_next,
    print_human,
    run_quick_summary,
    run_unittest,
    scan_process_receipts,
    build_report,
    print_quick_summary,
)

ROOT = Path(__file__).resolve().parents[1]


def _doctor_probe_patches():
    return patch.multiple(
        "scripts.project_doctor",
        check_node=lambda: {"name": "node", "status": "skip", "required": False},
        check_git=lambda _root: {"name": "git", "status": "skip", "required": False},
        check_operator_paths=lambda: {"name": "operator_paths", "status": "skip", "required": False},
        check_docker=lambda: {"name": "docker", "status": "fail", "required": False},
        git_head=lambda _root: "test-head",
    )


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
    def test_unittest_receives_tier_specific_docker_skip(self):
        captured = {}
        def fake_run(command, **kwargs):
            captured["command"] = command
            captured.update(kwargs)
            return unittest.mock.Mock(returncode=0, stdout="Ran 1 test", stderr="")
        with patch("scripts.project_doctor.subprocess.run", side_effect=fake_run), patch.dict(
            "os.environ", {"CHAMBER_SKIP_DOCKER": "inherited"}, clear=False
        ):
            run_unittest(False, 0)
            self.assertEqual(captured["env"]["CHAMBER_SKIP_DOCKER"], "1")
            run_unittest(True, 1)
            self.assertNotIn("CHAMBER_SKIP_DOCKER", captured["env"])
            self.assertIn("tests.test_chamber_isolation", captured["command"])

    def test_auth_is_not_probed_below_tier2_even_when_provider_selected(self):
        with _doctor_probe_patches(), patch("scripts.project_doctor.run_unittest", return_value={"name":"unittest","status":"pass","required":True}), \
             patch("scripts.project_doctor.run_chamber_verify", return_value={"name":"chamber_verify","status":"pass","required":True}), \
             patch("scripts.project_doctor.run_self_test", return_value={"name":"chamber01_self_test","status":"pass","required":True}), \
             patch("scripts.project_doctor.check_oauth") as oauth:
            build_report(0, quick=False, provider="", providers=["codex"], model=None, fix=False, profile="operator")
        oauth.assert_not_called()

    def test_tier2_requires_selected_route_and_only_selected_provider(self):
        with _doctor_probe_patches(), patch("scripts.project_doctor.run_unittest", return_value={"name":"unittest","status":"pass","required":True}), \
             patch("scripts.project_doctor.run_chamber_verify", return_value={"name":"chamber_verify","status":"pass","required":True}), \
             patch("scripts.project_doctor.run_self_test", return_value={"name":"chamber01_self_test","status":"pass","required":True}), \
             patch("scripts.project_doctor.check_oauth", side_effect=lambda p, m: {"name":f"oauth_{p}","status":"pass","required":False}) as oauth:
            report = build_report(2, quick=False, provider="", providers=["pi"], model="gpt-6-sol", fix=False, profile="operator")
            empty = build_report(2, quick=False, provider="", providers=[], model=None, fix=False, profile="operator")
        oauth.assert_called_once_with("pi", "gpt-6-sol")
        self.assertIn("operator_path_pi", [c["name"] for c in report["checks"]])
        self.assertIn("selected_routes", [c["name"] for c in empty["checks"]])
        self.assertEqual(empty["overall"], "fail")

    def test_tier2_rejects_unknown_provider_without_probing_it(self):
        with _doctor_probe_patches(), patch("scripts.project_doctor.run_unittest", return_value={"name":"unittest","status":"pass","required":True}), \
             patch("scripts.project_doctor.run_chamber_verify", return_value={"name":"chamber_verify","status":"pass","required":True}), \
             patch("scripts.project_doctor.run_self_test", return_value={"name":"chamber01_self_test","status":"pass","required":True}), \
             patch("scripts.project_doctor.check_oauth") as oauth:
            report = build_report(2, quick=False, provider="", providers=["unknown"], model=None, fix=False, profile="operator")
        oauth.assert_not_called()
        self.assertEqual(report["overall"], "fail")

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

    def test_tier2_requires_matching_selected_route_path_and_auth(self):
        checks = [check for check in _tier0_checks() if not check["name"].startswith("oauth_")]
        checks.extend([
            {"name": "docker", "status": "pass", "required": False},
            {"name": "operator_path_pi", "status": "pass", "required": True},
            {"name": "oauth_pi", "status": "pass", "required": False},
        ])
        self.assertTrue(evaluate_tier(checks, 2, profile="coordinator"))
        checks.append({"name": "oauth_codex", "status": "pass", "required": False})
        self.assertFalse(evaluate_tier(checks, 2, profile="coordinator"))
        checks.pop()
        checks.append({"name": "operator_path_codex", "status": "pass", "required": True})
        self.assertFalse(evaluate_tier(checks, 2, profile="coordinator"))

    def test_tier1_requires_docker_engine(self):
        checks = _tier0_checks()
        self.assertFalse(evaluate_tier(checks, 1, profile="coordinator"))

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

    def test_scan_process_receipts_flags_pending_and_marks_malformed_unknown(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            record_a = root / "process" / "record-a"
            record_a.mkdir(parents=True)
            (record_a / "filing-receipts.json").write_text(
                '{"notion": {"status": "pending readback"}}', encoding="utf-8"
            )
            (record_a / "broken-receipts.json").write_text("{", encoding="utf-8")
            record_b = root / "process" / "record-b"
            record_b.mkdir()
            (record_b / "filing-receipts.json").write_text(
                '{"notion": {"status": "verified"}}', encoding="utf-8"
            )
            result = scan_process_receipts(root)
        self.assertEqual(result["status"], "fail")
        self.assertEqual(result["detail"]["pending_records"], ["record-a"])
        self.assertEqual(result["detail"]["unknown_records"], [])
        self.assertEqual(result["detail"]["records"], 2)

    def test_scan_process_receipts_marks_malformed_only_records_unknown(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            record = root / "process" / "record-x"
            record.mkdir(parents=True)
            (record / "filing-receipts.json").write_text("not json", encoding="utf-8")
            result = scan_process_receipts(root)
        self.assertEqual(result["status"], "skip")
        self.assertEqual(result["detail"]["unknown_records"], ["record-x"])

    def test_quick_summary_honors_tier0_docker_skip(self):
        captured = {}

        def fake_run(command, **kwargs):
            captured["command"] = command
            captured["env"] = kwargs["env"]
            return unittest.mock.Mock(returncode=0, stdout="Ran 1 test", stderr="")

        with patch("scripts.project_doctor.subprocess.run", side_effect=fake_run), patch(
            "scripts.project_doctor.check_docker",
            return_value={"name": "docker", "status": "fail", "detail": "docker engine unavailable", "required": False},
        ), patch(
            "scripts.project_doctor.check_worktree_clean",
            return_value={"name": "worktree", "status": "pass", "detail": "clean", "required": False},
        ):
            summary = run_quick_summary()
        self.assertEqual(captured["env"]["CHAMBER_SKIP_DOCKER"], "1")
        self.assertIn("tests.test_chamber_forum", captured["command"])
        self.assertEqual(summary["overall"], "pass")
        labels = [label for label, _status, _detail in summary["lines"]]
        self.assertEqual(
            labels,
            [
                "unittest (quick subset, CHAMBER_SKIP_DOCKER=1)",
                "docker daemon",
                "process filing receipts",
                "working tree",
            ],
        )

    def test_quick_flag_prints_tier_report_and_uses_its_overall_status(self):
        report = {"tier": 0, "quick": True, "overall": "fail", "tier_commands": {0: []},
                  "checks": [{"name": "repository_docs", "status": "fail", "required": True,
                              "detail": "missing required coordinator document"}]}
        with patch("scripts.project_doctor.build_report", return_value=report) as build, \
             patch("sys.argv", ["project_doctor", "--quick"]):
            buffer = io.StringIO()
            with redirect_stdout(buffer), self.assertRaises(SystemExit) as ctx:
                main()
        self.assertEqual(ctx.exception.code, 1)
        build.assert_called_once_with(0, quick=True, provider="", providers=None,
                                      model=None, fix=False, profile="coordinator")
        text = buffer.getvalue()
        self.assertIn("tier 0", text)
        self.assertIn("repository_docs", text)
        self.assertIn("quick=True", text)

    def test_quick_cli_preserves_requested_gates_in_every_output_mode(self):
        for output in ([], ["--json"], ["--write-report", "unused.json"]):
            with self.subTest(output=output), \
                 patch("scripts.project_doctor.build_report", return_value={"overall": "fail"}) as build, \
                 patch("scripts.project_doctor.run_quick_summary", return_value={"overall": "pass", "lines": []}) as summary, \
                 patch("scripts.project_doctor.print_human"), \
                 patch("scripts.project_doctor.validate_report"), \
                 patch("scripts.project_doctor.write_report"), \
                 patch("sys.argv", ["project_doctor", "--quick", "--tier", "2", "--provider", "pi", "--fix", *output]), \
                 redirect_stdout(io.StringIO()), self.assertRaises(SystemExit) as result:
                main()
            self.assertEqual(result.exception.code, 1)
            summary.assert_not_called()
            build.assert_called_once_with(2, quick=True, provider="", providers=["pi"],
                                          model=None, fix=True, profile="coordinator")

    def test_quick_summary_advisory_lines_do_not_change_overall(self):
        with patch(
            "scripts.project_doctor.run_unittest",
            return_value={"name": "unittest", "status": "pass", "required": True},
        ), patch(
            "scripts.project_doctor.check_docker",
            return_value={"name": "docker", "status": "fail", "detail": "docker engine unavailable", "required": False},
        ), patch(
            "scripts.project_doctor.scan_process_receipts",
            return_value={
                "name": "process_receipts",
                "status": "fail",
                "detail": {
                    "records": 1,
                    "receipt_files": 1,
                    "pending_records": ["record-a"],
                    "unknown_records": [],
                },
                "required": False,
            },
        ), patch(
            "scripts.project_doctor.check_worktree_clean",
            return_value={"name": "worktree", "status": "pass", "detail": "clean", "required": False},
        ):
            summary = run_quick_summary()
        self.assertEqual(summary["overall"], "pass")
        statuses = {label: status for label, status, _detail in summary["lines"]}
        self.assertEqual(statuses["docker daemon"], "advisory-fail")
        self.assertEqual(statuses["process filing receipts"], "advisory-fail")
        self.assertEqual(statuses["working tree"], "advisory-pass")
        self.assertEqual(statuses["unittest (quick subset, CHAMBER_SKIP_DOCKER=1)"], "pass")
        buffer = io.StringIO()
        with redirect_stdout(buffer):
            print_quick_summary(summary)
        text = buffer.getvalue()
        self.assertIn("overall (unittest gate): pass", text)
        self.assertIn("[advisory-fail] docker daemon", text)
        self.assertIn("[advisory-fail] process filing receipts", text)
        self.assertIn("advisory checks (do not affect overall):", text)


if __name__ == "__main__":
    unittest.main()
