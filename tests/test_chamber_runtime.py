import json
import socket
import tempfile
import threading
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts.chamber_runtime import BrokerRuntime, BrokerServer
from scripts.chamber_worker import request


class RuntimeTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.path = Path(self.temp.name) / "case"
        self.broker = BrokerRuntime(self.path, ["a", "b"], {"a-clerk": "a", "b-clerk": "b"},
                                    "Synthetic question", mode="protocol")
        self.addCleanup(self.broker.close)
        self.a = self.broker.issue_session(self.broker.coordinator_key, "a")
        self.b = self.broker.issue_session(self.broker.coordinator_key, "b")

    def test_secure_mode_blocked_before_case_creation(self):
        target = Path(self.temp.name) / "secure"
        with self.assertRaises(RuntimeError):
            BrokerRuntime(target, ["a"], {"clerk": "a"}, "Q")
        self.assertFalse(target.exists())

    def test_failed_new_case_releases_lock_with_live_exception_traceback(self):
        target = Path(self.temp.name) / "invalid"
        failed = BrokerRuntime.__new__(BrokerRuntime)
        try:
            try:
                failed.__init__(target, ["a"], {}, "Q", mode="protocol")
            except ValueError as original:
                self.assertIsNotNone(original.__traceback__)
                self.assertFalse((target / "config.json").exists())
                valid = BrokerRuntime(target, ["a"], {"clerk": "a"}, "Q", mode="protocol")
                valid.close()
            else:
                self.fail("Invalid clerk configuration was accepted")
        finally:
            failed.close()

    def test_failed_existing_config_releases_lock_and_preserves_bytes(self):
        self.broker.close()
        before = {p.name: p.read_bytes() for p in self.path.iterdir() if p.is_file()}
        failed = BrokerRuntime.__new__(BrokerRuntime)
        try:
            try:
                failed.__init__(self.path, roster=["changed"], mode="protocol")
            except ValueError as original:
                self.assertIsNotNone(original.__traceback__)
                reopened = BrokerRuntime(self.path, mode="protocol")
                reopened.close()
            else:
                self.fail("New inputs on an existing case were accepted")
            self.assertEqual({p.name: p.read_bytes() for p in self.path.iterdir() if p.is_file()}, before)
        finally:
            failed.close()

    def test_failed_replay_releases_lock_without_truncating_journal(self):
        self.broker.close()
        journal = self.path / "operations.jsonl"
        journal.write_bytes(b'{"incomplete":')
        before = {p.name: p.read_bytes() for p in self.path.iterdir() if p.is_file()}
        failed = BrokerRuntime.__new__(BrokerRuntime)
        try:
            try:
                failed.__init__(self.path, mode="protocol")
            except RuntimeError as original:
                self.assertRegex(str(original), "Incomplete durable record")
                self.assertIsNotNone(original.__traceback__)
                with self.assertRaisesRegex(RuntimeError, "Incomplete durable record"):
                    BrokerRuntime(self.path, mode="protocol")
            else:
                self.fail("Incomplete journal was accepted")
            self.assertEqual({p.name: p.read_bytes() for p in self.path.iterdir() if p.is_file()}, before)
        finally:
            failed.close()

    def test_pre_rename_store_fails_closed_without_migration(self):
        self.broker.call(self.a, "initial", "post", channel="a", kind="initial", body="exact")
        self.broker.close()
        config_path = self.path / "config.json"
        config = json.loads(config_path.read_text(encoding="utf-8"))
        del config["main_chamber"]
        config_path.write_text(json.dumps(config), encoding="utf-8")
        original = (self.path / "operations.jsonl").read_bytes()
        with self.assertRaisesRegex(RuntimeError, "channel version mismatch"):
            BrokerRuntime(self.path, mode="protocol")
        self.assertEqual((self.path / "operations.jsonl").read_bytes(), original)

    def test_rejection_recovery_and_idempotency(self):
        with self.assertRaises(PermissionError):
            self.broker.call(self.a, "forbidden", "post", channel="b", kind="initial", body="leak")
        event_id = self.broker.call(self.a, "first", "post", channel="a", kind="initial", body="exact")
        self.assertEqual(event_id, self.broker.call(self.a, "first", "post", channel="a",
                                                      kind="initial", body="exact"))
        with self.assertRaises(ValueError):
            self.broker.call(self.a, "first", "post", channel="a", kind="initial", body="changed")
        with self.assertRaises(PermissionError):
            self.broker.call("wrong token", "unauthorized", "read")
        self.broker.close()
        reopened = BrokerRuntime(self.path, mode="protocol")
        self.addCleanup(reopened.close)
        self.assertEqual(reopened.call(self.a, "first", "post", channel="a", kind="initial", body="exact"),
                         event_id)
        self.assertEqual([e["body"] for e in reopened.call(self.a, "read1", "read") if e["kind"] == "initial"],
                         ["exact"])
        journal = (self.path / "operations.jsonl").read_text(encoding="utf-8")
        self.assertIn('"status":"rejected"', journal)
        self.assertIn('"state":"denied"', journal)
        self.assertNotIn(self.a, journal)
        self.assertNotIn(self.b, journal)

    def test_credential_redaction_and_phase_session_rotation(self):
        for value in (self.a, self.b, self.broker.coordinator_key):
            with self.assertRaises(ValueError):
                self.broker.call(self.a, "secret-" + value, "post", channel="a",
                                 kind="initial", body="artifact")
            with self.assertRaises(ValueError):
                self.broker.call(self.a, "safe", "post", channel="a", kind="initial", body=value)
        self.broker.call(self.a, "a-initial", "post", channel="a", kind="initial", body="a")
        self.broker.call(self.b, "b-initial", "post", channel="b", kind="initial", body="b")
        for clerk in ("a-clerk", "b-clerk"):
            token = self.broker.issue_session(self.broker.coordinator_key, clerk)
            self.broker.call(token, clerk, "post", channel=clerk[0], kind="clerk-note", body=clerk)
        self.broker.coordinator_call(self.broker.coordinator_key, "advance", "advance")
        with self.assertRaises(PermissionError):
            self.broker.call(self.a, "stale", "read")
        fresh = self.broker.issue_session(self.broker.coordinator_key, "a")
        self.assertTrue(self.broker.call(fresh, "fresh", "read"))
        self.broker.close()
        reopened = BrokerRuntime(self.path, mode="protocol")
        self.addCleanup(reopened.close)
        with self.assertRaises(ValueError):
            reopened.call(fresh, "secret-again", "post", channel="a", kind="memorandum", body=self.b)
        archive = (self.path / "operations.jsonl").read_text(encoding="utf-8")
        self.assertNotIn(self.a, archive)
        self.assertNotIn(self.b, archive)

    def test_unfinished_intent_recovered_and_write_failure_poisoned(self):
        # Simulate process death after intent fsync but before Forum mutation/result fsync.
        row = dict(seq=1, state="intent", actor="a", request_id="crash", operation="post",
                   params=dict(channel="a", kind="initial", body="recovered"))
        row["fingerprint"] = self.broker._digest(json.dumps([row["operation"], row["params"]],
                                                          sort_keys=True, ensure_ascii=False))
        (self.path / "operations.jsonl").write_text(json.dumps(row) + "\n", encoding="utf-8")
        self.broker.close()
        reopened = BrokerRuntime(self.path, mode="protocol")
        self.addCleanup(reopened.close)
        self.assertEqual(reopened.call(self.a, "crash", "post", **row["params"]), 2)
        with patch("scripts.chamber_runtime._sync_append", side_effect=OSError("disk failed")):
            with self.assertRaises(OSError):
                reopened.call(self.a, "next", "read")
        with self.assertRaises(RuntimeError):
            reopened.call(self.a, "later", "read")

    def test_local_transport_binds_session_not_claimed_actor(self):
        with BrokerServer(self.broker) as server:
            thread = threading.Thread(target=server.serve_forever, daemon=True)
            thread.start()
            try:
                port = server.server_address[1]
                denied = request("127.0.0.1", port, self.a, "wrong-channel", "post",
                                 dict(channel="b", kind="initial", body="leak"))
                self.assertEqual(denied["error"], "PermissionError")
                good = request("127.0.0.1", port, self.a, "own-channel", "post",
                               dict(channel="a", kind="initial", body="own"))
                self.assertTrue(good["ok"])
            finally:
                server.shutdown()
                thread.join()

    def test_malformed_transport_rejection_is_durable_without_raw_secret(self):
        with BrokerServer(self.broker) as server:
            thread = threading.Thread(target=server.serve_forever, daemon=True)
            thread.start()
            try:
                with socket.create_connection(server.server_address, timeout=2) as conn:
                    conn.sendall(('{bad frame ' + self.a + '}\n').encode())
                    with conn.makefile("rb") as stream:
                        self.assertFalse(json.loads(stream.readline())["ok"])
                journal = (self.path / "operations.jsonl").read_text(encoding="utf-8")
                self.assertIn("transport rejection: JSONDecodeError", journal)
                self.assertNotIn(self.a, journal)
            finally:
                server.shutdown()
                thread.join()


if __name__ == "__main__":
    unittest.main()
