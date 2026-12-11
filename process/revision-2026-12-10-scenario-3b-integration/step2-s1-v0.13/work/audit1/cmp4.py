
import re,sys,collections
def norm(t):
    t=t.replace('\u2019',"'").replace('\u2018',"'")
    t=re.sub(r'\[?\.*\s*more\s+offset\s+\d+\s*\]?',' ',t,flags=re.I)
    t=re.sub(r'formal opinion 512\s+\d+',' ',t,flags=re.I)
    return re.findall(r"[a-z']+",t.lower())
a=collections.Counter(norm(open(sys.argv[1]).read())); b=collections.Counter(norm(open(sys.argv[2]).read()))
print('in ACC more:',dict((a-b).most_common(40)))
print('in JUS more:',dict((b-a).most_common(60)))
