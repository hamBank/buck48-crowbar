import pcbnew, sys
src,dst=sys.argv[1],sys.argv[2]
b=pcbnew.LoadBoard(src)
M=pcbnew.FromMM
OX,OY,W,H=100.0,100.0,74.5,50.0
fps={f.GetReference():f for f in b.GetFootprints()}
# strip routing, zones, outline, rail parts, loose drawings
keep_txt=[]
import json
info=json.load(open(src+'.json'))
# swap L2 footprint
ref_b=pcbnew.LoadBoard('/home/claude/h31/revH/buck48_crowbar/buck48_crowbar.kicad_pcb')
l2nets={p.GetNumber():p.GetNetname() for f in ref_b.GetFootprints() if f.GetReference()=='L2' for p in f.Pads()}
print('L2 nets',l2nets)
new=pcbnew.FootprintLoad('/usr/share/kicad/footprints/Inductor_SMD.pretty','L_Changjiang_FXL0630')
new.SetFPID(pcbnew.LIB_ID('Inductor_SMD','L_Changjiang_FXL0630'))
new.SetReference('L2'); new.SetValue('22uH'); new.SetPath(pcbnew.KIID_PATH(info['L2path']))
for p in new.Pads(): p.SetNet(b.FindNet(l2nets[p.GetNumber()]))
new.SetField('MPN','ZE ZEMS0730-220M (22uH, Isat 3.2A, 135mR, 7x6.6mm)'); new.SetField('LCSC','C41422292')
for fld in new.GetFields():
    if fld.GetName()!='Reference': fld.SetVisible(False)
b.Add(new); fps['L2']=new
def crt(fp):
    c=fp.GetCourtyard(pcbnew.F_CrtYd)
    return c.BBox() if c.OutlineCount() else fp.GetBoundingBox(False,False)
def place(ref,x,y,rot=None):
    fp=fps[ref]
    if rot is not None: fp.SetOrientationDegrees(rot)
    bb=crt(fp); p=fp.GetPosition()
    fp.SetPosition(pcbnew.VECTOR2I(p.x+M(OX+x)-bb.GetLeft(), p.y+M(OY+y)-bb.GetTop()))
def move(ref,dx,dy):
    fp=fps[ref]; p=fp.GetPosition(); fp.SetPosition(pcbnew.VECTOR2I(p.x+M(dx),p.y+M(dy)))
# holes
for r,(x,y) in {'H1':(3.5,3.5),'H2':(W-3.5,3.5),'H3':(3.5,H-3.5),'H4':(W-3.5,H-3.5)}.items():
    fps[r].SetPosition(pcbnew.VECTOR2I(M(OX+x),M(OY+y)))
# row 1 power path
place('F1',7.5,0.6,0)
place('C1',24.6,0.8,90)
place('C3',36.2,1.0,90); place('C2',39.7,1.0,90); place('U1',43.3,1.0,0)
place('C4',36.2,6.1,0); place('R2',62.5,39.0,0); place('TP1',36.4,10.0)
place('C5',44.0,7.0,0); place('R1',47.5,7.0,0); place('TP2',48.0,9.6)
place('L1',51.5,0.3,0)
for i,r in enumerate(['C6','C7','C8']): place(r,52.5+3.5*i,14.0,90)
for i,r in enumerate(['C9','C10','C11']): place(r,52.5+3.5*i,19.0,-90)
place('J2',W-0.4-10.9,14.0,90)
place('TP5',67.0,7.8); place('TP4',70.5,7.8)
# input
place('J1',0.1,15.5,-90)
place('D1',11.6,8.6,0); place('R7',19.5,8.6,0); place('D3',19.8,11.2,180)
# 5V aux band
place('D5',16.2,14.6,-90); place('C20',20.0,15.5,-90); place('C19',23.5,15.5,-90)
place('L2',27.1,14.8,180)
place('U3',37.2,15.3,180); place('C17',45.1,15.5,-90); place('C16',47.0,15.0,-90)
place('C18',37.2,21.2,-90); place('R16',39.1,21.2,-90); place('R17',41.0,21.2,-90); place('R18',42.9,21.2,90)
place('J6',1.3,29.0,180)
# J3/J4 block translate
DX,DY=-35.0,-1.9
blk=['J3','J4','R3','R4','R10','R11','R12','R13','R14','R15','R29','R20','R21','R22','R23','R24','R25','R30']
for r in blk: move(r,DX,DY)
# crowbar + indicator
place('Q1',53.5,25.5,0)
place('R5',55.0,31.8,0); place('C12',60.0,31.9,0); place('D2',63.8,31.8,0); place('R6',69.0,32.0,0)
place('U2',55.0,34.8,0); place('C14',59.2,34.9,0); place('R26',59.2,36.7,0); place('C13',62.5,34.9,0)
place('R27',65.8,34.8,90); place('Q3',67.7,34.8,0); place('R28',71.9,34.8,90)
place('Q2',55.0,39.0,0); place('R9',59.2,39.0,0); place('R8',59.2,40.9,0); place('D4',62.5,40.9,180)
place('TP3',66.0,38.9)
# texts
def lab(s,x,y,size=1.0,bold=False,layer=pcbnew.F_SilkS,align='c'):
    t=pcbnew.PCB_TEXT(b); t.SetText(s); t.SetPosition(pcbnew.VECTOR2I(M(OX+x),M(OY+y))); t.SetLayer(layer)
    t.SetTextSize(pcbnew.VECTOR2I(M(size),M(size))); t.SetTextThickness(M(size*(0.2 if bold else 0.15)))
    if align=='l': t.SetHorizJustify(pcbnew.GR_TEXT_H_ALIGN_LEFT)
    if layer==pcbnew.B_SilkS: t.SetMirrored(True)
    b.Add(t)
volts=['1.5V','1.8V','2.5V','3.3V','5V','12V','31V']
for i,v in enumerate(volts):
    for xl in (167.7,185.7):
        lab(v,xl+DX-OX,134.0+2.54*i+DY-OY,1.0,align='l')
lab('VSET (J3)',165.0+DX-OX,131.6+DY-OY,1.0,True); lab('OV TRIP (J4)',183.0+DX-OX,131.6+DY-OY,1.0,True)
lab('58V MINI',4.2,8.9,0.9); lab('FUSE ONLY',4.2,10.4,0.9)
lab('+48V',13.6,18.6,1.1,True); lab('GND',13.6,23.7,1.1,True)
lab('GND',3.2,27.7,0.9,True); lab('+5V',7.3,27.7,0.9,True); lab('5V 1A',4.8,33.4,0.9)
lab('GND',68.6,12.9,1.1,True); lab('VOUT',69.0,26.6,1.1,True)
lab('OUT OK',63.5,43.6,0.9)
lab('SHUNTS ON',14.6,35.6,1.0,True); lab('SAME ROW!',14.6,37.2,1.0,True)
lab('48V > 1.5-31V 2A',14.6,39.4,0.8); lab('+5V AUX, CROWBAR',14.6,40.7,0.8); lab('rev J',14.6,42.0,0.8)
# barcode marker on bottom silk
for (x1,y1,x2,y2) in ((3.0,34.5,11.0,42.5),):
    s=pcbnew.PCB_SHAPE(b); s.SetShape(pcbnew.SHAPE_T_RECT); s.SetStart(pcbnew.VECTOR2I(M(OX+x1),M(OY+y1))); s.SetEnd(pcbnew.VECTOR2I(M(OX+x2),M(OY+y2)))
    s.SetLayer(pcbnew.B_SilkS); s.SetWidth(M(0.15)); b.Add(s)
# outline (board only; rails added later)
def seg(x1,y1,x2,y2,layer=pcbnew.Edge_Cuts):
    s=pcbnew.PCB_SHAPE(b); s.SetShape(pcbnew.SHAPE_T_SEGMENT); s.SetStart(pcbnew.VECTOR2I(M(OX+x1),M(OY+y1))); s.SetEnd(pcbnew.VECTOR2I(M(OX+x2),M(OY+y2))); s.SetLayer(layer); s.SetWidth(M(0.1)); b.Add(s)
seg(0,0,W,0); seg(W,0,W,H); seg(W,H,0,H); seg(0,H,0,0)
tb=b.GetTitleBlock(); tb.SetRevision('J'); b.SetTitleBlock(tb)
b.Save(dst)
# overlap report
items=[(f.GetReference(),crt(f)) for f in b.GetFootprints()]
for i in range(len(items)):
    for j in range(i+1,len(items)):
        a,ba=items[i]; c,bc=items[j]
        if ba.Intersects(bc):
            ov=min(ba.GetRight(),bc.GetRight())-max(ba.GetLeft(),bc.GetLeft()); oh=min(ba.GetBottom(),bc.GetBottom())-max(ba.GetTop(),bc.GetTop())
            if ov>M(0.05) and oh>M(0.05): print('overlap',a,c,round(ov/1e6,2),round(oh/1e6,2))
for f in b.GetFootprints():
    bb=crt(f)
    if bb.GetLeft()<M(OX) or bb.GetTop()<M(OY) or bb.GetRight()>M(OX+W) or bb.GetBottom()>M(OY+H): print('outside',f.GetReference(),bb.GetLeft()/1e6-OX,bb.GetTop()/1e6-OY,bb.GetRight()/1e6-OX,bb.GetBottom()/1e6-OY)
print('L2 crt',crt(fps['L2']).GetWidth()/1e6,crt(fps['L2']).GetHeight()/1e6)
