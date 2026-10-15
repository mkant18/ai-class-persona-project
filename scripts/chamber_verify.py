"""Scripted transport acceptance check; never an isolated model/persona run."""

import argparse
from contextlib import ExitStack
import json
import platform
import tempfile
import threading
from pathlib import Path

from scripts.chamber_runtime import BrokerRuntime, BrokerServer
from scripts.chamber_worker import request


def verify(output):
    target = Path(output)
    target.mkdir(parents=True, exist_ok=False)
    try:
        if not __debug__:
            raise RuntimeError("Verification requires Python checks enabled; omit -O")
        return _verify(target)
    except Exception as exc:
        (target / "failure.json").write_text(json.dumps(dict(error=type(exc).__name__,
            reason="Verification failed; inspect archived synthetic receipts. Exception text omitted to exclude secrets."),
            indent=2) + "\n", encoding="utf-8")
        raise


def _verify(target):
    receipts = []
    with tempfile.TemporaryDirectory() as root, ExitStack() as cleanup:
        store = Path(root) / "store"
        def capture():
            if (store / "operations.jsonl").exists():
                (target / "operations.jsonl").write_bytes((store / "operations.jsonl").read_bytes())
        cleanup.callback(capture)
        roster = ["fixture-a", "fixture-b", "fixture-c"]
        clerks = {f"{j}-{task}": j for j in roster for task in ("support", "oppose")}
        broker = BrokerRuntime(store, roster, clerks,
                               "SYNTHETIC SOFTWARE FIXTURE: choose fixture answer x or y; no research conclusion.",
                               mode="protocol", rounds=3)
        cleanup.callback(broker.close)
        server = BrokerServer(broker)
        cleanup.callback(server.server_close)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        def stop():
            if thread.is_alive():
                server.shutdown()
                thread.join()
        cleanup.callback(stop)
        serial = 0

        def call(identity, operation, expected=True, **params):
            nonlocal serial
            serial += 1
            session = broker.issue_session(broker.coordinator_key, identity)
            response = request("127.0.0.1", server.server_address[1], session,
                               f"fixture-{serial}", operation, params)
            receipts.append(dict(actor=identity, operation=operation, params=params, response=response,
                                 evidence="broker transport only; no OS capability proof"))
            save_receipt(receipts[-1])
            assert response["ok"] == expected, "Unexpected broker response; inspect archived receipt"
            return response.get("result")

        def admin(operation, **params):
            nonlocal serial
            serial += 1
            result = broker.coordinator_call(broker.coordinator_key, f"admin-{serial}", operation, **params)
            receipts.append(dict(actor="coordinator", operation=operation, params=params, result=result))
            save_receipt(receipts[-1])
            return result

        def save_receipt(receipt):
            with (target / "transport-receipts.jsonl").open("a", encoding="utf-8") as stream:
                stream.write(json.dumps(receipt, ensure_ascii=False) + "\n")

        def artifact(label):
            return (f"SYNTHETIC {label}. Position: fixture choice. Mechanism: scripted transition. "
                    "Strongest objection: no model exercised. Evidence limits: protocol fixture only. "
                    "Methods: deterministic coordinator test; no persona or enforced isolation.")

        try:
            for actor in roster:
                call(actor, "post", channel=actor, kind="initial", body=artifact(actor))
            for clerk, owner in clerks.items():
                call(clerk, "post", channel=owner, kind="clerk-note", body=artifact(clerk))
            initial = call(roster[0], "read")
            assert not any(e["kind"] == "clerk-note" for e in initial)
            call(roster[0], "post", expected=False, channel=roster[1], kind="initial", body="cross chamber")
            call(roster[0], "read", expected=False, actor=roster[1])
            call(roster[0], "advance", expected=False)
            for operation in ("read_file", "write_file", "shell", "browse_gitbook", "browse_notion",
                              "network", "message_peer", "export"):
                call(roster[0], operation, expected=False)
            admin("advance")
            for actor in roster:
                call(actor, "post", channel=actor, kind="memorandum", body=artifact("memorandum " + actor))
            admin("advance")
            admin("supplement", supplement_id="synthetic-s1", body="SYNTHETIC shared evidence; no external source.")
            for round_number in range(1, 4):
                for index, actor in enumerate(roster):
                    if round_number == 1 and index < 2:
                        call(actor, "candidate", answer_id="x" if index == 0 else "y",
                             body="SYNTHETIC operative answer " + ("x" if index == 0 else "y"))
                    call(actor, "post", channel="MAIN_Chamber", kind="argument",
                         body=artifact(f"round {round_number} {actor}"))
                    if index == 0:
                        peer = call(roster[1], "read")
                        assert not any(e["kind"] in {"argument", "candidate"} and e["round"] == round_number
                                       and e["actor"] == actor for e in peer)
                admin("advance")
            call(roster[0], "vote", answer="x", rationale=artifact("ballot a"), nomination=roster[0])
            assert not any(e["kind"] == "ballot" for e in call(roster[1], "read"))
            call(roster[1], "vote", answer="x", rationale=artifact("ballot b"), nomination=roster[0])
            call(roster[2], "vote", answer="y", rationale=artifact("ballot c"), nomination=roster[2])
            result = admin("tally")
            assert (result["answer"], result["author"], result["denominator"]) == ("x", roster[0], 3)
            for actor, kind in zip(roster, ("winning", "concurrence", "dissent")):
                call(actor, "brief", kind=kind, body=artifact(kind + " " + actor))
            assert broker.forum.phase == "closed"
            expected_events = json.loads(json.dumps(broker.forum.events))
        finally:
            stop()
            server.server_close()
            broker.close()
            if (store / "operations.jsonl").exists():
                (target / "operations.jsonl").write_bytes((store / "operations.jsonl").read_bytes())
        # Actual store close/reopen: replay accepted and rejected requests exactly once.
        reopened = BrokerRuntime(store, mode="protocol")
        try:
            assert reopened.forum.events == expected_events
            digest = reopened.export(reopened.coordinator_key, target / "forum")
        finally:
            reopened.close()
        try:
            BrokerRuntime(Path(root) / "secure-case", roster, clerks, "SYNTHETIC")
        except RuntimeError as exc:
            secure = dict(status="blocked", reason=str(exc), isolated_end_to_end="not run")
        else:
            raise AssertionError("Unverified secure execution was enabled")
    report = dict(label="SYNTHETIC scripted broker acceptance; no model workers", python=platform.python_version(),
                  system=platform.system(), protocol="passed", recovery="passed", forum_sha256=digest,
                  secure=secure, receipts=receipts)
    (target / "verification.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n",
                                              encoding="utf-8")
    return {key: report[key] for key in ("label", "protocol", "recovery", "secure", "forum_sha256")}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, help="New directory; never overwrites existing evidence")
    args = parser.parse_args()
    print(json.dumps(verify(args.output), indent=2))


if __name__ == "__main__":
    main()
