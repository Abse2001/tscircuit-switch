"""Route existing hub filter domains and explicit local ground returns."""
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
clusters=[]
for net,src,dst in [('HUB_1V8_CORE',('C107',1),('U10',25)),('HUB_1V8_PLL',('C108',1),('U10',62))]:
 q,z=ports[src],ports[dst];route=None
 for layers,maxvias,width in [(['top'],0,w)for w in [.3,.25,.2,.15,.1]]+[(['top','bottom'],2,w)for w in [.3,.2,.15]]:
  try:route=solve(objects,net,q,z,layers,maxvias,width=width,bounds=(min(q[0],z[0])-2.5,min(q[1],z[1])-2.5,max(q[0],z[0])+2.5,max(q[1],z[1])+2.5),step=.025);break
  except RuntimeError as exc:print(net,width,str(exc),flush=True)
 assert route,net
 clusters.append({'net':net,'trace_id_prefix':'local_'+net,'paths':[{'connection':f'.{src[0]} > .pin{src[1]}','source':list(src),'destination':list(dst),'route':route,'width_mm':width}]});emit(route,net,'new-local-'+net)
ground=[];ground_polys=[]
for p in j:
 if p['type']=='pcb_copper_pour'and p['layer']=='inner1'and ns.get(p.get('source_net_id'))=='GND':
  b=p['brep_shape'];ground_polys.append(Polygon([(q['x'],q['y'])for q in b['outer_ring']['vertices']], [[(q['x'],q['y'])for q in h['vertices']]for h in b.get('inner_rings',[])]))
for src in [('C107',2),('C108',2)]:
 q=ports[src];route=solve(objects,'GND',q,(q[0],q[1],'inner1'),['top','inner1'],1,width=.3,bounds=(q[0]-1.5,q[1]-1.5,q[0]+1.5,q[1]+1.5),step=.05,goal_is_plane=True);end=route[-1]
 assert any(p.covers(Point(end['x'],end['y']).buffer(.225))for p in ground_polys),'Via does not capture retained ground plane'
 ground.append({'connection':f'.{src[0]} > .pin{src[1]}','source':list(src),'destination':['PLANE','inner1'],'route':route,'width_mm':.3});emit(route,'GND','new-local-ground-'+src[0])
clusters.append({'net':'GND','trace_id_prefix':'local_hub_ground','paths':ground})
out={'status':'GEOMETRY_REQUIRES_NATIVE_AND_FULL_CONNECTIVITY_CHECKS','placement_stage_native_sha256':hashlib.sha256((a.directory/'circuit.json').read_bytes()).hexdigest(),'clusters':clusters,'hardware_accepted':False};(R/'evidence/power/hub-local-power/local-paths.json').write_text(json.dumps(out,indent=2)+'\n');print('DONE',flush=True)
