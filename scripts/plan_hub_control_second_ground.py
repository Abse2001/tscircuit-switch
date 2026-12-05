"""Restore the four measured ground islands after USB/audio routing."""
import sys,contextlib,io,json,hashlib,math,gzip,tempfile
from pathlib import Path
feedback_dir=Path(tempfile.mkdtemp(prefix='switch-module-ground-'));(feedback_dir/'circuit.json').write_bytes(gzip.decompress((Path(__file__).resolve().parents[1]/'evidence/power/hub-control-escape/after-first-restoration.circuit.json.gz').read_bytes()));sys.argv=[sys.argv[0],str(feedback_dir)]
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

net='GND';sha=hashlib.sha256((a.directory/'circuit.json').read_bytes()).hexdigest();assert sha=='5d4e214c52206b3f912a23a20ad8ac1748edb726c83763ff41dd912a50a71cde'
ids=set(a.out['groups'][0]['pour_ids']);polygons=[]
for p in j:
 if p['type']=='pcb_copper_pour'and p['layer']=='inner1'and p['pcb_copper_pour_id']in ids:
  b=p['brep_shape'];polygons.append(Polygon([(q['x'],q['y'])for q in b['outer_ring']['vertices']], [[(q['x'],q['y'])for q in h['vertices']]for h in b.get('inner_rings',[])]))
plane=unary_union(polygons);paths=[];trials=[]
for group in [g for g in a.out['groups'][1:]if g['port_count']]:
 route=None
 candidates=sorted(group['ports'],key=lambda p:(Point(*ports[(p['label'].split('.pin')[0],int(p['label'].split('.pin')[1]))][:2]).distance(plane),not p['label'].startswith('C'),p['label']))
 for target in candidates:
  ref,pin=target['label'].split('.pin');src=(ref,int(pin));q=ports[src]
  for width in [.25,.15]:
   try:route=solve(objects,net,q,(q[0],q[1],'inner1'),['top','inner1'],1,width=width,bounds=(q[0]-3,q[1]-3,q[0]+3,q[1]+3),step=.05,goal_is_plane=True,plane_geometry=plane);break
   except RuntimeError as exc:trials.append({'source':src,'width_mm':width,'reason':str(exc)})
  if route:break
 assert route,('Cannot restore actual ground island',group)
 paths.append({'net':'GND','connection':f'.{src[0]} > .pin{src[1]}','source':list(src),'width_mm':width,'route':route,'restored_island_port_count':group['port_count'],'restored_island_ports':[p['label']for p in group['ports']]});emit(route,net,'new-USB-audio-GND-'+str(len(paths)))
assert len(paths)==1
out={'status':'GROUND_RESTORATION_REQUIRES_NATIVE_AND_GRAPH_CHECKS','feedback_input_sha256':sha,'net':'GND','trace_id_prefix':'hub_control_ground_second','connections':[p['connection']for p in paths],'paths':paths,'trials':trials,'hardware_accepted':False};(R/'evidence/power/hub-control-escape/second-ground-paths.json').write_text(json.dumps(out,indent=2)+'\n');print('Ground islands planned:',len(paths))
