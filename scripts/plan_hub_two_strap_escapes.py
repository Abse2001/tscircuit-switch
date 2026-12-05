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
removed=['saved_phase_null_0_1','saved_phase_null_0_0'];assert [tn[t]for t in removed]==['HUB_STRAP_40','HUB_STRAP_45']
objects[:]=[o for o in objects if not any(o['id'].startswith(t+':')for t in removed)]
for t in j:
 if t['type']=='pcb_trace' and tn[t['pcb_trace_id']] in ['CTRL_USB_N','CTRL_USB_P','CTRL_SWITCH_USB_N','CTRL_SWITCH_USB_P','AUDIO_XTI','AUDIO_XTO']:
  for u,v in zip(t['route'],t['route'][1:]):
   if u['route_type']==v['route_type']=='wire' and u['layer']==v['layer'] and u['layer'] in ['top','bottom']:
    objects.append({'kind':'wire','id':'known-reference-reservation','g':LineString([(u['x'],u['y']),(v['x'],v['y'])]).buffer(max(u['width'],v['width'])/2+.15),'layers':{'inner1' if u['layer']=='top' else 'inner2'},'net':'GND_REFERENCE_RESERVATION'})
folder=R/'evidence/power/hub-control-escape';folder.mkdir(parents=True,exist_ok=True)
original=list(objects)
netmap={36:('USB_PORT7_POWER_EN',.15),37:('USB_PORT7_OVERCURRENT_N',.15),38:('USB_PORT6_OVERCURRENT_N',.15),39:('USB_PORT6_POWER_EN',.15),40:('HUB_STRAP_40',.1),45:('HUB_STRAP_45',.1)}
trials=[];winner=None
for radius in [4,6]:
 for order in [[36,37,38,39,40,45],[39,40,45,38,37,36],[45,40,39,38,37,36],[39,38,37,36,40,45],[40,45,36,37,38,39]]:
  objects[:]=original;paths=[]
  for pin in order:
   net,width=netmap[pin];q=ports[('U10',pin)]
   try:
    route=solve(objects,net,q,(*q[:2],'bottom'),['top','bottom'],1,width=width,bounds=(q[0]-radius,q[1]-radius,q[0]+radius,q[1]+radius),step=.05,goal_is_plane=True)
    paths.append({'pin':pin,'net':net,'width_mm':width,'route':route});emit(route,net,'escape-'+str(pin))
   except RuntimeError as exc:
    trials.append({'radius_mm':radius,'order':order,'escaped':[x['pin']for x in paths],'failed_pin':pin,'reason':str(exc)});print(trials[-1],flush=True);break
  if len(paths)==6:winner={'radius_mm':radius,'order':order,'escapes':paths};break
 if winner:break
out={'baseline_sha256':sha,'removed_parent_track':removed,'winner':winner,'trials':trials,'status':'LOCAL_ONLY_REQUIRES_FULL_ROUTES_AND_NATIVE_CHECKS'if winner else'INCOMPLETE_NO_COPPER_APPLIED','hardware_accepted':False}
(folder/'two-strap-joint-escapes.json').write_text(json.dumps(out,indent=2)+'\n');print(out['status'],flush=True)
