import json
from pathlib import Path
import tempfile
import unittest

from scripts.support_agents import SupportStore


SOURCE = {"id": "study", "locator": "p. 7", "text": "Figures exclude small firms."}
REF = {"id": "study", "locator": "p. 7"}
ORIGINAL = "The sample excludes small firms. The hiring outlook is unclear."


def edition(before=ORIGINAL, after=None):
    after = after or before
    return {
        "text": after, "citations": [REF], "concerns": ["Coverage limited to large firms."],
        "ledger": [{"before": before, "after": after, "reason": "Clarified wording"}] if before != after else [],
    }


def completion(result):
    return lambda task, prompt: json.dumps(result)


def question(number, **changes):
    return dict(id=str(number), question=f"What about {number}?", rationale="Could change the result.",
                sources=[], gaps=["Missing comparison"]) | changes


class SupportStoreTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.store = SupportStore(self.root)

    def add_brief(self, author, *, winning=False, context=""):
        return self.store.add_brief(author, ORIGINAL, [SOURCE], winning=winning,
                                    protected=("excludes small firms.",),
                                    required_citations=(REF,), author_context=context)

    def test_full_review_and_revision_invalidates_prior_approval(self):
        self.add_brief("author-a", winning=True, context="A adopted author context")
        first = self.store.edit("author-a", completion(edition()))
        with self.assertRaises(ValueError):
            self.store.approve("author-a", first)
        self.store.review("author-a", first, completion({"decision": "accept", "reason": "Faithful"}))
        self.store.approve("author-a", first)
        self.assertTrue(self.store.publication_ready()["ready"])
        self.store.request_revision("author-a", first, reason="Use plainer wording")
        self.assertFalse(self.store.publication_ready()["ready"])
        revised_text = ORIGINAL.replace("outlook is unclear", "outlook remains uncertain")
        second = self.store.revise("author-a", first, completion(edition(after=revised_text)))
        self.assertNotEqual(first, second)
        with self.assertRaisesRegex(ValueError, "Stale"):
            self.store.approve("author-a", first, reason="Old edition")
        self.store.review("author-a", second, completion({"decision": "revise", "reason": "Still awkward"}))
        with self.assertRaises(ValueError):
            self.store.request_revision("author-a", second, reason="Try again")
        with self.assertRaises(ValueError):
            self.store.revise("author-a", second, self.fail)
        with self.assertRaises(ValueError):
            self.store.approve("author-a", second)
        self.store.approve("author-a", second, reason="Wording retains the limitation")
        readiness = SupportStore(self.root).publication_ready()
        self.assertEqual(readiness, {"ready": True, "lead": "author-a", "reasons": [],
                                     "edition_hashes": {"author-a": second}})

    def test_each_author_prompt_is_fresh_and_own_brief_only(self):
        self.add_brief("author-a", context="private A material")
        self.add_brief("author-b", context="private B material")
        def edit(task, prompt):
            self.assertNotIn("private A material", prompt)
            self.assertNotIn("private B material", prompt)
            return json.dumps(edition())

        first = self.store.edit("author-a", edit)
        second = self.store.edit("author-b", edit)
        self.assertNotEqual(first, second)
        with self.assertRaises(ValueError):
            self.store.review("author-b", first, self.fail)

        def review(task, prompt):
            self.assertEqual(task.subject, "author-b")
            self.assertIn("private B material", prompt)
            self.assertNotIn("private A material", prompt)
            return '{"decision":"accept","reason":"faithful"}'

        self.store.review("author-b", second, review)
        self.store.approve("author-b", second)
        self.store.approve("author-a", first, reason="Direct human review")
        self.assertIsNone(self.store.publication_ready()["lead"])
        with self.assertRaises(ValueError):
            self.store.add_brief("author-b", "Another original", [SOURCE])
        self.store.reject("author-a", first, reason="Withhold this view")
        self.assertFalse(self.store.publication_ready()["ready"])

    def test_protected_negation_and_required_exact_citations(self):
        self.add_brief("author-a")
        changed = ORIGINAL.replace("excludes", "includes")
        with self.assertRaisesRegex(ValueError, "protected passage"):
            self.store.edit("author-a", completion(edition(after=changed)))
        self.add_brief("author-b")
        with self.assertRaisesRegex(ValueError, "required citation"):
            self.store.edit("author-b", completion(dict(edition(), citations=[])))
        self.assertEqual({row["status"] for row in self.store.snapshot()["attempts"].values()}, {"rejected"})

    def test_source_tampering_is_detected_on_reopen(self):
        self.add_brief("author-a")
        state = self.store.snapshot()
        state["briefs"]["author-a"]["source"]["original"] = "Other text"
        self.store.path.write_text(json.dumps(state), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "changed original"):
            SupportStore(self.root).snapshot()

    def test_unlogged_substantive_edit_is_rejected_and_retained(self):
        self.add_brief("author-a")
        result = edition(after=ORIGINAL.replace("sample", "study").replace(
            "The hiring outlook is unclear.", "Hiring will double by 2027."))
        result["ledger"] = [{"before": "sample", "after": "study", "reason": "Wording"}]
        with self.assertRaisesRegex(ValueError, "complete edited text"):
            self.store.edit("author-a", completion(result))
        state = SupportStore(self.root).snapshot()
        self.assertEqual(state["briefs"]["author-a"]["editions"], [])
        attempt, = state["attempts"].values()
        self.assertEqual(attempt["status"], "rejected")
        self.assertEqual(json.loads(attempt["output"]), result)

    def test_ledger_reconstructs_ordered_edits_and_anchored_insertions(self):
        self.add_brief("author-a")
        updated = ORIGINAL.replace("sample", "study example").replace("unclear", "uncertain")
        result = edition(after=updated)
        result["ledger"] = [
            {"before": "sample", "after": "study sample", "reason": "Clarify scope"},
            {"before": "study sample", "after": "study example", "reason": "Revise inserted wording"},
            {"before": "unclear", "after": "uncertain", "reason": "Wording"},
        ]
        digest = self.store.edit("author-a", completion(result))
        entry, = self.store.snapshot()["briefs"]["author-a"]["editions"]
        self.assertEqual(entry["sha256"], digest)
        self.assertEqual(entry["content"]["edition"]["text"], updated)

    def test_ambiguous_and_unanchored_ledger_spans_fail(self):
        for index, (original, updated, before, after) in enumerate((
            ("same same", "new same", "same", "new"),
            ("aaaa", "ba", "aaa", "b"),
            ("Original", "New Original", "", "New "),
        )):
            author = str(index)
            self.store.add_brief(author, original, [SOURCE])
            result = edition(before=original, after=updated)
            result["ledger"] = [{"before": before, "after": after, "reason": "Edit"}]
            with self.subTest(original=original), self.assertRaisesRegex(ValueError, "unambiguous"):
                self.store.edit(author, completion(result))

    def test_ledger_deletion_is_applied_exactly(self):
        self.add_brief("author-a")
        result = edition(after=ORIGINAL.replace("sample ", ""))
        result["ledger"] = [{"before": "sample ", "after": "", "reason": "Remove repetition"}]
        self.store.edit("author-a", completion(result))

    def test_failed_attempt_is_preserved_and_never_sent_twice(self):
        self.add_brief("author-a")

        def interrupted(task, prompt):
            raise TimeoutError("unknown outcome")

        with self.assertRaises(TimeoutError):
            self.store.edit("author-a", interrupted)
        reopened = SupportStore(self.root)
        with self.assertRaisesRegex(ValueError, "already attempted"):
            reopened.edit("author-a", self.fail)
        attempt, = reopened.snapshot()["attempts"].values()
        self.assertIn(ORIGINAL, attempt["prompt"])
        self.assertEqual(attempt["status"], "unknown")

    def test_questions_have_phase_limits_and_human_dispositions(self):
        with self.assertRaisesRegex(ValueError, "human-frozen"):
            self.store.questions("round-1", "Round one", [SOURCE], self.fail)
        before = self.store.questions("before", "Context", [SOURCE], completion({"questions": [question(0)]}))
        self.store.dispose_question("before", before[0]["id"], "retain", "The gap is relevant")
        self.store.freeze_query("What is the likely hiring impact?")
        with self.assertRaises(ValueError):
            self.store.freeze_query("Different question")
        with self.assertRaisesRegex(ValueError, "Earlier"):
            self.store.questions("round-2", "Round 2", [SOURCE], self.fail)
        for phase in ("round-1", "round-2"):
            output = self.store.questions(phase, phase, [SOURCE], completion({
                "questions": [question(1), question(2), question(3, sources=[REF], gaps=[])]
            }))
            self.assertEqual(len(output), 3)
        self.assertEqual(self.store.questions("after", "Close", [], completion({"questions": []})), [])
        state = self.store.snapshot()
        self.assertEqual(state["query"]["actor"], "Michael")
        self.assertEqual(state["questions"]["before"]["dispositions"]["0"][0]["disposition"], "retain")

    def test_excess_questions_and_unbacked_source_refs_fail(self):
        self.store.freeze_query("Question?")
        with self.assertRaisesRegex(ValueError, "phase limits"):
            self.store.questions("round-1", "Round one", [SOURCE], completion({
                "questions": [question(1), question(2), question(3), question(4)],
            }))
        second = SupportStore(self.root / "other")
        with self.assertRaisesRegex(ValueError, "source reference"):
            second.questions("before", "Context", [SOURCE], completion({"questions": [
                question(0, sources=[{"id": "study", "locator": "p. 11"}]),
            ]}))
        third = SupportStore(self.root / "third")
        with self.assertRaisesRegex(ValueError, "stated gap"):
            third.questions("before", "Context", [SOURCE], completion({"questions": [question(0, gaps=[])]}))

    def test_archived_final_agenda_preserves_missing_phase_history(self):
        self.store.freeze_query("Historical question")
        with self.assertRaisesRegex(ValueError, "Earlier"):
            self.store.questions("after", "Completed report", [SOURCE], self.fail)
        completed_run = {"run_id": "archived", "result_sha256": "0" * 64}
        self.store.questions(
            "after", "Completed report", [SOURCE], completion({"questions": [question(1)]}),
            completed_run=completed_run,
        )
        self.assertEqual(set(self.store.snapshot()["questions"]), {"after"})
