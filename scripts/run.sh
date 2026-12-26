set -e
cd /home/claude/j && rm -rf work && mkdir work && cp -r /home/claude/h31/revH/buck48_crowbar work/ && cd work/buck48_crowbar
python3 /home/claude/j/strip.py buck48_crowbar.kicad_pcb stripped.kicad_pcb >/dev/null
/usr/bin/python3 /home/claude/j/place.py stripped.kicad_pcb buck48_crowbar.kicad_pcb 2>&1 | grep -v -i "debug\|leak" || true
cp buck48_crowbar.kicad_pcb placed.kicad_pcb
/usr/bin/python3 -c "
import pcbnew; b=pcbnew.LoadBoard('buck48_crowbar.kicad_pcb'); pcbnew.ExportSpecctraDSN(b,'route.dsn')" 2>&1 | grep -v -i "leak\|debug" || true
python3 /home/claude/j/dsnclass.py route.dsn
timeout 900 xvfb-run -a java -jar /home/claude/tools/fr/freerouting.jar -de route.dsn -do route.ses -mp 300 > fr.log 2>&1 || true
test -s route.ses
/usr/bin/python3 /home/claude/j/finish.py buck48_crowbar.kicad_pcb route.ses 2>&1 | grep -v -i "leak\|debug" || true
kicad-cli pcb drc -o /tmp/drcj.txt buck48_crowbar.kicad_pcb >/dev/null 2>&1 || true
grep Found /tmp/drcj.txt; grep -oE "^\[[a-z_]+\]" /tmp/drcj.txt | sort | uniq -c
python3 /home/claude/j/stripedge.py buck48_crowbar.kicad_pcb
/usr/bin/python3 /home/claude/j/rails.py buck48_crowbar.kicad_pcb 2>&1 | grep -v -i "leak\|debug" || true
/usr/bin/python3 /home/claude/j/fill.py buck48_crowbar.kicad_pcb 2>&1 | grep -v -i "leak\|debug" || true
kicad-cli pcb drc -o /tmp/drcj2.txt buck48_crowbar.kicad_pcb >/dev/null 2>&1 || true
grep Found /tmp/drcj2.txt; grep -oE "^\[[a-z_]+\]" /tmp/drcj2.txt | sort | uniq -c
