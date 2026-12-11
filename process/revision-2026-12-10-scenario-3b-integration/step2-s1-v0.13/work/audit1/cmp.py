
import re,difflib,sys
def norm(t):
    t=t.replace('\u2019',"'").replace('\u2018',"'").replace('\u201c','"').replace('\u201d','"').replace('\u2013','-').replace('\u2014','-')
    t=re.sub(r'\s+',' ',t)
    return re.findall(r"[A-Za-z0-9']+",t.lower())
a=norm(open(sys.argv[1]).read()); b=norm(open(sys.argv[2]).read())
print(len(a),len(b))
sm=difflib.SequenceMatcher(None,a,b,autojunk=False)
print('ratio',round(sm.ratio(),4))
big=0
for tag,i1,i2,j1,j2 in sm.get_opcodes():
    if tag!='equal' and (i2-i1>=4 or j2-j1>=4):
        print(tag,'ACC:',' '.join(a[i1:i2])[:200],'|| JUS:',' '.join(b[j1:j2])[:200])
