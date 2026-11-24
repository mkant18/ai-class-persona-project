"""Prepare an immutable offline stage bundle; never calls an adapter.

Usage: python -m scripts.prepare_agent_stage --request request.json --artifact-root ROOT --output OUT
Request fields: workflow (relative JSON path), workflow_version, stage, actor, agent_id, agent_version,
agents ({id: relative JSON path}), routes ({agent_id: {stage_id: route}}), packet ({id,text,sha256}),
handoffs ([{id,sender,recipient,source_stage,channel,barrier,text,sha256,source_output_sha256,acceptance}]),
operation ({id,broker_operation,params,channel}). Example requests are in tests/fixtures/agent-contract/.
Routes contain route_id, adapter, model, auth_class, status, limits (input_bytes, output_bytes,
output_tokens, context_tokens, timeout_seconds, max_cost_microusd), optional upstream. Changed inputs
require a new output directory. Route token limits are declarations, not byte-to-token estimates.

Before writing the dispatch, the CLI prints an advisory worst-case prompt byte estimate
alongside the route's declared input_bytes bound (stderr). An over-bound estimate prints a
warning; validation and fail behavior are unchanged — the estimate never blocks preparation.
"""
import argparse, json, sys
from pathlib import Path
from scripts.agent_contract import ContractError, _confined_path, _read_json, prepare_bundle

def _estimate_prompt_bytes(request, root):
    """Worst-case prompt size from the frozen inputs; advisory only.

    Mirrors the compiler's prompt layout (agent card, assignment, stage assignment,
    packet, handoffs, broker view, output contract) so the operator sees the size
    before dispatch. Returns (estimate, input_bytes bound) or (None, None) when the
    request or definitions cannot be sized; validation remains the sole authority.
    """
    try:
        agents = {name: _read_json(_confined_path(root, rel)) for name, rel in request["agents"].items()}
        workflow = _read_json(_confined_path(root, request["workflow"]))
        stage = next(s for s in workflow["stages"] if s["id"] == request["stage"])
        agent = agents[request["agent_id"]]
        packet = request["packet"]
        parts = ["AGENT CARD "+agent["card"]["id"]+" v"+agent["card"]["version"]+" sha256:"+agent["card"]["sha256"]+"\n",
                 agent["card"]["text"], "\n\nAGENT ASSIGNMENT\n", agent["assignment"],
                 "\n\nSTAGE ASSIGNMENT\n", stage["assignment"],
                 "\n\nAUTHORIZED PACKET "+packet["id"]+"\n", packet["text"]]
        for h in request["handoffs"]:
            parts.append("\n\nAUTHORIZED HANDOFF "+h["source_stage"]+" "+h["barrier"]+"\n"+h["text"])
        broker_view = request.get("broker_view")
        if broker_view is not None:
            parts.append("\n\nAUTHORIZED BROKER HANDOFF\n"+json.dumps(broker_view, ensure_ascii=False, sort_keys=True, separators=(",", ":")))
        parts.append("\n\nOUTPUT CONTRACT\n"+json.dumps(stage.get("output_contract", agent["output_contract"]), sort_keys=True))
        estimate = sum(len(p.encode("utf-8")) for p in parts)
        bound = request["routes"].get(request["agent_id"], {}).get(request["stage"], {}).get("limits", {}).get("input_bytes")
        return estimate, bound
    except Exception:
        return None, None

def main(argv=None):
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--request",required=True); ap.add_argument("--artifact-root", "--root", dest="root",required=True); ap.add_argument("--output",required=True)
    a=ap.parse_args(argv)
    try:
        out=Path(a.output)
        if out.exists(): raise ContractError("output directory must be new")
        req=_read_json(Path(a.request))
        estimate,bound=_estimate_prompt_bytes(req,Path(a.root).resolve(strict=True))
        if estimate is not None and bound is not None:
            print("prompt byte estimate: %d (route input_bytes bound: %d) [%s]"%(estimate,bound,"within bound" if estimate<=bound else "EXCEEDS BOUND"),file=sys.stderr)
            if estimate>bound: print("warning: estimated prompt size exceeds the route input bound; preparation will fail validation unless the inputs shrink",file=sys.stderr)
        d,_=prepare_bundle(req,a.root,out)
        print(json.dumps({"ok":True,"dispatch_id":d["dispatch_id"],"authorization_sha256":d["authorization_sha256"]},sort_keys=True)); return 0
    except Exception as e:
        print(json.dumps({"ok":False,"error": e.args[0] if isinstance(e,ContractError) and e.args else "invalid request"},sort_keys=True),file=sys.stderr); return 2
if __name__ == "__main__": raise SystemExit(main())
