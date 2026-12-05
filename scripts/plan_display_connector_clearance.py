"""Find a provisional J120 location that frees controller through-via escapes.
Checks bottom copper/pads and through-vias, not folded FPC fit or enclosure CAD.
"""
import json,math,hashlib
from pathlib import Path
from shapely.geometry import Point,LineString
from shapely.affinity import translate
from shapely.strtree import STRtree
import analyze_ground_islands as a
r=a.r;j=a.j;cs={x['source_component_id']:x['name'] for x in j if x['type']=='source_component'};pcs={x['pcb_component_id']:x for x in j if x['type']=='pcb_component'};pc=next(x for x in pcs.values() if cs.get(x['source_component_id'])=='J120');pid=pc['pcb_component_id'];pads=[x for x in j if x['type'] in ['pcb_smtpad','pcb_plated_hole'] and x['pcb_component_id']==pid];pp={x['pcb_port_id']:x for x in j if x['type']=='pcb_port'};ownports={x['pcb_port_id'] for x in pads};owntraces=set()
for t in j:
 if t['type']=='pcb_trace' and any(v in ownports for p in t['route'] for k,v in p.items() if k in ['start_pcb_port_id','end_pcb_port_id']):owntraces.add(t['pcb_trace_id'])
assert len(pads)==52 and len(owntraces)==3
vias=[x for x in j if x['type']=='pcb_via'];wires=[]
for t in j:
 if t['type']!='pcb_trace' or t['pcb_trace_id'] in owntraces:continue
 for u,v in zip(t['route'],t['route'][1:]):
  if u['route_type']==v['route_type']=='wire' and u['layer']==v['layer']=='bottom':wires.append(LineString([(u['x'],u['y']),(v['x'],v['y'])]).buffer(max(u['width'],v['width'])/2))
proposals=[]
via_geoms=[Point(v['x'],v['y']).buffer(v['outer_diameter']/2+.15001) for v in vias]
obstacles=via_geoms+[w.buffer(.12001) for w in wires];tree=STRtree(obstacles)
for dx in sorted([i*.5 for i in range(-24,25)],key=abs):
 for tick in range(260,331):
  y=-tick/10;dy=y-pc['center']['y'];newpads=[translate(a.pad_shape(p),dx,dy) for p in pads];bad=0
  for g in newpads:
   if any(g.intersects(obstacles[int(k)]) for k in tree.query(g)):bad+=1
  proposals.append({'x':pc['center']['x']+dx,'y':y,'dx':dx,'dy':dy,'conflicting_pads':bad})
legal=[p for p in proposals if not p['conflicting_pads']]
if not legal:
 print(json.dumps(sorted(proposals,key=lambda p:p['conflicting_pads'])[:10],indent=2))
 assert False,'No candidate without copper conflict'
chosen=min(legal,key=lambda p:(math.hypot(p['dx'],p['y']+30),abs(p['dx'])))
out={'baseline_sha256':hashlib.sha256((a.directory/'circuit.json').read_bytes()).hexdigest(),'component':'J120','old_xy':[pc['center']['x'],pc['center']['y']],'new_xy':[chosen['x'],chosen['y']],'translated_pad_count':52,'translated_local_tie_trace_count':3,'other_pads_and_routes_must_remain_exact':True,'planar_cable_lower_bound_old_mm':49.98+pc['center']['y'],'planar_cable_lower_bound_new_mm':math.hypot(chosen['dx'],49.98+chosen['y']),'available_tail_min_mm':45,'layer_and_contact_orientation_changed':False,'folded_cable_fit_accepted':False,'candidate_electrical_screen':proposals,'status':'Provisional candidate; native DRC, ground, actual model and cable fit still required','hardware_accepted':False};p=r/'evidence/display-relocation';p.mkdir(exist_ok=True);(p/'placement-plan.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items() if k!='candidate_electrical_screen'},indent=2))
