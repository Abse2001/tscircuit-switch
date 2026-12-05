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
from shapely.ops import unary_union
report=json.load(open(a.directory/'ground-islands.json'));main=max(report['groups'],key=lambda x:x['port_count']);ids=set(main['pour_ids']);polys=[]
for p in j:
 if p['type']=='pcb_copper_pour'and p['layer']=='inner1'and p['pcb_copper_pour_id']in ids:
  b=p['brep_shape'];polys.append(Polygon([(q['x'],q['y'])for q in b['outer_ring']['vertices']], [[(q['x'],q['y'])for q in h['vertices']]for h in b.get('inner_rings',[])]))
assert polys;plane=unary_union(polys);paths=[]
for src in [('C109',2),('R201',2),('R202',2),('U10',19),('U10',65)]:
 q=ports[src];route=None
 for width in [.3,.2,.15]:
  margin=7 if src==('U10',65)else 3
  try:route=solve(objects,'GND',q,(q[0],q[1],'inner1'),['top','inner1'],1,width=width,bounds=(q[0]-margin,q[1]-margin,q[0]+margin,q[1]+margin),step=.05,goal_is_plane=True,plane_geometry=plane);break
  except RuntimeError as exc:print(src,width,str(exc),flush=True)
 if route is None:raise RuntimeError('No saved ground return '+str(src))
 paths.append({'connection':f'.{src[0]} > .pin{src[1]}','source':list(src),'route':route,'width_mm':width});emit(route,'GND','hub-ground-'+str(src))
out={'status':'STITCH_PLAN_REQUIRES_NATIVE_AND_ALL_GROUND_VERIFICATION','input_sha256':hashlib.sha256((a.directory/'circuit.json').read_bytes()).hexdigest(),'net':'GND','trace_id_prefix':'hub3v3_ground','connections':[p['connection']for p in paths],'paths':paths,'hardware_accepted':False};(R/'evidence/power/hub-3v3/ground-paths.json').write_text(json.dumps(out,indent=2)+'\n')
