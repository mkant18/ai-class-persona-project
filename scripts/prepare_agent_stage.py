"""Prepare an immutable offline stage bundle; never calls an adapter.

Usage: python -m scripts.prepare_agent_stage --request request.json --artifact-root ROOT --output OUT
Request fields: workflow (relative JSON path), workflow_version, stage, actor, agent_id, agent_version,
agents ({id: relative JSON path}), routes ({agent_id: {stage_id: route}}), packet ({id,text,sha256}),
handoffs ([{id,sender,recipient,source_stage,channel,barrier,text,sha256,source_output_sha256,acceptance}]),
operation ({id,broker_operation,params,channel}). Example requests are in tests/fixtures/agent-contract/.
Routes contain route_id, adapter, model, auth_class, status, limits (input_bytes, output_bytes,
output_tokens, context_tokens, timeout_seconds, max_cost_microusd), optional upstream. Changed inputs
require a new output directory. Route token limits are declarations, not byte-to-token estimates.
"""
import argparse, json, sys
from pathlib import Path
from scripts.agent_contract import ContractError, _read_json, prepare_bundle

def main(argv=None):
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--request",required=True); ap.add_argument("--artifact-root", "--root", dest="root",required=True); ap.add_argument("--output",required=True)
    a=ap.parse_args(argv)
    try:
        out=Path(a.output)
        if out.exists(): raise ContractError("output directory must be new")
        req=_read_json(Path(a.request))
        d,_=prepare_bundle(req,a.root,out)
        print(json.dumps({"ok":True,"dispatch_id":d["dispatch_id"],"authorization_sha256":d["authorization_sha256"]},sort_keys=True)); return 0
    except Exception as e:
        print(json.dumps({"ok":False,"error": e.args[0] if isinstance(e,ContractError) and e.args else "invalid request"},sort_keys=True),file=sys.stderr); return 2
if __name__ == "__main__": raise SystemExit(main())
