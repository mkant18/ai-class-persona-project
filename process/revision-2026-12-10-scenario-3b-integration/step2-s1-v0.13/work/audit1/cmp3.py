
import re,sys
def norm(t):
    t=t.replace('\u2019',"'").replace('\u2018',"'").replace('\u201c','"').replace('\u201d','"').replace('\u2013','-').replace('\u2014','-')
    t=re.sub(r'\[?\.*\s*more\s+offset\s+\d+\s*\]?',' ',t,flags=re.I)
    t=re.sub(r'formal opinion 512\s+\d+',' ',t,flags=re.I)
    w=re.findall(r"[a-z']+",t.lower()); return w
a=norm(open(sys.argv[1]).read()); b=norm(open(sys.argv[2]).read())
N=6
def miss(src,tgt):
    T=set(tuple(tgt[i:i+N]) for i in range(len(tgt)-N+1))
    bad=[i for i in range(len(src)-N+1) if tuple(src[i:i+N]) not in T]
    # cluster
    cl=[];
    for i in bad:
        if cl and i<=cl[-1][1]+1: cl[-1][1]=i
        else: cl.append([i,i])
    return [(s,e,' '.join(src[s:e+N])[:160]) for s,e in cl]
ma=miss(a,b); mb=miss(b,a)
print(len(a),len(b),'clusters A-not-B',len(ma),'B-not-A',len(mb))
print('--A not in B'); [print(x) for x in ma[:40]]
print('--B not in A'); [print(x) for x in mb[:40]]
