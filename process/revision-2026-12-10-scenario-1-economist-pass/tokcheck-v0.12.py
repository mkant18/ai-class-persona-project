"""Token/marker comparison, v0.11 -> v0.12 (adapted from tokcheck-v0.11.py). Reader layer = '## Primer' to the rule before the commentary block.
Usage: python3 tokcheck-v0.12.py OLD NEW.
Expected changes (approved cuts 1, 2, 4-7; cut 3 skipped):
  - commentary block identical: True (not touched).
  - 'signpost' -1 (cut 5 removes the six-questions paragraph, which defined it).
  - 'verified' unchanged in lowercase; the capitalised '"Verified" means' clause goes (cut 4), not counted by this case-sensitive token.
  - b-note markers 26 -> 0 (cut 2); numeric note markers unchanged.
  - [SUPP] 12, 'not established' 4, likelihood words 0, persona-name counts per branch unchanged (cut 6 keeps 'Truth Defenders'; cut 7 trims touch no name).
  - headings in the reader layer unchanged; appendix heading drops 'draft history' (cut 1)."""
import re, sys
from collections import Counter
PERSONAS = ["Builders", "Disruptors", "Displaced", "Environmental Critics", "Geopolitical Hawks", "Humanists", "Power Critics", "Safety Community", "Truth Defenders"]
FIXED = ["[SUPP]", "[COVERAGE SUPPLEMENT]", "not established", "resolver-verified", "outside the frozen sheet", "Dahl et al.", "Dahl and colleagues", "ABA Formal Opinion 512", "L1", "verified", "unverified", "E1", "E2", "E3", "E4", "E5", "E6", "E7", "World A", "signpost", "falsified", "Jev", "not in", "Scenario 3", "the map", "residency", "this document", "all nine", "All nine", "every persona"]
LIKELIHOOD = ["more likely", "likely", "probably", "inevitabl", "bound to", "will almost", "certainly", "unlikely", "odds", r"\bwill\b"]
def parts(path):
    t = open(path, encoding="utf-8").read()
    a = t.index("## Primer")
    c = t.index("`[MICHAEL COMMENTARY")
    if "## Appendix" in t:
        reader = t[a:t.index("---", t.index("## Across the branches"))]
        comm = t[c:t.index("## Appendix")]
    else:
        reader = t[a:t.index("## Notes")]
        comm = t[c:]
    reader = re.sub(r"## The panel.*?From each persona's v0.1 card\.", "", reader, flags=re.S)  # panel table handled separately
    return t, reader, comm
def count(text, toks): return Counter({k: len(re.findall(re.escape(k), text)) for k in toks})
ot, oa, oc = parts(sys.argv[1]); nt, na, nc = parts(sys.argv[2])
print("commentary block identical:", oc.strip() == nc.strip(), "(expected True)")
print("b-note markers in reader layer old/new:", len(re.findall(r"\[\^b\d+\]", oa)), len(re.findall(r"\[\^b\d+\]", na)), "(expected 26 -> 0)")
print("numeric note markers in reader layer old/new:", re.findall(r"\[\^(\d+)\]", oa) == re.findall(r"\[\^(\d+)\]", na), len(re.findall(r"\[\^(\d+)\]", oa)), len(re.findall(r"\[\^(\d+)\]", na)))
print("appendix heading old/new:", re.findall(r"^## Appendix.*", ot, re.M), re.findall(r"^## Appendix.*", nt, re.M))
print("words reader layer old/new (panel table excluded):", len(oa.split()), len(na.split()))
print("backticked strings identical:", sorted(re.findall(r"`[^`]+`", oa)) == sorted(re.findall(r"`[^`]+`", na)))
oh, nh = re.findall(r"^## .*", oa, re.M), re.findall(r"^## .*", na, re.M)
print("headings identical:", oh == nh, "| changed:", [h for h in oh if h not in nh], "->", [h for h in nh if h not in oh])
print("em dashes new:", na.count("\u2014"), "(old", oa.count("\u2014"), ")")
for name, toks in (("FIXED", FIXED), ("PERSONA", PERSONAS)):
    co, cn = count(oa, toks), count(na, toks)
    for k in toks:
        flag = "" if co[k] == cn[k] else "   <-- DIFF"
        print(f"{name:8} {k:28} old={co[k]:3} new={cn[k]:3}{flag}")
sec = lambda s, h: s[s.index(h):][:max(1, s[s.index(h)+3:].find("\n## ")+3)] if h in s else ""
for h in ["## Branch 1a", "## Branch 1b", "## Branch 1c"]:
    so, sn = sec(oa, h), sec(na, h)
    print(h, "persona names old/new:", {p: (so.count(p), sn.count(p)) for p in PERSONAS if so.count(p) != sn.count(p)} or "unchanged")
print("likelihood words in new reader layer:", {k: len(re.findall(k, na, re.I)) for k in LIKELIHOOD if re.search(k, na, re.I)})
print("British spellings new:", re.findall(r"\b\w*(?:ised|ising|isation|our)\b", na))
paras = [p for p in na.split("\n\n") if p.strip() and not p.startswith("##")]
print("paragraphs:", len(paras), "longest words:", max(len(p.split()) for p in paras))
print("numeric note definitions old/new:", len(re.findall(r"^\[\^\d+\]:", ot, re.M)), len(re.findall(r"^\[\^\d+\]:", nt, re.M)))
print("S-IDs cited in numeric notes old/new identical:", [re.findall(r"\[(S\d\d)", l) for l in re.findall(r"^\[\^\d+\]:.*$", ot, re.M)] == [re.findall(r"\[(S\d\d)", l) for l in re.findall(r"^\[\^\d+\]:.*$", nt, re.M)])
print("E/N/L refs in numeric notes old/new identical:", [re.findall(r"\[S\d\d(?:; ([^\]]+))?\]", l) for l in re.findall(r"^\[\^\d+\]:.*$", ot, re.M)] == [re.findall(r"\[S\d\d(?:; ([^\]]+))?\]", l) for l in re.findall(r"^\[\^\d+\]:.*$", nt, re.M)])
ci = lambda s: [re.match(r"\[\^\d+\]: (Cited in .*?\)\.) ", l).group(1) for l in re.findall(r"^\[\^\d+\]: Cited in .*$", s, re.M)]
print("'Cited in' clauses in numeric notes old/new identical:", ci(ot) == ci(nt), len(ci(ot)), len(ci(nt)))
print("note: 'four' in the British-spelling line is a false positive of the -our pattern")
