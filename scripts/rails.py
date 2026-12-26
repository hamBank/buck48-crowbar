#!/usr/bin/env python3
"""Add JLCPCB assembly rails: 5mm top/bottom rails with V-cut (User.1), 3 fiducials, 2 tooling holes."""
import pcbnew, sys
PCB = sys.argv[1]
OX, OY, W, H, RAIL = 100.0, 100.0, 74.5, 50.0, 10.0
M = pcbnew.FromMM; mm = pcbnew.ToMM
def P(x, y): return pcbnew.VECTOR2I(M(OX + x), M(OY + y))

b = pcbnew.LoadBoard(PCB)
_Z=[z for z in b.Zones()]
for fp in b.GetFootprints():
    if fp.GetReference() in ('U1','L1','D1','J2','U2','U3'): fp.Reference().SetVisible(False)

# 1. replace outline with panel outline (rails top and bottom)
y0, y1, r = -RAIL, H + RAIL, 2.0
def seg(x1, ya, x2, yb, layer=pcbnew.Edge_Cuts):
    s = pcbnew.PCB_SHAPE(b); s.SetShape(pcbnew.SHAPE_T_SEGMENT)
    s.SetStart(P(x1, ya)); s.SetEnd(P(x2, yb)); s.SetLayer(layer); s.SetWidth(M(0.1)); b.Add(s)
def arc(cx, cy, sx, sy):
    s = pcbnew.PCB_SHAPE(b); s.SetShape(pcbnew.SHAPE_T_ARC)
    s.SetCenter(P(cx, cy)); s.SetStart(P(sx, sy)); s.SetArcAngleAndEnd(pcbnew.EDA_ANGLE(90, pcbnew.DEGREES_T), True)
    s.SetLayer(pcbnew.Edge_Cuts); s.SetWidth(M(0.1)); b.Add(s)
seg(r, y0, W - r, y0); seg(W, y0 + r, W, y1 - r); seg(W - r, y1, r, y1); seg(0, y1 - r, 0, y0 + r)
arc(W - r, y0 + r, W - r, y0); arc(W - r, y1 - r, W, y1 - r); arc(r, y1 - r, r, y1); arc(r, y0 + r, 0, y0 + r)

# 2. V-cut lines on User.1 (merged into the outline Gerber at export)
seg(0, 0, W, 0, pcbnew.User_1)
seg(0, H, W, H, pcbnew.User_1)

# 4. fiducials (1 mm Cu, 2 mm mask opening), centre 3.85 mm from the panel edge, asymmetric
FID = [(8.0, y0 + 3.85), (W - 8.0, y0 + 3.85), (8.0, y1 - 3.85)]
for i, (x, y) in enumerate(FID):
    fp = pcbnew.FootprintLoad("/usr/share/kicad/footprints/Fiducial.pretty", "Fiducial_1mm_Mask2mm")
    fp.SetFPIDAsString("Fiducial:Fiducial_1mm_Mask2mm")
    fp.SetReference(f"FID{i+1}"); fp.SetPosition(P(x, y))
    fp.SetBoardOnly(True); fp.SetExcludedFromBOM(True); fp.SetExcludedFromPosFiles(True)
    fp.Reference().SetVisible(False); fp.Value().SetVisible(False)
    b.Add(fp)

# 5. tooling holes: 1.152 mm NPTH, 0.148 mm mask expansion, opposite corners, rail centreline
TH = [(3.5, y0 + RAIL / 2), (W - 3.5, y1 - RAIL / 2)]
for i, (x, y) in enumerate(TH):
    fp = pcbnew.FOOTPRINT(b)
    fp.SetFPIDAsString("buck48:ToolingHole_1.152mm_NPTH")
    fp.SetReference(f"TH{i+1}"); fp.SetValue("ToolingHole")
    pad = pcbnew.PAD(fp)
    pad.SetAttribute(pcbnew.PAD_ATTRIB_NPTH); pad.SetShape(pcbnew.PAD_SHAPE_CIRCLE)
    pad.SetSize(pcbnew.VECTOR2I(M(1.152), M(1.152))); pad.SetDrillSize(pcbnew.VECTOR2I(M(1.152), M(1.152)))
    pad.SetLocalSolderMaskMargin(M(0.148))
    ls = pcbnew.LSET(); ls.AddLayer(pcbnew.F_Mask); ls.AddLayer(pcbnew.B_Mask); pad.SetLayerSet(ls)
    fp.Add(pad)
    fp.SetPosition(P(x, y))
    fp.SetBoardOnly(True); fp.SetExcludedFromBOM(True); fp.SetExcludedFromPosFiles(True)
    fp.Reference().SetVisible(False); fp.Value().SetVisible(False)
    b.Add(fp)

pcbnew.SaveBoard(PCB, b)

# 6. report copper closer than 1.0 mm to a V-cut line
bad = []
items = list(b.GetTracks())
for fp in b.GetFootprints():
    if fp.GetReference().startswith(("FID", "TH")):
        continue
    items += list(fp.Pads())
for it in items:
    bb = it.GetBoundingBox()
    t, btm = mm(bb.GetTop()) - OY, mm(bb.GetBottom()) - OY
    for v in (0.0, H):
        d = 0 if t <= v <= btm else min(abs(t - v), abs(btm - v))
        if d < 1.0:
            bad.append((it.GetClass(), round(d, 2)))
for z in _Z:
    for layer in (pcbnew.F_Cu, pcbnew.B_Cu):
        if z.IsOnLayer(layer) and z.HasFilledPolysForLayer(layer):
            fb = z.GetFilledPolysList(layer).BBox()
            for v in (0.0, H):
                t, btm = mm(fb.GetTop()) - OY, mm(fb.GetBottom()) - OY
                if t < v + 1.0 - 1e-6 and v == 0.0 and t < 1.0 - 1e-3 and t > -RAIL:
                    bad.append(("zone " + z.GetNetname(), round(t, 2)))
                if v == H and btm > H - 1.0 + 1e-3 and btm < H + RAIL:
                    bad.append(("zone " + z.GetNetname(), round(H - btm, 2)))
print("copper within 1.0 mm of V-cut:", bad if bad else "none")
