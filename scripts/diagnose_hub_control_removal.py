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
trials=[]
original=list(objects)
for removed in [['saved_phase_null_0_1'],['saved_phase_null_0_1','saved_phase_null_0_0'],['saved_phase_null_0_1','saved_phase_null_0_0','saved_phase_null_0_16']]:
 objects[:]=[o for o in original if not any(o['id'].startswith(t+':') for t in removed)]
 for pin,net in [(36,'USB_PORT7_POWER_EN'),(37,'USB_PORT7_OVERCURRENT_N'),(38,'USB_PORT6_OVERCURRENT_N'),(39,'USB_PORT6_POWER_EN')]:
  q=ports[('U10',pin)]
  try:
   route=solve(objects,net,q,(*q[:2],'bottom'),['top','bottom'],1,width=.15,bounds=(q[0]-4,q[1]-4,q[0]+4,q[1]+4),step=.05,goal_is_plane=True)
   trial={'removed_tracks':removed,'pin':pin,'net':net,'status':'LOCAL_ESCAPE_FOUND','route':route}
  except RuntimeError as exc:trial={'removed_tracks':removed,'pin':pin,'net':net,'status':'NO_BOUNDED_LOCAL_ESCAPE','reason':str(exc)}
  trials.append(trial);print({k:v for k,v in trial.items()if k!='route'},flush=True)
f=R/'evidence/power/hub-control-escape';f.mkdir(exist_ok=True,parents=True)
(f/'removal-diagnostic.json').write_text(json.dumps({'baseline_sha256':sha,'bounds_halfwidth_mm':4,'track_width_mm':.15,'trials':trials,'not_applied':True},indent=2)+'\n')
