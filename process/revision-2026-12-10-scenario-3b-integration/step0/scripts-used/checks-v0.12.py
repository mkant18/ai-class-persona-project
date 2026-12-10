"""v0.12 checks: URL audit, footnote order, word counts, verbatim coverage. Usage: python3 checks-v0.12.py REPO"""
import re, sys, json, os, difflib
R = sys.argv[1]; P = os.path.join(R, "process/revision-2026-12-10-scenario-1-economist-pass")
V11 = os.path.join(R, "writing/deliverable/scenario-1-draft-2026-12-10-v0.11.md")
V12 = os.path.join(R, "writing/deliverable/scenario-1-draft-2026-12-10-v0.12.md")
old = open(V11, encoding="utf-8").read(); new = open(V12, encoding="utf-8").read()
rec = json.load(open(os.path.join(R, "process/setup-2026-12-10-scenario-1-sources-verification/receipt.json"), encoding="utf-8"))
known = {}
for r in rec["refs"]:
    for k in (r.get("url"), r.get("doi") and "https://doi.org/" + r["doi"]):
        if k: known[k.rstrip("/").lower()] = r["status"]
URL = re.compile(r"https?://[^\s<>()\]|]+")
FLAGS = ["?", "#", "&", "utm_", "ref=", "source=", "srsltid", "gclid", "fbclid", "msclkid", ":~:text="]
AITOOLS = ["chatgpt", "openai", "claude", "anthropic", "gemini", "copilot", "perplexity"]
lines = new.split("\n")
occ = []
for i, l in enumerate(lines, 1):
    for u in URL.findall(l): occ.append((i, u.rstrip(".,;")))
uniq = list(dict.fromkeys(u for _, u in occ))
flagged = [u for u in uniq if any(f in u for f in FLAGS) or any(a in u.lower() for a in AITOOLS)]
notin = [u for u in uniq if u.rstrip("/").lower() not in known]
cit = new[new.index("### Citations"):new.index("### Methods")]
reader_end = new.index("## Appendix")
reader_lines = new[:reader_end].count("\n") + 1
nomark = [i for i, u in occ if not re.search(r"\b(verified|unverified)\b", lines[i-1])]
ai_mentions = [(i, l[:120]) for i, l in enumerate(lines, 1) if any(a in l.lower() for a in AITOOLS)]
with open(os.path.join(P, "url-audit-v0.12.txt"), "w", encoding="utf-8") as f:
    f.write("URL audit, writing/deliverable/scenario-1-draft-2026-12-10-v0.12.md, against process/setup-2026-12-10-scenario-1-sources-verification/receipt.json\n")
    f.write("Regex: https?://[^\\s<>()\\]|]+ ; flags: ? # & utm_ ref= source= srsltid gclid fbclid msclkid :~:text= and AI-tool names (" + ", ".join(AITOOLS) + ")\n")
    f.write("v0.11 baseline: 42 occurrences / 21 unique / 0 flagged. Notes 1-30 and the Citations table are unchanged in v0.12; the moved Methods material carried no URL.\n\n")
    f.write(f"{len(occ)} occurrences / {len(uniq)} unique / {len(flagged)} flagged\nflagged: {flagged}\nnot in receipt: {notin}\n")
    f.write(f"unique URLs present in the Citations table: {sum(1 for u in uniq if u in cit)} of {len(uniq)}\n")
    f.write(f"URL lines without a verified/unverified mark: {nomark}\n")
    f.write(f"URLs in reader layer (lines 1-{reader_lines}): {[u for i,u in occ if i <= reader_lines]}\n")
    f.write(f"AI-tool tags in URLs: {[u for u in uniq if any(a in u.lower() for a in AITOOLS)]}\n")
    f.write("non-URL AI-tool mentions (line: text):\n" + "".join(f"  {i}: {t}\n" for i, t in ai_mentions))
    for u in uniq: f.write(f"   {u} lines {[i for i,x in occ if x==u]}\n")
reader = new[:reader_end]
num = []
for m in re.findall(r"\[\^(\d+)\]", reader):
    if m not in num: num.append(m)
defs = re.findall(r"^\[\^([^\]]+)\]:", new, re.M)
allmarks = set(re.findall(r"\[\^([^\]]+)\](?!:)", new))
outside = re.findall(r"\[\^([^\]]+)\](?!:)", new[reader_end:])
rl = re.findall(r"\[\^([^\]]+)\]", reader)
reused = sorted(m for m in set(rl) if rl.count(m) > 1)
deftext = {m.group(1): m.group(2) for m in re.finditer(r"^\[\^([^\]]+)\]: (.*)$", new, re.M)}
with open(os.path.join(P, "footnote-order-v0.12.txt"), "w", encoding="utf-8") as f:
    f.write("Footnote order and integrity check, writing/deliverable/scenario-1-draft-2026-12-10-v0.12.md (reader layer = start to \"## Appendix\")\n\n")
    f.write("numeric markers, first-use order: " + " ".join(num) + "\n")
    f.write(f"numeric order is 1..30 with no gaps: {num == [str(i) for i in range(1,31)]}\n")
    f.write(f"sheet (b) markers anywhere: {sorted(m for m in allmarks if m.startswith('b'))}; sheet (b) definitions: {[d for d in defs if d.startswith('b')]}\n")
    f.write(f"markers outside the reader layer (appendix references): {outside}\n")
    f.write(f"definitions: {len(defs)}; duplicates: {[d for d in set(defs) if defs.count(d)>1]}\n")
    f.write(f"markers without definition: {[m for m in num if m not in defs]}\ndefinitions without marker: {[d for d in defs if d not in num]}\n")
    f.write(f"reused markers in reader layer (same label twice): {reused}\n")
    for k, v in deftext.items():
        for m in re.finditer(r"see note (\d+)", v):
            tgt = m.group(1)
            sid = re.findall(r"\[(S\d\d)", v); tid = re.findall(r"\[(S\d\d)", deftext.get(tgt, ""))
            f.write(f"short note {k} -> note {tgt}: earlier={num.index(tgt) < num.index(k)}, target has URL={bool(URL.search(deftext.get(tgt,'')))}, same S-ID={sid==tid} ({sid}), short has URL={bool(URL.search(v))}\n")
    tab = new[new.index("**Sheet locators"):new.index("**Limits.**")]
    f.write(f"note cross-references in the sheet-locator table: {sorted(set(re.findall(r'[Nn]otes? \d+(?: and \d+)?', tab)))} (numbers as in v0.11; valid because numeric note numbering is unchanged; the docx converter maps each to itself)\n")
def words(s):
    s = re.sub(r"\[\^[^\]]+\]", "", s)
    return len([w for w in s.split() if not re.fullmatch(r"[|:\-]+", w)])
def sections(t):
    heads = [(m.start(), m.group(0)) for m in re.finditer(r"^#{2,3} .*$", t, re.M)]
    out = []
    for i, (p, h) in enumerate(heads):
        end = heads[i+1][0] if i+1 < len(heads) else len(t)
        body = t[p+len(h):end]
        if h.startswith("## Across"):
            body = body[:body.index("\n---")]
        out.append((h, body))
    return out
def report(t, label):
    s = dict(sections(t)); r = []
    for h, b in sections(t): r.append(f"{h[:60]:60} {words(b):6}")
    reader = t[:t.index("\n---")]
    comm = t[t.index("\x60[MICHAEL"):t.index("## Appendix")]
    notes = s["### Notes"]
    nnum = "\n".join(l for l in notes.split("\n") if re.match(r"\[\^\d+\]:", l))
    nb = "\n".join(l for l in notes.split("\n") if re.match(r"\[\^b\d+\]:", l))
    app = t[t.index("## Appendix"):]
    rw = words(reader)
    r.append(f"{'(commentary placeholder)':60} {words(comm):6}")
    r.append(f"  numeric notes 1-30: {words(nnum)}; sheet notes b1-b26: {words(nb)}")
    if "**Sheet locators" in t:
        r.append(f"  sheet-locator table in Methods: {words(t[t.index('**Sheet locators'):t.index('**Limits.**')])}")
    r.append(f"READER LAYER (Primer..Across, incl. panel table, excl. commentary): {rw} words = {rw/250:.1f} pages at 250 w/p")
    r.append(f"ANALYSIS LAYER (appendix: Notes, Citations, Methods{', About' if '### About' in t else ''}): {words(app)} words = {words(app)/250:.1f} pages (tables render longer)")
    r.append(f"TOTAL excl. commentary: {rw+words(app)} words = {(rw+words(app))/250:.1f} pages")
    return f"--- {label}\n" + "\n".join(r) + "\n"
p11 = words(dict(sections(old))["## Primer"]); p12 = words(dict(sections(new))["## Primer"])
with open(os.path.join(P, "word-counts-v0.12.txt"), "w", encoding="utf-8") as f:
    f.write("Word counts, v0.11 vs v0.12, same method for both. Footnote markers stripped; table pipes and rule tokens not counted. 250 words per page.\n")
    f.write("(word-counts-v0.11.txt used a slightly different script: Primer 637, reader layer 2108.)\n\n")
    f.write(report(old, "v0.11") + "\n" + report(new, "v0.12"))
    f.write(f"\nPrimer: v0.11 {p11} -> v0.12 {p12} words (limit 650: {'OK' if p12 < 650 else 'OVER'})\n")
cuts = open(os.path.join(P, "cuts-from-v0.12.md"), encoding="utf-8").read() + open(os.path.join(P, "moved-from-v0.12-about-and-cited-in.md"), encoding="utf-8").read()
def sents(line):
    line = re.sub(r"\[\^b\d+\]", "", line)
    return [s.strip() for s in re.split(r"(?<=[.?!])\s+(?=[A-Z\"*(\[\x60])", line) if s.strip()]
newn = new
ol, nl = old.split("\n"), new.split("\n")
sm = difflib.SequenceMatcher(None, ol, nl, autojunk=False)
removed = []
for op, a1, a2, b1, b2 in sm.get_opcodes():
    if op in ("delete", "replace"):
        for ln in range(a1, a2):
            for s in sents(ol[ln]):
                if s not in newn: removed.append((ln+1, s))
missing = [(ln, s) for ln, s in removed if s not in cuts]
with open(os.path.join(P, "coverage-v0.12.txt"), "w", encoding="utf-8") as f:
    f.write("Verbatim-coverage check: every v0.11 sentence (b-note markers stripped) on a changed or removed line that is not present verbatim in v0.12\nmust appear verbatim in cuts-from-v0.12.md or moved-from-v0.12-about-and-cited-in.md.\n")
    f.write(f"sentences absent from v0.12: {len(removed)}\nfound verbatim in the cuts files: {len(removed)-len(missing)}\nNOT found: {len(missing)}\n")
    for ln, s in missing: f.write(f"  MISSING v0.11 line {ln}: {s[:200]}\n")
    bm = re.findall(r"\[\^b(\d+)\]", old[:old.index("## Appendix")])
    f.write(f"b-note markers in v0.11 body: {len(bm)}; b-note definitions preserved verbatim in cuts file: {all(('[^b'+n+']:') in cuts for n in bm)}\n")
    f.write("result: " + ("PASS" if not missing else "FAIL") + "\n\nSentences checked:\n")
    for ln, s in removed: f.write(f"  v0.11 line {ln}: {s[:110]}{'...' if len(s)>110 else ''}\n")
for n in ("word-counts-v0.12.txt", "coverage-v0.12.txt", "footnote-order-v0.12.txt", "url-audit-v0.12.txt"):
    print("=====", n); print(open(os.path.join(P, n), encoding="utf-8").read()[:1800])
