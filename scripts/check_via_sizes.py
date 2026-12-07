"""Via size gate: every via needs drill >= 0.30 mm and pad >= 0.40 mm (house standard 0.30/0.45).
Usage: check_via_sizes.py <dist dir>"""
import json,sys,collections
from pathlib import Path
d=Path(sys.argv[1]);j=json.loads((d/'circuit.json').read_text())
vias=[v for v in j if v['type']=='pcb_via']
bad=[(v.get('pcb_via_id'),v['x'],v['y'],v['hole_diameter'],v['outer_diameter'])for v in vias if v['hole_diameter']<.3-1e-6 or v['outer_diameter']<.4-1e-6]
sizes=collections.Counter(f"{v['hole_diameter']:.3f}/{v['outer_diameter']:.3f}"for v in vias)
out={'vias':len(vias),'sizes_drill_pad_mm':dict(sizes),'min_drill_mm':.3,'min_pad_mm':.4,'below_minimum':bad}
(d/'via-sizes.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items()if k!='below_minimum'}|{'below_minimum':len(bad)}))
if bad:sys.exit('vias below 0.30/0.40 mm')
