import pcbnew,sys
b=pcbnew.LoadBoard(sys.argv[1]); M=pcbnew.FromMM; O=100.0
Z={'/SW':[(48.9,1.2),(51.2,1.2),(55.3,3.9),(55.3,9.7),(51.4,9.7),(51.0,3.0),(48.9,2.5)],
   '/SW5':[(33.2,16.4),(36.3,16.4),(36.6,19.4),(39.2,19.4),(39.2,20.6),(36.6,20.6),(36.3,20.4),(33.2,20.4)],
   '/VOUT':[(62.7,4.1),(66.3,4.1),(66.3,20.5),(70.6,20.5),(70.6,23.8),(66.0,23.8),(66.0,20.8),(52.6,20.8),(52.6,16.9),(62.7,16.9)]}
for n,pts in Z.items():
    z=pcbnew.ZONE(b); z.SetLayer(pcbnew.F_Cu); z.SetNet(b.FindNet(n)); z.SetZoneName(n.strip('/')+'_pour')
    ol=z.Outline(); ol.NewOutline()
    for x,y in pts: ol.Append(M(O+x),M(O+y))
    z.SetAssignedPriority(5); z.SetLocalClearance(M(0.25)); z.SetMinThickness(M(0.25))
    z.SetPadConnection(pcbnew.ZONE_CONNECTION_FULL); z.SetIslandRemovalMode(pcbnew.ISLAND_REMOVAL_MODE_ALWAYS)
    b.Add(z)
pcbnew.SaveBoard(sys.argv[1],b); print('zones added')
