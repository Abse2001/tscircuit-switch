"""Measure unapplied single-net searches against frozen native reference copper."""
from pathlib import Path
import json,hashlib,math,sys
from shapely.geometry import LineString,Polygon,Point
from shapely.ops import unary_union
from shapely.strtree import STRtree
from local_routing_context import Context
R=Path(__file__).resolve().parents[1];E=R/'evidence/controller/module-usb-pair';raw=(E/'physical-only-2-via-diagnostic.json').read_bytes();p=json.loads(raw)
c=Context(R/'dist/outer-drill-repair/circuit.json',p['baseline_sha256']);ground=json.loads((R/'dist/outer-drill-repair/ground-islands.json').read_text());assert ground['input_sha256']==c.sha
ids=set(ground['groups'][0]['pour_ids']);planes={}
for layer in ['inner1','inner2']:
 ps=[]
 for q in c.j:
  if q['type']!='pcb_copper_pour'or q['layer']!=layer or q['pcb_copper_pour_id']not in ids:continue
  s=q['brep_shape'];ps.append(Polygon([(v['x'],v['y'])for v in s['outer_ring']['vertices']], [[(v['x'],v['y'])for v in h['vertices']]for h in s.get('inner_rings',[])]))
 planes[layer]=unary_union(ps)
for path in p['paths']:c.emit(path['route'],path['net'],'diagnostic-'+path['net'])
rows=[]
for path in p['paths']:
 net=path['net'];route=path['route'];obs=[o for o in c.objects if o['net']!=net];tree=STRtree([o['g']for o in obs]);bad=[];crossings=[];segments=[];via_gaps=[]
 for k,(a,b) in enumerate(zip(route,route[1:])):
  if a['route_type']!=b['route_type']or a['route_type']!='wire'or a['layer']!=b['layer']:continue
  if (a['x'],a['y'])==(b['x'],b['y']):continue
  line=LineString([(a['x'],a['y']),(b['x'],b['y'])]);g=line.buffer(max(a['width'],b['width'])/2);inner='inner1'if a['layer']=='top'else'inner2'
  segments.append({'segment':k,'layer':a['layer'],'length_mm':line.length,'centerline_without_existing_main_GND_mm':line.difference(planes[inner]).length,'swept_copper_without_existing_main_GND_mm2':g.difference(planes[inner]).area})
  for idx in tree.query(g.buffer(.14)):
   o=obs[int(idx)]
   if a['layer']in o['layers']and g.distance(o['g'])<.12-1e-8:bad.append({'segment':k,'obstacle':o['id'],'gap_mm':g.distance(o['g'])})
   if inner in o['layers']and o['net']!='GND'and g.intersects(o['g']):crossings.append({'segment':k,'inner_layer':inner,'obstacle':o['id'],'net':o['net']})
 for a in route:
  if a['route_type']!='via':continue
  q=Point(a['x'],a['y'])
  for o in obs:
   if o['kind']=='wire'and o['id']!='known-reference-reservation'and {'top','bottom'}&o['layers']:
    gap=q.distance(o['g'])-.15
    if gap<.2-1e-8:via_gaps.append({'via_xy':[a['x'],a['y']],'obstacle':o['id'],'drill_to_wire_mm':gap})
 rows.append({'net':net,'length_mm':sum(s['length_mm']for s in segments),'vias':sum(a['route_type']=='via'for a in route),'native_not_built':True,'wire_clearance_failures':bad,'outer_drill_to_wire_failures':via_gaps,'projected_non_GND_crossings':crossings,'segments':segments})
out={'status':'REJECTED_AS_COMPLETE_PAIR_UNAPPLIED_GEOMETRY_DIAGNOSTIC','baseline_sha256':c.sha,'proposal_sha256':hashlib.sha256(raw).hexdigest(),'paths':rows,'skew_length_difference_mm':abs(rows[0]['length_mm']-rows[1]['length_mm']),'limitations':['Two independently searched 0.1mm traces are not a coupled 90ohm design.','Existing native GND geometry excludes proposed new signal drill antipads. Values expose existing uncovered areas only; no new reference acceptance.','No native build, restored-route, full drill, supply-partition, reference or SI acceptance. No carrier copper changed.']}
(E/'physical-diagnostic-analysis.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({'status':out['status'],'paths':[{'net':q['net'],'length_mm':q['length_mm'],'projected_crossings':len(q['projected_non_GND_crossings']),'outer_drill_failures':len(q['outer_drill_to_wire_failures'])}for q in rows]},indent=2))
