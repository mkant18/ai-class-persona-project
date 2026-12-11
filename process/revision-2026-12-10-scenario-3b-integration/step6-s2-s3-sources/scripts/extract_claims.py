#!/usr/bin/env python3
"""Stage 2 extraction helper: read-only claim harvest for Scenarios 2 and 3.

Reads the frozen memo generations and the unified-belief sheets, cuts the
Shock 2 / Shock 3 / stress-question sections, and emits every sentence that
carries a persona-local citation token (E1-E9, N1-N12, R1-R8, X1, L1, S1-S2,
H1, MR16, FRCP26, HEPPNER, E9d, E10) with the token resolved to the registry
S-ID.

No network, no writes outside the run folder. Output is a JSON list of
{scenario, source, persona, gen, file, line, token, text}.

Persona-local token numbers are NOT portable: each persona's refs.json maps
its own tokens. This helper resolves tokens per (persona, generation) file and
then maps the resolved reference to the global S-ID by URL/DOI/title.
"""

import json
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))

EXP = os.path.join(ROOT, "process", "setup-2026-12-08-shocks-exploratory")
V4 = os.path.join(ROOT, "process", "setup-2026-12-10-scenario-3b-persona-input", "edited")
SHEETS = os.path.join(ROOT, "writing", "deliverable", "unified-beliefs")

PERSONAS = [
    "builders", "displaced", "disruptors", "environmental-critics",
    "geopolitical-hawks", "humanists", "power-critics", "safety-community",
    "truth-defenders",
]

# --- global registry: canonical URL/DOI/title match ------------------------
# Ordered; first match wins. Matched on lowercased url, else doi, else title.
CANON = [
    ("S01", ["americanbar.org/groups/professional_responsibility/resources/ethics/faq/formal_opinions/formal-opinion-512",
             "americanbar.org/groups/professional_responsibility/resources/ethics_community_resources/ethics-opinion-letter-editor",
             "americanbar.org/groups/business_law/resources/business-law-today/2024/07/aba-issues-first-formal-opinion-guiding-lawyers-use-ai"]),
    ("S02", ["10.1093/jla/laae003"]),
    ("S03", ["crosby.ai/blog/ai-agent-insurance", "crosbylegal.com/blog/ai-agent-insurance"]),
    ("S04", ["nalp2026perspectiveslawstudentrec"]),
    ("S05", ["nalp.org/0526research"]),
    ("S06", ["lffi-q3-2026-expense-pressure"]),
    ("S07", ["jev-decision-models"]),
    ("S08", ["law-firms-thrive-as-demand-and-worked-rates-increase"]),
    ("S09", ["nationaljurist.com/nalp-report-law-student-recruiting-moves-earlier"]),
    ("S10", ["nationaljurist.com/entry-level-associate-hires-exceed-lateral-hires"]),
    ("S11", ["10.1126/science.aba3758"]),
    ("S12", ["aclanthology.org/p19-1355"]),
    ("S13", ["arxiv.org/abs/2304.03271"]),
    ("S14", ["10.1145/3630106.3658542", "arxiv.org/abs/2311.16863"]),
    ("S15", ["10.1177/0309132516662147"]),
    ("S16", ["thomson-reuters-launches-thomson-its-own-proprietary-llm"]),
    ("S17", ["study-estimates-2-of-federal-court-opinions"]),
    ("S18", ["its-no-hallucination-ai-generated-errors-persist"]),
    ("S19", ["10.1007/s40979-023-00146-z", "arxiv.org/abs/2306.15666"]),
    ("S20", ["10.1080/03007995.2024.2310086"]),
    ("S21", ["acc.com/sites/default/files/2024-08/2024.07.29-aba-formal-opinion-512.pdf"]),
    ("S22", ["lawnext.com/wp-content/uploads/2024/07/aba-formal-opinion-512.pdf"]),
    ("S23", ["techcrunch.com/2025/06/17/sequoia-backed-crosby"]),
    ("S24", ["lawsitesblog.com/2024/07/in-first-ethics-ruling-on-gen-ai"]),
    ("S25", ["finance.yahoo.com/technology/ai/articles/testudo-provides-ai-agent-insurance"]),
    ("S26", ["artificiallawyer.com/2026/11/10/crosby-insures-paralegal-agents-interview"]),
    ("S27", ["reinsurancene.ws/testudo-provides-ai-agent-insurance-to-ai-native-law-firm-crosby"]),
    ("S28", ["insurancebusinessmag.com"]),
    ("S29", ["blog.tmcnet.com/rich-tehrani"]),
    ("S30", ["jdsupra.com/legalnews/stepping-up-to-the-plate-lawyer-duties-1693734"]),
    ("S31", ["jdsupra.com/legalnews/malpractice-insurance-for-ai-errors-3517803"]),
    ("S32", ["jdjournal.com/2026-12-05/nalp-summer-associate-offers-rise"]),
    ("S33", ["jdjournal.com/2026-11-30/q3-2026-law-firm-demand-rising-expenses"]),
    ("S34", ["techtimes.com/articles/327111"]),
    ("S35", ["dig-in.com/news/insurers-using-ai-agents"]),
    ("S36", ["azcourts.gov/cld/alternative-business-structure"]),
    ("S37", ["abovethelaw.com/2026/03/the-heppner-and-warner-rulings"]),
    ("S38", ["abovethelaw.com/2026/02/does-asking-chatgpt-a-legal-question"]),
    ("S24", ["lawnext.com/2024/07/in-first-ethics-ruling-on-gen-ai"]),
    ("S39", ["lawnext.com/2025/02/a-compendium-of-legal-ethics-opinions-on-gen-ai"]),
    ("S40", ["lawnext.com/2020/08/arizona-is-first-state-to-eliminate-ban-on-nonlawyer-ownership"]),
    ("S41", ["lawnext.com/2025/06/five-years-after-reform-stanford-study"]),
    ("S42", ["lawnext.com/2021/05/utah-sandbox-oks-two-programs"]),
    ("S43", ["lawnext.com/2025/11/norm-ai-raises-50-million"]),
    ("S44", ["lawnext.com/2026/07/lawnext-from-product-to-practice"]),
    ("S45", ["lawnext.com/2025/01/report-from-thomson-reuters-and-georgetown-law"]),
    ("S46", ["abovethelaw.com/2026/12/the-10th-circuits-new-ai-rules"]),
    ("S47", ["abovethelaw.com/2026/10/content-and-context-matter-when-your-clients-use-ai"]),
    ("S48", ["jdsupra.com/legalnews/ai-conversations-are-becoming-5582306"]),
    ("S49", ["jdsupra.com/legalnews/texas-courts-strengthen-filing-6721014"]),
    ("S50", ["10.1093/qje/qjae044"]),
    ("S51", ["10.56201/jlgp.vol.10.no3.2025.pg150.176"]),
    ("S52", ["rule_1_6_confidentiality_of_information"]),
    ("S53", ["law.cornell.edu/rules/frcp/rule_26"]),
    ("S54", ["gov.uscourts.nysd.652138", "gov.uscourts.nysd.652137"]),
    ("S55", ["courtlistener.com/docket/71872024"]),
    ("S56", ["courtlistener.com/opinion/11085399"]),
    ("S57", ["gov.uscourts.mied.379552.94"]),
    ("S58", ["courtlistener.com/opinion/11096752"]),
    ("S59", ["morgan_v._v2x"]),
    ("S60", ["tate_group_v"]),
    ("S61", ["masslawyersweekly.com/files/2026/07/09-070-26.pdf"]),
    ("S62", ["nixonpeabody.com/insights/alerts/2026/07/29/lessons-from-shealy"]),
    ("S63", ["harvardlawreview.org/blog/2026/03/united-states-v-heppner"]),
    ("S64", ["gibsondunn.com/ai-privilege-waivers-sdny-rules-against-privilege-protection"]),
    ("S65", ["news.bloomberglaw.com/legal-exchange-insights-and-commentary/courts-reject-ai-waiver-rule"]),
]

# Titles that carry no URL in some receipts.
CANON_TITLE = [
    ("S01", ["formal opinion 512"]),
    ("S02", ["large legal fictions"]),
    ("S03", ["building safer lawyer agents", "ai agent insurance"]),
    ("S04", ["law-student recruiting", "law student recruiting", "perspectives on 2025 law student recruiting"]),
    ("S05", ["lateral hiring"]),
    ("S06", ["law firm financial index", "lffi"]),
    ("S07", ["jev"]),
    ("S14", ["power hungry processing"]),
    ("S11", ["recalibrating global data center"]),
    ("S12", ["energy and policy considerations"]),
    ("S13", ["thirsty"]),
    ("S15", ["cloud geographies"]),
    ("S54", ["heppner"]),
    ("S57", ["warner"]),
    ("S59", ["morgan"]),
]

# Packet-sheet token fallback: the frozen packet defines E1-E8 for all personas, so a
# persona-local E-number that its own receipt does not carry still resolves through
# the packet (used by power-critics, safety-community and the supplement).
PACKET = {"E1": "S01", "E2": "S02", "E3": "S03", "E4": "S04", "E5": "S05",
          "E6": "S06", "E7": "S07", "E8": "S23", "L1": "S14"}

TOKEN_RE = re.compile(
    r"(?<![A-Za-z0-9])("
    r"E(?:9?d|[1-9])|N(?:1[0-2]|[1-9])|R[1-8]|X1|L1|S[12]|H1|MR16|FRCP26|HEPPNER|E9d"
    r")(?![A-Za-z0-9])"
)


def load_refs(path):
    try:
        with open(path, encoding="utf-8") as handle:
            data = json.load(handle)
    except (OSError, ValueError):
        return []
    if isinstance(data, dict):
        data = data.get("refs") or []
    return [ref for ref in data if isinstance(ref, dict)]


def resolve_ref(ref):
    url = (ref.get("url") or "").lower()
    doi = (ref.get("doi") or "").lower()
    title = (ref.get("title") or "").lower()
    for sid, keys in CANON:
        for key in keys:
            if key in url or key in doi:
                return sid
    for sid, keys in CANON_TITLE:
        for key in keys:
            if key in title:
                return sid
    return None


def build_maps():
    """(persona, gen) -> {token: S-ID}, plus unmatched for the report."""
    maps, unmatched = {}, []
    for persona in PERSONAS:
        entries = [
            ("pass2", os.path.join(EXP, "pass2-portable", persona, "refs.json")),
            ("edited", os.path.join(EXP, "edited", persona, "refs.json")),
            ("supp", os.path.join(EXP, "supplement", persona, "refs.json")),
            ("v4", os.path.join(V4, persona, "refs-v4.json")),
            ("v4", os.path.join(V4, persona, "receipt-v4.json")),
        ]
        for gen, path in entries:
            for ref in load_refs(path):
                token = (ref.get("id") or "").strip()
                if not token:
                    continue
                sid = resolve_ref(ref)
                if sid:
                    maps.setdefault((persona, gen), {}).setdefault(token, sid)
                else:
                    unmatched.append((persona, gen, token, ref.get("title"), ref.get("url"), ref.get("doi")))
    # pass2 truth-defenders has its own folder
    for ref in load_refs(os.path.join(EXP, "pass2-portable-truth-defenders", "truth-defenders", "refs.json")):
        token = (ref.get("id") or "").strip()
        sid = resolve_ref(ref)
        if sid:
            maps.setdefault(("truth-defenders", "pass2"), {}).setdefault(token, sid)
    return maps, unmatched


SHOCK2_HEAD = re.compile(r"^#{2,3} .*(shock 2|2a|2b)", re.I)
SHOCK3_HEAD = re.compile(r"^#{2,3} .*(shock 3|3a|3b|3c|stress)", re.I)
STOP_HEAD = re.compile(r"^#{2,3} (citations|methods|what changed|unreconciled|cross-generation|standing|tensions|verification|evidence marks|reconciliation)", re.I)


def memo_sections(path):
    """Return list of (scenario, heading, line_no, body_text)."""
    with open(path, encoding="utf-8") as handle:
        lines = handle.readlines()
    out = []
    scenario = "S3" if "memo-v4" in path else None  # the v4 round argued branch 3b only
    for i, line in enumerate(lines, 1):
        if line.startswith("#"):
            if line.startswith("## "):
                head = line.strip()
                if SHOCK2_HEAD.search(head):
                    scenario = "S2"
                elif SHOCK3_HEAD.search(head):
                    scenario = "S3"
                elif STOP_HEAD.search(head):
                    scenario = None
                elif "memo-v4" in path:
                    scenario = "S3"
            continue
        if scenario:
            out.append((scenario, path, i, line))
    return out


SENT_SPLIT = re.compile(r"(?<=[.!?])\s+(?=[A-Z(\[\"“])")


def sentences(text):
    clean = re.sub(r"\s+", " ", text).strip()
    if not clean:
        return []
    return [s.strip() for s in SENT_SPLIT.split(clean) if s.strip()]


def main():
    maps, unmatched = build_maps()
    rows = []
    missing = []

    memo_paths = []
    for persona in PERSONAS:
        memo_paths.append((persona, "pass2", os.path.join(EXP, "pass2-portable", persona, "memo.md")))
        memo_paths.append((persona, "edited", os.path.join(EXP, "edited", persona, "memo.md")))
        memo_paths.append((persona, "supp", os.path.join(EXP, "supplement", persona, "memo.md")))
        memo_paths.append((persona, "v4", os.path.join(V4, persona, "memo-v4.md")))
    memo_paths = [(p, g, x) for (p, g, x) in memo_paths if not (p == "truth-defenders" and g == "pass2")]
    memo_paths.append(("truth-defenders", "pass2", os.path.join(EXP, "pass2-portable-truth-defenders", "truth-defenders", "memo.md")))
    memo_paths = [(p, g, x) for (p, g, x) in memo_paths if not (p == "truth-defenders" and g == "pass1")]
    # pass1 (local Qwen) memos: flat folder
    for persona in PERSONAS:
        memo_paths.append((persona, "pass1", os.path.join(EXP, "pass1", "round1", persona + ".md")))
    memo_paths = [x for x in memo_paths if not (x[0] == "truth-defenders" and x[1] == "pass1")]
    memo_paths.append(("truth-defenders", "pass1", os.path.join(EXP, "pass1-truth-defenders-100turns", "round1", "truth-defenders.md")))

    # unified-belief sheets: Shock 2 / Shock 3 / stress regions
    sheet_ranges = {
        "builders": [("S2", 35, 48), ("S3", 49, 74)],
        "displaced": [("S2", 69, 104), ("S3", 105, 175)],
        "disruptors": [("S2", 60, 91), ("S3", 92, 149)],
        "environmental-critics": [("S2", 55, 80), ("S3", 81, 138)],
        "geopolitical-hawks": [("S2", 59, 92), ("S3", 93, 153)],
        "humanists": [("S2", 57, 84), ("S3", 85, 135)],
        "power-critics": [("S2", 61, 90), ("S3", 91, 148)],
        "safety-community": [("S2", 67, 98), ("S3", 99, 159)],
        "truth-defenders": [("S2", 51, 71), ("S3", 72, 113)],
    }
    sheet_rows = []
    for persona, ranges in sheet_ranges.items():
        path = os.path.join(SHEETS, persona + ".md")
        if not os.path.exists(path):
            missing.append(("sheet", persona, "sheet", path))
            continue
        with open(path, encoding="utf-8") as handle:
            lines = handle.readlines()
        tokenmap = dict(maps.get((persona, "edited"), {}))
        tokenmap.update(maps.get((persona, "v4"), {}))
        for scenario, start, end in ranges:
            for line_no in range(start, min(end, len(lines)) + 1):
                line = lines[line_no - 1]
                if line.startswith("#"):
                    continue
                for sent in sentences(line):
                    for token in sorted(set(TOKEN_RE.findall(sent))):
                        sid = tokenmap.get(token)
                        by_packet = False
                        if not sid and token in PACKET:
                            sid = PACKET[token]
                            by_packet = True
                        if not sid:
                            missing.append(("sheet-token", persona, scenario, token))
                            continue
                        sheet_rows.append({
                            "scenario": scenario,
                            "source": sid,
                            "persona": persona,
                            "gen": "sheet",
                            "file": os.path.relpath(path, ROOT),
                            "line": line_no,
                            "token": token,
                            "packet_convention": by_packet,
                            "text": sent[:900],
                        })
    rows.extend(sheet_rows)

    # position cards. Two formats: pipe tables (per-source locator rows) and
    # bullet "Sources cited" entries. Both are harvested per scenario section.
    CARD = os.path.join(ROOT, "process", "revision-2026-12-10-scenario-3b-integration", "step4-s2-s3-cards")
    card_rows = []
    CARD_HEAD = re.compile(r"^#{2,3} .*(2a|2b|3a|3b|3c|stress)", re.I)
    for persona in PERSONAS:
        path = os.path.join(CARD, persona + ".md")
        if not os.path.exists(path):
            continue
        tokenmap = dict(maps.get((persona, "edited"), {}))
        tokenmap.update(maps.get((persona, "v4"), {}))
        scenario = None
        with open(path, encoding="utf-8") as handle:
            lines = handle.readlines()
        for line_no, line in enumerate(lines, 1):
            if line.startswith("#"):
                m = CARD_HEAD.search(line)
                if m:
                    key = m.group(1).lower()
                    scenario = "S2" if key in ("2a", "2b") else "S3-stress" if key == "stress" else "S3"
                else:
                    scenario = None
                continue
            if not scenario:
                continue
            text = None
            if line.startswith("|"):
                cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
                if not cells or cells[0].lower() in ("id", "---") or cells[0].startswith("---"):
                    continue
                head = cells[0]
                text = " | ".join(cells)
            elif line.startswith("- ") and TOKEN_RE.match(line[2:]) or line.startswith("  - ") and TOKEN_RE.match(line[4:]):
                text = line.strip(" -\n")
                head = text
            elif "Sources cited" in line or "Sources for this branch" in line:
                continue
            else:
                continue
            tokens = []
            for candidate in re.findall(r"\b(?:E(?:9?d|[1-9])|N(?:1[0-2]|[1-9])|R[1-8]|X1|L1|S[12]|H1|MR16|FRCP26)\b", head):
                if candidate not in tokens:
                    tokens.append(candidate)
            for token in tokens[:3]:
                if token in ("S1", "S2", "S3", "R4"):
                    # dossier / receipt locators in card text, not sources
                    continue
                sid = tokenmap.get(token)
                by_packet = False
                if not sid and token in PACKET:
                    sid = PACKET[token]
                    by_packet = True
                if not sid:
                    missing.append(("card-token", persona, token))
                    continue
                card_rows.append({
                    "scenario": scenario,
                    "source": sid,
                    "persona": persona,
                    "gen": "card",
                    "file": os.path.relpath(path, ROOT),
                    "line": line_no,
                    "token": token,
                    "packet_convention": by_packet,
                    "text": text[:900],
                })
    rows.extend(card_rows)

    for persona, gen, path in memo_paths:
        if not os.path.exists(path):
            missing.append(("memo", persona, gen, path))
            continue
        tokenmap = maps.get((persona, gen), {})
        # pass1 memos carry the packet tokens only
        if gen == "pass1":
            tokenmap = maps.get((persona, "pass2"), {})
        for scenario, file, line_no, line in memo_sections(path):
            for sent in sentences(line):
                tokens = sorted(set(TOKEN_RE.findall(sent)))
                for token in tokens:
                    sid = tokenmap.get(token)
                    by_packet = False
                    if not sid and token in PACKET:
                        sid = PACKET[token]
                        by_packet = True
                    if not sid:
                        missing.append(("token", persona, gen, token))
                        continue
                    rows.append({
                        "scenario": scenario,
                        "source": sid,
                        "persona": persona,
                        "gen": gen,
                        "file": os.path.relpath(file, ROOT),
                        "line": line_no,
                        "token": token,
                        "packet_convention": by_packet,
                        "text": sent[:900],
                    })

    with open(os.path.join(os.path.dirname(__file__), "..", "memo-claims-raw.json"), "w", encoding="utf-8") as handle:
        json.dump(rows, handle, indent=1, ensure_ascii=False)
    counts = {}
    for row in rows:
        counts[row["source"]] = counts.get(row["source"], 0) + 1
    print(json.dumps(counts, indent=1))
    print("rows", len(rows))
    print("unmatched refs", len(unmatched))
    for item in sorted(set(unmatched)):
        print("  UNMATCHED", item)
    print("missing", len(missing))
    for item in sorted(set(missing))[:40]:
        print("  MISSING", item)


if __name__ == "__main__":
    sys.exit(main())
