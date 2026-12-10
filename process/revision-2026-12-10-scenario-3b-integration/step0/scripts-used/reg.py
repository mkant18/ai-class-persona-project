
import json,re,os,glob,collections,sys
base='process/setup-2026-12-08-shocks-exploratory/'
P=['builders','displaced','disruptors','environmental-critics','geopolitical-hawks','humanists','power-critics','safety-community','truth-defenders']
def path(p,g):
    if p=='truth-defenders' and g=='pass1': return base+'pass1-truth-defenders-100turns/round1/truth-defenders.md'
    if p=='truth-defenders' and g=='pass2': return base+'pass2-portable-truth-defenders/truth-defenders/memo.md'
    return {'pass1':base+'pass1/round1/%s.md','pass2':base+'pass2-portable/%s/memo.md','edited':base+'edited/%s/memo.md','supp':base+'supplement/%s/memo.md'}[g]%p
def shock1(t,g):
    if g=='supp':
        m=re.search(r'(## Shock 1.*?)(?=\n## Shock [23]|\n## Citations)',t,re.S)
    else:
        m=re.search(r'(## Shock 1.*?)(?=\n## Shock 2)',t,re.S)
    return m.group(1) if m else ''
def cites(t):
    m=re.search(r'## Citations(.*?)(?=\n## |\Z)',t,re.S)
    rows={}
    if not m: return rows
    for line in m.group(1).splitlines():
        if line.startswith('|') and not line.startswith('|---') and not line.lower().startswith('| source'):
            c=[x.strip() for x in line.strip().strip('|').split('|')]
            mm=re.match(r'\**([A-Z]\d{1,2})\b',c[0])
            if mm: rows[mm.group(1)]=c
    return rows
res={}
for p in P:
  for g in ['pass1','pass2','edited','supp']:
    t=open(path(p,g)).read()
    s=shock1(t,g); rows=cites(t)
    toks=sorted(set(re.findall(r'\b([A-Z]\d{1,2})\b',s)))
    res[(p,g)]=dict(s=s,rows=rows,toks=toks)
if __name__=='__main__':
  for (p,g),d in res.items():
    print('##',p,g,len(d['s']),d['toks'])
    for k in d['toks']:
        r=d['rows'].get(k); print('   ',k,'->',(r or 'NO ROW') if not r else ' | '.join(r)[:230])
