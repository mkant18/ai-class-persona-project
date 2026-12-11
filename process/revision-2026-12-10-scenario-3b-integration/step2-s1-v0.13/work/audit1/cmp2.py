
import re,sys
def norm(t):
    t=t.replace('\u2019',"'").replace('\u2018',"'").replace('\u201c','"').replace('\u201d','"').replace('\u2013','-').replace('\u2014','-')
    t=re.sub(r'\[?\.*\s*more\s+offset\s+\d+\s*\]?',' ',t,flags=re.I) if len(sys.argv)>3 else t
    return re.findall(r"[a-z0-9']+",t.lower())
A=open(sys.argv[1]).read(); B=open(sys.argv[2]).read()
a=norm(A); b=norm(B)
bs=' '+' '.join(b)+' '; as_=' '+' '.join(a)+' '
# 8-gram shingles each direction
def sh(w,n=8): return [' '.join(w[i:i+n]) for i in range(0,len(w)-n+1)]
def miss(src,tgt):
    t=' '.join(tgt); m=[s for s in sh(src) if s not in t]
    return m
ma=miss(a,b); mb=miss(b,a)
print('words',len(a),len(b),'8grams of A not in B',len(ma),'of',len(a)-7,'; B not in A',len(mb),'of',len(b)-7)
print('A-miss samples:',ma[:15]); print('B-miss samples:',mb[:15])
