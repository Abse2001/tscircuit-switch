"""Plan short ground-pad escape traces to economy vias; candidate, not acceptance."""
import analyze_ground_islands as a
from shapely.geometry import Point,LineString,Polygon
from shapely.ops import unary_union
from shapely.strtree import STRtree
import json,math
j=a.j;via_obs=[];stub_obs=[]
for x in j:
 if x['type'] in ['pcb_smtpad','pcb_plated_hole']:
  g=a.pad_shape(x);via_obs.append(g.buffer(.375));p=a.pp[x['pcb_port_id']];ground='GND' in a.pn[p['source_port_id']]
  if not ground and 'top' in x.get('layers',[x.get('layer')]):stub_obs.append(g.buffer(.22))
 elif x['type']=='pcb_via':
  via_obs.append(Point(x['x'],x['y']).buffer(max((x['outer_diameter']+.45)/2+.15,(x['hole_diameter']+.3)/2+.24)))
  if a.ns.get(x.get('source_net_id'))!='GND':stub_obs.append(Point(x['x'],x['y']).buffer(x['outer_diameter']/2+.22))
 elif x['type']=='pcb_trace':
  for u,v in zip(x['route'],x['route'][1:]):
   if u['route_type']=='wire' and v['route_type']=='wire' and u['layer']==v['layer']:
    g=LineString([(u['x'],u['y']),(v['x'],v['y'])]);via_obs.append(g.buffer(max(u['width'],v['width'])/2+(.351 if u['layer'] in ['inner1','inner2'] else .346)))
    if u['layer']=='top':stub_obs.append(g.buffer(max(u['width'],v['width'])/2+.22))
 elif x['type']=='pcb_hole':
  g=Point(x['x'],x['y']).buffer(x.get('hole_diameter',x.get('diameter',max(x.get('hole_width',0),x.get('hole_height',0))))/2+.65);via_obs.append(g);stub_obs.append(g)
tv=STRtree(via_obs);ts=STRtree(stub_obs);by={c['id']:c for c in a.conductors};main=unary_union([by[i]['g'] for i in a.groups[0]['pour_ids'] if set(by[i]['layers'])&{'inner1','bottom'}]);boundary=Polygon([(p['x'],p['y']) for p in next(x for x in j if x['type']=='pcb_board')['outline']]).buffer(-.525)
plans=[];unresolved=[]
for group in a.groups[1:]:
 for p in group['ports']:
  if p['label'] not in ['C605.pin2','C609.pin2']:raise ValueError('Unexpected isolated pad '+p['label'])
  coords=[(round(p['x']+ix*.1,6),round(p['y']+iy*.1,6)) for ix in range(-40,41) for iy in range(-40,41)];chosen=None
  for x,y in sorted(coords,key=lambda q:math.dist(q,(p['x'],p['y']))):
   center=Point(x,y)
   if not boundary.contains(center) or any(via_obs[int(k)].intersects(center) for k in tv.query(center)):continue
   annulus=center.buffer(.225).difference(center.buffer(.15))
   if annulus.intersection(main).area<.005:continue
   segment=LineString([(p['x'],p['y']),(x,y)])
   if any(stub_obs[int(k)].intersects(segment) for k in ts.query(segment)):continue
   if any(math.hypot(x-v['x'],y-v['y'])<.6 for v in plans):continue
   chosen={'name':f'VG{a.out["ground_vias"]+len(plans)+1}','x':x,'y':y,'port':p['label'],'length_mm':segment.length,'width_mm':.2};break
  if chosen:plans.append(chosen)
  else:unresolved.append(p['label'])
out={'status':'CANDIDATES_ONLY','vias_and_spurs':plans,'unresolved':unresolved,'hardware_accepted':False};(a.directory/'core-ground-spur-plan.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2));assert not unresolved
