import pcbnew, sys
src,dst=sys.argv[1],sys.argv[2]
b=pcbnew.LoadBoard(src)
mm=pcbnew.FromMM
def net(name):
    n=b.FindNet(name)
    if n is None:
        n=pcbnew.NETINFO_ITEM(b,name); b.Add(n)
    return n
fps={f.GetReference():f for f in b.GetFootprints()}
lib='/usr/share/kicad/footprints/Connector_PinHeader_2.54mm.pretty'
for ref,sel in (('J3','/FBSEL'),('J4','/OVSEL')):
    old=fps[ref]
    new=pcbnew.FootprintLoad(lib,'PinHeader_2x07_P2.54mm_Vertical')
    new.SetFPID(pcbnew.LIB_ID('Connector_PinHeader_2.54mm','PinHeader_2x07_P2.54mm_Vertical'))
    new.SetReference(ref); new.SetValue(old.GetValue())
    new.SetPosition(old.GetPosition()); new.SetOrientation(old.GetOrientation())
    new.SetLayer(old.GetLayer())
    # keep ref/value text visibility/pos like old
    new.Reference().SetPosition(old.Reference().GetPosition()); new.Reference().SetVisible(old.Reference().IsVisible())
    new.Value().SetVisible(False)
    for fld in old.GetFields():
        if fld.GetName() not in ('Reference','Value','Footprint','Datasheet','Description'):
            new.SetField(fld.GetName(), fld.GetText().replace('2x6','2x7'))
    nets={p.GetNumber():p.GetNetname() for p in old.Pads()}
    nets['13']=sel+'7'; nets['14']='GND'
    for p in new.Pads(): p.SetNet(net(nets[p.GetNumber()]))
    new.SetPath(old.GetPath())
    b.Remove(old); b.Add(new)
# new resistors
def dup(srcref,ref,val,dy,n1,n2,mpn,lcsc):
    s=fps[srcref]
    f=pcbnew.FOOTPRINT(s)
    f.SetReference(ref); f.SetValue(val)
    f.SetPosition(pcbnew.VECTOR2I(s.GetPosition().x, s.GetPosition().y+mm(dy)))
    for p in f.Pads(): p.SetNet(net(n1 if p.GetNumber()=='1' else n2))
    for k,v in (('MPN',mpn),('LCSC',lcsc)):
        try: f.SetField(k,v)
        except Exception: pass
    import re
    sch=open(sys.argv[3]).read(); i=sch.index('(property "Reference" "%s"'%ref); a=sch.rfind('(symbol (lib_id',0,i)
    u=re.search(r'\(uuid ([0-9a-f-]+)\)',sch[a:i]).group(1)
    f.SetPath(pcbnew.KIID_PATH('/'+u))
    b.Add(f); return f
dup('R15','R29','3.32k 1%',2.54,'/FB','/FBSEL7','3.32k 1% 0603','')
dup('R25','R30','3.65k 1%',2.54,'/OVS','/OVSEL7','3.65k 1% 0603','')
def trk(x1,y1,x2,y2,n,w=0.25):
    t=pcbnew.PCB_TRACK(b); t.SetStart(pcbnew.VECTOR2I(mm(x1),mm(y1))); t.SetEnd(pcbnew.VECTOR2I(mm(x2),mm(y2)))
    t.SetWidth(mm(w)); t.SetLayer(pcbnew.F_Cu); t.SetNet(net(n)); b.Add(t)
y6,y7=146.7,149.24
trk(157.175,y6,157.175,y7,'/FB'); trk(162.5,y7,158.825,y7,'/FBSEL7')
trk(175.175,y6,175.175,y7,'/OVS'); trk(180.5,y7,176.825,y7,'/OVSEL7')
# values
for r in ['C6','C7','C8','C9','C10','C11']: fps[r].SetValue('10uF 50V')
fps['L1'].SetValue('68uH')
# silk
for d in list(b.GetDrawings()):
    if d.GetClass()!='PCB_TEXT': continue
    t=d.GetText(); p=d.GetPosition()
    if t=='12V':
        c=d.Duplicate(); c.SetText('31V'); c.SetPosition(pcbnew.VECTOR2I(p.x,p.y+mm(2.54))); b.Add(c)
    elif t=='SHUNTS ON SAME ROW!':
        d.SetPosition(pcbnew.VECTOR2I(p.x,mm(153.7)))
    elif t.startswith('48V > 1.5-12V'):
        d.SetText('48V > 1.5-31V 2A + 5V AUX, SCR CROWBAR  rev H')
    elif t=='5V 0.4A':
        d.SetText('5V 1A')
# title block rev
tb=b.GetTitleBlock(); tb.SetRevision('H'); b.SetTitleBlock(tb)
for fp in b.GetFootprints():
    if fp.GetReference() in ('J3','J4','R29','R30'):
        for fld in fp.GetFields():
            if fld.GetName()!='Reference': fld.SetVisible(False)
filler=pcbnew.ZONE_FILLER(b); filler.Fill(b.Zones())
b.Save(dst)
print('ok')
