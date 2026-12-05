"""Find economy through-via candidates that join grounded islands, never via-in-pad.
Diagnostic candidates only; native rebuild and full DRC are required.
"""
import analyze_ground_islands as a
from shapely.geometry import Point,LineString,Polygon
from shapely.ops import unary_union
from shapely.strtree import STRtree
import math,json,sys
j=a.j;ports=a.pp
# All copper pad outlines are conservatively avoided, including same-net pads.
obstacles=[]
for x in j:
 if x['type'] in ['pcb_smtpad','pcb_plated_hole']:obstacles.append(a.pad_shape(x).buffer(.375))
 elif x['type']=='pcb_via':obstacles.append(Point(x['x'],x['y']).buffer(max((x['outer_diameter']+.45)/2+.15,(x['hole_diameter']+.3)/2+.24)))
 elif x['type']=='pcb_hole':obstacles.append(Point(x['x'],x['y']).buffer(x.get('hole_diameter',x.get('diameter',max(x.get('hole_width',0),x.get('hole_height',0))))/2+.65))
 elif x['type']=='pcb_trace':
  route=x['route']
  for u,v in zip(route,route[1:]):
   if u['route_type']=='wire' and v['route_type']=='wire' and u['layer']==v['layer']:
    obstacles.append(LineString([(u['x'],u['y']),(v['x'],v['y'])]).buffer(max(u['width'],v['width'])/2+.225+.12))
# Existing vias have complete stack spans; checking all layers is conservative.
tree=STRtree(obstacles);board=next(x for x in j if x['type']=='pcb_board');boundary=Polygon([(p['x'],p['y']) for p in board['outline']]).buffer(-.525)
byid={c['id']:c for c in a.conductors};main=unary_union([byid[i]['g'] for i in a.groups[0]['pour_ids'] if 'inner1' in byid[i]['layers'] or 'bottom' in byid[i]['layers']])
plans=[];unresolved=[]
for group in a.groups[1:]:
 if not group['ports']:continue
 target=unary_union([byid[i]['g'] for i in group['pour_ids']]+[byid[p['id']]['g'] for p in group['ports']]);cx=sum(p['x'] for p in group['ports'])/group['port_count'];cy=sum(p['y'] for p in group['ports'])/group['port_count']
 candidates=set()
 for p in group['ports']:
  for ix in range(-32,33):
   for iy in range(-32,33):candidates.add((round(p['x']+ix*.1,4),round(p['y']+iy*.1,4)))
 chosen=None
 for x,y in sorted(candidates,key=lambda p:(p[0]-cx)**2+(p[1]-cy)**2):
  center=Point(x,y)
  if not boundary.contains(center) or any(obstacles[int(k)].intersects(center) for k in tree.query(center)):continue
  annulus=center.buffer(.225,quad_segs=64).difference(center.buffer(.15,quad_segs=64))
  if annulus.intersection(target).area<.005 or annulus.intersection(main).area<.005:continue
  if any(math.hypot(x-v['x'],y-v['y'])<.6 for v in plans):continue
  chosen={'name':f'VG{a.out["ground_vias"]+len(plans)+1}','x':x,'y':y,'joins_ports':[p['label'] for p in group['ports']],'hole_diameter':.3,'outer_diameter':.45,'layers':['top','inner1','inner2','bottom']};break
 if chosen:plans.append(chosen)
 else:unresolved.append([p['label'] for p in group['ports']])
out={'status':'DIAGNOSTIC_CANDIDATES','vias':plans,'unresolved_groups':unresolved,'hardware_accepted':False};(a.directory/'stitch-plan.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
if '--write-study' in sys.argv:
 rows=['import React,{Children,cloneElement} from "react";','import Board from "./control-relocated-escape";','export default()=>{const base=Board();return cloneElement(base,{},...Children.toArray(base.props.children),']
 for p in plans:rows.append('<via name='+json.dumps(p['name'])+' pcbX={'+str(p['x'])+'} pcbY={'+str(p['y'])+'} holeDiameter="0.3mm" outerDiameter="0.45mm" fromLayer="top" toLayer="bottom" connectsTo="net.GND" tented="both_sides"/>,')
 rows.append(');};');(a.r/'studies/control-relocated-ground-repair.tsx').write_text('\n'.join(rows)+'\n')
 s=(a.r/'scripts/build_ground_coverage.tsx').read_text().replace('../studies/ground-coverage','../studies/control-relocated-ground-repair').replace("out='dist/ground-coverage'","out='dist/control-relocated-ground-repair'");(a.r/'scripts/build_control_relocated_ground_repair.tsx').write_text(s)
