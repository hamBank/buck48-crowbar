import csv, subprocess, os, sys, zipfile, glob
sys.path.append('/usr/lib/python3/dist-packages')
P,REV,BOMSRC,OUT=sys.argv[1],sys.argv[2],sys.argv[3],sys.argv[4]
os.makedirs(OUT,exist_ok=True)
pcb=f'{P}/buck48_crowbar.kicad_pcb'
g=f'{OUT}/gerb_{REV}'; os.makedirs(g,exist_ok=True)
for f in glob.glob(g+'/*'): os.remove(f)
subprocess.run(['kicad-cli','pcb','export','gerbers','--layers','F.Cu,B.Cu,F.Mask,B.Mask,F.Paste,F.Silkscreen,B.Silkscreen','-o',g+'/',pcb],check=True,capture_output=True)
subprocess.run(['kicad-cli','pcb','export','gerbers','--layers','Edge.Cuts','-o',g+'/',pcb],check=True,capture_output=True)
subprocess.run(['python3','/home/claude/j/mergevcut.py',pcb,g+'/buck48_crowbar-Edge_Cuts.gm1'],check=True)
subprocess.run(['kicad-cli','pcb','export','drill','--excellon-separate-th','-o',g+'/',pcb],check=True,capture_output=True)
zp=f'{OUT}/buck48_crowbar_rev{REV}_gerbers.zip'
with zipfile.ZipFile(zp,'w',zipfile.ZIP_DEFLATED) as z:
    for f in sorted(glob.glob(g+'/*')):
        if f.endswith('.gbrjob'): continue
        z.write(f,os.path.basename(f))
rows=list(csv.reader(open(BOMSRC))); out=[rows[0]]
for r in rows[1:]:
    if r[1]=='L2' and REV=='J': r=['22uH','L2','L_Changjiang_FXL0630','1','ZE ZEMS0730-220M (22uH, Isat 3.2A, 135mR, 7x6.6mm)','C41422292']
    out.append(r)
csv.writer(open(f'{OUT}/bom_assembly_rev{REV}.csv','w',newline='')).writerows(out)
import pcbnew
b=pcbnew.LoadBoard(pcb)
ROT={'U1':-90,'U3':-90,'U2':180,'Q2':180,'Q4':180,'J3':90,'J4':90,'J1':0,'J2':0}
CENT={'J1','J2','J3','J4','Q1'}
bomrefs=set(x for r in out[1:] for x in r[1].split(','))
cpl=[]
for fp in sorted(b.GetFootprints(),key=lambda f:f.GetReference()):
    ref=fp.GetReference()
    if ref not in bomrefs: continue
    p=fp.GetPosition(); x,y=p.x/1e6,p.y/1e6
    if ref in CENT:
        xs=[pd.GetPosition().x/1e6 for pd in fp.Pads()]; ys=[pd.GetPosition().y/1e6 for pd in fp.Pads()]
        x,y=(min(xs)+max(xs))/2,(min(ys)+max(ys))/2
    rot=((fp.GetOrientationDegrees()+ROT.get(ref,0)+180)%360)-180
    if rot==-180: rot=180
    cpl.append([ref,f'{x:.3f}mm',f'{-y:.3f}mm','Top',f'{rot:g}'])
with open(f'{OUT}/cpl_jlcpcb_rev{REV}.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['Designator','Mid X','Mid Y','Layer','Rotation']); w.writerows(cpl)
print('cpl',len(cpl),'bom refs',len(bomrefs),'missing',bomrefs-set(r[0] for r in cpl))
