import tempfile
import unittest
from pathlib import Path

from scripts.chamber_runtime import BrokerRuntime


class ExactBrokerLookupTests(unittest.TestCase):
    def test_lookup_is_coordinator_only_exact_and_survives_phase_advance(self):
        with tempfile.TemporaryDirectory() as directory:
            broker = BrokerRuntime(Path(directory) / "store", ["fixture-a"], {"fixture-a-clerk": "fixture-a"}, "SYNTHETIC", mode="protocol")
            params = {"channel": "fixture-a", "kind": "initial", "body": "SYNTHETIC"}
            try:
                token = broker.issue_session(broker.coordinator_key, "fixture-a")
                before = list(broker.forum.events)
                broker.preflight_post(broker.coordinator_key, "fixture-a", "fixture-a", "initial")
                self.assertEqual(broker.forum.events, before)
                with self.assertRaises(PermissionError):
                    broker.preflight_post(broker.coordinator_key, "fixture-a", "fixture-a", "memorandum")
                self.assertIsNone(broker.lookup_request(broker.coordinator_key, "fixture-a", "same-request", "post", params))
                original = broker.call(token, "same-request", "post", **params)
                with self.assertRaises(PermissionError):
                    broker.preflight_post(broker.coordinator_key, "fixture-a", "fixture-a", "initial")
                clerk = broker.issue_session(broker.coordinator_key, "fixture-a-clerk")
                broker.call(clerk, "clerk", "post", channel="fixture-a", kind="clerk-note", body="SYNTHETIC CLERK")
                broker.coordinator_call(broker.coordinator_key, "advance", "advance")
                with self.assertRaises(PermissionError):
                    broker.call(token, "same-request", "post", **params)
                result = broker.lookup_request(broker.coordinator_key, "fixture-a", "same-request", "post", params)
                self.assertEqual(result["value"], original)
                with self.assertRaises(PermissionError):
                    broker.lookup_request(token, "fixture-a", "same-request", "post", params)
                with self.assertRaises(ValueError):
                    broker.lookup_request(broker.coordinator_key, "fixture-a", "same-request", "post", {**params, "body": "changed"})
            finally:
                broker.close()
            reopened = BrokerRuntime(Path(directory) / "store", mode="protocol")
            try:
                self.assertEqual(reopened.lookup_request(reopened.coordinator_key, "fixture-a", "same-request", "post", params)["value"], original)
            finally:
                reopened.close()


if __name__ == "__main__":
    unittest.main()
