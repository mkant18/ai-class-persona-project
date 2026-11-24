"""Generate a static, offline reading edition from a validated run model.

Usage: python -m scripts.run_library_web --output <fresh-directory> [--run <path>]
This renderer performs no network access and emits only escaped source text.
"""
from __future__ import annotations

import argparse
import hashlib
import html
import json
import re
import stat
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import quote

from scripts.run_library import load_run

VERSION = "run-library-web-v0.1"
WARNING = "NON-SECURE simulation — not a finding"
ID_PATTERN = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]{0,127}\Z")


def _safe_id(value: object, label: str) -> str:
    text = str(value)
    if text in {".", ".."} or not ID_PATTERN.fullmatch(text):
        raise ValueError(f"unsafe {label}: {text!r}")
    return text


def _is_link_or_reparse(path: Path) -> bool:
    if path.is_symlink():
        return True
    try:
        info = path.lstat()
    except FileNotFoundError:
        return False
    return bool(getattr(info, "st_file_attributes", 0) & 0x400) or (hasattr(path, "is_junction") and path.is_junction())


def esc(value: object) -> str:
    return html.escape(str(value), quote=True)


def _body(event: dict) -> dict:
    value = event.get("body", {})
    return value if isinstance(value, dict) else {"text": value}


def _text(event: dict) -> str:
    body = _body(event)
    for key in ("text", "rationale", "content", "answer"):
        if isinstance(body.get(key), str):
            return body[key]
    return json.dumps(body, ensure_ascii=False, sort_keys=True, indent=2)


def _find_dissent(model: dict) -> str:
    winner = str(model.get("result", {}).get("tally", {}).get("author", ""))
    briefs = model.get("briefs", {})
    return next((str(actor) for actor in model.get("roster", []) if actor != winner and actor in briefs and _body(briefs[actor]).get("kind") == "dissent"), winner)


def _page(title: str, content: str, run_id: str, css: str = "../../assets/library.css", nav_prefix: str = "", dissent_actor: str = "") -> str:
    current = {"Run overview": "index.html", "All events": "timeline.html", "Captured research": "research.html", "Prompts and attempts": "stages.html", "Filing snapshot": "filing.html"}.get(title)
    def nav_item(path: str, label: str) -> str:
        active = ' aria-current="page"' if current == path else ""
        return f'<a href="{nav_prefix}{path}"{active}>{label}</a>'
    return ("<!doctype html><html lang=\"en\"><head><meta charset=\"utf-8\"><meta name=\"viewport\" content=\"width=device-width,initial-scale=1\">"
            f"<title>{esc(title)} · {esc(run_id)}</title><link rel=\"stylesheet\" href=\"{css}\"></head><body>"
            f"<a class=\"skip\" href=\"#main\">Skip to content</a><header><a href=\"{nav_prefix}index.html\">AI / OUTCOMES</a><span>Michael · sole author</span><fieldset class=\"theme\"><legend>Theme</legend><label><input type=\"radio\" name=\"theme\" id=\"theme-system\" checked> System</label><label><input type=\"radio\" name=\"theme\" id=\"theme-light\"> Light</label><label><input type=\"radio\" name=\"theme\" id=\"theme-dark\"> Dark</label></fieldset></header>"
            f"<div class=\"notice\"><strong>{esc(WARNING)}</strong><span>Human disposition pending</span></div>"
            f"<nav aria-label=\"Run navigation\">{nav_item('index.html', 'Run overview')}{nav_item('timeline.html', 'Timeline')}{nav_item('research.html', 'Research')}{nav_item('stages.html', 'Stages')}{nav_item('filing.html', 'Filing')}<a href=\"{nav_prefix}justices/{quote(str(dissent_actor))}.html\">Dissent</a></nav>"
            f"<main id=\"main\"><p class=\"eyebrow\">{esc(run_id)} · offline edition</p><h1>{esc(title)}</h1>{content}</main>"
            f"<footer>{esc(WARNING)} · Michael is sole author · human disposition pending</footer></body></html>")


def _cite_links(text: str, events_by_id: dict[str, dict], research: dict, page_dir: str = "") -> str:
    # Retain the exact citation token as link text; unknown IDs remain literal and flagged.
    pattern = re.compile(r"\[[SR]\d+[^\]\n]*\]")
    declared = re.compile(r"\[(S\d+|R\d+)(?:\s*[;,–-]\s*(?:S|R)?\d+)*(?:, [^\]]+)?\]")
    parts, pos = [], 0
    for match in pattern.finditer(text):
        parts.append(esc(text[pos:match.start()]))
        token = match.group(0)
        refs = list(re.finditer(r"[SR]\d+", token))
        ids = [ref.group(0) for ref in refs]
        resolvable = bool(declared.fullmatch(token)) and "\ufffd" not in token and all((item[1:] in events_by_id if item.startswith("S") else item in research) for item in ids)
        if not resolvable:
            parts.append(f'<span class="unresolved" aria-label="{esc("Unresolved reference: " + token)}">{esc(token)}</span>')
            pos = match.end()
            continue
        cursor = 0
        for ref in refs:
            parts.append(esc(token[cursor:ref.start()]))
            ident = ref.group(0)
            destination = "timeline.html" if ident.startswith("S") else "research.html"
            anchor = ident if ident.startswith("S") else ident
            parts.append(f'<a href="{page_dir}{destination}#{anchor}">{esc(ident)}</a>')
            cursor = ref.end()
        parts.append(esc(token[cursor:]))
        pos = match.end()
    parts.append(esc(text[pos:]))
    return "".join(parts)


def render(model: dict) -> dict[str, str]:
    rid = _safe_id(model["run_id"], "run ID")
    events = model.get("events", [])
    by_id = {str(e.get("id")): e for e in events}
    research = model.get("research", {})
    result = model.get("result", {})
    tally = result.get("tally", {}) if isinstance(result, dict) else {}
    winner = str(tally.get("author", ""))
    roster = [_safe_id(actor, "roster actor") for actor in model.get("roster", [])]
    ballots, briefs = model.get("ballots", {}), model.get("briefs", {})
    runpath = f"runs/{quote(rid, safe='')}/"
    pages: dict[str, str] = {}
    dissent = _find_dissent(model)
    pages["index.html"] = _page("Chamber archive", f'<p><a href="runs/{quote(rid)}/index.html">{esc(rid)} · open offline run overview</a></p><p>Ordinary process records</p><p><a href="process-records/index.html">Browse process records</a></p>', rid, "assets/library.css", f"runs/{quote(rid)}/", dissent)
    backrefs: dict[str, list[str]] = {}
    shortcuts = ''.join(f'<a href="justices/{quote(str(a))}.html">{esc(a)}</a> ' for a in [winner] + [a for a in roster if a != winner and _body(briefs.get(a, {})).get("kind") == "dissent"] if a in briefs)
    rows = []
    for actor in roster:
        ballot, brief = ballots.get(actor), briefs.get(actor)
        kind = _body(brief).get("kind", "unknown") if brief else "missing"
        rows.append(f'<tr><th><a href="justices/{quote(str(actor))}.html">{esc(actor)}</a></th><td>{esc(kind)}</td><td>{esc(str(ballot.get("id", "missing")) if ballot else "missing")}</td><td>{esc(str(brief.get("id", "missing")) if brief else "missing")}</td></tr>')
        vote_text = _text(ballot) if ballot else "Ballot missing from validated model."
        brief_text = _text(brief) if brief else "Brief missing from validated model."
        def paras(text: str, prefix: str) -> str:
            out = []
            for i, p in enumerate(text.split("\n\n")):
                anchor = f"justices/{quote(str(actor))}.html#{prefix}-{i}"
                for token in re.findall(r"\[[SR]\d+[^\]\n]*\]", p):
                    for ident in re.findall(r"[SR]\d+", token):
                        backrefs.setdefault(ident, [])
                        if anchor not in backrefs[ident]:
                            backrefs[ident].append(anchor)
                out.append(f'<p id="{prefix}-{i}">{_cite_links(p, by_id, research, "../")}</p>')
            return "".join(out)
        content = (f'<p><a href="../index.html">Back to overview</a> · <a href="../justices/{quote(str(winner))}.html">Selected author</a> · <a href="../justices/{quote(str(dissent))}.html">Dissent</a></p>'
                   f'<div class="pair"><article><h2 id="vote">Ballot {_event_id(ballot)}</h2><a href="#brief">Jump to brief</a>{paras(vote_text, "vote")}</article><article><h2 id="brief">{esc(kind.title())} brief {_event_id(brief)}</h2><a href="#vote">Return to vote</a>{paras(brief_text, "brief")}</article></div>')
        pages[f"{runpath}justices/{quote(str(actor))}.html"] = _page(str(actor), content, rid, "../../../assets/library.css", "../", dissent)
    question = str(model.get("status", {}).get("question", ""))
    if not question:
        qevent = next((e for e in events if e.get("kind") == "question"), {})
        question = _text(qevent) if qevent else "Question text is recorded in the run evidence."
    stage_by_event: dict[str, list[str]] = {}
    for stage_name, stage in model.get("stages", {}).items():
        for event_id in stage.get("event_ids", []):
            stage_by_event.setdefault(str(event_id), []).append(str(stage_name))
    candidate_list = ''.join(f'<details><summary>{esc(key)} · S{esc(value.get("id", "unknown"))}</summary><p><a href="timeline.html#S{esc(value.get("id", "unknown"))}">Open candidate event</a> ' + ''.join(f'<a href="stages/{quote(name, safe="")}.html">Open exact prompt: {esc(name)}</a> ' for name in stage_by_event.get(str(value.get("id")), [])) + f'</p><pre>{_cite_links(_text(value), by_id, research, "")}</pre></details>' for key, value in model.get("candidates", {}).items())
    overview = (f'<section class="question"><h2>Research question</h2><p>{esc(question)}</p></section><p class="notice-copy">Recorded selection: {esc(tally.get("answer", "unknown"))} · author {esc(winner)} · counts {esc(tally.get("counts", {}))}. Selection is not empirical confirmation.</p>'
                f'<h2>Read selected author and dissent</h2><p class="shortcuts">{shortcuts}</p><h2>Frozen roster</h2><table><thead><tr><th>Justice</th><th>Brief kind</th><th>Ballot</th><th>Brief</th></tr></thead><tbody>{"".join(rows)}</tbody></table><h2>Recorded candidates</h2>{candidate_list}<p><a href="timeline.html">All events</a> · <a href="research.html">Captured research</a> · <a href="stages.html">Prompts and attempts</a> · <a href="print-all.html">Print all nine</a> · <a href="filing.html">Filing snapshot</a></p>')
    pages[f"{runpath}index.html"] = _page("Run overview", overview, rid, "../../assets/library.css", "", dissent)
    groups = []
    for key in sorted({(str(e.get("phase", "unknown")), str(e.get("round", "unknown"))) for e in events}):
        anchor = "phase-" + quote(key[0] + "-round-" + key[1], safe="-")
        groups.append(f'<a href="#{anchor}">{esc(key[0])} / round {esc(key[1])}</a>')
    indexed_events = []
    seen_groups = set()
    for e in events:
        key = (str(e.get("phase", "unknown")), str(e.get("round", "unknown")))
        if key not in seen_groups:
            anchor = "phase-" + quote(key[0] + "-round-" + key[1], safe="-")
            indexed_events.append(f'<h2 id="{anchor}">{esc(key[0])} · round {esc(key[1])}</h2>')
            seen_groups.add(key)
        returns = ''.join(f'<a href="{esc(target)}">Return to citing passage {index + 1}</a> ' for index, target in enumerate(backrefs.get("S" + str(e.get("id")), [])))
        stage_links = ''.join(f'<a href="stages/{quote(name, safe="")}.html">Exact stage prompt: {esc(name)}</a> ' for name in stage_by_event.get(str(e.get("id")), []))
        indexed_events.append(f'<article class="event" id="S{esc(e.get("id"))}"><p class="eyebrow">{esc(e.get("actor", ""))} · {esc(e.get("channel", ""))}</p><h3>{esc(e.get("kind", "event"))} · S{esc(e.get("id"))}</h3><p>{_cite_links(_text(e), by_id, research, "")}</p><p>{returns}{stage_links}</p></article>')
    pages[f"{runpath}timeline.html"] = _page("All events", f'<p>All archived events in source order. Choose a phase and round:</p><p>{" · ".join(groups)}</p>{"".join(indexed_events)}', rid, "../../assets/library.css", "", dissent)
    research_log = '<h2>Research query log and limits</h2><pre>' + esc(json.dumps(model.get("research_log", {}), ensure_ascii=False, indent=2, sort_keys=True)) + '</pre>'
    rhtml = research_log + ''.join(f'<article id="{esc(k)}"><h2>{esc(k)}</h2><p class="eyebrow">Captured excerpt · not independently verified</p><pre>{esc(v.get("text", ""))}</pre><h3>Source metadata</h3><pre>{esc(json.dumps(v.get("metadata", {}), ensure_ascii=False, indent=2, sort_keys=True))}</pre>' + ''.join(f'<a href="{esc(target)}">Return to citing passage {index + 1}</a> ' for index, target in enumerate(backrefs.get(k, []))) + '<p><a href="filing.html">Filing snapshot</a></p></article>' for k,v in research.items())
    pages[f"{runpath}research.html"] = _page("Captured research", rhtml, rid, "../../assets/library.css", "", dissent)
    stages = model.get("stages", {})
    stage_rows = []
    for key, value in stages.items():
        stage_id = _safe_id(key, "stage ID")
        encoded = quote(stage_id, safe="")
        route = f"{runpath}stages/{encoded}.html"
        event_links = ''.join(f'<li><a href="../timeline.html#S{quote(str(event_id))}">S{esc(event_id)} broker event</a></li>' for event_id in value.get("event_ids", []))
        raw_link = f'<p><a href="../raw/{encoded}/index.html">Open warning-labeled raw downloads</a></p>'
        body = (f'<p><a href="../stages.html">All stages</a></p><p>Actor: {esc(value.get("actor", "unknown"))} · family: {esc(value.get("family", "unknown"))}</p><p>Event join rule: {esc(value.get("event_join_rule", "not recorded"))}</p><h2>Broker linkage</h2><ul>{event_links}</ul>'
                f'<h2>Exact frozen prompt</h2><pre>{esc(value.get("prompt", ""))}</pre><h2>Attempts and accepted provenance</h2><pre>{esc(json.dumps({"attempts": value.get("attempts", {}), "accepted": value.get("accepted"), "prompt_sha256": value.get("prompt_sha256"), "prompt_record": value.get("prompt_record")}, ensure_ascii=False, indent=2, sort_keys=True))}</pre>{raw_link}')
        pages[route] = _page(str(key), body, rid, "../../../assets/library.css", "../", dissent)
        stage_rows.append(f'<li><a href="stages/{encoded}.html">{esc(key)}</a> · {esc(value.get("family", "stage"))}</li>')
    pages[f"{runpath}stages.html"] = _page("Prompts and attempts", '<p>Frozen stage prompts, every retained attempt, accepted result and broker links.</p><ul>' + ''.join(stage_rows) + '</ul>', rid, "../../assets/library.css", "", dissent)
    arch = model.get("archive", {})
    filing = ''.join(f'<li><strong>{esc(k.replace("_", " "))}:</strong> {esc(arch.get(k, "unknown"))}</li>' for k in ("notion_readback", "github_repository", "live_gitbook_rendering"))
    pages[f"{runpath}filing.html"] = _page("Filing snapshot", f'<p>Archive-time filing metadata; local integrity does not confirm a destination.</p><ul>{filing}</ul><p><a href="../../process-records/source/process-record.md">Original process record (separate frozen record)</a></p>', rid, "../../assets/library.css", "", dissent)
    pages["process-records/index.html"] = _page("Ordinary process records", '<p>Process records remain separate from chamber runs; no ballots or run classifications are inferred.</p>', rid, "../assets/library.css", "../runs/" + quote(rid) + "/", dissent)
    # Complete print-all page retains all nine paired source texts in roster order.
    all_pairs = ''.join(f'<section><h2>{esc(a)}</h2><h3>Ballot S{_event_id(ballots[a])}</h3><pre>{esc(_text(ballots[a]))}</pre><h3>{esc(_body(briefs[a]).get("kind", "unknown"))} brief S{_event_id(briefs[a])}</h3><pre>{esc(_text(briefs[a]))}</pre></section>' for a in roster if a in ballots and a in briefs)
    research_appendix = ''.join(f'<section><h3>{esc(ident)}</h3><pre>{esc(item.get("text", ""))}</pre><pre>{esc(json.dumps(item.get("metadata", {}), ensure_ascii=False, sort_keys=True, indent=2))}</pre></section>' for ident, item in research.items())
    statement_locators = ''.join(f'<li>S{esc(event.get("id"))} · {esc(event.get("kind"))} / {esc(event.get("actor"))} · forum/events.json events[{index}]</li>' for index, event in enumerate(events))
    print_intro = (f'<p><strong>{esc(WARNING)}</strong> · Model-generated arguments; human disposition pending. Michael is sole author.</p>'
                   f'<h2>Full question</h2><p>{esc(question)}</p><p>Edition: {esc(VERSION)} / {esc(rid)}. Source commit: {esc(model.get("source_commit") or "not supplied")}. Source ARCHIVE.json SHA-256: {esc(model.get("integrity", {}).get("archive_sha256", "not recorded"))}.</p>')
    appendix = '<h2>Citation appendix</h2><p>R IDs identify unverified captured excerpts. Full captured text and recorded metadata follow. S IDs identify statements, not independent sources; the locator list refers to the full offline timeline.</p>' + research_appendix + '<h3>Statement locators</h3><ul>' + statement_locators + '</ul>'
    pages[f"{runpath}print-all.html"] = _page("Print all ballots and briefs", print_intro + all_pairs + appendix, rid, "../../assets/library.css", "", dissent)
    return pages


def _event_id(event: dict | None) -> str:
    return esc(event.get("id", "missing")) if event else "missing"


def build(model: dict, output: Path) -> dict:
    snapshot_time = datetime.now(timezone.utc).isoformat()
    rendered_pages = render(model)
    # Keep generation inside this repository and reject links/reparse points on its path.
    project_root = Path(__file__).resolve().parents[1]
    source_root = Path(model["root"]).absolute()
    cursor = source_root
    while cursor != cursor.parent:
        if _is_link_or_reparse(cursor):
            raise ValueError(f"source path contains link/reparse point: {cursor}")
        cursor = cursor.parent
    source_root = source_root.resolve()
    try:
        source_root.relative_to(project_root)
    except ValueError as exc:
        raise ValueError("run source must stay inside the project") from exc
    archive_path = source_root / "ARCHIVE.json"
    archive_sha256 = hashlib.sha256(archive_path.read_bytes()).hexdigest()
    archive = model.get("archive", {})
    expected_sources = dict(archive.get("files", {}))
    expected_sources.update(archive.get("generated", {}))
    output = Path(output).absolute()
    if ".." in output.parts:
        raise ValueError("output must not contain parent traversal")
    try:
        relative_output = output.relative_to(project_root)
    except ValueError as exc:
        raise ValueError("output must stay inside the project") from exc
    cursor = project_root
    for part in relative_output.parts:
        cursor /= part
        if _is_link_or_reparse(cursor):
            raise ValueError(f"output path contains link/reparse point: {cursor}")
    output = output.resolve()
    output.relative_to(project_root)
    if output.exists():
        raise FileExistsError(f"output must be fresh: {output}")
    output.mkdir(parents=True)
    assets = Path(__file__).with_name("run_library_assets")
    (output / "assets").mkdir()
    css = assets / "library.css"
    (output / "assets/library.css").write_bytes(css.read_bytes())
    for rel, value in rendered_pages.items():
        target = output / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(value, encoding="utf-8", newline="\n")
    # Include only named JSON evidence from declared stage directories; never expose store/.
    source_root = Path(model["root"]).resolve()
    run_id = quote(str(model["run_id"]))
    project_root = source_root.parent.parent.parent
    process_list = []
    supporting_hashes = {}
    ordinary = output / "process-records" / "source"
    ordinary.mkdir(parents=True, exist_ok=True)
    for record in sorted((project_root / "process").glob("*.md")):
        if record.is_file() and not record.is_symlink():
            target = ordinary / record.name
            record_bytes = record.read_bytes()
            target.write_bytes(record_bytes)
            supporting_hashes[f"process/{record.name}"] = hashlib.sha256(record_bytes).hexdigest()
            process_list.append(f'<li><a href="source/{quote(record.name)}">{esc(record.name)}</a></li>')
    process_page = output / "process-records" / "index.html"
    process_page.write_text(_page("Ordinary process records", "<p>These Markdown process records are separate from chamber runs; they have no inferred ballots or run classifications.</p><ul>" + "".join(process_list) + "</ul>", str(model["run_id"]), "../assets/library.css", "../runs/" + run_id + "/", _find_dissent(model)), encoding="utf-8", newline="\n")
    try:
        from scripts.run_receipts import collect_receipts
        receipts = collect_receipts(project_root, str(model["run_id"]))
    except ImportError:
        receipts = []
    receipt_html = ''.join(
        '<article><h2>' + esc(row.get("data", {}).get("destination", "unknown destination")) + '</h2><p>Status: ' + esc(row.get("status", "pending")) + '</p><p>Attempt: ' + esc(row.get("data", {}).get("attempt_id", "unknown")) + '</p><p>Issues: ' + esc(row.get("issues", [])) + '</p><pre>' + esc(json.dumps(row.get("data", {}), ensure_ascii=False, indent=2, sort_keys=True)) + '</pre></article>'
        for row in receipts
    )
    (output / "runs" / run_id / "filing.html").write_text(
        _page("Filing snapshot", '<p>Receipt snapshot generated at ' + esc(snapshot_time) + '. This offline snapshot does not check current destination availability.</p><p>Three destination receipts are independent. Archive metadata is not a destination read-back.</p><ul>' + ''.join(f'<li><strong>{esc(k.replace("_", " "))}:</strong> {esc(model.get("archive", {}).get(k, "pending"))} (legacy archive-time flag; unconfirmed)</li>' for k in ("notion_readback", "github_repository", "live_gitbook_rendering")) + '</ul><h2>Append-only receipt attempts</h2>' + (receipt_html or '<p>No scoped receipt attempts found. All destination status remains pending.</p>'), str(model["run_id"]), "../../assets/library.css", "", _find_dissent(model)), encoding="utf-8", newline="\n")
    for stage_name in model.get("stages", {}):
        source_stage = source_root / "stages" / stage_name
        if not source_stage.is_dir() or _is_link_or_reparse(source_stage):
            raise ValueError(f"missing or unsafe stage directory: {source_stage}")
        base = output / "runs" / run_id / "raw" / quote(stage_name, safe="")
        base.mkdir(parents=True, exist_ok=True)
        links = []
        for entry in source_stage.rglob("*"):
            if _is_link_or_reparse(entry):
                raise ValueError(f"unsafe raw stage entry: {entry}")
        for source_file in sorted(source_stage.rglob("*.json")):
            if _is_link_or_reparse(source_file) or not source_file.is_file():
                raise ValueError(f"unsafe raw stage file: {source_file}")
            rel_inside = source_file.relative_to(source_stage)
            if any(part in {"..", "."} for part in rel_inside.parts):
                raise ValueError(f"unsafe raw stage path: {source_file}")
            destination = base / rel_inside
            destination.parent.mkdir(parents=True, exist_ok=True)
            rel_source = source_file.relative_to(source_root).as_posix()
            raw = source_file.read_bytes()
            expected = expected_sources.get(rel_source)
            if not expected or hashlib.sha256(raw).hexdigest() != expected:
                raise ValueError(f"stage source changed since validation: {rel_source}")
            destination.write_bytes(raw)
            if hashlib.sha256(destination.read_bytes()).hexdigest() != expected:
                raise ValueError(f"copied stage bytes differ from validated source: {rel_source}")
            links.append(f'<li><a download href="{quote(rel_inside.as_posix(), safe="/-._")}">{esc(rel_inside.as_posix())}</a></li>')
        (base / "index.html").write_text(_page("Raw stage downloads", "<p>Original archived stage JSON bytes. Store files are excluded.</p><ul>" + "".join(links) + "</ul>", str(model["run_id"]), "../../../../assets/library.css", "../../", _find_dissent(model)), encoding="utf-8", newline="\n")
    source_hashes = {"files": archive.get("files", {}), "generated": archive.get("generated", {})}
    exact_texts: dict[str, str] = {}
    for event in model.get("events", []):
        exact_texts[f"event:{event.get('id')}"] = _text(event)
    for actor, event in model.get("ballots", {}).items():
        exact_texts[f"ballot:{actor}:S{event.get('id')}"] = _text(event)
    for actor, event in model.get("briefs", {}).items():
        exact_texts[f"brief:{actor}:S{event.get('id')}"] = _text(event)
    for ident, item in model.get("research", {}).items():
        exact_texts[f"research:{ident}"] = str(item.get("text", ""))
    for stage, item in model.get("stages", {}).items():
        exact_texts[f"prompt:{stage}"] = str(item.get("prompt", ""))
    for candidate_id, event in model.get("candidates", {}).items():
        exact_texts[f"candidate:{candidate_id}:S{event.get('id')}"] = _text(event)
    for rel, expected in expected_sources.items():
        source_file = source_root / Path(rel)
        if not source_file.is_file() or hashlib.sha256(source_file.read_bytes()).hexdigest() != expected:
            raise ValueError(f"source changed during edition build: {rel}")
    if hashlib.sha256(archive_path.read_bytes()).hexdigest() != archive_sha256:
        raise ValueError("ARCHIVE.json changed during edition build")
    text_hashes = {rel: hashlib.sha256(path.read_bytes()).hexdigest() for rel, path in _walk(output)}
    manifest = {"built_at_utc": snapshot_time, "generator_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(), "version": VERSION, "run_id": model["run_id"], "source_commit": model.get("source_commit"), "source_files_sha256": source_hashes, "supporting_source_sha256": supporting_hashes, "source_text_sha256": {k: hashlib.sha256(v.encode("utf-8")).hexdigest() for k, v in exact_texts.items()}, "rendered_sha256": text_hashes, "files": sorted(text_hashes)}
    (output / "build-manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return manifest


def _walk(root: Path):
    for path in sorted(root.rglob("*")):
        if path.is_file() and path.name != "build-manifest.json":
            yield path.relative_to(root).as_posix(), path


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--run", default="process/runs/ask-002")
    parser.add_argument("--output", required=True)
    parser.add_argument("--source-commit")
    args = parser.parse_args(argv)
    model = load_run(Path(args.run), source_commit=args.source_commit)
    manifest = build(model, Path(args.output))
    print(json.dumps({"output": str(Path(args.output)), "run_id": manifest["run_id"], "files": len(manifest["files"])}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
