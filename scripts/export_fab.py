"""Writes the assembly files for the TSX board build (dist/board/circuit.json) in JLCPCB's CSV layouts:

  dist/board/fab/bom.csv   Comment, Designator, Footprint, JLCPCB Part #   (one row per part number)
  dist/board/fab/cpl.csv   Designator, Mid X, Mid Y, Layer, Rotation       (board coordinates, mm)
  dist/board/fab/fab.json  counts, parts without a JLCPCB number, do-not-place parts

Rotation is tscircuit's pcb rotation of the part. JLCPCB's own zero orientation differs per package, so every
rotation still has to be confirmed in JLCPCB's placement preview before ordering.
Gerbers and drill files come from tscircuit: npx tscircuit export -f gerbers board/index.tsx

Usage: python3 scripts/export_fab.py [dir with circuit.json]
"""
import json, csv, sys, collections
from pathlib import Path
R = Path(__file__).resolve().parents[1]
D = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else R / 'dist/board'
j = json.loads((D / 'circuit.json').read_text())
sc = {e['source_component_id']: e for e in j if e['type'] == 'source_component'}
pc = {e['source_component_id']: e for e in j if e['type'] == 'pcb_component' and e.get('source_component_id') in sc}
pads = collections.Counter(e.get('pcb_component_id') for e in j if e['type'] in ('pcb_smtpad', 'pcb_plated_hole'))
def value(c):
    f = c['ftype']
    if f == 'simple_resistor': return c.get('display_resistance') or f"{c['resistance']:g}"
    if f == 'simple_capacitor': return c.get('display_capacitance') or f"{c['capacitance']:g}F"
    if f == 'simple_inductor': return c.get('display_inductance') or f"{c['inductance']:g}H"
    return c.get('manufacturer_part_number') or c['name']
rows = collections.defaultdict(list); cpl = []; no_number = []; dnp = []; mech = []
def key(n):
    import re
    m = re.match(r'([A-Za-z_]+)(\d+)', n); return (m.group(1), int(m.group(2))) if m else (n, 0)
for sid, c in sorted(sc.items(), key=lambda kv: key(kv[1]['name'])):
    p = pc.get(sid)
    if not p or not pads[p['pcb_component_id']] or c['name'] == 'ImportedBoard': mech.append(c['name']); continue
    if c.get('do_not_place'): dnp.append(c['name']); continue
    num = (c.get('supplier_part_numbers') or {}).get('jlcpcb') or []
    if not num: no_number.append(c['name']); continue
    rows[(num[0], value(c), c.get('manufacturer_part_number') or '')].append(c['name'])
    cpl.append([c['name'], f"{p['center']['x']:.4f}mm", f"{p['center']['y']:.4f}mm", 'Top' if p.get('layer', 'top') == 'top' else 'Bottom', f"{p.get('rotation', 0) % 360:g}"])
out = D / 'fab'; out.mkdir(exist_ok=True)
with open(out / 'bom.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['Comment', 'Designator', 'Footprint', 'JLCPCB Part #'])
    for (num, val, mpn), names in sorted(rows.items(), key=lambda kv: key(kv[1][0])): w.writerow([val, ','.join(names), mpn, num])
with open(out / 'cpl.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['Designator', 'Mid X', 'Mid Y', 'Layer', 'Rotation']); w.writerows(cpl)
s = {'placed_parts': len(cpl), 'bom_lines': len(rows), 'layers': dict(collections.Counter(r[3] for r in cpl)),
     'without_jlcpcb_number': no_number, 'do_not_place': dnp, 'not_assembled': mech}
(out / 'fab.json').write_text(json.dumps(s, indent=1) + '\n'); print(json.dumps(s))
