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



net='GND';objects=[o for o in objects if not o['id'].startswith('thermal_ldo_ground_')]
# Reserve a mask dam around soldered ground lands for the external heat-spreading vias.
for o in list(objects):
 if o['kind']=='pad' and o['net']==net and o['g'].centroid.distance(Point(14,-18))<2.:
  objects.append({**o,'id':'mask-dam-'+o['id'],'g':o['g'].buffer(.1)})
paths=[];src=('U62',6);q=ports[src]
for i in range(4):
 route=None
 for width in [.8,.6,.5]:
  try:route=solve(objects,net,q,(*q[:2],'inner1'),['top','inner1'],1,width=width,bounds=(11.8,-20.6,16.6,-15.8),goal_is_plane=True);break
  except RuntimeError:pass
 if route is None:raise RuntimeError('No conservative external thermal stitch '+str(i))
 entry={'connection':'.U62 > .pin6','source':list(src),'width_mm':width,'route':route};paths.append(entry);emit(route,net,'new-thermal-'+str(i))
report={'status':'GEOMETRY_NATIVE_CHECKS_PENDING','geometry_baseline_sha256':hashlib.sha256((a.directory/'circuit.json').read_bytes()).hexdigest(),'net':net,'paths':paths,'trace_id_prefix':'thermal_ldo_ground','ground_pad_via_keepout_expansion_mm':.1,'hardware_accepted':False};(R/'evidence/controller/thermal-ldo/ground-paths.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report),flush=True)
