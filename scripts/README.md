# Build scripts

These scripts were used to produce rev H and rev J from the KiCad project. They run with KiCad 8's bundled Python (`/usr/bin/python3` with `pcbnew` importable) and Freerouting 1.9 (`java -jar freerouting.jar`, headless via `xvfb-run`). Paths inside the scripts point at the original build workspace; adjust them before re-running.

| Script | Purpose |
|---|---|
| `run.sh` | Full rev J pipeline: strip → place → DSN export → Freerouting → import → GND pours → rails → fill → DRC |
| `strip.py` | Text-level removal of tracks, zones, drawings and rail footprints (pcbnew's SWIG bindings break after bulk `Remove`) |
| `place.py` | Rev J placement: courtyard-based positions, L2 swap, silkscreen, outline |
| `dsnclass.py` | Adds Power (1.0mm), Mid (0.7mm) and Gnd (0.5mm) net classes to the Specctra DSN |
| `finish.py` | Imports the Freerouting SES and adds GND pours on both layers |
| `stripedge.py` / `rails.py` | Replaces the board outline with the panel outline, rails, V-cuts, fiducials and tooling holes |
| `powerzones.py` | Adds SW, SW5 and VOUT copper pours (priority above GND) |
| `fill.py` | Fills all zones in a fresh process |
| `fab.py` | Exports gerbers/drill, merges V-cuts into the outline (`mergevcut.py`), and writes the BOM and CPL with JLC rotation fixes |
| `revH_add_31v_row_*.py` | Rev G → rev H edits: 2 × 7 headers, R29/R30, new values |
| `revK_fuse_led_*.py` | Rev J → rev K: fuse-blown indicator symbols and footprints (then DSN export with existing wiring set to `protect`, Freerouting, SES import, fill) |
