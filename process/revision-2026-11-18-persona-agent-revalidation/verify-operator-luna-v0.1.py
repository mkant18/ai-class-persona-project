"""Retain actual offline operator and interruption evidence, without providers."""
import json
from pathlib import Path
import subprocess
import sys
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from scripts.chamber_agents import ChamberAgents, InjectedStop

DEST = ROOT / ".chamber-runtime" / "revalidation-luna-20261118-01" / "operator"
DEST.mkdir(parents=True, exist_ok=False)
commands = []


def cli(label, *args, expected=0):
    command = [sys.executable, "-m", "scripts.chamber_launch", *map(str, args)]
    result = subprocess.run(command, cwd=ROOT, capture_output=True, text=True, encoding="utf-8", timeout=120)
    (DEST / (label + ".stdout.txt")).write_text(result.stdout, encoding="utf-8")
    (DEST / (label + ".stderr.txt")).write_text(result.stderr, encoding="utf-8")
    commands.append({"label": label, "command": command, "exit": result.returncode, "expected": expected})
    assert result.returncode == expected, (label, result.stdout, result.stderr)
    return json.loads(result.stdout)


summaries = {}
for scenario in ("majority", "abstention", "deadlock"):
    target = DEST / scenario
    flags = [] if scenario == "majority" else ["--scenario", scenario]
    cli(scenario + "-stop", "agent-synthetic", "--output", target, *flags, "--fault", "before-tally", expected=1)
    result = cli(scenario + "-recover", "agent-recover", "--output", target)
    replay = cli(scenario + "-replay", "agent-recover", "--output", target)
    assert replay == result
    assert result["agents"] == 9 and result["provider_inference_calls"] == 0
    assert result["stages"] == (81 if scenario == "deadlock" else 90)
    reopened = ChamberAgents(target, resume=True)
    try:
        assert reopened.run() == result and reopened.adapter_calls == 0
        assert len(reopened.broker.forum.ballots) == 9
        assert sum(row["reservation"]["generations"] for row in reopened.supervisor._records.values()) == result["stages"]
        events = reopened.broker.forum.events
        (target / "replayed-events.json").write_text(json.dumps(events, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    finally:
        reopened.close()
    summaries[scenario] = result

# Unknown provider result must retain its reservation and never resubmit.
unknown = ChamberAgents(DEST / "unknown")
try:
    unknown.supervisor.adapter_factory = lambda route: (_ for _ in ()).throw(TimeoutError("fixture"))
    try:
        unknown.stage(unknown.entries[0], "initial")
    except TimeoutError:
        pass
    else:
        raise AssertionError("Expected unknown outcome")
finally:
    unknown.close()
cli("unknown-recover", "agent-recover", "--output", DEST / "unknown", expected=1)
unknown = ChamberAgents(DEST / "unknown", resume=True)
try:
    assert unknown.adapter_calls == 0
    assert len(unknown.supervisor._records) == 1
    assert next(iter(unknown.supervisor._records.values()))["state"] == "unknown"
finally:
    unknown.close()

# An interrupted undispatched reservation resumes within its original deadline.
prepared = ChamberAgents(DEST / "prepared")
try:
    with patch.object(prepared.supervisor, "_dispatch_prepared", side_effect=InjectedStop()):
        try:
            prepared.stage(prepared.entries[0], "initial")
        except InjectedStop:
            pass
finally:
    prepared.close()
prepared = ChamberAgents(DEST / "prepared", resume=True)
try:
    accepted = prepared.stage(prepared.entries[0], "initial")
    assert accepted["state"] == "broker-applied" and prepared.adapter_calls == 1
    assert len(prepared.supervisor._records) == 1
finally:
    prepared.close()

cli("retired-gateway", "synthetic", expected=1)
cli("secure-refusal", "secure-start", expected=1)
summary = {"status": "pass", "scenarios": summaries, "commands": commands,
           "unknown": "one retained reservation, zero redispatch", "prepared": "same reservation resumed",
           "limitations": "Software only. No model/provider/authentication or OS isolation qualification."}
(DEST / "verification-summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps({"status": "pass", "output": str(DEST), "scenarios": {k: v["phase"] for k, v in summaries.items()}}))
