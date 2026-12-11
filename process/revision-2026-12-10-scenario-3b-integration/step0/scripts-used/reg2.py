
import json,re,os,sys
sys.path.insert(0,'/tmp/claude-1000/-home-micha-dev-ai-ap-outcomes/622c947d-93dc-4566-98d4-981f1d835f57/scratchpad/')
from reg import *
def s1(t,g):
    if g=='supp':
        parts=re.split(r'\n(?=## )',t)
        return '\n'.join(x for x in parts if re.match(r'## (Shock 1|1[abc])',x))
    return shock1(t,g)
def refs(p,g):
    d={'pass1':None,'pass2':base+'pass2-portable/%s/','edited':base+'edited/%s/','supp':base+'supplement/%s/'}[g]
    if g=='pass1': return {},{}
    if p=='truth-defenders' and g=='pass2': d=base+'pass2-portable-truth-defenders/%s/'
    d=d%p
    r={x['id']:x for x in json.load(open(d+'refs.json'))}
    rc={x['id']:x for x in json.load(open(d+'receipt.json'))['refs']}
    return r,rc
out=[]
for p in P:
  for g in ['pass1','pass2','edited','supp']:
    t=open(path(p,g)).read(); s=s1(t,g); rows=cites(t)
    toks=sorted(set(re.findall(r'\b([A-Z]\d{1,2})\b',s))-{'Q3','Q1','Q2','Q4'})
    r,rc=refs(p,g)
    for k in toks:
        e=r.get(k); c=rc.get(k)
        out.append(dict(persona=p,gen=g,tok=k,title=(e or {}).get('title'),url=(e or {}).get('url'),doi=(e or {}).get('doi'),status=(c or {}).get('status'),basis=(c or {}).get('basis'),linkstatus=((c or {}).get('link') or {}).get('status'),row=' | '.join(rows[k]) if k in rows else None))
json.dump(out,open('/tmp/claude-1000/-home-micha-dev-ai-ap-outcomes/622c947d-93dc-4566-98d4-981f1d835f57/scratchpad/reg2.json','w'),indent=1)
for o in out:
    if o['tok'][0]!='E' or o['gen']=='pass1': print(o['persona'],o['gen'],o['tok'],'|',(o['title'] or o['row'] or '')[:90],'|',o['url'] or o['doi'],'|',o['status'],o['linkstatus'])
