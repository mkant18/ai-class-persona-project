
import json,re,sys,os
os.chdir('/home/micha/dev/ai_ap_outcomes')
sys.path.insert(0,'/tmp/claude-1000/-home-micha-dev-ai-ap-outcomes/622c947d-93dc-4566-98d4-981f1d835f57/scratchpad/')
from reg import *
exec(open('/tmp/claude-1000/-home-micha-dev-ai-ap-outcomes/622c947d-93dc-4566-98d4-981f1d835f57/scratchpad/reg2.py').read().split("out=[]")[0].split("from reg import *")[1])
exec(open('/tmp/claude-1000/-home-micha-dev-ai-ap-outcomes/622c947d-93dc-4566-98d4-981f1d835f57/scratchpad/claims.py').read().split("claims={}")[0].split("exec(open('/tmp/claude-1000/-home-micha-dev-ai-ap-outcomes/622c947d-93dc-4566-98d4-981f1d835f57/scratchpad/reg2.py')")[0].split("from reg import *")[1]) if False else None
prov={'E1':'S01','E2':'S02','E3':'S03','E4':'S04','E5':'S05','E6':'S06','E7':'S07'}
local={('builders','N7'):'S08',('displaced','N5'):'S09',('displaced','N6'):'S10',('environmental-critics','N1'):'S11',('geopolitical-hawks','N2'):'S11',('environmental-critics','N2'):'S12',('environmental-critics','N3'):'S13',('environmental-critics','L1'):'S14',('geopolitical-hawks','N1'):'S15',('geopolitical-hawks','N7'):'S16',('humanists','N7'):'S17',('safety-community','N6'):'S18',('truth-defenders','N6'):'S18',('truth-defenders','N8'):'S19',('truth-defenders','N9'):'S20',('safety-community','R3'):'S07',('safety-community','R6'):'S03',('safety-community','S1'):'S02'}
m={}
for p in P:
  for g in ['pass1','pass2','edited','supp']:
    t=open(path(p,g)).read(); s=s1(t,g)
    parts=re.split(r'\n(?=#{2,3} )',s)
    for part in parts:
        h=re.match(r'#{2,3} .*?\b(1[abc])\b',part)
        if not h: continue
        b=h.group(1)
        for k in set(re.findall(r'\b([A-Z]\d{1,2})\b',part)):
            sid=local.get((p,k)) or prov.get(k)
            if sid and not (p=='safety-community' and k in prov): m.setdefault(b,{}).setdefault(p,{}).setdefault(sid,set()).add(g)
json.dump({b:{p:{s:sorted(g) for s,g in d.items()} for p,d in v.items()} for b,v in m.items()},open('/tmp/claude-1000/-home-micha-dev-ai-ap-outcomes/622c947d-93dc-4566-98d4-981f1d835f57/scratchpad/bmap.json','w'),indent=1)
for b in sorted(m):
    print('==',b)
    for p in m[b]:
        print('  ',p,{k:''.join(x[0] if x!='pass1' and x!='pass2' else x[-1] for x in sorted(v)) for k,v in sorted(m[b][p].items())})
