"""Plan USB audio supply and crystal clusters."""
import sys,contextlib,io,json,hashlib,math
from pathlib import Path
with contextlib.redirect_stdout(io.StringIO()):import analyze_ground_islands as a
from shapely.geometry import Point,LineString
from local_copper_router import solve
from local_copper_router_via_endpoints import solve as solve_via_endpoints
j=a.j;R=a.r;ns=a.ns;st={x['source_trace_id']:x for x in j if x['type']=='source_trace'};net='CTRL_3V3';objects=[]
def trace_net(t):
 s=t.get('source_trace_id');names=[ns[s]] if s in ns else [ns[n] for n in st.get(s,{}).get('connected_source_net_ids',[])];assert len(names)==1;return names[0]
def emit(route,n,label):
 for i,(u,v) in enumerate(zip(route,route[1:])):
  if u['route_type']==v['route_type']=='wire' and u['layer']==v['layer'] and (u['x'],u['y'])!=(v['x'],v['y']):objects.append({'kind':'wire','id':label+':'+str(i),'g':LineString([(u['x'],u['y']),(v['x'],v['y'])]).buffer(max(u['width'],v['width'])/2),'layers':{u['layer']},'net':n})
 for i,v in enumerate(route):
  if v['route_type']=='via':objects.append({'kind':'via','id':label+':via'+str(i),'g':Point(v['x'],v['y']).buffer(v['via_diameter']/2),'layers':{'top','inner1','inner2','bottom'},'net':n})
tn={x['pcb_trace_id']:trace_net(x) for x in j if x['type']=='pcb_trace'}
for x in j:
 if x['type'] in ['pcb_smtpad','pcb_plated_hole']:
  sp=a.pp.get(x.get('pcb_port_id'),{}).get('source_port_id');nets=a.pn.get(sp,set());objects.append({'kind':'pad','id':x.get('pcb_smtpad_id',x.get('pcb_plated_hole_id')),'g':a.pad_shape(x),'layers':set(x.get('layers',[x.get('layer')])),'net':next(iter(nets)) if len(nets)==1 else None})
 elif x['type']=='pcb_trace':emit(x['route'],tn[x['pcb_trace_id']],x['pcb_trace_id'])
 elif x['type']=='pcb_via' and x.get('pcb_trace_id') not in tn:objects.append({'kind':'via','id':x['pcb_via_id'],'g':Point(x['x'],x['y']).buffer(x['outer_diameter']/2),'layers':set(x['layers']),'net':ns.get(x.get('source_net_id'))})
cs={x['source_component_id']:x['name'] for x in j if x['type']=='source_component'};sp={x['source_port_id']:(cs.get(x['source_component_id']),x.get('pin_number')) for x in j if x['type']=='source_port'};ports={sp[x['source_port_id']]:(x['x'],x['y'],x['layers'][0]) for x in j if x['type']=='pcb_port'}







sha=hashlib.sha256((a.directory/'circuit.json').read_bytes()).hexdigest();assert sha=='44cb4d75469c1c6207504dbee2d826167122c82fd40b0c46caa7b6a6c51d5e60'
# Remove only the identified wall trace from geometric obstacles. Native scope must
# prove its full replacement and preserve every other track/via exactly.
removed=['saved_phase_null_0_1','saved_phase_null_0_0'];assert [tn[t]for t in removed]==['HUB_STRAP_40','HUB_STRAP_45']
objects[:]=[o for o in objects if not any(o['id'].startswith(t+':')for t in removed)]
for t in j:
 if t['type']=='pcb_trace' and tn[t['pcb_trace_id']] in ['CTRL_USB_N','CTRL_USB_P','CTRL_SWITCH_USB_N','CTRL_SWITCH_USB_P','AUDIO_XTI','AUDIO_XTO']:
  for u,v in zip(t['route'],t['route'][1:]):
   if u['route_type']==v['route_type']=='wire' and u['layer']==v['layer'] and u['layer'] in ['top','bottom']:
    objects.append({'kind':'wire','id':'known-reference-reservation','g':LineString([(u['x'],u['y']),(v['x'],v['y'])]).buffer(max(u['width'],v['width'])/2+.15),'layers':{'inner1' if u['layer']=='top' else 'inner2'},'net':'GND_REFERENCE_RESERVATION'})
folder=R/'evidence/power/hub-control-escape';folder.mkdir(parents=True,exist_ok=True)
seed_raw=(folder/'complete-layer-choice-paths.json').read_bytes();seed=json.loads(seed_raw);assert seed['baseline_sha256']==sha and len(seed['paths'])==9
paths=seed['paths']
for path in paths:emit(path['route'],path['net'],'frozen-complete-'+str(len(objects)))
net='USB_PORT6_POWER_EN';src=('U21',4);dst=('R205',1);q=ports[src];candidates=[]
from shapely.ops import nearest_points
for path in paths:
 if path['net']!=net:continue
 for u,v in zip(path['route'],path['route'][1:]):
  if u['route_type']==v['route_type']=='wire'and u['layer']==v['layer']and(u['x'],u['y'])!=(v['x'],v['y']):
   line=LineString([(u['x'],u['y']),(v['x'],v['y'])]);point=nearest_points(Point(*q[:2]),line)[1];candidates.append({'xy':[point.x,point.y],'layers':[u['layer']],'kind':'existing_net_wire'})
 for v in path['route']:
  if v['route_type']=='via':candidates.append({'xy':[v['x'],v['y']],'layers':['top','inner1','inner2','bottom'],'kind':'existing_net_fullstack_via'})
# Prioritise existing full-stack via landings, then same-layer wire projections.
unique={}
for c in candidates:unique[(tuple(round(v,7)for v in c['xy']),tuple(c['layers']))]=c
candidates=list(unique.values());candidates.sort(key=lambda c:(c['kind']!='existing_net_fullstack_via',math.dist(q[:2],c['xy'])));failures=[];winner=None
for c in candidates[:8]:
 z=(*c['xy'],c['layers'][0])
 try:
  route=solve_via_endpoints(objects,net,q,z,['top','inner1','inner2','bottom'],1,width=.1,bounds=(min(q[0],z[0])-4,min(q[1],z[1])-4,max(q[0],z[0])+4,max(q[1],z[1])+4),step=.05,start_layers=['top'],goal_layers=c['layers']);winner=c;break
 except RuntimeError as exc:failures.append({'landing':c,'reason':str(exc)});print(failures[-1],flush=True)
if winner:
 paths.append({'net':net,'connection':'.U21 > .pin4','source':list(src),'destination':list(dst),'route':route,'width_mm':.1,'terminates_on_existing_net_tree':True,'attachment':winner})
out={**seed,'paths':paths,'unrouted_count':10-len(paths),'status':'PLAN_REQUIRES_NATIVE_CHECKS'if len(paths)==10 else'INCOMPLETE_NO_COPPER_APPLIED','tree_completion_seed_sha256':hashlib.sha256(seed_raw).hexdigest(),'tree_completion_failures':failures,'hardware_accepted':False}
(folder/'complete-tree-paths.json').write_text(json.dumps(out,indent=2)+'\n');print(out['status'],len(paths),'OF10',flush=True)
