
import json,re,sys
sys.path.insert(0,'/tmp/claude-1000/-home-micha-dev-ai-ap-outcomes/622c947d-93dc-4566-98d4-981f1d835f57/scratchpad/')
import os; os.chdir('/home/micha/dev/ai_ap_outcomes')
from reg import *
sys.path.insert(0,'/tmp/claude-1000/-home-micha-dev-ai-ap-outcomes/622c947d-93dc-4566-98d4-981f1d835f57/scratchpad/')
exec(open('/tmp/claude-1000/-home-micha-dev-ai-ap-outcomes/622c947d-93dc-4566-98d4-981f1d835f57/scratchpad/reg2.py').read().split("out=[]")[0].split("from reg import *")[1])
prov={ 'E1':'S01','E2':'S02','E3':'S03','E4':'S04','E5':'S05','E6':'S06','E7':'S07'}
local={('builders','N7'):'S08',('displaced','N5'):'S09',('displaced','N6'):'S10',('environmental-critics','N1'):'S11',('geopolitical-hawks','N2'):'S11',('environmental-critics','N2'):'S12',('environmental-critics','N3'):'S13',('environmental-critics','L1'):'S14',('geopolitical-hawks','N1'):'S15',('geopolitical-hawks','N7'):'S16',('humanists','N7'):'S17',('safety-community','N6'):'S18',('truth-defenders','N6'):'S18',('truth-defenders','N8'):'S19',('truth-defenders','N9'):'S20',('safety-community','R3'):'S07',('safety-community','R6'):'S03',('safety-community','S1'):'S02'}
claims={}
for p in P:
  for g in ['pass1','pass2','edited','supp']:
    t=open(path(p,g)).read(); s=s1(t,g)
    for line in s.splitlines():
        for sent in re.split(r'(?<=[.;:])\s+(?=[A-Z*(\[])',line):
            for k in set(re.findall(r'\b([A-Z]\d{1,2})\b',sent)):
                sid=local.get((p,k)) or (prov.get(k) if k in prov and not (p=='safety-community') else None)
                if sid: claims.setdefault(sid,[]).append(dict(persona=p,gen=g,tok=k,text=sent.strip()))
json.dump(claims,open('/home/micha/dev/ai_ap_outcomes/process/setup-2026-12-10-scenario-1-sources-verification/claims-by-source.json','w'),indent=1,ensure_ascii=False)
for k,v in sorted(claims.items()): print(k,len(v))
