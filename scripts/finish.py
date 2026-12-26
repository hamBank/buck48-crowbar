import pcbnew, sys
PCB=sys.argv[1]; SES=sys.argv[2]
OX,OY,W,H=100.0,100.0,74.5,50.0
M=pcbnew.FromMM
b=pcbnew.LoadBoard(PCB)
pcbnew.ImportSpecctraSES(b,SES)
gnd=b.FindNet('GND')
for layer in (pcbnew.B_Cu,pcbnew.F_Cu):
    z=pcbnew.ZONE(b); z.SetLayer(layer); z.SetNet(gnd)
    ol=z.Outline(); ol.NewOutline()
    for (x,y) in ((0.3,1.0),(W-0.3,1.0),(W-0.3,H-1.0),(0.3,H-1.0)): ol.Append(M(OX+x),M(OY+y))
    z.SetLocalClearance(M(0.3)); z.SetMinThickness(M(0.25))
    z.SetPadConnection(pcbnew.ZONE_CONNECTION_THERMAL); z.SetThermalReliefGap(M(0.3)); z.SetThermalReliefSpokeWidth(M(0.5))
    z.SetIslandRemovalMode(pcbnew.ISLAND_REMOVAL_MODE_ALWAYS)
    b.Add(z)
pcbnew.ZONE_FILLER(b).Fill(b.Zones())
pcbnew.SaveBoard(PCB,b)
print('ok')
