import pcbnew,sys,re
src,dst,sch=sys.argv[1],sys.argv[2],sys.argv[3]
b=pcbnew.LoadBoard(src); M=pcbnew.FromMM; O=100.0
S=open(sch).read()
def uuid_of(ref):
    i=S.index('(property "Reference" "%s"'%ref); a=S.rfind('(symbol (lib_id',0,i)
    return re.search(r'\(uuid ([0-9a-f-]+)\)',S[a:i]).group(1)
def net(n):
    x=b.FindNet(n)
    if x is None: x=pcbnew.NETINFO_ITEM(b,n); b.Add(x)
    return x
L='/usr/share/kicad/footprints/'
parts=[('R31','Resistor_SMD','R_1206_3216Metric','33k',{'1':'/VIN_RAW','2':'Net-(D6-A)'},(0.5,7.5),0,{'MPN':'33k 1% 1206'}),
       ('D6','LED_SMD','LED_0603_1608Metric','YELLOW',{'1':'GND','2':'Net-(D6-A)'},(5.4,8.3),0,{'MPN':'Hubei KENTO KT-0603Y (yellow 0603)','LCSC':'C2287'}),
       ('Q4','Package_TO_SOT_SMD','SOT-23','MMBT3904',{'1':'Net-(Q4-B)','2':'GND','3':'Net-(D6-A)'},(0.5,10.3),0,{'MPN':'MMBT3904 (SOT-23)'}),
       ('R32','Resistor_SMD','R_0603_1608Metric','100k',{'1':'/VIN','2':'Net-(Q4-B)'},(4.8,10.3),0,{'MPN':'100k 1% 0603'}),
       ('R33','Resistor_SMD','R_0603_1608Metric','47k',{'1':'Net-(Q4-B)','2':'GND'},(4.8,12.2),0,{'MPN':'47k 1% 0603'})]
for ref,lib,name,val,nets,(x,y),rot,flds in parts:
    f=pcbnew.FootprintLoad(L+lib+'.pretty',name); f.SetFPID(pcbnew.LIB_ID(lib,name))
    f.SetReference(ref); f.SetValue(val); f.SetPath(pcbnew.KIID_PATH('/'+uuid_of(ref)))
    for k,v in flds.items(): f.SetField(k,v)
    for fld in f.GetFields():
        if fld.GetName()!='Reference': fld.SetVisible(False)
    f.Reference().SetVisible(False)
    for p in f.Pads(): p.SetNet(net(nets[p.GetNumber()]))
    f.SetOrientationDegrees(rot); b.Add(f)
    c=f.GetCourtyard(pcbnew.F_CrtYd).BBox(); pos=f.GetPosition()
    f.SetPosition(pcbnew.VECTOR2I(pos.x+M(O+x)-c.GetLeft(),pos.y+M(O+y)-c.GetTop()))
    c=f.GetCourtyard(pcbnew.F_CrtYd).BBox(); print(ref,round(c.GetLeft()/1e6-O,2),round(c.GetTop()/1e6-O,2),round(c.GetRight()/1e6-O,2),round(c.GetBottom()/1e6-O,2))
def lab(s,x,y,size):
    t=pcbnew.PCB_TEXT(b); t.SetText(s); t.SetPosition(pcbnew.VECTOR2I(M(O+x),M(O+y))); t.SetLayer(pcbnew.F_SilkS)
    t.SetTextSize(pcbnew.VECTOR2I(M(size),M(size))); t.SetTextThickness(M(size*0.15)); b.Add(t)
lab('FUSE',9.75,10.6,0.8); lab('BLOWN',9.75,11.8,0.8); lab('58V MINI FUSE',5.8,14.6,0.8)
tb=b.GetTitleBlock(); tb.SetRevision('K'); b.SetTitleBlock(tb)
b.Save(dst); print('saved')
