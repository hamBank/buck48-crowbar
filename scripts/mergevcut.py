import re,sys,subprocess,glob,os,tempfile
pcb,edge=sys.argv[1],sys.argv[2]
td=tempfile.mkdtemp()
subprocess.run(['kicad-cli','pcb','export','gerbers','--layers','User.1','-o',td+'/',pcb],check=True,capture_output=True)
u=open(glob.glob(td+'/*User*')[0]).read()
aps=re.findall(r'%ADD(\d+)([^%]*)%',u)
body=u[u.index('%LPD*%')+len('%LPD*%'):u.rindex('M02*')] if '%LPD*%' in u else ''
lines=[l for l in body.splitlines() if l and not l.startswith(('G04','%TO','%TD','%TA','%AD','%AM'))]
def ren(m): return 'D'+str(int(m.group(1))+100)+'*'
lines=[re.sub(r'^D(\d{2,})\*$',ren,l) for l in lines]
e=open(edge).read()
apdefs=''.join(f'%ADD{int(n)+100}{d}%\n' for n,d in aps)
i=e.rindex('M02*')
e=e[:i]+apdefs+'\n'.join(lines)+'\n'+e[i:]
open(edge,'w').write(e); print('merged',sum(1 for l in lines if 'D01' in l),'vcut draws')
