"""Grow hub3V3 from pinned paths; bulk feeds avoid sense and pullup branches."""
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





net='HUB_3V3';labels={label for pid,label in sp.items()if net in a.pn.get(pid,set())};seed=json.load(open(R/'evidence/power/hub-3v3/distribution-seed.json'));assert seed['baseline_sha256']==hashlib.sha256((a.directory/'circuit.json').read_bytes()).hexdigest();paths=seed['paths'];connected=[('L15',2)]+[tuple(t['source'])for t in paths];remaining=labels-set(connected);failures=[]
for i,t in enumerate(paths):emit(t['route'],net,'seed-hub3v3-'+str(i))
while remaining:
 options=sorted((math.dist(ports[src][:2],ports[dst][:2]),src,dst)for src in remaining for dst in connected if dst[0].startswith('C') or dst[0]=='L15' or(src[0]in ['R123','R124']and dst[0]in ['R123','R124'])or(src[0].startswith('R21')and dst[0].startswith('R21')));success=False
 if ('C109',1)in remaining:options=[o for o in options if o[1]==('C109',1)]
 for dist,src,dst in options:
  q,z=ports[src],ports[dst];route=None
  for layers,maxvias,width in ([(['top'],0,.4),(['top','bottom'],2,.4),(['top','bottom'],2,.3)]if src==('C109',1)else[(['top'],0,.3),(['top','bottom'],2,.3),(['top','bottom'],2,.2)]):
   try:route=solve(objects,net,q,z,layers,maxvias,width=width,bounds=(min(q[0],z[0])-3,min(q[1],z[1])-3,max(q[0],z[0])+3,max(q[1],z[1])+3),step=.05);break
   except RuntimeError as exc:failures.append({'source':src,'destination':dst,'width':width,'maxvias':maxvias,'reason':str(exc)});print(src,dst,width,maxvias,str(exc),flush=True)
  if route is None:continue
  paths.append({'connection':f'.{src[0]} > .pin{src[1]}','source':list(src),'destination':list(dst),'route':route,'width_mm':width});emit(route,net,'new-hub3v3-'+str(len(paths)));connected.append(src);remaining.remove(src);success=True;break
 if not success:break
 out={'status':'PLAN_REQUIRES_NATIVE_AND_ELECTRICAL_CHECKS','baseline_sha256':hashlib.sha256((a.directory/'circuit.json').read_bytes()).hexdigest(),'net':net,'trace_id_prefix':'hub_3v3','connections':[f'.{x[0]} > .pin{x[1]}'for x in connected],'paths':paths,'unrouted':sorted(remaining),'failures':failures,'hardware_accepted':False};folder=R/'evidence/power/hub-3v3';folder.mkdir(exist_ok=True);(folder/'paths.json').write_text(json.dumps(out,indent=2)+'\n');print('CONNECTED',len(connected),'REMAIN',len(remaining),flush=True)
