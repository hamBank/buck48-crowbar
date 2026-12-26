# Ordering notes

## JLCPCB assembly

- **Hand-fit:** F1 fuse holder (Keystone 3568, Digi-Key AU 36-3568-ND) and the fuse itself (Littelfuse 0997002.WXN 2A, or a 3A MINI 58V fuse for the 31V setting). J6 is solder pads and is excluded from the BOM/CPL.
- **CPL rotation corrections** (applied in `scripts/fab.py`): U1 and U3 −90°, U2, Q2 and Q4 180°, J3 and J4 +90°, J1 and J2 0°. J1–J4 and Q1 use the pad-centre as the centroid. Always confirm in JLC's preview.
- **C1** must be a 10 × 10.2 mm part: ROQANG RVT2A470M1010 (C335988). Alternates: Honor RVT2A470M1010 (C87862), CX VT476M100GA5RR0NB1VP0 (C3039782).
- **Panel:** JLC's PCBA minimum is 70 mm, so rev J ships as a 74.5 × 70 mm panel with 10mm top/bottom rails and V-cuts.

## Key parts (rev K)

| Ref | Part | LCSC |
|---|---|---|
| U1, U3 | TI LMR38020SDDAR | — |
| L1 | ZE ZEMS1360-680M, 68µH 13.5 × 12.6 mm | C41422298 |
| L2 | ZE ZEMS0730-220M, 22µH 7 × 6.6 mm | C41422292 |
| C6–C11 | Samsung CL32B106KBJNNNE, 10µF 50V X7R 1210 | C138687 |
| C1 | ROQANG RVT2A470M1010, 47µF 100V | C335988 |
| J3, J4 | XFCN PZ254V-12-14P, 2 × 7 header | C492424 |
| R29 | Bourns CR0603-FX-3321ELF, 3.32k 1% | C203533 |
| R30 | FH TD03G3651BT, 3.65k 0.1% | C666984 |
| D6 | Hubei KENTO KT-0603Y, yellow 0603 LED (fuse blown) | C2287 |
| R31 | 33k 1% 1206 | — |
| Q4 | MMBT3904 (same as Q2; CPL rotation +180°) | — |

## Loose-parts orders (blank boards)

LCSC was far cheaper than Australian distributors for the full parts list (≈ A$250 incl. shipping vs ≈ A$424 from Digi-Key AU alone). Pay in USD on the card rather than accepting PayPal's or the merchant's conversion. LCSC can ship together with a JLCPCB order to save on freight.
