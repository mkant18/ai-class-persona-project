"""Offline v1 stage contract compiler. Literal packets are bounded to 32768 UTF-8 bytes; the complete prompt must also fit its frozen route. Request JSON keys: workflow/workflow_version/stage/actor/agents/routes/packet/handoffs/operation/output_dir. See --help on prepare_agent_stage.py for the concrete request shape."""
from __future__ import annotations
import hashlib
import json
import os
from pathlib import Path

# Validation is pure: importing this function constructs no adapter, reads no
# credentials and opens no transport. One route checker prevents policy drift.
from scripts.provider_adapters import canonical_route, GatewayError

class ContractError(ValueError):
    """Preparation failed without constructing a provider or revealing input."""

def canonical_bytes(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False).encode("utf-8")

def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()

def fingerprint(value) -> str:
    return sha256_bytes(canonical_bytes(value))

def _keys(obj, required, optional=()):
    if not isinstance(obj, dict) or set(obj) - set(required) - set(optional) or set(required) - set(obj):
        raise ContractError("invalid object keys")

def _text(value):
    if not isinstance(value, str) or not value.strip():
        raise ContractError("invalid text value")

def _limit(value, zero=False):
    if type(value) is not int or value < (0 if zero else 1):
        raise ContractError("invalid route limit")

def _read_json(path):
    if Path(path).stat().st_size > 4_000_000:
        raise ContractError("JSON artifact exceeds preparation limit; restricted retrieval required")
    return load_json(Path(path).read_text(encoding="utf-8"))

def load_json(text):
    if not isinstance(text, str) or len(text.encode("utf-8")) > 4_000_000:
        raise ContractError("JSON artifact exceeds preparation limit; restricted retrieval required")
    def pairs(items):
        obj={}
        for k,v in items:
            if k in obj: raise ContractError("duplicate JSON key")
            obj[k]=v
        return obj
    def reject_constant(_):
        raise ContractError("nonfinite JSON value")
    try:
        return json.loads(text, object_pairs_hook=pairs, parse_constant=reject_constant)
    except ContractError:
        raise
    except (ValueError, TypeError) as exc:
        raise ContractError("invalid JSON") from exc

def _confined_path(root, rel):
    raw = Path(rel)
    if raw.is_absolute() or raw.drive or ":" in str(rel) or ".." in raw.parts: raise ContractError("definition path escapes artifact root")
    candidate=root / raw
    cursor=root
    for part in raw.parts:
        cursor=cursor/part
        if cursor.is_symlink(): raise ContractError("definition symlink is forbidden")
    resolved=candidate.resolve(strict=True)
    if not resolved.is_relative_to(root): raise ContractError("definition path escapes artifact root")
    return resolved

def validate_definitions(agents, workflow):
    _keys(workflow, ("schema_version","id","version","stages","actors"))
    if type(workflow["schema_version"]) is not int or workflow["schema_version"] != 1 or not isinstance(workflow["stages"], list) or not isinstance(workflow["actors"],list) or len(set(workflow["actors"]))!=len(workflow["actors"]): raise ContractError("invalid workflow")
    for field in ("id", "version"): _text(workflow[field])
    for actor in workflow["actors"]: _text(actor)
    ids=[]
    agent_ids=[]
    for a in agents.values():
        _keys(a,("schema_version","id","version","card","assignment","actors","stages","output_contract"))
        if type(a["schema_version"]) is not int or a["schema_version"] != 1: raise ContractError("unsupported agent version")
        for field in ("id","version","assignment"): _text(a[field])
        if not isinstance(a["actors"],list) or not isinstance(a["stages"],list) or len(set(a["actors"]))!=len(a["actors"]) or len(set(a["stages"]))!=len(a["stages"]): raise ContractError("invalid agent authorization")
        for actor in a["actors"]: _text(actor)
        for sid in a["stages"]: _text(sid)
        agent_ids.append(a["id"])
        _keys(a["card"],("id","version","text","sha256"))
        for field in ("id", "version", "text"): _text(a["card"][field])
        if sha256_bytes(a["card"]["text"].encode()) != a["card"]["sha256"]: raise ContractError("card hash mismatch")
        _keys(a["output_contract"],("max_bytes","format","exact_keys","body_only"))
        _limit(a["output_contract"]["max_bytes"])
        if a["output_contract"]["format"]!="json_object" or a["output_contract"]["exact_keys"] != ["body"] or a["output_contract"]["body_only"] is not True: raise ContractError("invalid output contract")
    if len(set(agent_ids))!=len(agent_ids): raise ContractError("duplicate agent identity")
    stages={}
    for s in workflow["stages"]:
        _keys(s,("id","agent","actor","assignment","operation","requires","handoffs"),("output_contract",))
        if s["id"] in stages: raise ContractError("duplicate stage")
        for field in ("id","actor","assignment"): _text(s[field])
        if s["agent"] not in agents: raise ContractError("unknown stage agent")
        _keys(s["operation"],("id","broker_operation","params"),("channel",))
        _text(s["operation"]["id"])
        op=s["operation"]["broker_operation"]
        if op == "post":
            if s["operation"].get("channel") not in workflow["actors"]: raise ContractError("invalid operation channel")
            _keys(s["operation"]["params"],("kind",))
            if s["operation"]["params"]["kind"] not in {"initial","clerk-note","memorandum","argument"}: raise ContractError("invalid operation kind")
        elif op == "candidate":
            if "channel" in s["operation"]: raise ContractError("unexpected operation channel")
            _keys(s["operation"]["params"],("answer_id",))
            _text(s["operation"]["params"]["answer_id"])
        elif op == "vote":
            if "channel" in s["operation"]: raise ContractError("unexpected operation channel")
            _keys(s["operation"]["params"],())
        elif op == "brief":
            if "channel" in s["operation"]: raise ContractError("unexpected operation channel")
            _keys(s["operation"]["params"],("kind",))
            if s["operation"]["params"]["kind"] not in {"winning","concurrence","dissent","mixed","abstention","separate"}: raise ContractError("invalid brief kind")
        else: raise ContractError("unsupported broker operation")
        c=s.get("output_contract",agents[s["agent"]]["output_contract"])
        _keys(c,("max_bytes","format","exact_keys","body_only"))
        _limit(c["max_bytes"])
        if c["format"]!="json_object" or not isinstance(c["exact_keys"],list) or len(set(c["exact_keys"]))!=len(c["exact_keys"]) or c["body_only"] is not (c["exact_keys"]==["body"]): raise ContractError("invalid stage output contract")
        if c["exact_keys"] not in (["body"],["answer","nomination","rationale"]): raise ContractError("unsupported stage output fields")
        if (op == "vote") != (c["exact_keys"] == ["answer","nomination","rationale"]): raise ContractError("stage output contract does not match operation")
        if not isinstance(s["requires"],list) or len(set(s["requires"]))!=len(s["requires"]) or not isinstance(s["handoffs"],list): raise ContractError("invalid stage barriers")
        for barrier in s["requires"]: _text(barrier)
        if s["actor"] not in agents[s["agent"]]["actors"] or s["id"] not in agents[s["agent"]]["stages"]: raise ContractError("stage authorization mismatch")
        stages[s["id"]]=s; ids.append(s["id"])
    # Barriers form a DAG: a barrier may only be required if some prior stage emits it.
    emitted={}; seen=set()
    for sid in ids:
        s=stages[sid]
        if any(b not in emitted for b in s["requires"]): raise ContractError("unsatisfied barrier")
        for h in s["handoffs"]:
            _keys(h,("recipient","channel","barrier"))
            for field in ("recipient", "channel", "barrier"): _text(h[field])
            if h["recipient"] not in agents: raise ContractError("unknown handoff recipient")
            if h["channel"] != "handoff": raise ContractError("forbidden handoff channel")
            if h["barrier"] in emitted: raise ContractError("duplicate barrier")
            emitted[h["barrier"]]=sid
        if sid in seen: raise ContractError("workflow cycle")
        seen.add(sid)
    return stages

def _compile_request(request, load_definition):
    _keys(request,("workflow","workflow_version","stage","actor","agent_id","agent_version","agents","routes","packet","handoffs","operation"),("output_dir","broker_view"))
    agents={}; agent_sources={}
    for name, rel in request["agents"].items():
        agents[name]=load_definition(rel)
        agent_sources[name]=str(Path(rel).as_posix())
        if agents[name].get("id") != name: raise ContractError("agent identity mismatch")
    workflow_source=str(Path(request["workflow"]).as_posix())
    workflow=load_definition(request["workflow"])
    if workflow["version"] != request["workflow_version"]: raise ContractError("workflow version mismatch")
    stages=validate_definitions(agents,workflow)
    if request["stage"] not in stages: raise ContractError("unknown stage")
    if request["actor"] not in workflow["actors"]: raise ContractError("actor not authorized")
    stage=stages[request["stage"]]
    if stage["agent"] != request["agent_id"]: raise ContractError("stage agent mismatch")
    if stage["actor"] != request["actor"]: raise ContractError("stage actor mismatch")
    agent=agents[request["agent_id"]]
    output_contract=stage.get("output_contract",agent["output_contract"])
    if agent["version"] != request["agent_version"]: raise ContractError("agent version mismatch")
    if request["stage"] not in agent["stages"] or request["actor"] not in agent["actors"]: raise ContractError("agent stage/actor mismatch")
    if request["operation"] != stage["operation"]: raise ContractError("operation mismatch")
    broker_view=request.get("broker_view")
    if broker_view is not None:
        _keys(broker_view,("actor","phase","round","events","sha256"))
        if broker_view["actor"] != request["actor"]: raise ContractError("broker view actor mismatch")
        _text(broker_view["phase"]); _limit(broker_view["round"])
        if not isinstance(broker_view["events"],list) or fingerprint(broker_view["events"]) != broker_view["sha256"]: raise ContractError("broker view hash mismatch")
    # Packet is literal authorized text, so no path can smuggle ambient/coordinator files.
    packet=request["packet"]
    _keys(packet,("id","text","sha256"))
    for field in ("id", "text", "sha256"): _text(packet[field])
    if not isinstance(request["handoffs"], list): raise ContractError("handoffs must be a list")
    raw=packet["text"].encode("utf-8")
    if sha256_bytes(raw) != packet["sha256"]: raise ContractError("packet hash mismatch")
    if len(raw)>32768: raise ContractError("packet exceeds input limit")
    expected=[]; handoff_ids={packet["id"]}; handoff_barriers=set()
    for h in request["handoffs"]:
        _keys(h,("id","sender","recipient","source_stage","channel","barrier","text","sha256","source_output_sha256","acceptance"))
        for field in ("id", "sender", "recipient", "source_stage", "channel", "barrier", "text", "sha256"): _text(h[field])
        if h["id"] in handoff_ids: raise ContractError("duplicate handoff id")
        handoff_ids.add(h["id"])
        if h["barrier"] in handoff_barriers: raise ContractError("duplicate handoff barrier")
        handoff_barriers.add(h["barrier"])
        if h["recipient"] != request["agent_id"] or h["channel"] != "handoff": raise ContractError("handoff provenance mismatch")
        prior=stages.get(h["source_stage"])
        declarations=[x for x in prior["handoffs"]] if prior is not None else []
        if prior is None or h["source_stage"]==request["stage"] or h["barrier"] not in stage["requires"] or h["sender"] != prior["agent"]: raise ContractError("handoff provenance mismatch")
        if not any(x["barrier"]==h["barrier"] and x["recipient"]==h["recipient"] and x["channel"]==h["channel"] for x in declarations): raise ContractError("handoff provenance mismatch")
        _keys(h["acceptance"],("mode","status","source_output_sha256"))
        if h["acceptance"]!={"mode":"synthetic-fixture","status":"accepted","source_output_sha256":h["source_output_sha256"]}: raise ContractError("synthetic handoff acceptance missing")
        if not isinstance(h["source_output_sha256"],str) or len(h["source_output_sha256"])!=64 or any(c not in "0123456789abcdef" for c in h["source_output_sha256"]): raise ContractError("invalid source output hash")
        if h["barrier"] not in stage["requires"]: raise ContractError("handoff barrier not required")
        b=h["text"].encode("utf-8")
        if sha256_bytes(b)!=h["sha256"]: raise ContractError("handoff hash mismatch")
        expected.append(h)
    if set(stage["requires"]) - {h["barrier"] for h in expected}: raise ContractError("required handoff missing")
    route=request["routes"].get(request["agent_id"],{}).get(request["stage"])
    if route is None: raise ContractError("route missing")
    try:
        route, _ = canonical_route(route)
    except GatewayError as exc:
        raise ContractError("invalid frozen route") from exc
    prompt="AGENT CARD "+agent["card"]["id"]+" v"+agent["card"]["version"]+" sha256:"+agent["card"]["sha256"]+"\n"+agent["card"]["text"]+"\n\nAGENT ASSIGNMENT\n"+agent["assignment"]+"\n\nSTAGE ASSIGNMENT\n"+stage["assignment"]+"\n\nAUTHORIZED PACKET "+packet["id"]+"\n"+packet["text"]
    for h in expected: prompt += "\n\nAUTHORIZED HANDOFF "+h["source_stage"]+" "+h["barrier"]+"\n"+h["text"]
    if broker_view is not None:
        prompt += "\n\nAUTHORIZED BROKER HANDOFF\n"+json.dumps(broker_view,ensure_ascii=False,sort_keys=True,separators=(",",":"))
    prompt += "\n\nOUTPUT CONTRACT\n"+json.dumps(output_contract,sort_keys=True)
    pb=prompt.encode("utf-8")
    if len(pb)>route["limits"]["input_bytes"]: raise ContractError("prompt exceeds route input limit")
    defs={"workflow":fingerprint(workflow),"stage":fingerprint(stage),"agent":fingerprint(agent),"route":fingerprint(route)}
    inputs=[{"type":"packet","id":packet["id"],"sha256":packet["sha256"],"text":packet["text"],"byte_count":len(raw)}]+[{"type":"handoff","id":h["id"],"source_stage":h["source_stage"],"sender":h["sender"],"recipient":h["recipient"],"channel":h["channel"],"barrier":h["barrier"],"sha256":h["sha256"],"text":h["text"],"source_output_sha256":h["source_output_sha256"],"acceptance":h["acceptance"],"byte_count":len(h["text"].encode())} for h in expected]
    auth={"workflow":defs["workflow"],"stage":defs["stage"],"agent":defs["agent"],"actor":request["actor"],"operation":stage["operation"],"inputs":inputs,"prompt_sha256":sha256_bytes(pb)}
    if broker_view is not None: auth["broker_view_sha256"]=broker_view["sha256"]
    dispatch={"schema_version":1,"dispatch_id":fingerprint(auth),"actor_id":request["actor"],"agent":{"id":request["agent_id"],"version":agent["version"],"definition_sha256":defs["agent"],"card":agent["card"],"output_contract":output_contract},"workflow":{"id":workflow["id"],"version":workflow["version"],"sha256":defs["workflow"]},"stage":{"id":request["stage"],"sha256":defs["stage"]},"operation":stage["operation"],"route":route,"route_sha256":defs["route"],"authorization_sha256":fingerprint(auth),"limits":route["limits"],"fresh_context":True,"inputs":inputs,"prompt":{"file":"prompt.txt","sha256":sha256_bytes(pb),"byte_count":len(pb)},"definition_fingerprints":defs,"definition_sources":{"workflow":workflow_source,"agents":agent_sources},"definition_snapshot":{"workflow":workflow,"agents":agents,"agent":agent,"stage":stage}}
    if broker_view is not None: dispatch["broker_view"]=broker_view
    return dispatch,pb


def compile_request(request, artifact_root):
    """Pure offline compilation; definitions are read only inside artifact_root."""
    root = Path(artifact_root).resolve(strict=True)
    try:
        return _compile_request(request, lambda ref: _read_json(_confined_path(root, ref)))
    except (KeyError, TypeError, AttributeError, UnicodeError, OverflowError, OSError) as exc:
        raise ContractError("malformed stage contract") from exc


def prepare_bundle(request, artifact_root, output_dir):
    """Create-only bundle; incomplete writes remain visibly inadmissible.

    Exclusive directory creation prevents races from replacing an existing empty
    directory. A completion marker is written only after both exact files fsync.
    Failed directories are retained for inspection, never silently reused.
    """
    dispatch, prompt = compile_request(request, artifact_root)
    out = Path(output_dir)
    try:
        out.mkdir(parents=True, exist_ok=False)
    except FileExistsError as exc:
        raise ContractError("output directory must be new") from exc
    artifacts = {"prompt.txt": prompt, "dispatch.json": canonical_bytes(dispatch) + b"\n"}
    for name, content in artifacts.items():
        with (out / name).open("xb") as stream:
            if stream.write(content) != len(content):
                raise OSError("short bundle write")
            stream.flush()
            os.fsync(stream.fileno())
    marker = {name: sha256_bytes(content) for name, content in artifacts.items()}
    with (out / "complete.json").open("xb") as stream:
        data = canonical_bytes(marker) + b"\n"
        if stream.write(data) != len(data):
            raise OSError("short bundle completion write")
        stream.flush()
        os.fsync(stream.fileno())
    return dispatch, prompt



def validate_frozen_dispatch(dispatch, prompt_bytes=None, artifact_root=None):
    """Validate all frozen fields using the compiler, without files or adapters."""
    try:
        snapshot = dispatch["definition_snapshot"]
        _keys(snapshot, ("workflow", "agents", "agent", "stage"))
        sources = dispatch["definition_sources"]
        _keys(sources, ("workflow", "agents"))
        if set(sources["agents"]) != set(snapshot["agents"]):
            raise ContractError("definition source mismatch")
        definitions = {sources["workflow"]: snapshot["workflow"]}
        for name, ref in sources["agents"].items():
            if ref in definitions:
                raise ContractError("duplicate definition reference")
            definitions[ref] = snapshot["agents"][name]
        for ref in definitions:
            value = Path(ref)
            if value.is_absolute() or value.drive or ":" in ref or ".." in value.parts:
                raise ContractError("definition path escapes artifact root")
        if artifact_root is not None:
            root = Path(artifact_root).resolve(strict=True)
            for ref, definition in definitions.items():
                if _read_json(_confined_path(root, ref)) != definition:
                    raise ContractError("definition changed")
        packets = [item for item in dispatch["inputs"] if item.get("type") == "packet"]
        handoffs = [item for item in dispatch["inputs"] if item.get("type") == "handoff"]
        if len(packets) != 1 or len(packets) + len(handoffs) != len(dispatch["inputs"]):
            raise ContractError("invalid input manifest")
        request = {
            "workflow": sources["workflow"], "workflow_version": dispatch["workflow"]["version"],
            "stage": dispatch["stage"]["id"], "actor": dispatch["actor_id"],
            "agent_id": dispatch["agent"]["id"], "agent_version": dispatch["agent"]["version"],
            "agents": sources["agents"],
            "routes": {dispatch["agent"]["id"]: {dispatch["stage"]["id"]: dispatch["route"]}},
            "packet": {key: packets[0][key] for key in ("id", "text", "sha256")},
            "handoffs": [{key: item[key] for key in ("id", "sender", "recipient", "source_stage", "channel", "barrier", "text", "sha256", "source_output_sha256", "acceptance")} for item in handoffs],
            "operation": dispatch["operation"],
            **({"broker_view":dispatch["broker_view"]} if dispatch.get("broker_view") is not None else {}),
        }
        expected, prompt = _compile_request(request, definitions.__getitem__)
        if dispatch != expected or (prompt_bytes is not None and prompt_bytes != prompt):
            raise ContractError("dispatch differs from frozen contract")
        return dispatch
    except (KeyError, TypeError, AttributeError, UnicodeError, OverflowError, OSError) as exc:
        raise ContractError("malformed frozen dispatch") from exc


def validate_bundle(directory, artifact_root=None):
    """Validate exact files and snapshot; artifact_root also checks current defs."""
    try:
        path = Path(directory)
        names = ("dispatch.json", "prompt.txt", "complete.json")
        if any((path / name).is_symlink() for name in names):
            raise ContractError("bundle symlink is forbidden")
        raw = {name: (path / name).read_bytes() for name in names}
        marker = load_json(raw["complete.json"].decode("utf-8"))
        if marker != {name: sha256_bytes(raw[name]) for name in ("prompt.txt", "dispatch.json")}:
            raise ContractError("bundle incomplete or changed")
        dispatch = load_json(raw["dispatch.json"].decode("utf-8"))
        if raw["dispatch.json"] != canonical_bytes(dispatch) + b"\n":
            raise ContractError("dispatch is not canonical")
        return validate_frozen_dispatch(dispatch, raw["prompt.txt"], artifact_root)
    except (KeyError, TypeError, AttributeError, UnicodeError, OverflowError, OSError) as exc:
        raise ContractError("malformed stage bundle") from exc
