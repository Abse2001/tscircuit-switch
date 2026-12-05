"""Verify new carrier components against saved schematic intent and supplier geometry."""
import json,sys,math
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
path=Path(sys.argv[1]) if len(sys.argv)>1 else ROOT/'dist/native-roundtrip.circuit.json'
j=json.loads(path.read_text());historical=json.loads((ROOT/'evidence/schematic-406.circuit.json').read_text());spec=json.loads((ROOT/'evidence/carrier-additions.json').read_text())['components']
def collect(rows):
 cs={c['source_component_id']:c for c in rows if c['type']=='source_component'};ps={p['source_port_id']:p for p in rows if p['type']=='source_port'};ns={n['source_net_id']:n['name'] for n in rows if n['type']=='source_net'};pn={}
 for t in rows:
  if t['type']=='source_trace':
   for p in t.get('connected_source_port_ids',[]):pn.setdefault(p,set()).update(ns[n] for n in t.get('connected_source_net_ids',[]))
 manual={x['source_manually_placed_via_id'] for x in rows if x['type']=='source_manually_placed_via'}
 assert all(p['source_component_id'] in cs or p['source_component_id'] in manual for p in ps.values()),'Unknown source port owner'
 return {c['name']:c for c in cs.values()},{(cs[p['source_component_id']]['name'],str(p['pin_number'])):pn.get(i,set()) for i,p in ps.items() if p['source_component_id'] in cs},ps
current,nets,ports=collect(j);old,oldnets,_=collect(historical);pp={p['pcb_port_id']:p for p in j if p['type']=='pcb_port'}
for c in spec:
 n=c['name'];assert current[n]['resistance']==old[n]['resistance']==47000,n
 assert current[n]['manufacturer_part_number']==c['mpn'] and current[n]['supplier_part_numbers']['jlcpcb']==[c['jlcpcb']],n
 pads=[]
 for p in j:
  if p['type']!='pcb_smtpad':continue
  sp=ports[pp[p['pcb_port_id']]['source_port_id']]
  if sp['source_component_id']!=current[n]['source_component_id']:continue
  pin=str(sp['pin_number']);pads.append(pin)
  assert nets[n,pin]==oldnets[n,pin]=={c['pin_nets'][pin]},(n,pin)
  assert p['shape']=='rect' and p['layer']=='top'
  assert math.dist([p['x'],p['y']],c['pin_centers'][pin])<1e-7,(n,pin,'position')
  assert abs(p['width']-c['pad_width'])<1e-7 and abs(p['height']-c['pad_height'])<1e-7,(n,pin,'shape')
 assert sorted(pads)==['1','2'],n
out={'status':'PASS','added_components':len(spec),'added_conductive_pads':2*len(spec),'historical_value_and_net_assignment':'matches','supplier':'JLCPCB C25792, imported 0402WGF4702TCE','placement_qualification':'Separate placement, courtyard and clearance checks required'}
(ROOT/'dist/carrier-additions-verification.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out))
