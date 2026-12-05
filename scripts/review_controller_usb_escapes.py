"""Review rejected local USB/haptic escape trials without applying any copper."""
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





from shapely.strtree import STRtree
original_objects=list(objects);trials=[]
for width in [.15,.1]:
 for vias in [0,2]:
  try:
   route=solve(original_objects,'CTRL_USB_N',ports[('U60',46)],ports[('R600',1)],['top','bottom'],vias,width=width,bounds=(-1,-20,13,-12.5),step=.05)
   trials.append({'width_mm':width,'max_vias':vias,'status':'ROUTE_REQUIRES_SEPARATE_PAIR_AND_NATIVE_REVIEW'})
  except RuntimeError as exc:trials.append({'width_mm':width,'max_vias':vias,'status':'NO_ROUTE','reason':str(exc)})
target='saved_phase_null_12_6';obstacles=[o for o in original_objects if not o['id'].startswith(target+':')];tree=STRtree([o['g'] for o in obstacles])
def check(point):
 q=Point(*point);blockers=[];margin=99.
 for oid in tree.query(q.buffer(.61)):
  o=obstacles[int(oid)]
  if o['kind']=='pad':need=.22501 if o['net']=='CTRL_HAPTIC_ENABLE' else .37501
  elif o['kind']=='via':need=.376
  elif o['net']=='CTRL_HAPTIC_ENABLE':continue
  else:need=.35001 if {'inner1','inner2'}&o['layers'] else .34501
  m=q.distance(o['g'])-need;margin=min(margin,m)
  if m<0:blockers.append({'object':o['id'],'net':o['net'],'shortfall_mm':-m})
 return blockers,margin
relocations=[]
for x,y in [(1.,-16.),(2.,-16.6),(2.,-15.6),(5.1,-19.8)]:
 blockers,margin=check((x,y));entry={'candidate_mm':[x,y],'clearance_blockers':blockers}
 if not blockers:
  try:solve(obstacles,'CTRL_HAPTIC_ENABLE',(3.424936,-17.799975,'top'),(x,y,'top'),['top'],0,width=.1,bounds=(1.5,-21,6.5,-15.5),step=.025);entry['status']='REQUIRES_INNER_ROUTE_AND_NATIVE_CHECKS'
  except RuntimeError as exc:entry.update(status='NO_TOP_ESCAPE',reason=str(exc))
 else:entry['status']='CLEARANCE_REJECTED'
 relocations.append(entry)
valid=[]
for ix in range(-20,161):
 for iy in range(-720,-595):
  x,y=ix*.025,iy*.025;blockers,margin=check((x,y))
  if not blockers:valid.append({'x':round(x,4),'y':round(y,4),'extra_margin_mm':margin})
report={'status':'LOCAL_TRIALS_ONLY_NO_COPPER_APPLIED','baseline_sha256':hashlib.sha256((a.directory/'circuit.json').read_bytes()).hexdigest(),'original_USB_N_trials':trials,'haptic_via_relocation_trials':relocations,'sampled_region_mm':[-.5,-18,4,-14.9],'sampling_step_mm':.025,'sampled_clearance_valid_vias':valid,'continuous_global_impossibility_claimed':False,'next':'Review bounded rerouting of interfering button/control inner tracks or wider controller placement before a paired USB route. No clearance relaxation or default enable/pin change.','hardware_accepted':False}
out=R/'evidence/controller/usb-pair';out.mkdir(exist_ok=True);(out/'rejected-local-trials.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps({'trials':len(trials),'relocations':len(relocations),'sampled_clearance_valid':len(valid),'copper_applied':False}))
