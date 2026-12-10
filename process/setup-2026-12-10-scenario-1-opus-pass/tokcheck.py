"""Token/marker comparison between two Scenario 1 drafts. Usage: python tokcheck.py OLD NEW"""
import re, sys
from collections import Counter

PERSONAS = ["Builders", "Disruptors", "Displaced", "Environmental Critics",
            "Geopolitical Hawks", "Humanists", "Power Critics",
            "Safety Community", "Truth Defenders"]
FIXED = ["[SUPP]", "[COVERAGE SUPPLEMENT]", "not established", "resolver-verified",
         "outside the frozen sheet", "Dahl et al.", "ABA Formal Opinion 512", "L1",
         "verified", "unverified", "E1", "E2", "E3", "E4", "E5", "E6", "E7",
         "World A", "signpost", "falsified", "Jev", "not in", "Scenario 3"]
LIKELIHOOD = ["more likely", "likely", "probably", "inevitabl", "bound to", "will almost",
              "certainly", "unlikely", "odds"]

def body(path):
    t = open(path, encoding="utf-8").read()
    # analysis = from '## Primer' to the '---' before the commentary block
    a = t.index("## Primer")
    b = t.index("`[MICHAEL COMMENTARY")
    return t[a:b], t[b:]

def count(text, toks):
    return Counter({k: len(re.findall(re.escape(k), text)) for k in toks})

old_a, old_c = body(sys.argv[1])
new_a, new_c = body(sys.argv[2])
print("commentary block identical:", old_c == new_c)
print("words analysis old/new:", len(old_a.split()), len(new_a.split()))
print("backticked strings old/new:", sorted(re.findall(r"`[^`]+`", old_a)) == sorted(re.findall(r"`[^`]+`", new_a)))
print("headings:", re.findall(r"^## .*", old_a, re.M) == re.findall(r"^## .*", new_a, re.M))
print("em dashes new:", new_a.count("—"), "(old", old_a.count("—"), ")")
for name, toks in (("FIXED", FIXED), ("PERSONA", PERSONAS)):
    co, cn = count(old_a, toks), count(new_a, toks)
    for k in toks:
        flag = "" if co[k] == cn[k] else "   <-- DIFF"
        print(f"{name:8} {k:28} old={co[k]:3} new={cn[k]:3}{flag}")
print("likelihood words in new:", {k: len(re.findall(k, new_a, re.I)) for k in LIKELIHOOD if re.search(k, new_a, re.I)})
print("British spellings new:", re.findall(r"\b\w*(?:ised|ising|isation|our)\b", new_a))
# paragraph lengths
paras = [p for p in new_a.split("\n\n") if p.strip() and not p.startswith("##")]
print("paragraphs:", len(paras), "longest words:", max(len(p.split()) for p in paras))
