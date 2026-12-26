import sys,re
s=open(sys.argv[1]).read()
out=[];i=0
pat=re.compile(r'\n\s*\(gr_line\b')
res=s; 
# remove gr_line/gr_rect blocks on Edge.Cuts
def blocks(s):
    idx=0
    while True:
        m=re.search(r'\(gr_(line|rect|arc)\b',s[idx:])
        if not m: return
        a=idx+m.start(); d=0
        for k in range(a,len(s)):
            if s[k]=='(':d+=1
            elif s[k]==')':
                d-=1
                if d==0: e=k+1;break
        yield a,e; idx=e
dr=[(a,e) for a,e in blocks(s) if '"Edge.Cuts"' in s[a:e]]
for a,e in reversed(dr): s=s[:a]+s[e:]
open(sys.argv[1],'w').write(s); print('edge removed',len(dr))
