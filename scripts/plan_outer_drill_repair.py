"""Greedy bounded via displacement with coupled wire/contact/reference checks.

Only an explicit point transform is proposed; no native board file is modified.
"""
from pathlib import Path
import json,math,hashlib
from collections import defaultdict
from shapely.geometry import Point,LineString,Polygon
from shapely.ops import unary_union
from shapely.strtree import STRtree
from local_routing_context import Context
R=Path(__file__).resolve().parents[1];E=R/'evidence/routing/outer-drill-repair';E.mkdir(parents=True,exist_ok=True)
B=R/'dist/hub-upstream-pair';SHA='ba861c4e6d656f874004866e86ae852cec77a6ce1324fd4ac400c373d11952ea';c=Context(B/'circuit.json',SHA)
f=json.loads((B/'outer-via-drill-clearance.json').read_text());assert f['input_sha256']==SHA and len(f['findings'])==42
c.objects=[o for o in c.objects if o['net']!='GND_REFERENCE_RESERVATION'];baseline_objects=list(c.objects)
traces={t['pcb_trace_id']:t for t in c.j if t['type']=='pcb_trace'};routes={k:t['route']for k,t in traces.items()};oldroutes=dict(routes)
# Main plane geometry is used solely to reserve existing RF ground coverage.
g=json.loads((B/'ground-islands.json').read_text());assert g['input_sha256']==SHA;ids=set(g['groups'][0]['pour_ids']);planes={}
for layer in ['inner1','inner2']:
 shapes=[]
 for t in c.j:
  if t['type']=='pcb_copper_pour'and t['layer']==layer and t['pcb_copper_pour_id']in ids:
   b=t['brep_shape'];shapes.append(Polygon([(v['x'],v['y'])for v in b['outer_ring']['vertices']], [[(v['x'],v['y'])for v in h['vertices']]for h in b.get('inner_rings',[])]))
 planes[layer]=unary_union(shapes)
rf={'CTRL_USB_N','CTRL_USB_P','CTRL_SWITCH_USB_N','CTRL_SWITCH_USB_P','AUDIO_USB_N','AUDIO_USB_P','USB_PORT3_N','USB_PORT3_P','HUB_UPSTREAM_N','HUB_UPSTREAM_P','AUDIO_XTI','AUDIO_XTO','HUB_XTAL1','HUB_XTAL2'}
rfzones=unary_union([Point(q['x'],q['y']).buffer(.65)for tid,r in routes.items()if c.trace_nets[tid]in rf for q in r if q['route_type']=='via'])
coverage={l:[]for l in planes}
for tid,r in routes.items():
 if c.trace_nets[tid]not in rf:continue
 for a,b in zip(r,r[1:]):
  if a['route_type']==b['route_type']=='wire'and a['layer']==b['layer']and a['layer']in ['top','bottom']:
   layer='inner1'if a['layer']=='top'else'inner2';coverage[layer].append(LineString([(a['x'],a['y']),(b['x'],b['y'])]).buffer(max(a['width'],b['width'])/2+.15))
protected={l:unary_union(v).intersection(planes[l]).difference(rfzones)for l,v in coverage.items()}
coords={}
for q in f['findings']:coords[(q['via_net'],tuple(q['via_xy_mm']))]=True
jobs=sorted(coords,key=lambda k:min(q['drill_edge_to_wire_copper_mm']for q in f['findings']if q['via_net']==k[0]and tuple(q['via_xy_mm'])==k[1]))
moves=[];failed=[];changed=set();reasons=defaultdict(int)
close=lambda a,b:math.dist(a,b)<1e-7

def transform(route,old,new):
 return[{**q,'x':new[0],'y':new[1]}if close((q['x'],q['y']),old)else dict(q)for q in route]

def check(net,old,new,touched):
 pt=Point(new);oldpt=Point(old);affected=set(touched)
 others=[o for o in c.objects if not any(o['id'].startswith(t+':')for t in affected)and not(o['kind']=='via'and o['net']==net and close(tuple(o['g'].centroid.coords)[0],old))]
 tree=STRtree([o['g']for o in others])
 for idx in tree.query(pt.buffer(.8)):
  o=others[int(idx)];d=pt.distance(o['g'])
  if o['kind']=='pad':
   need=.22501 if o['net']==net else .37501
   if d<need:return False,'via-pad'
  elif o['kind']=='via':
   if pt.distance(o['g'].centroid)<.6001:return False,'via-via'
  elif o['net']!=net:
   # Exact circle-to-round-wire distance uses the stored copper geometry;
   # extra0.001mm guards polygonal end-cap approximation in this planner.
   need=.356 if {'top','bottom'}&o['layers']else .3502
   if d<need:return False,'via-wire'
 radius=.15 if net=='GND'else .5
 delta=pt.buffer(radius).difference(oldpt.buffer(radius))
 if any(delta.intersection(p).area>1e-10 for p in protected.values()):return False,'RF-hole-reservation'
 out={tid:transform(routes[tid],old,new)for tid in touched}
 for tid,r in out.items():
  oldr=routes[tid]
  for i,(a,b)in enumerate(zip(r,r[1:])):
   if a==oldr[i]and b==oldr[i+1]:continue
   if a['route_type']!=b['route_type']or a['route_type']!='wire'or a['layer']!=b['layer']or(a['x'],a['y'])==(b['x'],b['y']):continue
   line=LineString([(a['x'],a['y']),(b['x'],b['y'])]);half=max(a['width'],b['width'])/2;shape=line.buffer(half)
   for idx in tree.query(shape.buffer(.36)):
    o=others[int(idx)]
    if o['net']==net:continue
    if o['kind']=='via':
     if line.distance(o['g'].centroid)-half-.15<.2001:return False,'wire-drill'
    elif a['layer']in o['layers']and shape.distance(o['g'])<.12001:return False,'wire-copper'
   if net in rf and a['layer']in ['top','bottom']:
    layer='inner1'if a['layer']=='top'else'inner2';prior=LineString([(oldr[i]['x'],oldr[i]['y']),(oldr[i+1]['x'],oldr[i+1]['y'])]).buffer(half+.15)
    if shape.buffer(.15).difference(rfzones).difference(planes[layer]).area>prior.difference(rfzones).difference(planes[layer]).area+1e-8:return False,'RF-wire-reservation'
 return out,None

for net,xy in jobs:
 touched=[tid for tid,r in routes.items()if c.trace_nets[tid]==net and any(close((q['x'],q['y']),xy)for q in r)]
 candidates=sorted([(round(xy[0]+i*.0025,7),round(xy[1]+k*.0025,7))for i in range(-12,13)for k in range(-12,13)if i or k],key=lambda q:(math.dist(q,xy),q))
 winner=None;local=defaultdict(int)
 for new in candidates:
  result,reason=check(net,xy,new,touched)
  if result is not False:winner=(new,result);break
  local[reason]+=1
 if winner is None:
  failed.append({'net':net,'xy_mm':list(xy),'touched_tracks':touched,'rejections':dict(local)});print('BLOCKED',net,xy,dict(local),flush=True);continue
 new,out=winner
 if touched:
  c.objects=[o for o in c.objects if not any(o['id'].startswith(t+':')for t in touched)]
  for tid,r in out.items():routes[tid]=r;c.emit(r,net,tid);changed.add(tid)
 else:
  for o in c.objects:
   if o['kind']=='via'and o['net']==net and close(tuple(o['g'].centroid.coords)[0],xy):o['g']=Point(new).buffer(.225)
 moves.append({'net':net,'from_xy_mm':list(xy),'to_xy_mm':list(new),'displacement_mm':math.dist(xy,new),'touched_tracks':touched,'unbound_manual_via':not bool(touched)})
 print('MOVED',net,xy,'->',new,'tracks',len(touched),flush=True)
# At two packed sites, preserve the via and move only the neighbouring wire.
reliefs=[];remaining=[]
for failure in failed:
 net=failure['net'];xy=failure['xy_mm'];q=Point(xy)
 targets=sorted({v['wire_track']for v in f['findings']if v['via_net']==net and close(v['via_xy_mm'],xy)})
 solved=False
 for tid in targets:
  owner=c.trace_nets[tid];prior=routes[tid];anchors=[(v['x'],v['y'])for v in prior if v['route_type']=='via']+[(prior[0]['x'],prior[0]['y']),(prior[-1]['x'],prior[-1]['y'])]
  others=[o for o in c.objects if not o['id'].startswith(tid+':')];tree=STRtree([o['g']for o in others])
  for scale in [1+i*.005 for i in range(1,21)]:
   new=[]
   for v in prior:
    pt=(v['x'],v['y']);d=math.dist(pt,xy)
    if v['route_type']=='wire'and .001<d<.85 and not any(close(pt,a)for a in anchors):new.append({**v,'x':round(xy[0]+(v['x']-xy[0])*scale,7),'y':round(xy[1]+(v['y']-xy[1])*scale,7)})
    else:new.append(dict(v))
   valid=True
   for i,(a,b)in enumerate(zip(new,new[1:])):
    if a['route_type']!=b['route_type']or a['route_type']!='wire'or a['layer']!=b['layer']or(a['x'],a['y'])==(b['x'],b['y']):continue
    line=LineString([(a['x'],a['y']),(b['x'],b['y'])]);half=max(a['width'],b['width'])/2;shape=line.buffer(half)
    if a['layer']in ['top','bottom']and q.distance(line)-half-.15<.205:valid=False;break
    for idx in tree.query(shape.buffer(.36)):
     o=others[int(idx)]
     if o['net']==owner:continue
     if o['kind']=='via'and line.distance(o['g'].centroid)-half-.15<.2001:valid=False;break
     if o['kind']!='via'and a['layer']in o['layers']and(a!=prior[i]or b!=prior[i+1])and shape.distance(o['g'])<.12001:valid=False;break
    if not valid:break
   if valid:
    c.objects=[o for o in c.objects if not o['id'].startswith(tid+':')];routes[tid]=new;c.emit(new,owner,tid);changed.add(tid)
    reliefs.append({'stationary_via_net':net,'stationary_via_xy_mm':xy,'wire_track':tid,'wire_net':owner,'radial_scale':scale,'largest_vertex_displacement_mm':max(math.dist((a['x'],a['y']),(b['x'],b['y']))for a,b in zip(prior,new))});print('WIRE_RELIEF',tid,scale,flush=True);solved=True;break
  if solved:break
 if not solved:remaining.append(failure)
failed=remaining
out={'status':'ALL_FINDINGS_PLANNED_REQUIRES_NATIVE_FULL_NET_AND_REFERENCE_CHECKS'if not failed else'PARTIAL_NO_NATIVE_COPPER_APPLIED','baseline_sha256':SHA,'original_findings':42,'original_sites':34,'moves':moves,'stationary_via_wire_reliefs':reliefs,'failed':failed,'paths':[{'replaces_track':tid,'net':c.trace_nets[tid],'route':routes[tid]}for tid in sorted(changed)],'original_parts_and_CAD_not_moved':True,'native_files_changed':False,'order_ready':False,'goal_status':'ACTIVE'}
(E/'plan.json').write_text(json.dumps(out,indent=2)+'\n');print('PLANNED',len(moves),'FAILED',len(failed),'TRACKS',len(changed),flush=True)
