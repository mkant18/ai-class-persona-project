"""Synthetic manual transport. Files and BrokerRuntime only; no OAuth and no Docker."""

import io
import json
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest.mock import patch

from scripts.chamber_manual import (
    ManualTransportError,
    advance_mode,
    export_stage,
    import_stage,
    main,
)
from scripts.chamber_runtime import BrokerRuntime
from scripts.chamber_schema import SCHEMA_RUN_MANIFEST, build_run_manifest, validate_document

QUESTION = (
    "SYNTHETIC INFRASTRUCTURE TEST ONLY: select fictional marker x or y. "
    "No legal or research finding."
)
ROSTER = ["fixture-a", "fixture-b", "fixture-c"]
CLERKS = {f"{actor}-clerk": actor for actor in ROSTER}


def _body(actor: str) -> str:
    return (
        f"Position: marker x for {actor}.\n"
        "Mechanism: the synthetic packet checksum names marker x.\n"
        "Strongest objection: the packet is invented.\n"
        "Evidence limits: no source outside the exported packet and card.\n"
        "Methods: tools used: none. Inputs seen: prompt.txt, packet.txt, card.txt. "
        "No peers. Isolation unverified.\n"
    )


class ManualTransportTests(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        self.store = self.root / "store"
        self.packet = self.root / "packet.txt"
        self.card = self.root / "card.txt"
        self.packet.write_text("S1 (invented fixture): marker x passed a checksum.\n", encoding="utf-8")
        self.card.write_text("Fixture card v0. No adopted persona.\n", encoding="utf-8")
        self.broker = BrokerRuntime(
            self.store, ROSTER, CLERKS, QUESTION, mode="protocol", rounds=1
        )

    def tearDown(self):
        self.broker.close()
        self._tmp.cleanup()

    def _stage(self, actor: str) -> Path:
        forum = self.broker.forum
        return self.root / "stages" / f"{forum.phase}-r{forum.round}-{actor}"

    def _export(self, actor: str, mode: str = "protocol", authorization_ref=None):
        return export_stage(
            self.broker,
            actor=actor,
            out_dir=self._stage(actor),
            packet_path=self.packet,
            card_path=self.card,
            run_id="synthetic-manual-001",
            mode=mode,
            authorization_ref=authorization_ref,
        )

    def _write_body(self, actor: str) -> Path:
        path = self.root / "returns" / f"{actor}.txt"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(_body(actor), encoding="utf-8")
        return path

    def test_broker_still_rejects_instruction_only_open(self):
        with self.assertRaises(RuntimeError):
            BrokerRuntime(self.root / "blocked", mode="instruction-only")

    def test_synthetic_fixture_files_only_round_and_replay(self):
        actors = list(ROSTER) + list(CLERKS)
        envelopes = {actor: self._export(actor) for actor in actors}
        for envelope in envelopes.values():
            self.assertIsNone(envelope["isolation_receipt"])
            self.assertFalse(envelope["secure_claim"])
            self.assertFalse(envelope["cursor_subagent"])
            self.assertEqual(envelope["transport"], "manual-files")
            stage = self._stage(envelope["actor"])
            readme = (stage / "README.md").read_text(encoding="utf-8")
            self.assertIn("not a Cursor subagent", readme)
            self.assertIn("not a secure chamber run", readme)
            blob = "\n".join(path.read_text(encoding="utf-8") for path in stage.iterdir())
            self.assertNotIn(self.broker.coordinator_key, blob)
            for token in self.broker.forum.credentials.values():
                self.assertNotIn(token, blob)

        first = import_stage(
            self.broker,
            stage_dir=self._stage("fixture-a"),
            body_path=self._write_body("fixture-a"),
        )
        self.assertFalse(first["replay"])
        self.assertIsNone(first["receipt"]["isolation_receipt"])
        from scripts.chamber_schema import SCHEMA_STAGE_RECEIPT

        self.assertEqual(validate_document(SCHEMA_STAGE_RECEIPT, first["receipt"]), [])
        again = import_stage(
            self.broker,
            stage_dir=self._stage("fixture-a"),
            body_path=self._write_body("fixture-a"),
        )
        self.assertTrue(again["replay"])
        self.assertEqual(again["event_id"], first["event_id"])

        changed = self.root / "returns" / "fixture-a-changed.txt"
        changed.write_text(_body("fixture-a") + "Position revised.\n", encoding="utf-8")
        with self.assertRaisesRegex(ManualTransportError, "different payload"):
            import_stage(
                self.broker,
                stage_dir=self._stage("fixture-a"),
                body_path=changed,
            )
        restored = import_stage(
            self.broker,
            stage_dir=self._stage("fixture-a"),
            body_path=self._write_body("fixture-a"),
        )
        self.assertTrue(restored["replay"])
        self.assertEqual(restored["event_id"], first["event_id"])

        for actor in actors:
            if actor == "fixture-a":
                continue
            import_stage(
                self.broker,
                stage_dir=self._stage(actor),
                body_path=self._write_body(actor),
            )
        self.broker.coordinator_call(self.broker.coordinator_key, "advance-initial", "advance")
        self.assertEqual(self.broker.forum.phase, "memorandum")
        with self.assertRaisesRegex(ManualTransportError, "clerks submit only"):
            self._export("fixture-a-clerk")
        memo = self._export("fixture-a")
        self.assertEqual(memo["phase"], "memorandum")
        self.assertEqual(memo["submission_kind"], "memorandum")
        imported = import_stage(
            self.broker,
            stage_dir=self._stage("fixture-a"),
            body_path=self._write_body("fixture-a"),
        )
        self.assertFalse(imported["replay"])
        self.assertNotEqual(imported["event_id"], first["event_id"])

    def test_phase_hash_methods_and_isolation_fail_before_post(self):
        envelope = self._export("fixture-b")
        stage = self._stage("fixture-b")
        body = self._write_body("fixture-b")
        before = len(self.broker.forum.events)

        envelope["phase"] = "memorandum"
        (stage / "envelope.json").write_text(json.dumps(envelope) + "\n", encoding="utf-8")
        with self.assertRaisesRegex(ManualTransportError, "Phase barrier"):
            import_stage(self.broker, stage_dir=stage, body_path=body)
        self.assertEqual(len(self.broker.forum.events), before)

        envelope["phase"] = "initial"
        envelope["isolation_receipt"] = "docker-ok"
        (stage / "envelope.json").write_text(json.dumps(envelope) + "\n", encoding="utf-8")
        with self.assertRaisesRegex(ManualTransportError, "isolation_receipt must be null"):
            import_stage(self.broker, stage_dir=stage, body_path=body)
        self.assertEqual(len(self.broker.forum.events), before)

        envelope["isolation_receipt"] = None
        (stage / "envelope.json").write_text(json.dumps(envelope, indent=2) + "\n", encoding="utf-8")
        packet = stage / "packet.txt"
        packet.write_bytes(packet.read_bytes() + b"\n")
        with self.assertRaisesRegex(ManualTransportError, "packet_hash mismatch"):
            import_stage(self.broker, stage_dir=stage, body_path=body)
        self.assertEqual(len(self.broker.forum.events), before)

        self.broker.close()
        self.broker = BrokerRuntime(self.store, mode="protocol")
        fresh = self.root / "stages-fresh"
        export_stage(
            self.broker,
            actor="fixture-b",
            out_dir=fresh,
            packet_path=self.packet,
            card_path=self.card,
            run_id="synthetic-manual-001",
        )
        thin = self.root / "thin.txt"
        thin.write_text("Position only.\n", encoding="utf-8")
        with self.assertRaisesRegex(ManualTransportError, "Missing required sections"):
            import_stage(self.broker, stage_dir=fresh, body_path=thin)
        card = fresh / "card.txt"
        card.write_bytes(card.read_bytes() + b"x")
        with self.assertRaisesRegex(ManualTransportError, "card_hash mismatch"):
            import_stage(self.broker, stage_dir=fresh, body_path=body)
        self.assertEqual(
            [event["actor"] for event in self.broker.forum.events if event["kind"] == "initial"],
            [],
        )

    def test_instruction_only_requires_authorization_ref(self):
        manifest = build_run_manifest(
            run_id="synthetic-manual-001",
            mode="synthetic",
            question=QUESTION,
            software_test=True,
        )
        with self.assertRaisesRegex(ManualTransportError, "without authorization_ref"):
            advance_mode(manifest, "instruction-only")
        with self.assertRaisesRegex(ManualTransportError, "without authorization_ref"):
            self._export("fixture-c", mode="instruction-only")
        self.assertFalse(self._stage("fixture-c").exists())
        authorized = advance_mode(
            manifest,
            "instruction-only",
            "michael-2026-10-19-instruction-only-synthetic",
        )
        self.assertEqual(authorized["mode"], "instruction-only")
        self.assertEqual(
            authorized["authorization_ref"],
            "michael-2026-10-19-instruction-only-synthetic",
        )
        self.assertEqual(validate_document(SCHEMA_RUN_MANIFEST, authorized), [])
        envelope = self._export(
            "fixture-c",
            mode="instruction-only",
            authorization_ref="michael-2026-10-19-instruction-only-synthetic",
        )
        self.assertIsNone(envelope["isolation_receipt"])
        self.assertFalse(envelope["secure_claim"])
        with self.assertRaisesRegex(ManualTransportError, "cannot open secure"):
            advance_mode(manifest, "secure")

    def test_invalid_envelope_and_saved_body_do_not_consume_request(self):
        envelope = self._export("fixture-a")
        stage = self._stage("fixture-a")
        body = self._write_body("fixture-a")
        initial_events = list(self.broker.forum.events)
        for field, value in (("run_id", None), ("run_id", ""), ("run_id", []),
                             ("schema_version", "0.0.0"), ("stage", "ballot"),
                             ("role", "clerk"), ("transport", "unknown"),
                             ("prompt_path", "other.txt")):
            with self.subTest(field=field, value=value):
                invalid = dict(envelope)
                if value is None:
                    invalid.pop(field)
                else:
                    invalid[field] = value
                (stage / "envelope.json").write_text(json.dumps(invalid), encoding="utf-8")
                with patch.object(self.broker, "issue_session", wraps=self.broker.issue_session) as issue:
                    with self.assertRaises(ManualTransportError):
                        import_stage(self.broker, stage_dir=stage, body_path=body)
                issue.assert_not_called()
                self.assertEqual(self.broker.forum.events, initial_events)
                self.assertFalse((stage / "stage-receipt.json").exists())
        (stage / "envelope.json").write_text(json.dumps(envelope), encoding="utf-8")
        (stage / "body.txt").write_text("conflicting saved content", encoding="utf-8")
        with patch.object(self.broker, "issue_session", wraps=self.broker.issue_session) as issue:
            with self.assertRaises(ManualTransportError):
                import_stage(self.broker, stage_dir=stage, body_path=body)
        issue.assert_not_called()
        self.assertEqual(self.broker.forum.events, initial_events)
        (stage / "body.txt").write_bytes(body.read_bytes())
        accepted = import_stage(self.broker, stage_dir=stage, body_path=body)
        self.assertFalse(accepted["replay"])
        self.assertEqual(len(self.broker.forum.events), len(initial_events) + 1)

    def test_receipt_write_failure_recovers_without_duplicate_post(self):
        self._export("fixture-a")
        stage, body = self._stage("fixture-a"), self._write_body("fixture-a")
        with patch.object(Path, "write_text", side_effect=OSError("receipt disk full")):
            with self.assertRaisesRegex(OSError, "receipt disk full"):
                import_stage(self.broker, stage_dir=stage, body_path=body)
        self.assertFalse((stage / "stage-receipt.json").exists())
        accepted_events = list(self.broker.forum.events)
        self.broker.close()
        self.broker = BrokerRuntime(self.store, mode="protocol")
        recovered = import_stage(self.broker, stage_dir=stage, body_path=body)
        self.assertTrue(recovered["replay"])
        self.assertEqual(self.broker.forum.events, accepted_events)
        self.assertTrue((stage / "stage-receipt.json").exists())

    def test_cli_export_import_and_set_mode(self):
        self.broker.close()
        packet = str(self.packet)
        card = str(self.card)
        out = str(self.root / "cli-stage")
        stdout = io.StringIO()
        with redirect_stdout(stdout):
            code = main(
                [
                    "export-stage",
                    "--store",
                    str(self.store),
                    "--out",
                    out,
                    "--actor",
                    "fixture-a",
                    "--packet",
                    packet,
                    "--card",
                    card,
                    "--run-id",
                    "synthetic-manual-001",
                ]
            )
        self.assertEqual(code, 0)
        stdout.seek(0)
        stdout.truncate()
        body = self.root / "cli-body.txt"
        body.write_text(_body("fixture-a"), encoding="utf-8")
        with redirect_stdout(stdout):
            code = main(
                [
                    "import-stage",
                    "--store",
                    str(self.store),
                    "--stage-dir",
                    out,
                    "--body",
                    str(body),
                ]
            )
        self.assertEqual(code, 0)
        first = json.loads(stdout.getvalue())
        self.assertFalse(first["replay"])
        self.assertIsNone(first["receipt"]["isolation_receipt"])
        stdout.seek(0)
        stdout.truncate()
        with redirect_stdout(stdout):
            code = main(
                [
                    "import-stage",
                    "--store",
                    str(self.store),
                    "--stage-dir",
                    out,
                    "--body",
                    str(body),
                ]
            )
        self.assertEqual(code, 0)
        second = json.loads(stdout.getvalue())
        self.assertTrue(second["replay"])
        self.assertEqual(second["event_id"], first["event_id"])

        manifest_path = self.root / "manifest.json"
        manifest_path.write_text(
            json.dumps(
                build_run_manifest(
                    run_id="synthetic-manual-001",
                    mode="protocol",
                    question=QUESTION,
                    software_test=True,
                )
            )
            + "\n",
            encoding="utf-8",
        )
        err = io.StringIO()
        with redirect_stderr(err):
            code = main(
                ["set-mode", "--manifest", str(manifest_path), "--mode", "instruction-only"]
            )
        self.assertEqual(code, 1)
        self.assertIn("authorization_ref", err.getvalue())
        saved = json.loads(manifest_path.read_text(encoding="utf-8"))
        self.assertEqual(saved["mode"], "protocol")
        self.assertNotIn("authorization_ref", saved)
        with redirect_stdout(io.StringIO()):
            code = main(
                [
                    "set-mode",
                    "--manifest",
                    str(manifest_path),
                    "--mode",
                    "instruction-only",
                    "--authorization-ref",
                    "michael-2026-10-19-instruction-only-synthetic",
                ]
            )
        self.assertEqual(code, 0)
        saved = json.loads(manifest_path.read_text(encoding="utf-8"))
        self.assertEqual(saved["authorization_ref"], "michael-2026-10-19-instruction-only-synthetic")


if __name__ == "__main__":
    unittest.main()
