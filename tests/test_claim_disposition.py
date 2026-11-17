import contextlib
import io
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from scripts.claim_disposition import classify, main, parse_rows


REGISTER = "\n".join([
    "| Claim or proposal | Type | Evidence/support and restriction | Current disposition |",
    "| --- | --- | --- | --- |",
    "| Earlier employer-led summer recruiting predates the scenario | Observed survey condition | R01 public release, reporting/cohort changes; not a large-firm census or AI causal estimate | Human verification pending |",
    "| Summer-2027 recruiting occurs in 2026; 2027 starts and 2027 recruiting are distinct | Observed timing/design | R13 questionnaire overview, not outcome results; do not assign every role the same lag | Human verification pending |",
    "| Recent lateral and associate-demand growth complicates universal contraction | Observed condition plus inference | R02/R04 samples, size differences and vendor interest; no 2027 extrapolation | Human verification pending |",
    "| Earlier large-firm graduate hires declined | Observed cohort condition | R03 class-size/sector and timing confounders; no AI attribution | Human verification pending |",
    "| Continuing investment means a quantified 2027 productivity or hiring change | Unsupported extrapolation | H1 supplies no numerical rate; adoption, productivity and labor demand differ | Do not assert; human review pending |",
    "| AI-aware work samples, clear tool expectations and mentored onboarding | Conditional pathway and recommendation | R08/R12 support supervision/training plausibility, not selection prevalence or efficacy | Human recommendation disposition pending |",
    "| Independent reasoning and accessible alternative assessments | Designed safeguard | Humanists and other card commitments; sector adoption and selection validity unmeasured | Human recommendation disposition pending |",
    "| Paid mentoring and worker input into redesign | Normative recommendation | Displaced card commitments; not an observed 2027 norm | Human recommendation disposition pending |",
    "| Task substitution reduces junior openings | Conditional causal hypothesis | Need linked dated rollout/task/demand/offer/start records; unavailable | Unresolved; human review pending |",
    "| Review work or more matters preserves entry hiring | Competing conditional hypothesis | Oversight duty is not proof of added jobs; net costs/work expansion unmeasured | Unresolved; human review pending |",
    "| Technical/security/environmental specialists increase | Speculative role pathway | No linked requisition/budget panel; existing staff may absorb duties | Do not forecast a surge; human review pending |",
    "| Recruiting AI has uniform nationwide legal requirements | Unsupported legal generalization | R11 covers particular NYC uses; complete rules/applicability not reviewed | Do not assert; human legal verification pending |",
    "| A training experiment proves large-firm staffing effects | Unsupported external-validity leap | R09 abstract only, student issue-spotting task | Do not assert; human review pending |",
    "| Historic hallucination rates describe current products | Unsupported temporal extrapolation | R10 abstract only, historical tools | Do not assert; human review pending |",
    "| Four-vote Humanists candidate won, or vote shares are forecast probabilities | Invalid procedural/scientific inference | Five of nine required; one model, correlated packets, no calibration | Rejected as a reporting interpretation; not a human manuscript disposition |",
    "| Candidate consolidation could resolve the deadlock | Workflow proposal | Near-equivalent candidate IDs fragmented preferences; no merged candidate or new vote tested | Michael's future decision; no silent protocol change |",
])


class ClaimDispositionTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)

    def write_register(self, text):
        path = Path(self.temp.name) / "register.md"
        path.write_text(text, encoding="utf-8")
        return path

    def run_main(self, path):
        stdout = io.StringIO()
        with contextlib.redirect_stdout(stdout):
            main()
        return stdout.getvalue()

    def test_verified_disposition_counts_as_human_verified(self):
        self.assertEqual(classify("Verified by Michael; checked R01 p.2; retained"),
                         "human-verified")
        self.assertEqual(classify("Retained against R04; reasons recorded"),
                         "human-verified")

    def test_negated_and_pending_never_count_as_verified(self):
        for disposition in ("Unverified; awaiting Michael",
                            "Not verified; locators unchecked",
                            "Human verification pending"):
            self.assertNotEqual(classify(disposition), "human-verified")
        self.assertEqual(classify("Unverified; awaiting Michael"), "unparsed")
        self.assertEqual(classify("Not verified; locators unchecked"), "unparsed")
        self.assertEqual(classify("Human verification pending"),
                         "pending human verification")

    def test_first_match_wins_across_buckets(self):
        self.assertEqual(classify("Rejected; do not assert"), "rejected")
        self.assertEqual(classify("Michael's future decision; no silent change"),
                         "deferred (future decision)")
        self.assertEqual(classify("Rejected; pending"), "rejected")

    def test_chamber01_register_buckets_14_pending_1_rejected_1_deferred(self):
        path = Path(__file__).resolve().parent.parent / "process" / "chamber01" / "claim-dispositions.md"
        rows = parse_rows(path.read_text(encoding="utf-8"))
        self.assertEqual(len(rows), 16)
        buckets = {}
        for _, _, disposition in rows:
            bucket = classify(disposition)
            buckets[bucket] = buckets.get(bucket, 0) + 1
        self.assertEqual(buckets.get("pending human verification"), 14)
        self.assertEqual(buckets.get("rejected"), 1)
        self.assertEqual(buckets.get("deferred (future decision)"), 1)
        self.assertNotIn("human-verified", buckets)

    def test_separator_and_header_rows_are_skipped(self):
        rows = parse_rows(REGISTER)
        self.assertEqual(len(rows), 16)
        for claim, _, disposition in rows:
            self.assertNotEqual(claim.lower(), "claim or proposal")
            self.assertFalse(set(claim) <= {"-", ":", " "})

    def test_evidence_cell_is_parsed(self):
        rows = parse_rows(REGISTER)
        by_claim = {claim: evidence for claim, evidence, _ in rows}
        self.assertEqual(
            by_claim["Earlier employer-led summer recruiting predates the scenario"],
            "Observed survey condition | R01 public release, reporting/cohort "
            "changes; not a large-firm census or AI causal estimate",
        )

    def test_pending_output_lists_evidence_text(self):
        path = self.write_register(REGISTER)
        with patch("sys.argv", ["claim_disposition", str(path)]):
            output = self.run_main(path)
        self.assertIn("Pending human verification (14):", output)
        self.assertIn("evidence: Observed survey condition | R01 public release",
                      output)
        self.assertIn("Summary: 0 of 16 entries human-verified; 15 awaiting Michael.",
                      output)

    def test_verified_row_prints_in_summary(self):
        register = "\n".join([
            "| Claim or proposal | Type | Evidence/support and restriction | Current disposition |",
            "| --- | --- | --- | --- |",
            "| A retained claim | Observed condition | R01 p.2, checked against primary text | Verified by Michael; checked R01 p.2; retained |",
        ])
        path = self.write_register(register)
        with patch("sys.argv", ["claim_disposition", str(path)]):
            output = self.run_main(path)
        self.assertIn("human-verified: 1", output)
        self.assertIn("Summary: 1 of 1 entries human-verified; 0 awaiting Michael.",
                      output)


if __name__ == "__main__":
    unittest.main()
