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


# Remove only the four explicitly bounded signal pieces for joint replanning.
changes={'saved_phase_null_4_16':13}
traces={x['pcb_trace_id']:x for x in j if x['type']=='pcb_trace'}
objects=[o for o in objects if not any(o['id'].startswith(t+':') and (cut is None or (':via' not in o['id'] and int(o['id'].split(':')[-1])<cut)) for t,cut in changes.items())]
base_plan=json.load(open(R/'evidence/controller/ctrl-3v3-local-paths.json'))
for label,start,end in [('C609',(3.420064,-23.325063),(5.5,-23.325063)),('C607',(.8,-12.279884),(.8,-10.6)),('U69',(33.9,12.),(35.5,12.))]:
 objects.append({'kind':'wire','id':label+'_GND_return_guard','g':LineString([start,end]).buffer(.15),'layers':{'top'},'net':'GND'})
islands=json.load(open(a.directory/'ctrl-3v3-islands.json'));labels={p['label'] for g in islands['groups'][1:] for p in g['ports']};jobs=[(p['component'],p['pin']) for p in json.load(open(R/'evidence/controller/ctrl-3v3-endpoints.json'))['ports'] if f"{p['component']}.pin{p['pin']}" in labels]
paths=[];failed=[]
for src in [('U60',10)]:
 q=ports[src];route=None
 for width in [.25,.2,.15]:
  try:
   route=solve(objects,net,q,ports[('C601',1)],['top'],0,width=width,bounds=(-6,-20.5,-2.5,-17.8))
   length=sum(math.hypot(u['x']-v['x'],u['y']-v['y']) for u,v in zip(route,route[1:]) if u['route_type']==v['route_type']=='wire' and u['layer']==v['layer'])
   if length>6:route=None;continue
   break
  except RuntimeError as e:print('Pending',src,width,str(e),flush=True)
 if route is None:failed.append(list(src));continue
 path={'connection':f'.{src[0]} > .pin{src[1]}','source':list(src),'route':route,'width_mm':width,'wire_length_mm':length};paths.append(path);emit(route,net,'completion-'+str(len(paths)))
signal_changes=[]
bounds_by_trace={'saved_phase_null_4_16':(-7.,-22.,-2.5,-17.5),'saved_phase_null_71_0':(-1.8,-24.7,1.,-20.9),'saved_phase_null_11_5':(3.2,-17.2,6.6,-12.7),'saved_phase_null_11_6':(3.2,-18.5,10.,-10.8)}
for tid,cut in changes.items():
 old=traces[tid];r=old['route'];n=trace_net(old)
 q=r[0];end=r[cut] if cut else r[-1];start=(q['x'],q['y'],q['layer']);goal=(end['x'],end['y'],end.get('layer',end.get('from_layer')))
 try:
  try:route=solve(objects,n,start,goal,['top'],0,width=.1,bounds=bounds_by_trace[tid]);tail=r[cut:] if cut is not None else []
  except RuntimeError:
   if tid=='saved_phase_null_71_0':raise
   if cut is not None:
    route=solve(objects,n,start,(*goal[:2],'inner1'),['top','inner1'],1,width=.1,bounds=bounds_by_trace[tid]);tail=[{**r[cut],'from_layer':'inner1'},*r[cut+1:]]
   else:route=solve(objects,n,start,goal,['top','inner1','inner2'],2,width=.1,bounds=bounds_by_trace[tid]);tail=[]
  route=route+tail
  signal_changes.append({'trace_id':tid,'net':n,'prefix_cut_index':cut,'route':route});emit(route,n,'changed-'+tid)
 except RuntimeError as e:print('SIGNAL REPLAN FAILED',tid,str(e),flush=True);failed.append(['signal',tid])
report={'status':'JOINT_GEOMETRY_NATIVE_CHECKS_PENDING' if not failed else 'INCOMPLETE_NOT_ACCEPTED','trace_id_prefix':'reworked_ctrl_3v3','net':net,'net_source_trace_ids':base_plan['net_source_trace_ids'],'width_mm':.25,'baseline_sha256':hashlib.sha256((a.directory/'circuit.json').read_bytes()).hexdigest(),'paths':paths,'pending_escape_ports':failed,'signal_changes':signal_changes,'hardware_accepted':False}
(R/'evidence/controller/ctrl-3v3-west-rework-paths.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps({k:v for k,v in report.items() if k not in ['paths','net_source_trace_ids','signal_changes']}),flush=True)
