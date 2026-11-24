"""Injected coordinator acceptance; these tests perform no live inference."""
import copy
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from scripts.agent_contract import fingerprint
from scripts.agent_supervisor import Supervisor
from scripts.chamber_live import LIVE_POLICY, LiveChamber, live_output_failure, run_live


QUESTION = "How should the supplied research note affect the proposed pilot?"
SOURCES = [{"id": "S1", "title": "Owner supplied note", "text": "Retain the quoted note exactly: café — 17.",
            "locator": "owner-note:paragraph-1", "read_scope": "One supplied paragraph; not independently verified"}]


def route():
    return {"route_id": "test-live-codex", "adapter": "codex", "model": "gpt-6-sol",
            "auth_class": "chatgpt", "status": "candidate",
            "limits": {"input_bytes": 262144, "output_bytes": 65536, "output_tokens": 8192,
                       "context_tokens": 131072, "timeout_seconds": 120, "max_cost_microusd": 0}}


class InjectedProvider:
    def __init__(self, selected, calls, deadlock=False, near_limits=False, brief_failures=None):
        self.route, self.calls, self.deadlock = selected, calls, deadlock
        self.near_limits, self.brief_failures = near_limits, brief_failures

    def complete(self, prompt):
        self.calls.append(prompt)
        output_contract = json.loads(prompt.split("\n\nOUTPUT CONTRACT\n")[1])
        output = {"body": "Injected test output referring to S1; no real inference or verification."}
        assignment = prompt.split("\n\nSTAGE ASSIGNMENT\n")[1].split("\n\nAUTHORIZED PACKET ")[0]
        if "brief" in assignment:
            paragraph = 'The supplied S1 supports only the scoped test statement, not an external finding. ' * 4
            output["body"] = '\n\n'.join(section + ':\n' + paragraph for section in LIVE_POLICY["brief_sections"])
            if self.near_limits:
                sentence = ' Quoted "S1" stays bounded.'
                output["body"] += sentence * ((5900 - len(output["body"])) // len(sentence))
            if self.brief_failures is not None and not self.brief_failures:
                self.brief_failures.append(True)
                output["body"] = 'Missing required headings. ' * 60
        elif self.near_limits and "answer" not in output_contract["exact_keys"]:
            if "candidate" in assignment:
                output["body"] = 'Quoted "S1" stays bounded. ' * 36
            else:
                output["body"] = '\n\n'.join(section + ':\n' + ('Quoted "S1" stays bounded. ' * 14)
                                              for section in LIVE_POLICY['brief_sections'])
        elif 'candidate' not in assignment and 'answer' not in output_contract['exact_keys']:
            output['body'] = '\n\n'.join(section + ': Injected complete response based on S1; no real inference.'
                                          for section in LIVE_POLICY['brief_sections'])
        if "answer" in output_contract["exact_keys"]:
            view = json.loads(prompt.split("\n\nAUTHORIZED BROKER HANDOFF\n")[1].split("\n\nOUTPUT CONTRACT\n")[0])
            roster = ["justice-" + slug for slug in ("builders", "displaced", "disruptors", "environmental-critics",
                "geopolitical-hawks", "humanists", "power-critics", "safety-community", "truth-defenders")]
            index = roster.index(view["actor"])
            chosen = roster[(index + 1) % 9] if self.deadlock else roster[0 if 0 < index < 6 else 1]
            if any(event['kind'] == 'runoff' for event in view['events']):
                from scripts.chamber_live_provider import output_schema
                eligible = output_schema(prompt)['properties']['answer']['enum']
                chosen = 'justice-' + eligible[0].removeprefix('candidate-')
            output = {"answer": "candidate-" + chosen.removeprefix("justice-"), "nomination": chosen,
                      "rationale": "Injected rationale tied to S1, not a substantive research finding."}
        from scripts.chamber_live_provider import output_schema
        return json.dumps(output), {"route_id": self.route["route_id"], "route_sha256": fingerprint(self.route),
            "model": self.route["model"], "provider": "openai", "auth_class": "chatgpt", "termination": "stop",
            'output_schema_sha256': fingerprint(output_schema(prompt)),
            "usage": {"input_tokens": 100, "output_tokens": 30, "cost_microusd": 0}}


class LiveCoordinatorTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.path = Path(self.temp.name) / "run"
        self.calls, self.admissions = [], []

    def admission(self, selected, manifest):
        self.admissions.append((copy.deepcopy(selected), manifest["packet_sha256"]))

    def options(self, **kwargs):
        return {"provider_factory": lambda selected: InjectedProvider(selected, self.calls),
                "route_admission": self.admission, "non_secure": True, **kwargs}

    def new(self, **kwargs):
        return LiveChamber(self.path, QUESTION, SOURCES, route=route(), **self.options(**kwargs))

    def test_exact_real_packet_complete_recovery_and_no_fixture_answers(self):
        substantial_sources = copy.deepcopy(SOURCES)
        substantial_sources[0]["text"] += '\n' + 'Owner supplied source passage; interpretation remains pending. ' * 300
        options = self.options(provider_factory=lambda selected: InjectedProvider(selected, self.calls, near_limits=True))
        result = run_live(self.path, QUESTION, substantial_sources, route=route(), **options)
        self.assertEqual((result["phase"], result["agents"], result["stages"]), ("closed", 9, 90))
        self.assertEqual(result["tally"]["denominator"], 9)
        self.assertEqual(result["reservations"]["generations"], 90)
        self.assertEqual(len(self.calls), 90)
        self.assertGreater(max(len(prompt.encode('utf-8')) for prompt in self.calls), 100000)
        self.assertLessEqual(max(len(prompt.encode('utf-8')) for prompt in self.calls), route()['limits']['input_bytes'])
        for prompt in self.calls:
            self.assertIn(SOURCES[0]["text"], prompt)
            self.assertIn("Michael adopted these nine composite personas", prompt)
            self.assertIn("for roster adoption status only", prompt)
            self.assertIn("not statements by real speakers", prompt)
            self.assertNotIn("synthetic_expected_response", prompt)
            self.assertNotIn("S2 invented", prompt)
        export = json.loads((self.path / "export.json").read_text(encoding="utf-8"))
        self.assertEqual(len([e for e in export["events"] if e["kind"] == "brief"]), 9)
        self.assertFalse(any(e["kind"] in {"supplement", "abstention-approval"} for e in export["events"]))
        ballots = self.path / "bundles" / "justice.ballot.truth-defenders" / "dispatch.json"
        self.assertFalse(any(e["kind"] == "ballot" for e in json.loads(ballots.read_text(encoding="utf-8"))["broker_view"]["events"]))
        status = json.loads((self.path / "status.json").read_text(encoding="utf-8"))
        self.assertEqual((status["state"], status["completed_stages"]), ("complete", 90))
        self.assertNotIn(SOURCES[0]["text"], json.dumps(status))
        self.assertNotIn("tally", status)
        self.assertEqual(run_live(self.path, resume=True, **options), result)
        self.assertEqual(len(self.calls), 90)

    def test_nine_way_split_runs_one_sealed_runoff_and_preserves_both_ballots(self):
        options = self.options(provider_factory=lambda selected: InjectedProvider(selected, self.calls, deadlock=True))
        result = run_live(self.path, QUESTION, SOURCES, route=route(), **options)
        self.assertEqual((result["phase"], result["stages"]), ("closed", 99))
        self.assertEqual(result['tally']['ballot_round'], 2)
        self.assertEqual(result['tally']['answer'], 'candidate-builders')
        events = json.loads((self.path / 'export.json').read_text(encoding='utf-8'))['events']
        tallies = [event['body'] for event in events if event['kind'] == 'tally']
        self.assertEqual(len(tallies), 2)
        self.assertEqual(sorted(tallies[0]['counts'].values()), [1] * 9)
        self.assertIsNone(tallies[0]['answer'])
        self.assertEqual(len([e for e in events if e['kind'] == 'ballot']), 18)
        self.assertEqual(len([e for e in events if e['kind'] == 'brief']), 9)
        briefs = {e['actor']: e['body'] for e in events if e['kind'] == 'brief'}
        self.assertEqual(briefs['justice-builders']['kind'], 'separate')
        self.assertEqual(sorted(b['kind'] for b in briefs.values()), ['separate'] * 8 + ['winning'])
        brief_prompt = (self.path / 'bundles/justice.separate-brief.builders/prompt.txt').read_text(encoding='utf-8')
        self.assertIn('independently of your constrained ballot', brief_prompt)
        self.assertIn('explain any difference caused by the no-self rule', brief_prompt)
        for event in events:
            if event['kind'] == 'ballot':
                self.assertNotEqual(event['body']['answer'], 'candidate-' + event['actor'].removeprefix('justice-'))
        bundle = self.path / 'bundles/justice.ballot.truth-defenders.runoff/dispatch.json'
        view = json.loads(bundle.read_text(encoding='utf-8'))['broker_view']
        self.assertFalse(any(e['kind'] == 'ballot' and e['round'] == view['round'] for e in view['events']))
        self.assertEqual(run_live(self.path, resume=True, **options), result)
        self.assertEqual(len(self.calls), 99)

    def test_unknown_dispatch_remains_blocked_after_restart_without_new_calls(self):
        def failing(selected):
            self.calls.append("factory")
            raise TimeoutError("private upstream detail")
        run = self.new(provider_factory=failing)
        try:
            with self.assertRaises(TimeoutError):
                run.run()
        finally:
            run.close()
        self.assertFalse((self.path / "export.json").exists())
        status_text = (self.path / "status.json").read_text(encoding="utf-8")
        self.assertNotIn("private upstream detail", status_text)
        self.assertEqual(json.loads(status_text)["attempts"][0]["state"], "unknown")
        with self.assertRaisesRegex(RuntimeError, "unknown"):
            run_live(self.path, resume=True, **self.options())
        self.assertEqual(self.calls, ["factory"])

    def test_typed_gateway_failure_survives_restart_without_private_text_or_retry(self):
        from scripts.chamber_gateway import GatewayError
        def failing(selected):
            self.calls.append('factory')
            raise GatewayError('SECRET account/provider details', code='usageLimitExceeded')
        run = self.new(provider_factory=failing)
        try:
            with self.assertRaises(GatewayError):
                run.run()
        finally:
            run.close()
        status_text = (self.path / 'status.json').read_text(encoding='utf-8')
        journal = (self.path / 'supervisor/attempts.jsonl').read_text(encoding='utf-8')
        self.assertNotIn('SECRET', status_text + journal)
        status = json.loads(status_text)
        self.assertEqual(status['gateway_failure']['code'], 'usageLimitExceeded')
        self.assertEqual(status['attempts'][0]['gateway_failure']['code'], 'usageLimitExceeded')
        self.assertIn('Never replay an unknown call', status['gateway_failure']['action'])
        with self.assertRaisesRegex(RuntimeError, 'unknown'):
            run_live(self.path, resume=True, **self.options())
        resumed = json.loads((self.path / 'status.json').read_text(encoding='utf-8'))
        self.assertEqual(resumed['attempts'][0]['gateway_failure']['code'], 'usageLimitExceeded')
        self.assertEqual(self.calls, ['factory'])

    def test_partial_runoff_recovers_without_repeating_accepted_votes(self):
        options = self.options(provider_factory=lambda selected: InjectedProvider(selected, self.calls, deadlock=True))
        run = LiveChamber(self.path, QUESTION, SOURCES, route=route(), **options)
        stage = run.stage
        def interrupted(entry, phase, **kwargs):
            if kwargs.get('runoff') and entry == run.entries[3]:
                raise RuntimeError('Stop before fourth runoff reservation')
            return stage(entry, phase, **kwargs)
        try:
            with patch.object(run, 'stage', side_effect=interrupted):
                with self.assertRaisesRegex(RuntimeError, 'fourth runoff'):
                    run.run()
            self.assertEqual(len(self.calls), 84)
        finally:
            run.close()
        result = run_live(self.path, resume=True, **options)
        self.assertEqual((result['phase'], result['stages'], len(self.calls)), ('closed', 99, 99))

    def test_self_vote_cannot_bypass_broker_by_ignoring_native_schema(self):
        class SelfVoter(InjectedProvider):
            def complete(self, prompt):
                text, receipt = super().complete(prompt)
                value = json.loads(text)
                if 'answer' in value:
                    value['answer'] = 'candidate-builders'
                return json.dumps(value), receipt
        run = self.new(provider_factory=lambda selected: SelfVoter(selected, self.calls))
        try:
            with self.assertRaisesRegex(RuntimeError, 'blocked at failed'):
                run.run()
            self.assertEqual(len(self.calls), 73)
            self.assertEqual(run.broker.forum.ballots, {})
            row = run.supervisor._records['stage-073-1']
            self.assertEqual(row['failure'], 'broker-rejected')
            self.assertEqual(json.loads(row['completion'])['answer'], 'candidate-builders')
        finally:
            run.close()

    def test_prepared_interruption_resumes_one_reserved_attempt(self):
        run = self.new()
        try:
            with patch.object(run.supervisor, "_dispatch_prepared", side_effect=RuntimeError("interrupt")):
                with self.assertRaises(RuntimeError):
                    run.stage(run.entries[0], "initial")
        finally:
            run.close()
        reopened = LiveChamber(self.path, resume=True, **self.options())
        try:
            row = reopened.stage(reopened.entries[0], "initial")
            self.assertEqual(row["state"], "broker-applied")
            self.assertEqual(len(reopened.supervisor._records), 1)
            self.assertEqual(len(self.calls), 1)
        finally:
            reopened.close()

    def test_live_admission_explicit_and_offline_supervisor_unchanged(self):
        with self.assertRaisesRegex(ValueError, "NON-SECURE"):
            self.new(non_secure=False)
        self.assertFalse(self.path.exists())
        def reject(*args):
            raise ValueError("Evidence rejected")
        with self.assertRaisesRegex(ValueError, "Evidence rejected"):
            self.new(route_admission=reject)
        self.assertFalse(self.path.exists())
        run = self.new()
        try:
            run.stage(run.entries[0], "initial")
            dispatch = next(iter(run.supervisor._records.values()))["dispatch"]
            with self.assertRaisesRegex(ValueError, "fake test-double"):
                Supervisor.validate_dispatch(dispatch)
            changed = copy.deepcopy(dispatch)
            changed["route"]["model"] = "other"
            with self.assertRaises(ValueError):
                run.supervisor.validate_dispatch(changed)
        finally:
            run.close()

    def test_recovery_rejects_changed_packet_or_implementation(self):
        run = self.new()
        run.close()
        with self.assertRaisesRegex(ValueError, "frozen question"):
            LiveChamber(self.path, "changed", resume=True, **self.options())
        path = self.path / "live-run.json"
        manifest = json.loads(path.read_text(encoding="utf-8"))
        manifest["packet"]["sources"][0]["text"] = "tampered"
        path.write_text(json.dumps(manifest), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "Frozen run"):
            LiveChamber(self.path, resume=True, **self.options())
        self.assertEqual(self.calls, [])

    def test_source_provenance_and_route_rejected_before_provider_or_store(self):
        malformed = copy.deepcopy(SOURCES)
        malformed[0].pop("read_scope")
        with self.assertRaises(ValueError):
            LiveChamber(self.path, QUESTION, malformed, route=route(), **self.options())
        with self.assertRaises(ValueError):
            LiveChamber(self.path, QUESTION, SOURCES + SOURCES, route=route(), **self.options())
        self.assertFalse(self.path.exists())
        self.assertFalse(self.calls)

    def test_oversized_output_is_preserved_without_broker_effect_or_extra_repair(self):
        calls = self.calls
        class Oversized(InjectedProvider):
            def complete(self, prompt):
                _, receipt = super().complete(prompt)
                return json.dumps({"body": "x" * (LIVE_POLICY["body_bytes"] + 1)}), receipt
        run = self.new(provider_factory=lambda selected: Oversized(selected, calls))
        try:
            with self.assertRaisesRegex(RuntimeError, "repair budget exhausted"):
                run.run()
            self.assertEqual(len(calls), 2)
            self.assertEqual(len(run.broker.forum.events), 1)
            for row in run.supervisor._records.values():
                self.assertEqual((row["state"], row["failure"]), ("failed", "output-byte-limit"))
                self.assertEqual(json.loads(row["completion"])["body"], "x" * (LIVE_POLICY["body_bytes"] + 1))
        finally:
            run.close()
        self.assertFalse((self.path / "export.json").exists())
        with self.assertRaisesRegex(RuntimeError, "repair budget exhausted"):
            run_live(self.path, resume=True, **self.options())
        self.assertEqual(len(calls), 2)

    def test_missing_brief_sections_get_one_bounded_repair_and_preserve_original(self):
        failures = []
        options = self.options(provider_factory=lambda selected: InjectedProvider(selected, self.calls, brief_failures=failures))
        result = run_live(self.path, QUESTION, SOURCES, route=route(), **options)
        self.assertEqual(result["phase"], "closed")
        self.assertEqual(result["reservations"]["generations"], 91)
        journal = [json.loads(line) for line in (self.path / "supervisor" / "attempts.jsonl").read_text(encoding="utf-8").splitlines()]
        rejected = [row for row in journal if row.get("live_failure") == "required-sections-missing"]
        self.assertEqual(len(rejected), 1)
        self.assertEqual(rejected[0]["failure"], "output-fields-mismatch")
        self.assertIn("Missing required headings", rejected[0]["completion"])

    def test_large_source_packet_rejected_without_truncation_or_provider(self):
        large = copy.deepcopy(SOURCES)
        large[0]["text"] = 'x' * LIVE_POLICY['packet_bytes']
        with self.assertRaisesRegex(ValueError, "packet exceeds"):
            LiveChamber(self.path, QUESTION, large, route=route(), **self.options())
        self.assertFalse(self.path.exists())
        self.assertFalse(self.calls)

    def test_complete_1600_byte_body_is_accepted_without_modifying_output(self):
        calls = self.calls
        body = '\n\n'.join(section + ': Complete evidence-limited sentence.' for section in LIVE_POLICY['brief_sections'])
        body += ' ' + 'x' * (1600 - len(body) - 2) + '.'
        class Body1600(InjectedProvider):
            def complete(self, prompt):
                _, receipt = super().complete(prompt)
                return json.dumps({"body": body}), receipt
        run = self.new(provider_factory=lambda selected: Body1600(selected, calls))
        try:
            row = run.stage(run.entries[0], "initial")
            self.assertEqual(row["state"], "broker-applied")
            self.assertEqual(run.broker.forum.events[-1]["body"], body)
            self.assertEqual(len(calls), 1)
            self.assertEqual(run.manifest["live_policy"]["version"], "live-complete-text-v4")
        finally:
            run.close()

    def test_unapproved_abstention_is_preserved_and_stops_for_human_review(self):
        calls = self.calls
        class AbstentionRequest(InjectedProvider):
            def complete(self, prompt):
                text, receipt = super().complete(prompt)
                if "answer" in json.loads(text):
                    text = json.dumps({"answer": None, "nomination": None,
                        "rationale": "S1 cannot support a conditional choice. Request review and a better source."})
                return text, receipt
        run = self.new(provider_factory=lambda selected: AbstentionRequest(selected, calls))
        try:
            with self.assertRaisesRegex(RuntimeError, "blocked at failed"):
                run.run()
            self.assertEqual(len(calls), 73)
            self.assertEqual(run.broker.forum.approvals, {})
            self.assertEqual(run.broker.forum.ballots, {})
            failed = [row for row in run.supervisor._records.values() if row["state"] == "failed"]
            self.assertEqual(len(failed), 1)
            self.assertEqual(failed[0]["failure"], "broker-rejected")
            self.assertEqual(failed[0]["live_failure"], "human-abstention-review-required")
            self.assertIsNone(json.loads(failed[0]["completion"])["answer"])
        finally:
            run.close()
        status = json.loads((self.path / "status.json").read_text(encoding="utf-8"))
        self.assertEqual(status["attempts"][-1]["live_failure"], "human-abstention-review-required")
        self.assertNotIn("Request review", json.dumps(status))
        with self.assertRaisesRegex(RuntimeError, "blocked at failed"):
            run_live(self.path, resume=True, **self.options())
        self.assertEqual(len(calls), 73)

    def test_syntactic_backstop_rejects_fragments_empty_sections_and_multibyte_overshoot(self):
        valid = '\n\n'.join(section + ': Complete sentence.' for section in LIVE_POLICY['brief_sections'])
        self.assertIsNone(live_output_failure('post', {'body': valid}))
        for text in ('...', 'This ends mid', 'A clipped ending,\u200c'):
            self.assertIsNotNone(live_output_failure('candidate', {'body': text}))
        for text in (valid.replace('Methods: Complete sentence.', 'Methods: '),
                     valid.replace('Mechanism: Complete sentence.', 'Mechanism:\n'),
                     valid.replace('Position: Complete sentence.', 'Position: ...')):
            self.assertIsNotNone(live_output_failure('post', {'body': text}))
        oversized = valid + '\n' + '界' * 700 + '.'
        self.assertLess(len(oversized), LIVE_POLICY['body_bytes'])
        self.assertEqual(live_output_failure('post', {'body': oversized})[0], 'output-byte-limit')

    def test_saved_schema_tamper_stops_recovery_before_provider(self):
        run = self.new()
        try:
            run.stage(run.entries[0], 'initial')
        finally:
            run.close()
        path = self.path / 'bundles/justice.initial.builders/output-schema.json'
        schema = json.loads(path.read_text(encoding='utf-8'))
        schema['properties']['body']['description'] = 'tampered'
        path.write_text(json.dumps(schema), encoding='utf-8')
        reopened = LiveChamber(self.path, resume=True, **self.options())
        try:
            with self.assertRaisesRegex(RuntimeError, 'different content'):
                reopened.stage(reopened.entries[0], 'initial')
            self.assertEqual(reopened.adapter_calls, 0)
            self.assertEqual(len(self.calls), 1)
        finally:
            reopened.close()

    def test_effective_schema_mismatch_is_not_automatically_retried(self):
        class WrongSchema(InjectedProvider):
            def complete(self, prompt):
                text, receipt = super().complete(prompt)
                receipt['output_schema_sha256'] = '0' * 64
                return text, receipt
        run = self.new(provider_factory=lambda selected: WrongSchema(selected, self.calls))
        try:
            with self.assertRaisesRegex(RuntimeError, 'blocked at failed'):
                run.run()
            self.assertEqual(len(self.calls), 1)
            self.assertEqual(len(run.broker.forum.events), 1)
            self.assertEqual(next(iter(run.supervisor._records.values()))['failure'], 'output-schema-mismatch')
        finally:
            run.close()

    def test_recovery_checks_validated_text_before_broker_application(self):
        class Fragment(InjectedProvider):
            def complete(self, prompt):
                _, receipt = super().complete(prompt)
                return json.dumps({'body': 'This response ends before'}), receipt
        run = self.new(provider_factory=lambda selected: Fragment(selected, self.calls))
        try:
            with patch.object(run.supervisor, '_apply_validated', side_effect=RuntimeError('interrupt')):
                with self.assertRaisesRegex(RuntimeError, 'interrupt'):
                    run.stage(run.entries[0], 'initial')
            self.assertEqual(next(iter(run.supervisor._records.values()))['state'], 'validated')
        finally:
            run.close()
        reopened = LiveChamber(self.path, resume=True, **self.options())
        try:
            row = reopened.stage(reopened.entries[0], 'initial')
            self.assertEqual(row['state'], 'broker-applied')
            self.assertEqual(reopened.supervisor._records['stage-001-1']['live_failure'], 'incomplete-text-ending')
            self.assertEqual(len(reopened.broker.forum.events), 2)
            self.assertNotIn('ends before', reopened.broker.forum.events[-1]['body'])
            self.assertEqual(len(self.calls), 2)
        finally:
            reopened.close()


if __name__ == "__main__":
    unittest.main()
