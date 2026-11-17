import os
import shutil
import subprocess
import unittest
import secrets

from scripts.chamber_isolation import DockerWorker, IsolationError, build_image, verify_isolation


def _docker_required() -> bool:
    if os.environ.get("CHAMBER_SKIP_DOCKER") == "1":
        return False
    if not shutil.which("docker"):
        return False
    try:
        result = subprocess.run(["docker", "info"], stdout=subprocess.DEVNULL,
                                stderr=subprocess.DEVNULL, timeout=10)
    except (FileNotFoundError, subprocess.TimeoutExpired, OSError):
        return False
    return result.returncode == 0


@unittest.skipUnless(_docker_required(), "Docker unavailable or CHAMBER_SKIP_DOCKER=1")
class DockerIsolationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        # Setup failures intentionally fail this integration test; they are not containment passes.
        cls.image_id = build_image(tag="chamber-worker:test-" + secrets.token_hex(8))

    def test_worker_stdio_is_single_launch_and_frozen(self):
        packet = {"phase_packet": "synthetic", "input": "fixture"}
        worker = DockerWorker(self.image_id, packet, actor="fixture-a", case_id="synthetic",
                             phase="initial", round_number=1, timeout=30)
        packet["input"] = "mutated after launch construction"
        self.assertEqual(worker.binding["actor"], "fixture-a")
        self.assertEqual(worker.binding["phase"], "initial")
        try:
            request = worker.start()
            self.assertEqual(request["type"], "generate")
            self.assertEqual(request["packet"]["input"], "fixture")
            self.assertEqual(worker.complete("SYNTHETIC response"), "SYNTHETIC response")
            with self.assertRaises(RuntimeError):
                worker.start()
        finally:
            worker.close()
        self.assertIsNone(worker.container_id)

    def test_hostile_container_probes_and_fresh_scratch(self):
        report = verify_isolation(self.image_id)
        self.assertEqual(report["status"], "passed")
        self.assertEqual(len(report["receipts"]), 2)
        self.assertEqual(len(report['ipc_denials']), 10)
        for receipt in report["receipts"]:
            self.assertTrue(all(receipt["configuration"].values()))
            self.assertTrue(all(receipt["checks"].values()))

    def test_rejects_mutable_image_reference_and_bad_binding(self):
        with self.assertRaises(ValueError):
            DockerWorker("chamber-worker:test", {}, actor="fixture-a", case_id="synthetic",
                         phase="initial", round_number=1)
        with self.assertRaises(ValueError):
            DockerWorker(self.image_id, {}, actor="coordinator", case_id="synthetic",
                         phase="initial", round_number=1)

    def test_malformed_and_spoofed_completion_frames_fail_closed(self):
        worker = DockerWorker(self.image_id, {"input": "fixture"}, actor="fixture-a",
                              case_id="synthetic", phase="initial", round_number=1, timeout=20)
        try:
            worker.start()
            worker._send({"type": "completion", "launch_id": "0" * 32, "text": "spoof"})
            with self.assertRaises(IsolationError):
                worker._read()
        finally:
            worker.close()

        malformed = DockerWorker(self.image_id, {"input": "fixture"}, actor="fixture-a",
                                 case_id="synthetic", phase="initial", round_number=1, timeout=20)
        try:
            malformed.start()
            malformed.process.stdin.write(b'{bad json}\n')
            malformed.process.stdin.flush()
            with self.assertRaises(IsolationError):
                malformed._read()
        finally:
            malformed.close()


if __name__ == "__main__":
    unittest.main()
