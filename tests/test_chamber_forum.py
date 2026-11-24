import json
import tempfile
import unittest
from pathlib import Path

from scripts.chamber_forum import Forum


class ChamberTests(unittest.TestCase):
    def setUp(self):
        self.f = Forum(["a", "b", "c"], {"a-clerk": "a", "b-clerk": "b", "c-clerk": "c"},
                       "Hypothetical test question", mode="protocol", rounds=2)
        self.admin, self.keys = self.f.coordinator, self.f.credentials

    def hearing(self, complete=True):
        for j in self.f.roster:
            self.f.post(self.keys[j], j, "initial", "initial " + j)
            self.f.post(self.keys[j + "-clerk"], j, "clerk-note", "note " + j)
        self.f.advance(self.admin)
        for j in self.f.roster:
            self.f.post(self.keys[j], j, "memorandum", "memorandum " + j)
        self.f.advance(self.admin)
        self.f.candidate(self.keys["a"], "yes", "Exact answer yes")
        self.f.candidate(self.keys["b"], "no", "Exact answer no")
        for index in range(2):
            for j in self.f.roster:
                self.f.post(self.keys[j], "MAIN_Chamber", "argument", "argument " + j)
            if not complete and index == 0:
                return
            self.f.advance(self.admin)

    def test_secure_mode_fails_closed(self):
        with self.assertRaises(RuntimeError):
            Forum(["a"], {"clerk": "a"}, "Question")

    def test_identity_channels_blindness_and_barriers(self):
        with self.assertRaises(PermissionError):
            self.f.read("forged")
        with self.assertRaises(PermissionError):
            self.f.advance(self.keys["a"])
        with self.assertRaises(PermissionError):
            self.f.post(self.keys["a"], "b", "initial", "leak")
        with self.assertRaises(PermissionError):
            self.f.post(self.keys["a-clerk"], "MAIN_Chamber", "argument", "leak")
        self.f.post(self.keys["a-clerk"], "a", "clerk-note", "secret clerk note")
        self.f.post(self.keys["a"], "a", "initial", "secret initial")
        self.assertEqual([e["kind"] for e in self.f.read(self.keys["b"])], ["question"])
        self.assertNotIn("clerk-note", [e["kind"] for e in self.f.read(self.keys["a"])])
        self.assertNotIn("initial", [e["kind"] for e in self.f.read(self.keys["a-clerk"])])
        with self.assertRaises(ValueError):
            self.f.advance(self.admin)
        with self.assertRaises(PermissionError):
            self.f.post(self.keys["a"], "a", "initial", "overwrite")
        received = self.f.read(self.keys["a"])
        received[0]["body"] = "mutated"
        self.assertEqual(self.f.events[0]["body"], "Hypothetical test question")

    def test_same_round_arguments_sealed_and_previous_round_released(self):
        self.hearing(complete=False)
        self.assertEqual(sum(e["kind"] == "argument" for e in self.f.read(self.keys["b"])), 1)
        self.f.advance(self.admin)
        self.assertEqual(sum(e["kind"] == "argument" for e in self.f.read(self.keys["b"])), 3)
        self.f.post(self.keys["a"], "MAIN_Chamber", "argument", "new argument")
        self.assertEqual(sum(e["kind"] == "argument" for e in self.f.read(self.keys["b"])), 3)

    def test_ballots_sealed_majority_author_and_briefs(self):
        self.hearing()
        self.f.vote(self.keys["a"], "yes", "reason a", "b")
        self.assertFalse(any(e["kind"] == "ballot" for e in self.f.read(self.keys["b"])))
        with self.assertRaises(ValueError):
            self.f.tally(self.admin)
        self.f.vote(self.keys["b"], "yes", "different reasoning", "b")
        self.f.vote(self.keys["c"], "no", "reason c", "c")
        with self.assertRaises(PermissionError):
            self.f.vote(self.keys["a"], "no", "changed", "c")
        result = self.f.tally(self.admin)
        self.assertEqual((result["answer"], result["author"], result["denominator"]), ("yes", "b", 3))
        with self.assertRaises(ValueError):
            self.f.brief(self.keys["a"], "concurrence", "too soon")
        self.f.brief(self.keys["b"], "winning", "WINNING brief")
        with self.assertRaises(ValueError):
            self.f.brief(self.keys["a"], "separate", "Legacy policy still rejects this new kind")
        with self.assertRaises(ValueError):
            self.f.brief(self.keys["a"], "join", "I join")
        self.f.brief(self.keys["a"], "concurrence", "own distinct reasoning")
        self.f.brief(self.keys["c"], "dissent", "own alternative reasoning")
        self.assertEqual(self.f.phase, "closed")
        with tempfile.TemporaryDirectory() as root:
            target = Path(root) / "case"
            digest = self.f.export(self.admin, target)
            data = (target / "events.json").read_text(encoding="utf-8")
            self.assertEqual(json.loads(data)["events"], self.f.events)
            self.assertEqual(len(digest), 64)
            self.assertNotIn(self.admin, data)
            for key in self.keys.values():
                self.assertNotIn(key, data)
            with self.assertRaises(FileExistsError):
                self.f.export(self.admin, target)

    def test_abstention_does_not_reduce_denominator_deadlock(self):
        self.hearing()
        with self.assertRaises(ValueError):
            self.f.vote(self.keys["c"], None, "avoid vote")
        self.f.approve_abstention(self.admin, "c", "Synthetic Michael decision: indispensable evidence absent")
        self.f.vote(self.keys["c"], None, "No offered conditional answer addresses missing fact")
        self.f.vote(self.keys["a"], "yes", "reason", "a")
        self.f.vote(self.keys["b"], "no", "reason", "b")
        result = self.f.tally(self.admin)
        self.assertIsNone(result["answer"])
        self.assertEqual(result["denominator"], 3)
        self.assertEqual(self.f.phase, "deadlocked")
        with self.assertRaises(PermissionError):
            self.f.brief(self.keys["a"], "winning", "invented winner")

    def test_shared_supplement_requires_equal_response_opportunity(self):
        with self.assertRaises(PermissionError):
            self.f.supplement(self.admin, "s1", "premature")
        for j in self.f.roster:
            self.f.post(self.keys[j], j, "initial", "initial")
            self.f.post(self.keys[j + "-clerk"], j, "clerk-note", "note")
        self.f.advance(self.admin)
        for j in self.f.roster:
            self.f.post(self.keys[j], j, "memorandum", "memorandum")
        self.f.advance(self.admin)
        with self.assertRaises(PermissionError):
            self.f.supplement(self.keys["a"], "s1", "worker cannot admit evidence")
        self.f.supplement(self.admin, "s1", "SYNTHETIC shared source and read scope")
        copies = [[e for e in self.f.read(self.keys[j]) if e["kind"] == "evidence-supplement"]
                  for j in self.f.roster]
        self.assertEqual(copies[0], copies[1])
        self.assertEqual(copies[1], copies[2])
        self.f.post(self.keys["a"], "MAIN_Chamber", "argument", "response started")
        with self.assertRaises(PermissionError):
            self.f.supplement(self.admin, "s2", "mid-round change")
        for j in ("b", "c"):
            self.f.post(self.keys[j], "MAIN_Chamber", "argument", "response")
        self.f.advance(self.admin)
        with self.assertRaises(PermissionError):
            self.f.supplement(self.admin, "s1", "replace earlier evidence")
        self.f.supplement(self.admin, "s2", "next common evidence version")


if __name__ == "__main__":
    unittest.main()
