"""Plan USB audio supply and crystal clusters."""
import sys,contextlib,io,json,hashlib,math
from pathlib import Path
with contextlib.redirect_stdout(io.StringIO()):import analyze_ground_islands as a
from shapely.geometry import Point,LineString
from local_copper_router import solve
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
removed='saved_phase_null_0_1';assert tn[removed]=='HUB_STRAP_40'
objects[:]=[o for o in objects if not o['id'].startswith(removed+':')]
for t in j:
 if t['type']=='pcb_trace' and tn[t['pcb_trace_id']] in ['CTRL_USB_N','CTRL_USB_P','CTRL_SWITCH_USB_N','CTRL_SWITCH_USB_P','AUDIO_XTI','AUDIO_XTO']:
  for u,v in zip(t['route'],t['route'][1:]):
   if u['route_type']==v['route_type']=='wire' and u['layer']==v['layer'] and u['layer'] in ['top','bottom']:
    objects.append({'kind':'wire','id':'known-reference-reservation','g':LineString([(u['x'],u['y']),(v['x'],v['y'])]).buffer(max(u['width'],v['width'])/2+.15),'layers':{'inner1' if u['layer']=='top' else 'inner2'},'net':'GND_REFERENCE_RESERVATION'})
folder=R/'evidence/power/hub-control-escape';folder.mkdir(parents=True,exist_ok=True)
paths=[];failures=[]
def add(net,src,dst,route,width):
 paths.append({'net':net,'connection':f'.{src[0]} > .pin{src[1]}','source':list(src),'destination':list(dst),'route':route,'width_mm':width});emit(route,net,'hub-control-'+str(len(paths)))
# Intentionally move strap onto bottom early, before the neighbouring control
# paths are reserved. Same net names and pinout; no new straps or pullups.
net='HUB_STRAP_40';src=('U10',40);dst=('R123',1);q=ports[src];z=ports[dst]
try:
 escape=solve(objects,net,q,(*q[:2],'bottom'),['top','bottom'],1,width=.1,bounds=(q[0]-4,q[1]-4,q[0]+4,q[1]+4),step=.05,goal_is_plane=True)
 emit(escape,net,'strap-escape');last=escape[-1]
 tail=solve(objects,net,(last['x'],last['y'],'bottom'),z,['top','bottom'],1,width=.1,bounds=(min(q[0],z[0])-5,min(q[1],z[1])-5,max(q[0],z[0])+5,max(q[1],z[1])+5),step=.1)
 add(net,src,dst,escape+tail[1:],.1)
except RuntimeError as exc:failures.append({'net':net,'reason':str(exc)})
tasks=[('USB_PORT6_POWER_EN',('U10',39),('R205',1),.15),('USB_PORT6_POWER_EN',('U21',4),('R205',1),.15),('USB_PORT6_OVERCURRENT_N',('U10',38),('R215',1),.15),('USB_PORT6_OVERCURRENT_N',('U21',13),('R215',1),.15),('USB_PORT7_OVERCURRENT_N',('U10',37),('R216',1),.15),('USB_PORT7_OVERCURRENT_N',('U21',12),('R216',1),.15),('USB_PORT7_POWER_EN',('U10',36),('R206',1),.15),('USB_PORT7_POWER_EN',('U21',7),('R206',1),.15)]
if len(paths)==1:
 for net,src,dst,width in tasks:
  assert net in a.pn[next(k for k,v in sp.items()if v==src)] and net in a.pn[next(k for k,v in sp.items()if v==dst)]
  q=ports[src];z=ports[dst];route=None
  for layers,via_count in [(['top'],0),(['top','bottom'],2),(['top','inner1','inner2','bottom'],2)]:
   try:
    route=solve(objects,net,q,z,layers,via_count,width=width,bounds=(min(q[0],z[0])-4,min(q[1],z[1])-4,max(q[0],z[0])+4,max(q[1],z[1])+4),step=.1);break
   except RuntimeError as exc:
    failures.append({'net':net,'source':src,'destination':dst,'layers':layers,'reason':str(exc)});print(failures[-1],flush=True)
  if route is None:break
  add(net,src,dst,route,width);print('CONNECTED',len(paths),'OF9',flush=True)
  out={'status':'PLAN_REQUIRES_NATIVE_CHECKS' if len(paths)==9 else 'INCOMPLETE_NO_COPPER_APPLIED','baseline_sha256':sha,'removed_parent_track':removed,'paths':paths,'unrouted':tasks[len(paths)-1:],'failures':failures,'hardware_accepted':False}
  (folder/'paths.json').write_text(json.dumps(out,indent=2)+'\n')
out={'status':'PLAN_REQUIRES_NATIVE_CHECKS' if len(paths)==9 else 'INCOMPLETE_NO_COPPER_APPLIED','baseline_sha256':sha,'removed_parent_track':removed,'paths':paths,'unrouted':tasks[max(0,len(paths)-1):],'failures':failures,'hardware_accepted':False}
(folder/'paths.json').write_text(json.dumps(out,indent=2)+'\n');print(out['status'],flush=True)
