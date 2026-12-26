import re,sys
p=sys.argv[1]; s=open(p).read()
power=['/VIN_RAW','/SW','/VOUT']; mid=['/VIN','/SW5','/V5']; gnd=['GND']
a=s.index('(class kicad_default'); e=s.index('(circuit',a)
toks=re.findall(r'"[^"]*"|\S+',s[a+len('(class kicad_default'):e])
rest=[t for t in toks if t not in power+mid+gnd]
s=s[:a]+'(class kicad_default '+' '.join(rest)+'\n      '+s[e:]
i=s.index('(class kicad_default'); d=0
for k in range(i,len(s)):
    if s[k]=='(':d+=1
    elif s[k]==')':
        d-=1
        if d==0: end=k+1;break
add=f'''
    (class Power {' '.join(power)}
      (circuit (use_via "Via[0-1]_600:300_um"))
      (rule (width 1000) (clearance 250))
    )
    (class Mid {' '.join(mid)}
      (circuit (use_via "Via[0-1]_600:300_um"))
      (rule (width 700) (clearance 200))
    )
    (class Gnd {' '.join(gnd)}
      (circuit (use_via "Via[0-1]_600:300_um"))
      (rule (width 500) (clearance 200))
    )'''
s=s[:end]+add+s[end:]; open(p,'w').write(s)
