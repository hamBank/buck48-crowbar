# buck48-crowbar

48V-input, jumper-selectable 1.5–31V / 2A buck module with an SCR overvoltage crowbar and a 5V auxiliary rail. Designed in KiCad 8 for JLCPCB assembly.

![Rev K top copper and silkscreen](docs/images/revK_top_preview.png)

## Current revision: K

| | |
|---|---|
| Input | 48V nominal, 51V continuous max (SMBJ51A TVS), 2A MINI blade fuse (3A recommended for the 31V setting) |
| Main output | 1.5 / 1.8 / 2.5 / 3.3 / 5 / 12 / 31V via J3, 2A continuous, LMR38020 at ~300kHz |
| Crowbar | TLV431 + BT151 SCR, trips ~13% above the selected voltage via J4 (shunts on J3 and J4 must be on the same row) |
| Indicators | Blue: fused input present · Red: output in regulation · Yellow: fuse blown (lit when input is present but F1 is open) |
| 5V aux | LMR38020, 1A continuous (2A with light main load), solder pads J6 at 5.08mm pitch (fits a terminal block) |
| Board | 74.5 × 50 mm, 2-layer; panel 74.5 × 70 mm with 10mm rails, V-cuts, fiducials and tooling holes |

Full ratings, efficiency estimates and protection details: [docs/specification.md](docs/specification.md).

## Repository layout

| Path | Contents |
|---|---|
| `hardware/` | KiCad 8 project (schematic, PCB, local symbol/footprint libraries) for the current revision |
| `fab/revK/` | JLCPCB order files for rev K (current): gerbers + drill zip, BOM, CPL, schematic PDF |
| `fab/revJ/` | Rev J order files (same board without the fuse-blown LED) |
| `fab/revH/` | Rev H order files (99.5 × 60 mm board, first with the 31V row); gerbers corrected to include V-cut lines |
| `scripts/` | Python/pcbnew scripts used to place, route (Freerouting), pour, panelise and export the board |
| `docs/` | Specification, ordering notes, revision history, preview images |

## Ordering at JLCPCB

1. Upload `fab/revK/buck48_crowbar_revK_gerbers.zip` (2 layers, panel already includes rails and V-cuts).
2. Enable assembly, upload `bom_assembly_revK.csv` and `cpl_jlcpcb_revK.csv`.
3. Check rotations in the placement preview, especially J1–J4, Q1, Q2/Q4 and the inductors. See [docs/ordering.md](docs/ordering.md).
4. F1 (Keystone 3568 fuse holder) and J6 are excluded from assembly: hand-fit them.

## Revision history

See [CHANGELOG.md](CHANGELOG.md).
