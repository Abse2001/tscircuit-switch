"""Measure actual main-GND projection and return-via attachment, no SI acceptance."""
from pathlib import Path
import json,hashlib,sys
from shapely.geometry import Polygon,LineString,Point
from shapely.ops import unary_union,linemerge
R=Path(__file__).resolve().parents[1];D=R/(sys.argv[1]if len(sys.argv)>1 else'dist/audio-ground-corridors');j=json.loads((D/'circuit.json').read_text());sha=hashlib.sha256((D/'circuit.json').read_bytes()).hexdigest();g=json.loads((D/'ground-islands.json').read_text());assert g['input_sha256']==sha;ids=set(g['groups'][0]['pour_ids']);planes={}
for l in ['inner1','inner2']:
 ps=[]
 for p in j:
  if p['type']=='pcb_copper_pour'and p['layer']==l and p['pcb_copper_pour_id']in ids:
   b=p['brep_shape'];ps.append(Polygon([(v['x'],v['y'])for v in b['outer_ring']['vertices']], [[(v['x'],v['y'])for v in h['vertices']]for h in b.get('inner_rings',[])]))
 planes[l]=unary_union(ps)
traces=[t for t in j if t['type']=='pcb_trace'and t['pcb_trace_id']in ['upstream_pair_USB_PORT3_N_0','upstream_pair_USB_PORT3_P_0']];zones=unary_union([Point(v['x'],v['y']).buffer(.6)for t in traces for v in t['route']if v['route_type']=='via']);legs=[]
for t in traces:
 row={'track':t['pcb_trace_id']}
 for l,adj in [('top','inner1'),('bottom','inner2')]:
  lines=[LineString([(a['x'],a['y']),(b['x'],b['y'])])for a,b in zip(t['route'],t['route'][1:])if a['route_type']==b['route_type']=='wire'and a['layer']==b['layer']==l and(a['x'],a['y'])!=(b['x'],b['y'])];wire=unary_union(lines);strip=linemerge(wire).buffer(.3,cap_style=2,join_style=1);missing=strip.difference(zones).difference(planes[adj]);linegap=wire.difference(zones).difference(planes[adj]);row[l]={'wire_mm':wire.length,'raw_without_main_GND_mm':wire.difference(planes[adj]).length,'outside_all_signal_via_zones_without_GND_mm':linegap.length,'wire_plus_0p15mm_lateral_margin_missing_GND_mm2':missing.area,'margin_missing_bounds_mm':list(missing.bounds)if missing.area>1e-7 else None}
 legs.append(row)
p=json.loads((R/'evidence/controller/audio-ground-corridors/plan.json').read_text());returns=[]
for q in p['ground_vias']:
 v=next(v for v in j if v['type']=='pcb_via'and abs(v['x']-q['x'])<1e-7 and abs(v['y']-q['y'])<1e-7);ring=Point(v['x'],v['y']).buffer(.225).difference(Point(v['x'],v['y']).buffer(.15));areas={l:ring.intersection(planes[l]).area for l in planes};returns.append({'xy_mm':[v['x'],v['y']],'annulus_main_GND_contact_mm2':areas})
out={'status':'ACTUAL_MAIN_GND_PROJECTION_AND_RETURN_CONTACT_DIAGNOSTIC_ONLY','input_sha256':sha,'legs':legs,'ground_returns':returns,'diagnostic_via_radius_mm':.6,'radius_and_lateral_margin_are_USB_requirements':False,'impedance_return_inductance_eye_USB_and_hardware_accepted':False,'order_ready':False}
(D/'ground-reference-measurement.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
