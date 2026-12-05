"""Explicit new-plane/drill and new-power-via/inner-GND clearance screen."""
import json,hashlib
from pathlib import Path
from shapely.geometry import Point,Polygon
R=Path(__file__).resolve().parents[1];d=R/'dist/ctrl-3v3-repair';raw=(d/'circuit.json').read_bytes();j=json.loads(raw);base=json.load(open(R/'dist/ctrl-3v3-local/circuit.json'));oldids={v['pcb_via_id'] for v in base if v['type']=='pcb_via'};ns={x['source_net_id']:x['name'] for x in j if x['type']=='source_net'};st={x['source_trace_id']:x for x in j if x['type']=='source_trace'}
def net(t):
 s=t.get('source_trace_id');return ns[s] if s in ns else next(iter({ns[n] for n in st.get(s,{}).get('connected_source_net_ids',[])}),None)
tn={t['pcb_trace_id']:net(t) for t in j if t['type']=='pcb_trace'};pairs=[]
for p in j:
 if p['type']!='pcb_copper_pour' or p['layer'] not in ['inner1','inner2']:continue
 n=ns[p['source_net_id']];b=p['brep_shape'];g=Polygon([(v['x'],v['y']) for v in b['outer_ring']['vertices']], [[(v['x'],v['y']) for v in h['vertices']] for h in b.get('inner_rings',[])])
 for v in j:
  if v['type']!='pcb_via':continue
  vn=tn.get(v.get('pcb_trace_id'),ns.get(v.get('source_net_id')))
  if vn==n or (n!='CTRL_3V3' and v['pcb_via_id'] in oldids):continue
  gap=Point(v['x'],v['y']).distance(g)-v['hole_diameter']/2
  if gap<.5:pairs.append({'via':v['pcb_via_id'],'via_net':vn,'pour':p['pcb_copper_pour_id'],'pour_net':n,'layer':p['layer'],'drill_edge_to_copper_mm':gap})
bad=[p for p in pairs if p['drill_edge_to_copper_mm']<.2-1e-6];out={'input_sha256':hashlib.sha256(raw).hexdigest(),'scope':'New CTRL_3V3 inner2 plane against all different-net via drills; new power vias against inner1 GND','requirement_mm':.2,'minimum_mm':min(p['drill_edge_to_copper_mm'] for p in pairs),'below_requirement':bad,'checked_nearby_pairs':len(pairs),'fabrication_accepted':False};(d/'power-plane-drill-clearance.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out));assert not bad
