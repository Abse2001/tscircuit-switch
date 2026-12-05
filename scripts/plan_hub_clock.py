"""Route existing module, SSD and peripheral contact/bypass nets without altering prior copper."""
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




from shapely.geometry import Polygon
from shapely.ops import unary_union
clusters=[]
for net,root,remaining in [('HUB_XTAL1',('U10',61),[('R125',1),('Y10',1),('C110',1)]),('HUB_XTAL2',('U10',60),[('R125',2),('Y10',3),('C111',1)])]:
 connected=[root];paths=[]
 while remaining:
  options=sorted((math.dist(ports[src][:2],ports[dst][:2]),src,dst)for src in remaining for dst in connected);success=False
  for _,src,dst in options:
   q,z=ports[src],ports[dst];route=None
   for width in [.15,.125,.1]:
    try:route=solve(objects,net,q,z,['top'],0,width=width,bounds=(-7,21.5,3,31),step=.025);break
    except RuntimeError as exc:print(net,src,dst,width,str(exc),flush=True)
   if route is None:continue
   paths.append({'connection':f'.{src[0]} > .pin{src[1]}','source':list(src),'destination':list(dst),'route':route,'width_mm':width});emit(route,net,'new-clock-'+net+str(len(paths)));remaining.remove(src);connected.append(src);success=True;break
  if not success:raise RuntimeError('No planar clock route '+net)
 clusters.append({'net':net,'trace_id_prefix':'clock_'+net,'connections':[f'.{x[0]} > .pin{x[1]}'for x in connected],'paths':paths})
ground_polys=[]
for p in j:
 if p['type']=='pcb_copper_pour'and p['layer']=='inner1'and ns.get(p.get('source_net_id'))=='GND':
  b=p['brep_shape'];ground_polys.append(Polygon([(q['x'],q['y'])for q in b['outer_ring']['vertices']], [[(q['x'],q['y'])for q in h['vertices']]for h in b.get('inner_rings',[])]))
paths=[]
for src in [('Y10',2),('Y10',4),('C110',2),('C111',2)]:
 q=ports[src];route=solve(objects,'GND',q,(q[0],q[1],'inner1'),['top','inner1'],1,width=.3,bounds=(q[0]-1.7,q[1]-1.7,q[0]+1.7,q[1]+1.7),step=.05,goal_is_plane=True,plane_geometry=unary_union(ground_polys));end=route[-1];assert any(p.covers(Point(end['x'],end['y']).buffer(.225))for p in ground_polys)
 paths.append({'connection':f'.{src[0]} > .pin{src[1]}','source':list(src),'destination':['PLANE','inner1'],'route':route,'width_mm':.3});emit(route,'GND','new-clock-ground-'+str(src))
clusters.append({'net':'GND','trace_id_prefix':'clock_ground','connections':[p['connection']for p in paths],'paths':paths});out={'status':'PLANAR_CLOCK_PATHS_PENDING_NATIVE_AND_ELECTRICAL_CHECKS','placement_stage_sha256':hashlib.sha256((a.directory/'circuit.json').read_bytes()).hexdigest(),'clusters':clusters,'hardware_accepted':False};(R/'evidence/clock/hub/paths.json').write_text(json.dumps(out,indent=2)+'\n');print('DONE',flush=True)
