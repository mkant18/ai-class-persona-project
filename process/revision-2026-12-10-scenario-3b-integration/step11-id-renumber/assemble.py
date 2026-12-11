"""Assemble the shock document (v0.3): background v0.2 + S1 v0.15 + S2 v0.2 + S3 v0.3 + methodology placeholder + per-scenario appendices.
Copy of step9-assembly/assemble.py with S1 v0.15 (global source numbering) and the v0.3 banner; step 9 is kept as it was.
Usage: python3 assemble.py OUT.md
Footnote ids are prefixed per scenario (s1_.. s3_) so numeric ids cannot collide; 'note N' text is prefixed likewise.
Appendices stay per scenario because each is gated against its own receipt. Since S1 v0.15 the source numbers S01-S67 are one global numbering (check_ids.py)."""
import re, sys
W = "writing/deliverable/"
parts = [("s1", "scenario-1-draft-2026-12-10-v0.15.md", "1"), ("s2", "scenario-2-draft-2026-12-10-v0.2.md", "2"), ("s3", "scenario-3-draft-2026-12-10-v0.3.md", "3")]
def pfx(t, k, ids):
      # only real footnote ids are prefixed; historical labels (e.g. v0.11 'b1') stay as written
    t = re.sub(r"\[\^([^\]]+)\]", lambda m: f"[^{k}_{m.group(1)}]", t)
    def note(m):
        lst = re.sub(r"b?\d+", lambda x: f"{k}_{x.group(0)}" if x.group(0) in ids else x.group(0), m.group(2))
        return m.group(1) + " " + lst
    return re.sub(r"\b(notes?) ((?:b?\d+)(?:(?:–|, | and | to )(?:b?\d+))*)", note, t)
out = ["# Who Checks, Who Pays: Three Shocks to AI-Assisted Legal Work", "", "**Provisional title (default pending Michael's M12 ruling). Working draft v0.3 of the shock document (December 10, 2026): shared background, three scenarios with commentary placeholders, methodology placeholder, then each scenario's sources and method. Nothing here is approved by Michael.**", "", open(W + "shared-background-2026-12-10-v0.2.md", encoding="utf-8").read().strip(), ""]
apps = []
for k, f, n in parts:
    t = open(W + f, encoding="utf-8").read()
    ids = set(re.findall(r"^\[\^([^\]]+)\]:", t, flags=re.M))
    body, _, app = t.partition("\n## Appendix: sources and method")
    out += ["", pfx(body.strip(), k, ids), ""]
    apps.append((n, k, app, ids))
out += ["", "# Methodology", "", "`[MICHAEL METHODOLOGY — target ~4 pages]`", ""]
out += ["", "# Appendices: sources and method", "", "Each appendix below belongs to one scenario and is gated against that scenario's own source receipt. The appendices are outside the 27-page count (Michael's M10 ruling). Source numbers S01–S67 are one numbering across the three appendices: the same S-number names the same source in every scenario.", ""]
for n, k, app, ids in apps:
    app = pfx(app, k, ids)
    app = re.sub(r"^### ", "#### ", app, flags=re.M)
    out += ["", f"## Appendix — Scenario {n}: sources and method", app.strip(), ""]
open(sys.argv[1], "w", encoding="utf-8").write("\n".join(out) + "\n")
print("ok")
