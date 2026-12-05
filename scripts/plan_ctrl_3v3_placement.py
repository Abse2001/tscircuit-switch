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


from shapely.affinity import translate
from shapely.strtree import STRtree
base_plan=json.load(open(R/'evidence/controller/ctrl-3v3-local-paths.json'));parts={c['name']:c for c in j if c['type']=='source_component'};pc={cs.get(x['source_component_id']):x for x in j if x['type']=='pcb_component'};pads={n:[o for o in objects if o['kind']=='pad' and any(x.get('pcb_smtpad_id')==o['id'] and x['pcb_component_id']==pc[n]['pcb_component_id'] for x in j if x['type']=='pcb_smtpad')] for n in ['C602','C604','C606']}
for label,start,end in [('C609',(3.420064,-23.325063),(5.5,-23.325063)),('C607',(.8,-12.279884),(.8,-10.6)),('U69',(33.9,12.),(35.5,12.))]:
 objects.append({'kind':'wire','id':label+'_GND_return_guard','g':LineString([start,end]).buffer(.15),'layers':{'top'},'net':'GND'})
# Retain the two independently found escapes in this joint geometry plan.
completion=json.load(open(R/'evidence/controller/ctrl-3v3-completion-paths.json'));paths=list(completion['paths']);changes={};failed=[]
for i,p in enumerate(paths):emit(p['route'],net,'completion-'+str(i))
from shapely.geometry import Polygon
courtyards={x['pcb_component_id']:Polygon([(v['x'],v['y']) for v in x['outline']]) for x in j if x['type']=='pcb_courtyard_outline' and x['layer']=='top'}
for n in ['C602','C604','C606']:
 own=pads[n];ids={o['id'] for o in own};others=[o for o in objects if o['id'] not in ids];padothers=[o for o in others if o['kind']=='pad' and 'top' in o['layers']];pt=STRtree([o['g'] for o in padothers]);ot=STRtree([o['g'] for o in others]);q=ports[(n,1)];choices=sorted([(dx,dy) for dx in [i/10 for i in range(-11,12)] for dy in [i/10 for i in range(-11,12)] if .01<math.hypot(dx,dy)<1.12],key=lambda z:(math.hypot(*z),z))
 found=False
 for dx,dy in choices:
  cid=pc[n]['pcb_component_id'];court=translate(courtyards[cid],dx,dy)
  if any(court.intersection(g).area>1e-9 for other,g in courtyards.items() if other!=cid):continue
  moved=[{**o,'g':translate(o['g'],dx,dy)} for o in own]
  if any(p['g'].distance(padothers[int(k)]['g'])<.15 for p in moved for k in pt.query(p['g'].buffer(.15))):continue
  if any(p['net']!=o['net'] and p['layers']&o['layers'] and p['g'].distance(o['g'])<(.15 if o['kind'] in ['via','pad'] else .12001) for p in moved for k in ot.query(p['g'].buffer(.16)) for o in [others[int(k)]]):continue
  ground=next(o for o in moved if o['net']=='GND');gq=(ground['g'].centroid.x,ground['g'].centroid.y);direction=1 if gq[0]>pc[n]['center']['x']+dx else -1;guard={'kind':'wire','id':n+'_GND_return_guard','g':LineString([gq,(gq[0]+direction,gq[1])]).buffer(.1),'layers':{'top'},'net':'GND'}
  current=others+moved+[guard];start=(q[0]+dx,q[1]+dy,'top')
  try:route=solve(current,net,start,(*start[:2],'inner2'),['top','inner2'],1,width=.25,bounds=(start[0]-3,start[1]-3,start[0]+3,start[1]+3),goal_is_plane=True)
  except RuntimeError:continue
  changes[n]={'old_center':[pc[n]['center']['x'],pc[n]['center']['y']],'delta':[dx,dy],'center':[pc[n]['center']['x']+dx,pc[n]['center']['y']+dy]};objects=current;courtyards[cid]=court;path={'connection':f'.{n} > .pin1','source':[n,1],'route':route,'width_mm':.25};paths.append(path);emit(route,net,'moved-'+n);found=True;print('MOVED',n,changes[n],flush=True);break
 if not found:failed.append(n)
report={'status':'PLACEMENT_GEOMETRY_NATIVE_CHECKS_PENDING','trace_id_prefix':'placed_ctrl_3v3','net':net,'net_source_trace_ids':base_plan['net_source_trace_ids'],'width_mm':.25,'baseline_sha256':hashlib.sha256((a.directory/'circuit.json').read_bytes()).hexdigest(),'paths':paths,'component_changes':changes,'failed_components':failed,'hardware_accepted':False};(R/'evidence/controller/ctrl-3v3-placement-paths.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps({k:v for k,v in report.items() if k not in ['paths','net_source_trace_ids']}),flush=True)
