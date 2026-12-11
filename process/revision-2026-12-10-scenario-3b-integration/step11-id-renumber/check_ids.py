"""Global S-ID check: every S-ID in the three scenario appendices must name one source, and every source one S-ID.
Usage: python3 check_ids.py S1.md S2.md S3.md   (reads the appendix tables; exit 1 on any conflict)
Same-source URL variants are normalized first: crosbylegal.com -> crosby.ai; yyyy-mm-dd vs yyyy/mm/dd path dates (S03, S18, noted in id-map.md)."""
import re, sys, collections
def norm(u):
    u = u.rstrip('/.,;)')
    u = u.replace('www.crosbylegal.com', 'crosby.ai')
    return re.sub(r'/(\d{4})[-/](\d{2})[-/](\d{2})/', r'/\1-\2-\3/', u)
rows = collections.defaultdict(lambda: collections.defaultdict(set))  # id -> url -> files
for f in sys.argv[1:]:
    for line in open(f, encoding='utf-8'):
        m = re.match(r'\|\s*(S\d\d[a-z]?)\s*\|', line)
        if m:
            u = re.search(r'<(https?://[^>]+)>', line)
            if u: rows[m.group(1)][norm(u.group(1))].add(f.split('/')[-1][:12])
bad = 0
for i, d in sorted(rows.items()):
    if len(d) > 1:
        bad += 1; print('ID CONFLICT', i, dict(d))
byurl = collections.defaultdict(set)
for i, d in rows.items():
    for u in d: byurl[u].add(i)
for u, ids in sorted(byurl.items()):
    if len(ids) > 1:
        bad += 1; print('URL UNDER TWO IDS', u, sorted(ids))
print(f'{len(rows)} IDs, {len(byurl)} distinct URLs, conflicts: {bad}')
sys.exit(1 if bad else 0)
