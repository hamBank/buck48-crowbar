import re,uuid,sys
p=sys.argv[1]; s=open(p).read(); U=lambda:str(uuid.uuid4())
def block(s,start):
    d=0
    for i in range(start,len(s)):
        if s[i]=='(':d+=1
        elif s[i]==')':
            d-=1
            if d==0: return i+1
def symblock(ref):
    i=s.index('(property "Reference" "%s"'%ref); a=s.rfind('(symbol (lib_id',0,i); return a,block(s,a)
def shift(txt,dx,dy):
    def f(m): return f'{m.group(1)}{float(m.group(2))+dx:.2f} {float(m.group(3))+dy:.2f}'
    t=re.sub(r'(\((?:at|xy) )([\d.]+) ([\d.]+)',f,txt)
    return re.sub(r'\(uuid [0-9a-f-]+\)',lambda m:f'(uuid {U()})',t)
pw=max(int(x) for x in re.findall(r'"#PWR(\d+)"',s))
def cp(ref,newref,dx,dy,extra_lines=0,val=None,fp=None,mpn=None,lcsc=None,relabel=None):
    global pw
    a,e=symblock(ref); end=e
    for _ in range(extra_lines): end=s.index('\n',end+1)
    t=shift(s[a:end],dx,dy)
    if newref is None:
        pw+=1; newref=f'#PWR{pw:03d}'
    t=t.replace(f'"{ref}"',f'"{newref}"')
    if val: t=re.sub(r'\(property "Value" "[^"]*"',f'(property "Value" "{val}"',t,1)
    if fp: t=re.sub(r'\(property "Footprint" "[^"]*"',f'(property "Footprint" "{fp}"',t,1)
    if mpn: t=re.sub(r'\(property "MPN" "[^"]*"',f'(property "MPN" "{mpn}"',t,1)
    if lcsc:
        if '(property "LCSC"' in t: t=re.sub(r'\(property "LCSC" "[^"]*"',f'(property "LCSC" "{lcsc}"',t,1)
    if relabel: t=t.replace(f'(label "{relabel[0]}"',f'(label "{relabel[1]}"')
    return t
gnd_ref=re.search(r'\(property "Reference" "(#PWR\d+)" \(at 68.58 90.17',s).group(1)
q_gnd=re.search(r'\(property "Reference" "(#PWR\d+)" \(at 375.92 110.49',s).group(1)
new=[]
new.append(cp('R7','R31',21.59,10.16,2,'33k','Resistor_SMD:R_1206_3216Metric','33k 1% 1206',relabel=('VIN','VIN_RAW')))
new.append(cp('D3','D6',21.59,10.16,1,'YELLOW','LED_SMD:LED_0603_1608Metric','Hubei KENTO KT-0603Y (yellow 0603)',lcsc='C2287'))
new.append(cp(gnd_ref,None,21.59,10.16))
new.append(cp('Q2','Q4',-273.05,-7.62,1,'MMBT3904'))
new.append(cp(q_gnd,None,-273.05,-7.62))
new.append(cp('R9','R32',-273.05,2.54,2,'100k',relabel=('PG','VIN')))
new.append(cp('R7','R33',26.67,33.02,0,'47k','Resistor_SMD:R_0603_1608Metric','47k 1% 0603'))
new.append(cp(gnd_ref,None,26.67,25.40))
W=lambda x1,y1,x2,y2:f'(wire (pts (xy {x1:.2f} {y1:.2f}) (xy {x2:.2f} {y2:.2f})) (stroke (width 0) (type default)) (uuid {U()}))'
J=lambda x,y:f'(junction (at {x:.2f} {y:.2f}) (diameter 0) (color 0 0 0 0) (uuid {U()}))'
new+= [W(90.17,90.17,102.87,90.17),J(90.17,90.17),W(95.25,95.25,95.25,105.41),J(95.25,105.41),W(95.25,113.03,95.25,115.57),
       f'(text "Fuse-blown indicator: Q4 shorts D6 while VIN is present; D6 lights from VIN_RAW when F1 is open" (at 85.09 121.92 0) (effects (font (size 1.27 1.27)) (justify left bottom)) (uuid {U()}))']
# insert before sheet_instances
i=s.index('(sheet_instances')
s=s[:i]+'\n'.join(new)+'\n'+s[i:]
s=s.replace('(rev "J")','(rev "K")')
open(p,'w').write(s); print('ok, pwr up to',pw)
