"""Propose local capacitor moves where signal fanout isolates ground lands.
No changes to pin nets, pad shapes, values or supplier models. Native checks required.
"""
import analyze_ground_islands as a
from shapely.geometry import Point,LineString,box,Polygon
from shapely.affinity import rotate,translate
from shapely.strtree import STRtree
from shapely.ops import unary_union
import json,math
j=a.j;sc={x['source_component_id']:x for x in j if x['type']=='source_component'};pc={x['pcb_component_id']:x for x in j if x['type']=='pcb_component'};moving={'C605','C609'};padsets={name:[] for name in moving};obstacles=[]
for x in j:
 if x['type'] in ['pcb_smtpad','pcb_plated_hole']:
  name=sc[pc[x['pcb_component_id']]['source_component_id']]['name']
  if name in moving:padsets[name].append(x);continue
  if 'top' in x.get('layers',[x.get('layer')]):obstacles.append(a.pad_shape(x).buffer(.15))
 elif x['type']=='pcb_via':obstacles.append(Point(x['x'],x['y']).buffer(x['outer_diameter']/2+.15))
 elif x['type']=='pcb_trace':
  for u,v in zip(x['route'],x['route'][1:]):
   if u['route_type']=='wire' and v['route_type']=='wire' and u['layer']==v['layer']=='top':obstacles.append(LineString([(u['x'],u['y']),(v['x'],v['y'])]).buffer(max(u['width'],v['width'])/2+.12))
 elif x['type']=='pcb_hole':obstacles.append(Point(x['x'],x['y']).buffer(x.get('hole_diameter',x.get('diameter',max(x.get('hole_width',0),x.get('hole_height',0))))/2+.3))
# Keep the passive body outside every other physical component's footprint envelope.
for c in pc.values():
 if c.get('source_component_id') not in sc or sc[c['source_component_id']]['name'] in moving or c.get('layer')!='top':continue
 if sc[c['source_component_id']]['name']=='ImportedBoard':continue
 x=c['center']['x'];y=c['center']['y'];obstacles.append(box(x-c['width']/2,y-c['height']/2,x+c['width']/2,y+c['height']/2).buffer(.1))
courtyards={};court_obstacles=[]
for x in j:
 if x['type'] not in ['pcb_courtyard_rect','pcb_courtyard_outline'] or x.get('layer')!='top':continue
 if x['type']=='pcb_courtyard_outline':g=Polygon([(p['x'],p['y']) for p in x['outline']])
 else:
  cx=x['center']['x'];cy=x['center']['y'];g=box(cx-x['width']/2,cy-x['height']/2,cx+x['width']/2,cy+x['height']/2)
  g=rotate(g,x.get('ccw_rotation',0),origin=(cx,cy))
 name=sc[pc[x['pcb_component_id']]['source_component_id']]['name']
 if name in moving:courtyards[name]=g
 else:court_obstacles.append(g.buffer(.001))
ct=STRtree(court_obstacles)
tree=STRtree(obstacles);by={x['id']:x for x in a.conductors};main=unary_union([by[i]['g'] for i in a.groups[0]['pour_ids'] if 'top' in by[i]['layers']]);plans=[];placed=[]
for name,anchor in [('C605',(-3.424936,-15.399929)),('C609',(.599948,-21.425063))]:
 c=next(c for c in pc.values() if c.get('source_component_id') in sc and sc[c['source_component_id']]['name']==name);ox=c['center']['x'];oy=c['center']['y'];options=[]
 for ix in range(-50,51):
  for iy in range(-50,51):
   x=round(anchor[0]+ix*.1,6);y=round(anchor[1]+iy*.1,6)
   for rotation in [0,90,180,270]:
    shapes=[translate(rotate(a.pad_shape(p),rotation-c['rotation'],origin=(ox,oy)),x-ox,y-oy) for p in padsets[name]]
    # Footprint envelope conservatively represents the passive body and lands.
    envelope=unary_union(shapes).envelope
    if any(obstacles[int(k)].intersects(envelope) for k in tree.query(envelope)):continue
    court=translate(rotate(courtyards[name],rotation-c['rotation'],origin=(ox,oy)),x-ox,y-oy)
    if any(court_obstacles[int(k)].intersects(court) for k in ct.query(court)):continue
    if any(court.distance(other)<.001 for other in placed):continue
    ground=next(g for p,g in zip(padsets[name],shapes) if a.sp[a.pp[p['pcb_port_id']]['source_port_id']]['pin_number']==2)
    if ground.intersection(main).area<.03:continue
    power=next(g for p,g in zip(padsets[name],shapes) if a.sp[a.pp[p['pcb_port_id']]['source_port_id']]['pin_number']==1)
    # Short straight approach from the chosen MCU supply pad to this capacitor.
    options.append((Point(*anchor).distance(power),math.hypot(x-ox,y-oy),x,y,rotation,court,shapes))
 if not options:raise ValueError('No clear capacitor candidate '+name)
 best=min(options,key=lambda q:q[:5]);distance,_,x,y,rotation,envelope,shapes=best;placed.append(envelope)
 pins=[]
 for pad,g in zip(padsets[name],shapes):
  pin=a.sp[a.pp[pad['pcb_port_id']]['source_port_id']]['pin_number'];pins.append({'pin':pin,'old_center':[pad['x'],pad['y']],'new_center':[g.centroid.x,g.centroid.y]})
 plans.append({'name':name,'old_center':[ox,oy],'new_center':[x,y],'old_rotation':c['rotation'],'new_rotation':rotation,'anchor_mcu_supply_center':anchor,'supply_pad_edge_distance_mm':distance,'pins':pins})
out={'status':'PROPOSED_ONLY','reason':'Recover ground connection after controller flash/clock fanout; keep capacitors near MCU supply pads','moves':plans,'hardware_accepted':False};(a.r/'evidence/controller-cap-placement.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
rows=['import React,{Children,cloneElement} from "react";','import Board from "./controller-ground-repair";','const moves='+json.dumps({p['name']:{'pcbX':p['new_center'][0],'pcbY':p['new_center'][1],'pcbRotation':p['new_rotation']} for p in plans})+';','export default()=>{const base=Board();return cloneElement(base,{},...Children.toArray(base.props.children).map((child:any)=>moves[child.props?.name as keyof typeof moves]?cloneElement(child,moves[child.props.name as keyof typeof moves]):child));};'];(a.r/'studies/controller-cap-placement.tsx').write_text('\n'.join(rows)+'\n')
s=(a.r/'scripts/build_controller_ground_repair.tsx').read_text().replace('controller-ground-repair','controller-cap-placement');(a.r/'scripts/build_controller_cap_placement.tsx').write_text(s)
