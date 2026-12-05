"""Check connector pins/pads against the selected supplier drawings, not old DSI J120."""
from pathlib import Path
import json,sys,math,hashlib
R=Path(__file__).resolve().parents[1];path=R/(sys.argv[1] if len(sys.argv)>1 else 'dist/native-roundtrip.circuit.json');raw=path.read_bytes();j=json.loads(raw)
expected=json.loads((R/'evidence/display/connector-placement.json').read_text())['components'];cs={c['source_component_id']:c for c in j if c['type']=='source_component'};ps={p['source_port_id']:p for p in j if p['type']=='source_port'};pp={p['pcb_port_id']:p for p in j if p['type']=='pcb_port'};ns={n['source_net_id']:n['name'] for n in j if n['type']=='source_net'};pn={}
for t in j:
 if t['type']=='source_trace':
  for p in t.get('connected_source_port_ids',[]):pn.setdefault(p,set()).update(ns[n] for n in t.get('connected_source_net_ids',[]))
if '--relocated-display' in sys.argv:
 plan=json.loads((R/'evidence/display-relocation/placement-plan.json').read_text())
 target=next(c for c in expected if c['name']=='J120')
 assert all(abs(a-b)<1e-10 for a,b in zip([target['x'],target['y']],plan['old_xy'])),'Unexpected original supplier placement'
 target['x'],target['y']=plan['new_xy']
count=0
for c in expected:
 sc=next(x for x in cs.values() if x['name']==c['name']);assert sc['manufacturer_part_number']==c['mpn'];assert c['jlcpcb'] in sc['supplier_part_numbers']['jlcpcb']
 pc=next(x for x in j if x['type']=='pcb_component' and x['source_component_id']==sc['source_component_id']);assert pc['layer']==c['layer']
 pads={ps[pp[p['pcb_port_id']]['source_port_id']]['pin_number']:p for p in j if p['type']=='pcb_smtpad' and p['pcb_component_id']==pc['pcb_component_id']};assert set(pads)=={p['pin'] for p in c['pads']}
 for p in c['pads']:
  actual=pads[p['pin']];assert actual['layer']==c['layer'] and actual['shape']=='rect'
  for k,v in [('x',c['x']+(-1 if c['layer']=='bottom' else 1)*p['local_x']),('y',c['y']+p['local_y']),('width',p['width']),('height',p['height'])]:assert abs(actual[k]-v)<1e-7,(c['name'],p['pin'],k)
  sp=ps[pp[actual['pcb_port_id']]['source_port_id']];net=c['pin_nets'].get(str(p['pin']));assert pn.get(sp['source_port_id'],set())==({net} if net else set()),(c['name'],p['pin'],'net')
  count+=1
report={'status':'PASS','input_sha256':hashlib.sha256(raw).hexdigest(),'connectors':2,'conductive_pads':count,'checked':'Exact supplier pin table, explicit NC pins, MPN, JLC part, layer-aware mirrored pads and dimensions','limits':['Does not qualify FPC mating orientation or cable reach','Does not qualify video bridge, bias rails, backlight or Linux touch operation','Supplier Parasolid is now locally tessellated; fold and insertion fit remain unqualified'],'hardware_accepted':False}
(path.parent/'display-connector-verification.json' if '--relocated-display' in sys.argv else R/'dist/display-connector-verification.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report))
