import sys,re
s=open(sys.argv[1]).read()
def top_forms(s):
    # find top-level child forms of (kicad_pcb ...)
    i=s.index('(',1); out=[]; 
    depth=0; start=None; k=0
    body_start=s.index('\n')  # after first line
    pos=body_start
    res=[]
    d=0; st=None; instr=False; esc=False
    for idx in range(body_start,len(s)):
        c=s[idx]
        if instr:
            if esc: esc=False
            elif c=='\\': esc=True
            elif c=='"': instr=False
            continue
        if c=='"': instr=True; continue
        if c=='(':
            if d==0: st=idx
            d+=1
        elif c==')':
            d-=1
            if d==0 and st is not None: res.append((st,idx+1)); st=None
            if d<0: break
    return res
forms=top_forms(s)
drop=[]; info={}
for a,e in forms:
    f=s[a:e]; head=re.match(r'\((\w+)',f).group(1)
    if head in ('segment','via','arc','zone','gr_line','gr_text','gr_rect','gr_arc','gr_circle','gr_poly'):
        drop.append((a,e))
    elif head=='footprint':
        m=re.search(r'\(property "Reference" "([^"]+)"',f)
        ref=m.group(1) if m else ''
        if ref in ('FID1','FID2','FID3','TH1','TH2','L2'):
            if ref=='L2': info['L2path']=re.search(r'\(path "([^"]+)"\)',f).group(1); info['L2fields']=re.findall(r'\(property "(MPN|LCSC)" "([^"]*)"',f)
            drop.append((a,e))
out=s
for a,e in sorted(drop,reverse=True): out=out[:a]+out[e:]
open(sys.argv[2],'w').write(out)
import json; json.dump(info,open(sys.argv[2]+'.json','w')); print(len(drop),'dropped',info)
