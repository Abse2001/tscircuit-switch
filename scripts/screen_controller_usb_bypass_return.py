"""Plan USB plus two required control replacements; reject incomplete combined rework."""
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
assert sum(x['type']=='pcb_trace'for x in j)==439 and sum(x['type']=='pcb_via'for x in j)==444,'Incomplete or unexpected staged copper'
plane={}
for layer,net in [('inner1','GND'),('top','GND'),('inner2','CTRL_3V3')]:
 polys=[]
 for p in j:
  if p['type']=='pcb_copper_pour'and p['layer']==layer and ns.get(p.get('source_net_id'))==net and(net!='GND'or p['pcb_copper_pour_id']in a.out['groups'][0]['pour_ids']):
   b=p['brep_shape'];polys.append(Polygon([(q['x'],q['y'])for q in b['outer_ring']['vertices']], [[(q['x'],q['y'])for q in h['vertices']]for h in b.get('inner_rings',[])]))
 plane[(net,layer)]=unary_union(polys)
from shapely.affinity import rotate,translate
from shapely.geometry import box
from shapely.strtree import STRtree
pc={x['pcb_component_id']:x for x in j if x['type']=='pcb_component'};cap=next(x for x in pc.values()if cs.get(x['source_component_id'])=='C607');ox,oy=cap['center']['x'],cap['center']['y'];cp=[x for x in j if x['type']=='pcb_smtpad'and x['pcb_component_id']==cap['pcb_component_id']];ids={x['pcb_smtpad_id']for x in cp};base=[o for o in objects if o['id']not in ids];oldcourt=next(Polygon([(q['x'],q['y'])for q in x['outline']])for x in j if x['type']=='pcb_courtyard_outline'and x['pcb_component_id']==cap['pcb_component_id']);rc=[]
for x in j:
 if x['type']=='pcb_courtyard_outline'and cs.get(pc[x['pcb_component_id']]['source_component_id'])in ['R600','R601']:rc.append(Polygon([(q['x'],q['y'])for q in x['outline']]))
trials=[];winner=None
for pose in json.load(open(R/'evidence/controller/usb-placement/placement-search.json'))['part_pose_candidates']['C607']:
 x,y=pose['xy'];rot=pose['rotation'];court=translate(rotate(oldcourt,rot-cap['rotation'],origin=(ox,oy)),x-ox,y-oy)
 if any(court.distance(c)<.05 for c in rc):continue
 available=list(base);pp={};paths=[]
 for p in cp:
  lab=sp[a.pp[p['pcb_port_id']]['source_port_id']];n=next(iter(a.pn[a.pp[p['pcb_port_id']]['source_port_id']]));g=translate(rotate(a.pad_shape(p),rot-cap['rotation'],origin=(ox,oy)),x-ox,y-oy);available.append({'kind':'pad','id':p['pcb_smtpad_id'],'g':g,'layers':{'top'},'net':n});pp[lab]=(*g.centroid.coords[0],'top')
 try:
  for pin,n in [(2,'GND'),(1,'CTRL_3V3')]:
   q=pp[('C607',pin)];route=None
   opts=[('inner1',.2,1),('top',.15,0)]if pin==2 else[('inner2',.25,1)]
   for layer,width,mv in opts:
    try:route=solve(available,n,q,(q[0],q[1],layer),['top',layer]if layer!='top'else['top'],mv,width=width,bounds=(q[0]-2,q[1]-2,q[0]+2,q[1]+2),step=.05,goal_is_plane=True,plane_geometry=plane[(n,layer)]);break
    except RuntimeError:pass
   if route is None:raise RuntimeError('No local feed '+n)
   paths.append({'net':n,'pin':pin,'route':route,'width_mm':width});at=len(objects);emit(route,n,'screen-cap-'+n);available+=objects[at:]
  winner={'pose':pose,'paths':paths};trials.append({'pose':pose,'status':'BOTH_LOCAL_FEEDS_FOUND'});break
 except RuntimeError as exc:trials.append({'pose':pose,'status':'NO_COMPLETE_FEEDS','reason':str(exc)})
 if len(trials)>=50:break
 print(json.dumps(trials[-1]),flush=True)
out={'status':'GEOMETRIC_FEEDS_FOUND_REQUIRE_NATIVE_REPLAY'if winner else'REJECTED_BOUNDED_RETURN_SCREEN','input_sha256':hashlib.sha256((a.directory/'circuit.json').read_bytes()).hexdigest(),'trials':trials,'candidate':winner,'hardware_accepted':False};(R/'evidence/controller/usb-placement/bypass-return-screen.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({'status':out['status'],'trials':len(trials),'candidate':winner}),flush=True)
