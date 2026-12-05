"""Joint full hub-to-codec pair geometry with explicitly bounded old-track rework.

No native copper is written. Pair polarity/orientation, both fanouts and the
entire coupled corridor are reserved before restoring the four crossing nets.
Actual reference planes, native DRC and physical connectivity remain required.
"""
from pathlib import Path
import json,math,contextlib,io,os
from shapely.geometry import LineString,Point
from shapely.strtree import STRtree
from local_routing_context import Context
from local_copper_router import solve
from paired_corridor_router import solve as solve_corridor
R=Path(__file__).resolve().parents[1];D=R/'evidence/controller/audio-upstream-channel';D.mkdir(exist_ok=True)
c=Context(R/'dist/audio-usb-pair/circuit.json','6087fb2334b9a8676f9646f2f052072fcf49bba213ceffc22bcb38a9f0edbd8b')
reference_aware=os.environ.get('CHANNEL_REFERENCE_AWARE')=='1'
removed={'hub_3v3_16':'HUB_3V3','hub_3v3_18':'HUB_3V3','saved_phase_null_16_4':'USB_PORT4_OVERCURRENT_N','saved_phase_null_0_4':'HUB_STRAP_48'}
if reference_aware:removed['saved_phase_null_0_10']='HUB_STRAP_47'
extra_reference_controls=reference_aware and os.environ.get('CHANNEL_REFERENCE_EXTRA_CONTROLS')=='1'
if extra_reference_controls:removed.update({'saved_phase_null_12_8':'CTRL_HAPTIC_RIGHT_SDA','saved_phase_null_13_2':'CTRL_IMU_SCL'})
for k,n in removed.items():assert c.trace_nets[k]==n
old={t['pcb_trace_id']:t for t in c.j if t['type']=='pcb_trace'and t['pcb_trace_id']in removed}
c.objects=[o for o in c.objects if not any(o['id'].startswith(k+':')for k in removed)]
if reference_aware:
 for o in list(c.objects):
  if o['net']=='GND'or o['id']=='known-reference-reservation':continue
  for inner,outer in [('inner1','top'),('inner2','bottom')]:
   if inner in o['layers']:c.objects.append({**o,'id':'reference-proxy:'+o['id'],'kind':'wire','layers':{outer},'g':o['g'].buffer(.23)})
base=list(c.objects);trials=[];candidate=None
WIDTH=.3;GAP=.15;PITCH=WIDTH+GAP
start=(-2.3,18.75);end=(25.5,-5.0)
def wire(q,layer='bottom',width=WIDTH):return {'route_type':'wire','x':q[0],'y':q[1],'layer':layer,'width':width}
def via(q,a,b):return {'route_type':'via','x':q[0],'y':q[1],'from_layer':a,'to_layer':b,'via_diameter':.45,'via_hole_diameter':.3}
def verify(plans):
 objects=list(c.objects)
 for p in plans:c.emit(p['route'],p['net'],p['id'])
 newobjects=c.objects[len(objects):]
 for p in plans:
  obs=[o for o in c.objects if o['net']!=p['net']];tree=STRtree([o['g']for o in obs])
  for a,b in zip(p['route'],p['route'][1:]):
   if a['route_type']!=b['route_type']or a['route_type']!='wire'or a['layer']!=b['layer']or(a['x'],a['y'])==(b['x'],b['y']):continue
   line=LineString([(a['x'],a['y']),(b['x'],b['y'])]);w=max(a['width'],b['width'])
   for k in tree.query(line.buffer(w/2+.14)):
    o=obs[int(k)]
    if a['layer']not in o['layers']:continue
    need=w/2+(.126 if o['kind']=='via'and a['layer']in ['inner1','inner2']else .121 if o['kind']=='via'else .12001)
    if line.distance(o['g'])<need-1e-8:raise RuntimeError('wire '+p['net']+' / '+o['id'])
  tree=STRtree([o['g']for o in c.objects])
  for v in p['route']:
   if v['route_type']!='via':continue
   q=Point(v['x'],v['y'])
   for k in tree.query(q.buffer(.62)):
    o=c.objects[int(k)]
    if o['kind']=='via'and o['net']==p['net']and q.distance(o['g'].centroid)<1e-8:continue
    if o['kind']=='pad':need=.22501 if o['net']==p['net']else .37501
    elif o['kind']=='via':need=.376
    elif o['net']==p['net']:continue
    else:need=.35001 if {'inner1','inner2'}&o['layers']else .34501
    if q.distance(o['g'])<need-1e-8:raise RuntimeError('via '+p['net']+' / '+o['id'])
 return newobjects
def normal(a,b):
 dx=b[0]-a[0];dy=b[1]-a[1];length=math.hypot(dx,dy);assert length>0
 return (-dy/length,dx/length)

def offset(q,n,d):return (q[0]+n[0]*d,q[1]+n[1]*d)

for max_vias in ([0,2,4]if reference_aware else[0,2]):
 c.objects=list(base)
 try:
  envelope_objects=[o for o in c.objects if o['net']not in ['USB_PORT3_N','USB_PORT3_P']]
  r=solve_corridor(envelope_objects,'USB_PAIR_CORRIDOR',(-1.3,18.75,'bottom'),(24.5,-5,'bottom'),['bottom']if max_vias==0 else['bottom','top'],max_vias,width=2*WIDTH+GAP,bounds=(-8,-12,34,28),step=.2)
  center_route=[wire(start)]+r+[wire(end)]
  groups=[{'layer':'bottom','coords':[]}];fields=[]
  for q in center_route:
   if q['route_type']=='via':
    fields.append(q);groups.append({'layer':q['to_layer'],'coords':[]})
   else:
    point=(q['x'],q['y'])
    if not groups[-1]['coords']or point!=groups[-1]['coords'][-1]:groups[-1]['coords'].append(point)
  for g in groups:assert len(g['coords'])>=2
  field_normals=[]
  for g,h in zip(groups,groups[1:]):
   n=normal(*g['coords'][-2:]);m=normal(*h['coords'][:2]);d=(n[0]+m[0],n[1]+m[1]);length=math.hypot(*d)
   assert length>1,'Virtual field turns too sharply for this bounded fanout'
   field_normals.append((d[0]/length,d[1]/length))
  paths=[]
  for side,sign,pin,source_via,target_via,dest in [('N',1,6,(-3.7125,19.25),(27.2,-3.6),('R700',1)),('P',-1,7,(-3.5625,18.3),(27.3,-6.5),('R701',1))]:
   src=c.ports['U10',pin];dst=c.ports[dest];net='USB_PORT3_'+side
   assert c.port_nets['U10',pin]==c.port_nets[dest]=={net}
   route=[wire(src,'top')]+([wire((-3.9625,18.75),'top')]if side=='P'else[])+[wire(source_via,'top'),via(source_via,'top','bottom'),wire(source_via)]
   for i,g in enumerate(groups):
    curve=LineString(g['coords']).offset_curve(sign*PITCH/2,join_style='round',quad_segs=8)
    assert curve.geom_type=='LineString'and not curve.is_empty,'Offset splits or collapses'
    points=list(curve.coords)
    assert math.dist(points[0],offset(g['coords'][0],normal(*g['coords'][:2]),sign*PITCH/2))<1e-7
    assert math.dist(points[-1],offset(g['coords'][-1],normal(*g['coords'][-2:]),sign*PITCH/2))<1e-7
    route.extend(wire(q,g['layer'])for q in points)
    if i<len(fields):
     f=fields[i];xy=offset((f['x'],f['y']),field_normals[i],sign*.45)
     route += [wire(xy,g['layer']),via(xy,g['layer'],groups[i+1]['layer']),wire(xy,groups[i+1]['layer'])]
   expected=(start[0],start[1]+sign*PITCH/2)
   assert math.dist(tuple(groups[0]['coords'][0]),start)<1e-7,'Source centre changed'
   assert math.dist(tuple(LineString(groups[0]['coords']).offset_curve(sign*PITCH/2,join_style='round',quad_segs=8).coords[0]),expected)<1e-7,'Source polarity/orientation changed'
   assert math.dist((route[-1]['x'],route[-1]['y']),(end[0],end[1]+sign*PITCH/2))<1e-7,'Destination polarity/orientation changed'
   route += [wire(target_via),via(target_via,'bottom','top'),wire(target_via,'top'),wire(dst,'top')]
   paths.append({'id':'upstream-pair-'+side,'net':net,'source':['U10',pin],'destination':list(dest),'route':route})
  verify(paths)
  candidate={'pair_paths':paths,'centerline_groups':groups,'virtual_fields':fields,'virtual_field_diameter_mm':1.35,'actual_intermediate_pair_via_pitch_mm':.9,'pair_width_mm':WIDTH,'pair_gap_mm':GAP,'center_pitch_mm':PITCH,'signal_vias_per_leg':2+len(fields),'removed_tracks_for_candidate':list(removed),'restored_paths':[]}
  print('JOINT_PAIR_CORRIDOR_GEOMETRY_FOUND',flush=True);break
 except (RuntimeError,AssertionError)as e:trials.append({'stage':'joint-pair','max_virtual_fields':max_vias,'reason':str(e)});print('PAIR_SEARCH_FAILED',str(e),flush=True)

if candidate:
 c.objects=[o for o in c.objects if not o['id'].startswith('reference-proxy:')]
 if reference_aware:
  for t in candidate['pair_paths']:
   for a,b in zip(t['route'],t['route'][1:]):
    if a['route_type']==b['route_type']=='wire'and a['layer']==b['layer']and(a['x'],a['y'])!=(b['x'],b['y']):
     c.objects.append({'kind':'wire','id':'new-pair-reference-reservation','g':LineString([(a['x'],a['y']),(b['x'],b['y'])]).buffer(WIDTH/2+.23),'layers':{'inner1'if a['layer']=='top'else'inner2'},'net':'GND_REFERENCE_RESERVATION'})
 # Restore the original exact endpoint coordinates/net and at least original
 # minimum wire width. Keep source-side old routing by preferring a suffix
 # splice later; this first full-endpoint feasibility search is not acceptance.
 for k in list(removed):
  t=old[k];a=t['route'][0];b=t['route'][-1];net=removed[k];width=min(q['width']for q in t['route']if q['route_type']=='wire');route=None
  for layers,nvia in [(['top'],0),(['top','bottom'],2),(['top','inner1','bottom'],2),(['top','inner1','inner2','bottom'],2)]:
   try:route=solve(c.objects,net,(a['x'],a['y'],a['layer']),(b['x'],b['y'],b['layer']),layers,nvia,width=width,bounds=(min(a['x'],b['x'])-5,min(a['y'],b['y'])-5,max(a['x'],b['x'])+5,max(a['y'],b['y'])+5),step=.1)
   except RuntimeError as e:trials.append({'stage':'restore','track':k,'layers':layers,'reason':str(e)});continue
   break
  if route is None:print('RESTORATION_BLOCKED',k,flush=True);break
  p={'id':'restore-'+k,'replaces_track':k,'net':net,'width_mm':width,'route':route};c.emit(route,net,p['id']);candidate['restored_paths'].append(p);print('RESTORED',k,flush=True)
status='JOINT_GEOMETRY_REQUIRES_NATIVE_AND_REFERENCE'if candidate and len(candidate['restored_paths'])==len(removed) else'PARTIAL_UNAPPLIED_NO_BOARD_COPPER_CHANGED'
out={'status':status,'baseline_sha256':c.sha,'candidate':candidate,'trials':trials,'actual_ground_reference_impedance_full_USB_channel_pullup_and_hardware_accepted':False,'native_board_files_changed':False,'reference_aware_obstacle_projection':reference_aware,'extra_reference_controls':extra_reference_controls,'reference_proxy_expansion_mm':.23 if reference_aware else None}
(D/('reference-aware-extra-controls-plan.json'if extra_reference_controls else'reference-aware-channel-plan.json'if reference_aware else'channel-plan.json')).write_text(json.dumps(out,indent=2)+'\n');print(status,flush=True)
