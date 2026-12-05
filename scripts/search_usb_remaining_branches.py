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







sha=hashlib.sha256((a.directory/'circuit.json').read_bytes()).hexdigest();assert sha=='ce519b6fb57a7d844fc315e541d5659c3950225c8a68b8992f36a57876ab766e'
for t in j:
 if t['type']=='pcb_trace' and tn[t['pcb_trace_id']] in ['CTRL_USB_N','CTRL_USB_P','CTRL_SWITCH_USB_N','CTRL_SWITCH_USB_P','AUDIO_XTI','AUDIO_XTO']:
  for u,v in zip(t['route'],t['route'][1:]):
   if u['route_type']==v['route_type']=='wire' and u['layer']==v['layer'] and u['layer'] in ['top','bottom']:
    objects.append({'kind':'wire','id':'known-reference-reservation','g':LineString([(u['x'],u['y']),(v['x'],v['y'])]).buffer(max(u['width'],v['width'])/2+.15),'layers':{'inner1' if u['layer']=='top' else 'inner2'},'net':'GND_REFERENCE_RESERVATION'})
folder=R/'evidence/power/usb-remaining-branches';folder.mkdir(parents=True,exist_ok=True)
tasks=[('USB_PORT4_VBUS',('C213',1),('U20',10),.4),('USB_PORT5_VBUS',('C214',1),('U21',15),.4),('USB_PORT6_VBUS',('C215',1),('U21',14),.4)]
paths=[];failures=[]
for net,src,dst,width in tasks:
 assert not any(n==net for n in tn.values()),'Net already has recorded routes'
 assert net in a.pn[next(k for k,v in sp.items() if v==src)] and net in a.pn[next(k for k,v in sp.items() if v==dst)]
 q=ports[src];z=ports[dst];route=None
 for layers,via_count in [(['top'],0),(['top','bottom'],2),(['top','inner1','inner2','bottom'],2)]:
  try:
   route=solve(objects,net,q,z,layers,via_count,width=width,bounds=(min(q[0],z[0])-3,min(q[1],z[1])-3,max(q[0],z[0])+3,max(q[1],z[1])+3),step=.1 if math.dist(q[:2],z[:2])>10 else .05);break
  except RuntimeError as exc:
   failures.append({'net':net,'source':src,'destination':dst,'width':width,'layers':layers,'reason':str(exc)});print(failures[-1],flush=True)
 if route is None:break
 paths.append({'net':net,'connection':f'.{src[0]} > .pin{src[1]}','source':list(src),'destination':list(dst),'route':route,'width_mm':width});emit(route,net,'usb-remaining-'+str(len(paths)))
 print('CONNECTED',len(paths),'OF',len(tasks),flush=True)
out={'status':'PLAN_REQUIRES_NATIVE_CHECKS' if len(paths)==len(tasks) else 'INCOMPLETE_NO_COPPER_APPLIED','baseline_sha256':sha,'paths':paths,'unrouted':[{'net':t[0],'source':t[1],'destination':t[2]} for t in tasks[len(paths):]],'failures':failures,'reference_shadow_extra_mm':.15,'hardware_accepted':False}
(folder/'search-paths.json').write_text(json.dumps(out,indent=2)+'\n')
