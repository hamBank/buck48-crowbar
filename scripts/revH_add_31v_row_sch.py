import re, uuid, sys
p=sys.argv[1]; s=open(p).read()
U=lambda: str(uuid.uuid4())
def block(s,start):
    d=0
    for i in range(start,len(s)):
        if s[i]=='(': d+=1
        elif s[i]==')':
            d-=1
            if d==0: return i+1
# 1. lib symbol 02x07
a=s.index('  (symbol "Connector_Generic:Conn_02x06_Odd_Even"'); e=block(s,a)
lib=s[a:e]
n=lib.replace('Conn_02x06_Odd_Even','Conn_02x07_Odd_Even').replace('02x06','02x07')
n=n.replace('(end 3.81 -8.89)','(end 3.81 -11.43)').replace('(at 1.27 -10.16 0)','(at 1.27 -12.7 0)')
# duplicate row-6 pin rectangles
for side in ('(start -1.27 -7.493)\n        (end 0 -7.747)','(start 3.81 -7.493)\n        (end 2.54 -7.747)'):
    i=n.index(side); rs=n.rfind('      (rectangle',0,i); re_=block(n,rs)
    r=n[rs:re_].replace('-7.493','-10.033').replace('-7.747','-10.287')
    n=n[:re_]+'\n'+r+n[re_:]
# duplicate pins 11,12
for num,new in (('11','13'),('12','14')):
    m=re.search(r'\(number "%s"'%num,n); ps=n.rfind('      (pin ',0,m.start()); pe=block(n,ps)
    pin=n[ps:pe].replace('-7.62','-10.16').replace('(number "%s"'%num,'(number "%s"'%new).replace('(name "Pin_%s"'%num,'(name "Pin_%s"'%new)
    n=n[:pe]+'\n'+pin+n[pe:]
s=s[:e]+'\n'+n+s[e:]
# 2. J3/J4 instances
for ref,(x,y),sel in (('J3',(160.02,125.73),'FBSEL7'),('J4',(160.02,190.50),'OVSEL7')):
    i=s.index('(property "Reference" "%s"'%ref); a=s.rfind('(symbol (lib_id',0,i); e=block(s,a)
    sym=s[a:e].replace('Conn_02x06_Odd_Even','Conn_02x07_Odd_Even').replace('PinHeader_2x06','PinHeader_2x07').replace('2x6 2.54mm','2x7 2.54mm')
    sym=sym.replace('  (pin "1" (uuid','  (pin "13" (uuid %s))\n  (pin "14" (uuid %s))\n  (pin "1" (uuid'%(U(),U()),1)
    yy=y+10.16
    extra=(f'\n(wire (pts (xy 154.94 {yy:.2f}) (xy 152.40 {yy:.2f})) (stroke (width 0) (type default)) (uuid {U()}))'
           f'\n(label "{sel}" (at 152.40 {yy:.2f} 180) (fields_autoplaced) (effects (font (size 1.27 1.27)) (justify right bottom)) (uuid {U()}))'
           f'\n(wire (pts (xy 167.64 {yy:.2f}) (xy 170.18 {yy:.2f})) (stroke (width 0) (type default)) (uuid {U()}))'
           f'\n(junction (at 170.18 {yy:.2f}) (diameter 0) (color 0 0 0 0) (uuid {U()}))')
    s=s[:a]+sym+extra+s[e:]
# 3. new resistors: copy R15 / R25 + 4 following lines, shift x
def dup(srcref,newref,val,mpn,sel_old,sel_new,dx):
    global s
    i=s.index('(property "Reference" "%s"'%srcref); a=s.rfind('(symbol (lib_id',0,i); e=block(s,a)
    # include following 4 lines
    end=e
    for _ in range(4): end=s.index('\n',end+1)
    chunk=s[a:end]
    def shx(m): return f'{m.group(1)}{float(m.group(2))+dx:.2f} '
    chunk=re.sub(r'(\((?:at|xy) )([\d.]+) ',shx,chunk)
    chunk=re.sub(r'\(uuid [0-9a-f-]+\)',lambda m:f'(uuid {U()})',chunk)
    chunk=chunk.replace(f'"{srcref}"',f'"{newref}"').replace(sel_old,sel_new)
    chunk=re.sub(r'\(property "Value" "[^"]*"',f'(property "Value" "{val}"',chunk)
    chunk=re.sub(r'\(property "MPN" "[^"]*"',f'(property "MPN" "{mpn}"',chunk)
    s=s[:end]+'\n'+chunk+s[end:]
dup('R15','R29','3.32k 1%','3.32k 1% 0603','FBSEL6','FBSEL7',10.16)
dup('R25','R30','3.65k 1%','3.65k 1% 0603','OVSEL6','OVSEL7',10.16)
# 4. values
def setval(ref,val,mpn=None):
    global s
    i=s.index('(property "Reference" "%s"'%ref); a=s.rfind('(symbol (lib_id',0,i); e=block(s,a)
    sym=re.sub(r'\(property "Value" "[^"]*"',f'(property "Value" "{val}"',s[a:e])
    if mpn: sym=re.sub(r'\(property "MPN" "[^"]*"',f'(property "MPN" "{mpn}"',sym)
    s=s[:a]+sym+s[e:]
for c in ['C6','C7','C8','C9','C10','C11']: setval(c,'10uF 50V','10uF 50V X7R 1210')
setval('L1','68uH','TAI-TECH TMPA1265SP-680MN-D (68uH)')
# 5. text
s=s.replace('6 = 12V"','6 = 12V   7 = 31V"')
s=s.replace('Max 12V/2A; validate Cout at 1.5V and 12V corners','Max 31V/2A (31V needs VIN >= 35V); validate Cout at 1.5V and 31V corners')
s=re.sub(r'\(title "48V -> 1.5-12V','(title "48V -> 1.5-31V',s)
s=s.replace('(rev "G")','(rev "H")')
s=s.replace('~0.4A max. Output on solder pads J6','1A max (2A with light main load). Output on solder pads J6')
open(p,'w').write(s); print('ok')
