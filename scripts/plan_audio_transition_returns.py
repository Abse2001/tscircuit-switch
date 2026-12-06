"""Measure actual two-plane return attachment and propose nearer GND stitches.

Distance is a geometric optimization objective, never an SI acceptance limit.
All existing copper and holes remain immutable. No native board is written.
"""
from pathlib import Path
import json, math
from shapely.geometry import Point, Polygon
from shapely.ops import unary_union
from shapely.strtree import STRtree
from local_routing_context import Context

R=Path(__file__).resolve().parents[1];D=R/'evidence/controller/audio-transition-returns';D.mkdir(exist_ok=True)
c=Context(R/'dist/audio-reference-margin/circuit.json','fd00443059e12ffc1c8f71aa37ce668c2bf0765c86c8ce9e886d7f8fc8aeed94')
g=json.loads((R/'dist/audio-reference-margin/ground-islands.json').read_text());assert g['input_sha256']==c.sha
ids=set(g['groups'][0]['pour_ids']);planes={}
for layer in ['inner1','inner2']:
 ps=[]
 for p in c.j:
  if p['type']=='pcb_copper_pour'and p['layer']==layer and p['pcb_copper_pour_id']in ids:
   b=p['brep_shape'];ps.append(Polygon([(v['x'],v['y'])for v in b['outer_ring']['vertices']], [[(v['x'],v['y'])for v in h['vertices']]for h in b.get('inner_rings',[])]))
 planes[layer]=unary_union(ps)
def fully_attached(x,y):
 q=Point(x,y);ring=q.buffer(.225).difference(q.buffer(.15));return all(ring.difference(p).area<1e-8 for p in planes.values())
ground=[]
for o in c.objects:
 if o['kind']=='via'and o['net']=='GND':
  q=o['g'].centroid
  if fully_attached(q.x,q.y):ground.append((q.x,q.y))
ground=list(set(ground));assert ground
signals=[]
for t in c.j:
 if t['type']=='pcb_trace'and t['pcb_trace_id']in ['upstream_pair_USB_PORT3_N_0','upstream_pair_USB_PORT3_P_0']:
  for i,v in enumerate(t['route']):
   if v['route_type']=='via':signals.append({'track':t['pcb_trace_id'],'node':i,'xy_mm':[v['x'],v['y']]})
def nearest(xy,sites):
 site=min(sites,key=lambda p:math.dist(xy,p));return {'xy_mm':list(site),'distance_mm':math.dist(xy,site)}
for s in signals:s['before']=nearest(s['xy_mm'],ground)
# GND stitches support the reference; virtual foreign-signal shadows are not
# physical obstacles for GND. Every actual pad, wire and barrel is retained.
c.objects=[o for o in c.objects if o['net']!='GND_REFERENCE_RESERVATION']
added=[];trials=[]
for s in sorted(signals,key=lambda s:-s['before']['distance_mm']):
 xy=s['xy_mm'];current=nearest(xy,ground+[(v['x'],v['y'])for v in added])
 tree=STRtree([o['g']for o in c.objects]);winner=None;tested=0
 # A 0.05 mm grid in a bounded 4 x 4 mm box; nearest legal site first.
 candidates=sorted((math.hypot(i,k),round(xy[0]+i*.05,8),round(xy[1]+k*.05,8))for i in range(-40,41)for k in range(-40,41))
 for _,x,y in candidates:
  if math.dist(xy,(x,y))>=current['distance_mm']-.1:break
  tested+=1;q=Point(x,y)
  if not fully_attached(x,y):continue
  ok=True
  for z in tree.query(q.buffer(.7)):
   o=c.objects[int(z)]
   if o['kind']=='pad':need=.22501 if o['net']=='GND'else .42501 if{'inner1','inner2'}&o['layers']else .37501
   elif o['kind']=='via':need=.376 if o['net']=='GND'else .42501
   elif o['net']=='GND':continue
   else:need=.42501 if{'inner1','inner2'}&o['layers']else .34501
   if q.distance(o['g'])<need:ok=False;break
  if ok:winner={'x':x,'y':y,'target_signal_xy_mm':xy,'previous_nearest_mm':current['distance_mm'],'new_nearest_mm':math.dist(xy,(x,y))};break
 trials.append({'track':s['track'],'node':s['node'],'sites_checked':tested,'improved':winner is not None})
 if winner:
  added.append(winner);c.objects.append({'kind':'via','id':'transition-return-'+str(len(added)),'g':Point(winner['x'],winner['y']).buffer(.225),'layers':{'top','inner1','inner2','bottom'},'net':'GND'});print('RETURN',winner,flush=True)
for s in signals:s['planned_after']=nearest(s['xy_mm'],ground+[(v['x'],v['y'])for v in added])
out={'status':'ADDITIVE_RETURN_PLAN_REQUIRES_NATIVE_GROUND_AND_REFERENCE_CHECKS','baseline_sha256':c.sha,'existing_vias_fully_attached_to_both_inner_main_GND_pours':len(ground),'ground_vias':added,'signals':signals,'trials':trials,'distance_is_SI_acceptance_criterion':False,'order_ready':False,'hardware_accepted':False}
(D/'plan.json').write_text(json.dumps(out,indent=2)+'\n');print('PROPOSED',len(added),'new full-stack GND vias',flush=True)
