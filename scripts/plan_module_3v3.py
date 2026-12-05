"""Plan module-output 3V3 branches without changing immutable prior copper."""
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






net='MODULE_3V3';sha=hashlib.sha256((a.directory/'circuit.json').read_bytes()).hexdigest();assert sha=='7d25b1ebf70f165b0aaaa5502bc8563d55743e75a61ec3d91839f93959164a0d'
folder=R/'evidence/power/module-3v3';folder.mkdir(parents=True,exist_ok=True)
paths=[];failures=[]
# A short output escape supplies a wider remote distribution trunk.
tap=(-53.75,-9.1,'top')
tasks=[(('J1',84),None,tap,.25),(('J1',86),('J1',84),None,.25),(('J1',78),('J1',84),None,.25),(('U140',1),None,tap,.4),(('C1400',1),('U140',1),None,.25),(('R1400',2),('C1400',1),None,.25),(('C500',1),None,tap,.3),(('U50',10),('C500',1),None,.25),(('R500',1),('C500',1),None,.25)]
for src,dst,point,width in tasks:
 q=ports[src];z=ports[dst] if dst else point;route=None
 for layers,via_count in [(['top'],0),(['top','bottom'],2),(['top','inner2','bottom'],2)]:
  try:
   route=solve(objects,net,q,z,layers,via_count,width=width,bounds=(min(q[0],z[0])-3,min(q[1],z[1])-3,max(q[0],z[0])+3,max(q[1],z[1])+3),step=.1 if math.dist(q[:2],z[:2])>10 else .05);break
  except RuntimeError as exc:
   failures.append({'source':src,'destination':dst or point,'width':width,'layers':layers,'reason':str(exc)});print(failures[-1],flush=True)
 if route is None:break
 paths.append({'connection':f'.{src[0]} > .pin{src[1]}','source':list(src),'destination':list(dst) if dst else None,'destination_tree_tap':list(point) if point else None,'route':route,'width_mm':width});emit(route,net,'module-3v3-'+str(len(paths)))
 out={'status':'PLAN_REQUIRES_NATIVE_AND_ELECTRICAL_CHECKS' if len(paths)==len(tasks) else 'INCOMPLETE_NO_COPPER_APPLIED','baseline_sha256':sha,'net':net,'trace_id_prefix':'module_3v3','connections':[f'.{x[0]} > .pin{x[1]}' for x,_,_,_ in tasks],'paths':paths,'unrouted':[list(t[0]) for t in tasks[len(paths):]],'failures':failures,'hardware_accepted':False};(folder/'paths.json').write_text(json.dumps(out,indent=2)+'\n');print('CONNECTED',len(paths),'OF',len(tasks),flush=True)
