# Changelog

## Rev K — 2026-12-26
- Added a fuse-blown indicator: yellow LED D6 (KT-0603Y, C2287) fed from VIN_RAW through R31 (33k 1206), shorted by Q4 (MMBT3904) while VIN is present; Q4 base driven from VIN by R32/R33 (100k/47k).
- D6 lights only when input is present and F1 is open; no current is fed into the regulator side. Standby cost ≈ 65mW.
- Parts placed below the fuse holder; fuse label moved under them; "FUSE BLOWN" legend beside D6.
- Incremental route (existing tracks protected), DRC and schematic parity clean.

## Rev J — 2026-12-22
- Board shrunk from 99.5 × 60 mm to 74.5 × 50 mm (−38% area); panel 74.5 × 70 mm with 10mm rails.
- Main power path along the top edge: J1 → F1 → C1 → U1 → L1 → Cout → J2.
- 5V aux moved up under C1/U1; crowbar moved up and right under Q1/J2; output-OK LED grouped with the crowbar.
- L2 (5V aux) changed to ZE ZEMS0730-220M, 22µH 7 × 6.6 mm (C41422292), replacing the 13.5 mm part.
- R2 (PG pull-up to VAUX) moved next to the indicator circuit; schematic unchanged.
- JLC order-number box moved to the bottom silkscreen.
- Fresh Freerouting autoroute, then copper pours added on SW (~32 mm²), SW5 (~14 mm²) and VOUT (~108 mm²).
- DRC and schematic parity clean (only the custom tooling-hole footprint library warning).

## Rev H — 2026-12-22
- Added a 7th row (31V) to J3 (VSET, R29 3.32k) and J4 (OV trip, R30 3.65k → 35.2V trip).
- Output capacitors C6–C11 changed to 10µF 50V X7R 1210 (Samsung CL32B106KBJNNNE, C138687).
- L1 changed to 68µH (ZE ZEMS1360-680M, C41422298) to keep peak current under the 2.6A minimum limit at 31V.
- J3/J4 changed to 2 × 7 headers (XFCN PZ254V-12-14P, C492424).
- Fix: gerbers re-exported with the V-cut lines merged into the board-outline file (the first rev H export omitted them).

## Rev G
- J1 moved down for finger room under the fuse holder; silkscreen moved into the freed area.
- F1 hand-fitted (Keystone 3568 not stocked at JLC); excluded from BOM/CPL.
- CPL rotation corrections settled: U1/U3 −90°, U2/Q2 180°, J3/J4 +90°, J1/J2 0°.
- C1 changed to ROQANG RVT2A470M1010 (C335988) after a package mismatch at JLC.

## Rev F
- Crowbar section moved up; 5V pads moved to the board edge; board resized to 99.5 × 60 mm to meet JLC's 70 mm panel minimum.

## Rev E
- Compaction pass: LEDs beside their signal sources, regulator path at the top edge, shunt blocks right, 5V section up and left.

## Rev D
- Added the 5V auxiliary rail (second LMR38020) with output on solder pads J6.
