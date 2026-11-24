"""Bootstrap command construction only; never installs a package."""
import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

from scripts import bootstrap_codex


class BootstrapTests(unittest.TestCase):
    def test_windows_batch_launcher_uses_node_without_shell(self):
        with tempfile.TemporaryDirectory() as tmp:
            node_dir = Path(tmp) / "node & tools"
            cli = node_dir / "node_modules/npm/bin/npm-cli.js"
            cli.parent.mkdir(parents=True)
            cli.write_text("fixture", encoding="utf-8")
            node = node_dir / "node.exe"
            node.write_text("fixture", encoding="utf-8")
            launcher = node_dir / "npm.CMD"
            launcher.write_text("fixture", encoding="utf-8")
            install = Path(tmp) / "project & literal%name"
            with patch("scripts.bootstrap_codex.shutil.which", return_value=str(launcher)), \
                 patch("scripts.bootstrap_codex.subprocess.run", return_value=Mock(returncode=1, stderr="fixture stop")) as run:
                with self.assertRaisesRegex(RuntimeError, "fixture stop"):
                    bootstrap_codex.install_codex(install)
            argv = run.call_args.args[0]
            self.assertEqual(argv[:3], [str(node), str(cli), "install"])
            self.assertIn(str(bootstrap_codex.codex_install_dir(install)), argv)
            self.assertFalse(run.call_args.kwargs.get("shell", False))

    def test_missing_npm_fails_before_install_directory_creation(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            with patch("scripts.bootstrap_codex.shutil.which", return_value=None), \
                 patch("scripts.bootstrap_codex.subprocess.run") as run:
                with self.assertRaisesRegex(RuntimeError, "npm"):
                    bootstrap_codex.install_codex(root)
            run.assert_not_called()
            self.assertFalse(bootstrap_codex.codex_install_dir(root).exists())

    def test_missing_windows_cli_refuses_batch_shell_fallback(self):
        with tempfile.TemporaryDirectory() as tmp:
            launcher = Path(tmp) / "npm.cmd"
            with patch("scripts.bootstrap_codex.shutil.which", return_value=str(launcher)), \
                 patch("scripts.bootstrap_codex.subprocess.run") as run:
                with self.assertRaisesRegex(RuntimeError, "npm-cli.js"):
                    bootstrap_codex.install_codex(Path(tmp))
            run.assert_not_called()

    def test_native_npm_executable_keeps_argv(self):
        with patch("scripts.bootstrap_codex.shutil.which", return_value="/usr/bin/npm"):
            self.assertEqual(bootstrap_codex.npm_command("--version"), ["/usr/bin/npm", "--version"])


if __name__ == "__main__":
    unittest.main()
