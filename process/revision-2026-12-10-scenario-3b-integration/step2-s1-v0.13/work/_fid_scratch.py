
import re,sys
t=open('/home/micha/dev/ai_ap_outcomes/process/revision-2026-12-10-scenario-3b-integration/step2-s1-v0.13/work/audit1/tw-text.txt').read()
for k in ['confidence','gate','legal','TypesafeAI','parameter','accuracy','September','coding']:
    ms=[m.start() for m in re.finditer(k,t,re.I)]
    print(k,len(ms))
    for s in ms[:2]: print('   ',t[max(0,s-150):s+200].replace('\n',' '))
c=open('/home/micha/dev/ai_ap_outcomes/process/revision-2026-12-10-scenario-3b-integration/step2-s1-v0.13/work/audit1/crosby-text.txt').read()
for k in ['oversight','Testudo','Lloyd']:
    for m in list(re.finditer(k,c))[:1]: print(k,'::',c[max(0,m.start()-200):m.start()+250].replace('\n',' '))
tr=open('/home/micha/dev/ai_ap_outcomes/process/revision-2026-12-10-scenario-3b-integration/step2-s1-v0.13/work/audit1/tri-text.txt').read()
for k in ['3\\.2%','1\\.3','September']:
    for m in list(re.finditer(k,tr))[:1]: print(k,'::',tr[max(0,m.start()-200):m.start()+250].replace('\n',' '))
