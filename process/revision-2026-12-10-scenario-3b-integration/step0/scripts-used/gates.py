"""Generic draft gates (stage 2+). Usage: python3 gates.py OLD NEW OUTDIR RECEIPT FREEZE
Writes OUTDIR/gates-<newname>.txt: URL audit, footnote order, word counts, token/persona/likelihood check,
sentence diff, history guard. Exit 0 if hard gates pass (URLs in receipt with matching marks, no flagged URLs,
footnotes 1..N in order with defs, likelihood 0, persona sets per branch unchanged, history unchanged)."""
import re, sys, json, os, hashlib
OLD, NEW, OUT, REC, FRZ = sys.argv[1:6]
old = open(OLD, encoding="utf-8").read(); new = open(NEW, encoding="utf-8").read()
rep = []; hard = []
def H(name, ok, detail=""):
    rep.append(f"[{'PASS' if ok else 'FAIL'}] {name} {detail}"); 
    if not ok: hard.append(name)
rec = json.load(open(REC, encoding="utf-8"))
known = {}
for r in rec["refs"]:
    for k in (r.get("url"), r.get("doi") and "https://doi.org/" + r["doi"]):
        if k: known[k.rstrip("/").lower()] = r.get("status") or r.get("verdict")
URL = re.compile(r"https?://[^\s<>()\]|]+")
FLAGS = ["?", "#", "&", "utm_", "ref=", "source=", "srsltid", "gclid", "fbclid", "msclkid", ":~:text="]
AIT = ["chatgpt", "openai", "claude", "anthropic", "gemini", "copilot", "perplexity"]
lines = new.split("\n")
occ = [(i, u.rstrip(".,;")) for i, l in enumerate(lines, 1) for u in URL.findall(l)]
uniq = list(dict.fromkeys(u for _, u in occ))
flagged = [u for u in uniq if any(f in u for f in FLAGS)]
aiurl = [u for u in uniq if any(a in u.lower() for a in AIT)]
notin = [u for u in uniq if u.rstrip("/").lower() not in known]
badmark = []
for i, u in occ:
    st = known.get(u.rstrip("/").lower()); l = lines[i-1]
    m = re.search(re.escape(u) + r".{0,40}?\b(unverified|verified)\b", l)
    if st and m and m.group(1) != st: badmark.append((i, u, m.group(1), st))
rep.append(f"URL audit: {len(occ)} occurrences / {len(uniq)} unique; receipt {REC}")
H("URLs all in receipt", not notin, str(notin))
H("no tracking/fragment flags", not flagged, str(flagged))
rep.append(f"[INFO] URLs naming an AI vendor (allowed only as sources): {aiurl}")
H("marks match receipt", not badmark, str(badmark))
ae = new.index("## Appendix"); reader = new[:ae]
num = list(dict.fromkeys(re.findall(r"\[\^(\d+)\]", reader)))
defs = re.findall(r"^\[\^([^\]]+)\]:", new, re.M)
H("footnotes 1..N in first-use order", num == [str(i) for i in range(1, len(num)+1)], f"N={len(num)} order={' '.join(num)}")
H("every marker defined, every def used", set(num) == set(defs) and len(defs) == len(set(defs)), f"undef={[m for m in num if m not in defs]} unused={[d for d in defs if d not in num]}")
dt = {m.group(1): m.group(2) for m in re.finditer(r"^\[\^(\d+)\]: (.*)$", new, re.M)}
back = [(k, t) for k, v in dt.items() for t in re.findall(r"see note (\d+)", v) if int(t) >= int(k)]
H("'see note N' points to an earlier note", not back, str(back))
nonnum = [m for m in set(re.findall(r"\[\^([^\]\d][^\]]*)\]", new))]
H("no provisional/b-note markers", not nonnum, str(nonnum))
def words(s):
    s = re.sub(r"\[\^[^\]]+\]", "", s); return len([w for w in s.split() if not re.fullmatch(r"[|:\-#*]+", w)])
def readerlayer(t):
    c = t.find("\x60[MICHAEL"); end = t.rfind("\n---", 0, c) if c > 0 else t.index("## Appendix")
    return t[:end]
ro, rn = readerlayer(old), readerlayer(new)
rep.append(f"[INFO] words reader layer old/new: {words(ro)} / {words(rn)}; appendix new: {words(new[ae:])}; pages at 250 w/p: {words(rn)/250:.1f}")
for h in re.findall(r"^#{1,2} .*$", rn, re.M):
    s = rn[rn.index(h)+len(h):]; nx = re.search(r"^#{1,2} ", s, re.M); s = s[:nx.start()] if nx else s
    rep.append(f"   {h[:60]:60} {words(s)}")
P = ["Builders", "Disruptors", "Displaced", "Environmental Critics", "Geopolitical Hawks", "Humanists", "Power Critics", "Safety Community", "Truth Defenders"]
def branch_sets(t):
    out = {}
    for m in re.finditer(r"^## (Branch \w+|Across the branches|Primer)", t, re.M):
        s = t[m.end():]; nx = re.search(r"^## ", s, re.M); s = s[:nx.start()] if nx else s
        out[m.group(1)] = sorted(p for p in P if p in s)
    return out
bo, bn = branch_sets(ro), branch_sets(rn)
for k in sorted(set(bo) | set(bn)):
    same = bo.get(k) == bn.get(k)
    rep.append(f"[{'PASS' if same else 'INFO'}] persona set {k}: {'unchanged' if same else f'old={bo.get(k)} new={bn.get(k)}'}")
for k in [k for k in bo if k.startswith("Branch")]:
    H(f"persona set {k} unchanged", bo.get(k) == bn.get(k))
LIK = ["more likely", "likely", "probably", "inevitabl", "bound to", "will almost", "certainly", "unlikely", "odds", r"\bwill\b"]
lk = {k: len(re.findall(k, rn, re.I)) for k in LIK if re.search(k, rn, re.I)}
H("likelihood words in reader layer = 0", not lk, str(lk))
H("no we/I/our in reader layer", not re.search(r"\b(we|We|our|Our|I)\b", re.sub(r"\x60[^\x60]*\x60", "", rn)), str(re.findall(r"[^.]*\b(?:we|We|our|Our|I)\b[^.]*", rn)[:3]))
CNT = [r"\ball nine\b", r"\bsix of\b", r"\bfour of\b", r"\bmost personas\b", r"\bsharpest\b", r"\bcoalition\b", r"\bmajority\b"]
cn = {k: len(re.findall(k, rn, re.I)) for k in CNT if re.search(k, rn, re.I)}
H("no counting/ranking words", not cn, str(cn))
brit = re.findall(r"\b\w+(?:ised|ising|isation|isations|yse|ysed)\b|\b(?:colour|behaviour|favour|labour|centre|programme|defence|licence)\w*\b", rn)
H("American spelling (heuristic)", not brit, str(brit))
FIX = ["[SUPP]", "not established", "verified", "unverified", "signpost", "the map", "Scenario 3", "Jev", "Dahl"]
for k in FIX: rep.append(f"   token {k!r}: old={ro.count(k)} new={rn.count(k)}")
for p in P: rep.append(f"   name {p}: old={ro.count(p)} new={rn.count(p)}")
def sents(t):
    t = re.sub(r"\[\^\d+\]", "", t)
    return [s.strip() for s in re.split(r"(?<=[.?!])\s+(?=[A-Z\"*(\[\x60])|\n+", t) if s.strip()]
so, sn = set(sents(old)), set(sents(new))
gone = [s for s in sents(old) if s not in sn]; added = [s for s in sents(new) if s not in so]
rep.append(f"[INFO] sentence diff (note markers ignored): {len(gone)} removed/changed, {len(added)} added/changed")
with open(os.path.join(OUT, "sentdiff-" + os.path.basename(NEW) + ".txt"), "w", encoding="utf-8") as f:
    f.write("REMOVED OR CHANGED (old)\n" + "".join(f"- {s}\n" for s in gone) + "\nADDED OR CHANGED (new)\n" + "".join(f"+ {s}\n" for s in added))
bad = []
for ln in open(FRZ, encoding="utf-8"):
    m = re.match(r"^([0-9a-f]{64})  (\S.*)$", ln.strip())
    if not m: continue
    p = m.group(2)
    if not os.path.exists(p): bad.append((p, "missing")); continue
    if hashlib.sha256(open(p, "rb").read()).hexdigest() != m.group(1): bad.append((p, "changed"))
H("history guard (all frozen inputs unchanged)", not bad, str(bad))
out = os.path.join(OUT, "gates-" + os.path.basename(NEW) + ".txt")
open(out, "w", encoding="utf-8").write(f"Gates for {NEW} vs {OLD}\n" + "\n".join(rep) + f"\n\nHARD FAILS: {hard}\n")
print(open(out, encoding="utf-8").read()); sys.exit(1 if hard else 0)
