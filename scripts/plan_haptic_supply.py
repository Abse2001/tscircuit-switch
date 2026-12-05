"""Complete pending physical 3.3 V escapes without altering existing copper."""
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


net='HAPTIC_3V3';remaining=[]
for p in j:
 if p['type']=='source_port' and net in a.pn.get(p['source_port_id'],set()):remaining.append(sp[p['source_port_id']])
remaining=list(dict.fromkeys(remaining));assert len(remaining)==18
connected=[('U66',1)];remaining.remove(connected[0]);paths=[];failed=[]
while remaining:
 options=sorted((math.dist(ports[src][:2],ports[dst][:2]),src,dst) for src in remaining for dst in connected)
 success=False
 for _,src,dst in options:
  q,z=ports[src],ports[dst];bounds=(min(q[0],z[0])-2,min(q[1],z[1])-2,max(q[0],z[0])+2,max(q[1],z[1])+2);route=None
  for width in [.5,.4,.3,.25]:
   try:route=solve(objects,net,q,z,['top','bottom'],2,width=width,bounds=bounds,step=.1);break
   except RuntimeError as e:print('Pending',src,dst,width,str(e),flush=True)
  if route is None:continue
  paths.append({'connection':f'.{src[0]} > .pin{src[1]}','source':list(src),'destination':list(dst),'route':route,'width_mm':width});emit(route,net,'new-haptic-'+str(len(paths)));remaining.remove(src);connected.append(src);success=True;print('ROUTED',src,dst,width,flush=True);break
 if not success:failed=remaining;break
report={'status':'GEOMETRY_ONLY_NATIVE_CHECKS_PENDING','baseline_sha256':hashlib.sha256((a.directory/'circuit.json').read_bytes()).hexdigest(),'net':net,'trace_id_prefix':'haptic_supply','paths':paths,'pending':failed,'input_bypass_planar_probe':'Rejected: preserved CTRL_HAPTIC_ENABLE top wire blocks short planar route; retain checked two-via input feed','hardware_accepted':False}
(R/'evidence/controller/haptic-supply').mkdir(exist_ok=True)
(R/'evidence/controller/haptic-supply/paths.json').write_text(json.dumps(report,indent=2)+'\n');print('DONE',len(paths),failed,flush=True)
