"""Bounded inner2 GND patches, one retained-power feed and local return vias.

Planning only; real native plane attachment/coverage and all old ports must pass.
"""
from pathlib import Path
import json,math
from shapely.geometry import Point,Polygon,LineString,box
from shapely.ops import unary_union
from shapely.strtree import STRtree
from local_routing_context import Context
from local_copper_router import solve
R=Path(__file__).resolve().parents[1];D=R/'evidence/controller/audio-ground-corridors';D.mkdir(exist_ok=True)
c=Context(R/'dist/audio-reference-crossings-six/circuit.json','a5a469f9fc6149c125de297ffa6af6d3bd170c75f6cd3405070c235fc504c310')
g=json.loads((R/'dist/audio-reference-crossings-six/ground-islands.json').read_text());assert g['input_sha256']==c.sha;ids=set(g['groups'][0]['pour_ids']);ps=[]
for q in c.j:
 if q['type']=='pcb_copper_pour'and q['layer']=='inner1'and q['pcb_copper_pour_id']in ids:
  b=q['brep_shape'];ps.append(Polygon([(p['x'],p['y'])for p in b['outer_ring']['vertices']], [[(p['x'],p['y'])for p in h['vertices']]for h in b.get('inner_rings',[])]))
plane=unary_union(ps);patches=[[-5.,-1.,1.5,22.5],[13.6,-7.4,28.3,-2.5]];proposed=unary_union([box(*b).buffer(-.3,join_style=2)for b in patches])
for t in c.j:
 if t['type']!='pcb_trace'or not t['pcb_trace_id'].startswith('upstream_pair_'):continue
 for a,b in zip(t['route'],t['route'][1:]):
  if a['route_type']==b['route_type']=='wire'and a['layer']==b['layer']and(a['x'],a['y'])!=(b['x'],b['y']):c.objects.append({'kind':'wire','id':'new-pair-reference-reservation','g':LineString([(a['x'],a['y']),(b['x'],b['y'])]).buffer(max(a['width'],b['width'])/2+.23),'layers':{'inner1'if a['layer']=='top'else'inner2'},'net':'GND_REFERENCE_RESERVATION'})
t=next(t for t in c.j if t['type']=='pcb_trace'and t['pcb_trace_id']=='local_ctrl_3v3_31');v=next(v for v in t['route']if v['route_type']=='via');assert c.trace_nets[t['pcb_trace_id']]=='CTRL_3V3'
ctrl=json.loads((R/'dist/audio-reference-crossings-six/ctrl-3v3-islands.json').read_text());assert ctrl['input_sha256']==c.sha;ctrlids=set(ctrl['groups'][0]['pour_ids']);polys=[]
for x in c.j:
 if x['type']=='pcb_copper_pour'and x['layer']=='inner2'and x['pcb_copper_pour_id']in ctrlids:
  b=x['brep_shape'];polys.append(Polygon([(p['x'],p['y'])for p in b['outer_ring']['vertices']], [[(p['x'],p['y'])for p in h['vertices']]for h in b.get('inner_rings',[])]))
target=unary_union(polys).difference(unary_union([box(*b).buffer(.5,join_style=2)for b in patches]))
r=solve(c.objects,'CTRL_3V3',(v['x'],v['y'],'inner2'),(v['x'],-1.5,'inner2'),['inner2'],0,width=.25,bounds=(15,-3.2,19,-.8),step=.05,goal_is_plane=True,plane_geometry=target)
power={'net':'CTRL_3V3','source_parent_track':t['pcb_trace_id'],'source_trace_id':t['source_trace_id'],'connectsTo':t['connectsTo'],'width_mm':.25,'route':r};c.emit(r,'CTRL_3V3','ground-corridor-power-feed')
# GND barrels support a reference instead of cutting it, so reference-only
# reservations are excluded here; all actual outer/inner metal remains checked.
c.objects=[o for o in c.objects if o['net']!='GND_REFERENCE_RESERVATION'];vias=[];trials=[]
for index,preferred in enumerate([(-3.1,19.9),(-3.1,17.4),(-.3,1.3),(15.9,-3.2),(25.9,-3.8)]):
 tree=STRtree([o['g']for o in c.objects]);winner=None
 for _,x,y in sorted((math.hypot(i,k),round(preferred[0]+i*.05,8),round(preferred[1]+k*.05,8))for i in range(-50,51)for k in range(-50,51)):
  q=Point(x,y);ring=q.buffer(.225)
  if not plane.covers(ring)or not proposed.covers(ring):continue
  ok=True
  for z in tree.query(q.buffer(.7)):
   o=c.objects[int(z)]
   if o['kind']=='pad':need=.22501 if o['net']=='GND'else .42501 if{'inner1','inner2'}&o['layers']else .37501
   elif o['kind']=='via':need=.376 if o['net']=='GND'else .42501
   elif o['net']=='GND':continue
   else:need=.42501 if{'inner1','inner2'}&o['layers']else .34501
   if q.distance(o['g'])<need:ok=False;break
  if ok:winner={'x':x,'y':y,'preferred_xy_mm':list(preferred),'preferred_index':index,'required_field_return':index in [2,3]};break
 if not winner:trials.append({'preferred':preferred,'index':index,'required_field_return':index in [2,3],'reason':'No clear via on actual inner1 GND and proposed inset patch within 2.5mm'});continue
 vias.append(winner);c.objects.append({'kind':'via','id':'new-return-'+str(len(vias)),'g':Point(winner['x'],winner['y']).buffer(.225),'layers':{'top','inner1','inner2','bottom'},'net':'GND'});print('GND_RETURN',winner,flush=True)
out={'status':'GND_CORRIDOR_PLAN_REQUIRES_NATIVE_CTRL_GND_AND_REFERENCE_PROOF'if all(any(v['preferred_index']==i for v in vias)for i in [2,3])else'PARTIAL_NO_NATIVE_COPPER_APPLIED','baseline_sha256':c.sha,'baseline_native_directory':'dist/audio-reference-crossings-six','patch_bounds_mm':patches,'CTRL_cutout_gap_mm':.2,'ground_vias':vias,'power_paths':[power],'trials':trials,'order_ready':False,'hardware_accepted':False}
(D/'plan.json').write_text(json.dumps(out,indent=2)+'\n');print(out['status'],flush=True)
