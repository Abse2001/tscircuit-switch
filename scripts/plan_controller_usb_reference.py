"""Plan GND stitches and power contacts for a local USB reference region."""
import sys,contextlib,io,json,hashlib,math,gzip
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






from shapely.geometry import Polygon,box
from shapely.ops import unary_union
from shapely.strtree import STRtree
config=json.load(open(R/'evidence/controller/usb-reference/plan.json'));assert hashlib.sha256((a.directory/'circuit.json').read_bytes()).hexdigest()==config['baseline_sha256'];assert sum(x['type']=='pcb_trace'for x in j)==447 and sum(x['type']=='pcb_via'for x in j)==460
x0,y0,x1,y1=config['ground_patch_bounds_mm'];patch=box(x0,y0,x1,y1);pours=[]
for p in j:
 if p['type']=='pcb_copper_pour'and p['layer']=='inner1'and p['pcb_copper_pour_id']in a.out['groups'][0]['pour_ids']:
  b=p['brep_shape'];pours.append(Polygon([(q['x'],q['y'])for q in b['outer_ring']['vertices']], [[(q['x'],q['y'])for q in h['vertices']]for h in b.get('inner_rings',[])]))
plane=unary_union(pours);baseline=list(objects);ground=[];power=[];trials=[]
def fixed_via_clear(x,y,net):
 q=Point(x,y)
 for oid in vt.query(q.buffer(.61)):
  o=objects[int(oid)]
  if o['kind']=='pad':need=.22501 if o['net']==net else .37501
  elif o['kind']=='via':need=.376
  elif o['net']==net:continue
  else:need=.35001 if{'inner1','inner2'}&o['layers']else .34501
  if q.distance(o['g'])<need:return False,o['id']
 return True,None
for preferred in config['GND_stitch_targets_mm']:
 vt=STRtree([o['g']for o in objects]);choices=sorted([(i*.05,jj*.05)for i in range(round((preferred[0]-2.5)*20),round((preferred[0]+2.5)*20)+1)for jj in range(round((preferred[1]-2.5)*20),round((preferred[1]+2.5)*20)+1)],key=lambda q:math.dist(q,preferred));winner=None
 for vx,vy in choices:
  if not plane.covers(Point(vx,vy).buffer(.225))or not patch.covers(Point(vx,vy).buffer(.225)):continue
  ok,why=fixed_via_clear(vx,vy,'GND')
  if ok:winner=(vx,vy);break
 assert winner,('No ground stitch near preferred',preferred)
 vx,vy=winner;ground.append({'net':'GND','preferred_via':preferred,'actual_via':[vx,vy],'hole_diameter':.3,'outer_diameter':.45,'layers':['top','inner1','inner2','bottom'],'main_inner1_GND_covers_annulus':True});objects.append({'kind':'via','id':'new-reference-ground-'+str(len(ground)),'g':Point(vx,vy).buffer(.225),'layers':{'top','inner1','inner2','bottom'},'net':'GND'});print(json.dumps({'preferred_ground':preferred,'actual_ground_via':[vx,vy]}),flush=True)
# Preserve actual ground directly under the USB metal while escaping power contacts.
for t in j:
 if t['type']=='pcb_trace'and tn[t['pcb_trace_id']]in['CTRL_USB_N','CTRL_USB_P','CTRL_SWITCH_USB_N','CTRL_SWITCH_USB_P']:
  for u,v in zip(t['route'],t['route'][1:]):
   if u['route_type']==v['route_type']=='wire'and u['layer']==v['layer']=='bottom':objects.append({'kind':'wire','id':'USB-return-reservation','g':LineString([(u['x'],u['y']),(v['x'],v['y'])]).buffer(max(u['width'],v['width'])/2+.1),'layers':{'inner2'},'net':'USB_RETURN_RESERVED'})
allpower=[]
for p in j:
 if p['type']=='pcb_copper_pour'and p['layer']=='inner2'and ns.get(p.get('source_net_id'))=='CTRL_3V3':
  b=p['brep_shape'];allpower.append(Polygon([(q['x'],q['y'])for q in b['outer_ring']['vertices']], [[(q['x'],q['y'])for q in h['vertices']]for h in b.get('inner_rings',[])]))
target=unary_union(allpower).difference(patch.buffer(.2,join_style=2))
feedback_path=R/'evidence/controller/usb-reference/feedback.circuit.json.gz'
feedback_rail=R/'evidence/controller/usb-reference/feedback-ctrl-3v3-islands.json'
assert feedback_path.exists()and feedback_rail.exists(),'Missing pinned native plane feedback'
if True:
 fbraw=gzip.decompress(feedback_path.read_bytes());feedback=json.loads(fbraw);report=json.load(open(feedback_rail));assert hashlib.sha256(fbraw).hexdigest()==report['input_sha256'];ids=set(report['groups'][0]['pour_ids']);ps=[]
 for p in feedback:
  if p['type']=='pcb_copper_pour'and p['layer']=='inner2'and p['pcb_copper_pour_id']in ids:
   b=p['brep_shape'];ps.append(Polygon([(q['x'],q['y'])for q in b['outer_ring']['vertices']], [[(q['x'],q['y'])for q in h['vertices']]for h in b.get('inner_rings',[])]))
 target=unary_union(ps)

for v in j:
 if v['type']!='pcb_via'or tn.get(v.get('pcb_trace_id'),ns.get(v.get('source_net_id')))!='CTRL_3V3'or not patch.buffer(1.5,join_style=2).covers(Point(v['x'],v['y'])):continue
 if not patch.covers(Point(v['x'],v['y']))and Point(v['x'],v['y']).buffer(.225).intersects(target):continue
 route=None
 for width in [.25,.2,.15]:
  try:route=solve(objects,'CTRL_3V3',(v['x'],v['y'],'inner2'),(v['x'],v['y'],'inner2'),['inner2'],0,width=width,bounds=(x0-2,y0-2,x1+2,y1+2),step=.05,goal_is_plane=True,plane_geometry=target);break
  except RuntimeError as exc:print(json.dumps({'power_via':v['pcb_via_id'],'width':width,'failure':str(exc)}),flush=True);trials.append({'source_via':v['pcb_via_id'],'width_mm':width,'status':'NO_POWER_ESCAPE','reason':str(exc)})
 assert route,('Cannot restore old power via',v)
 src=next(t for t in j if t['type']=='pcb_trace'and t['pcb_trace_id']==v['pcb_trace_id']);power.append({'net':'CTRL_3V3','source_existing_via':v['pcb_via_id'],'source_parent_trace':src['pcb_trace_id'],'source_trace_id':src['source_trace_id'],'route':route,'width_mm':width});emit(route,'CTRL_3V3','new-reference-power-'+str(len(power)))
assert len(ground)==5 and len(power)>=6
out={'status':'GEOMETRIC_REFERENCE_PATCH_FEEDS_REQUIRE_NATIVE_REPLAY','baseline_sha256':config['baseline_sha256'],'config_sha256':hashlib.sha256((R/'evidence/controller/usb-reference/plan.json').read_bytes()).hexdigest(),'feedback_input_sha256':hashlib.sha256(fbraw).hexdigest(),'USB_return_shadow_extra_mm':.1,'ground_vias':ground,'power_paths':power,'trials':trials,'hardware_accepted':False};(R/'evidence/controller/usb-reference/paths.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({'ground_paths':len(ground),'power_paths':len(power)}))
