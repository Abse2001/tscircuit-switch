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



traces={x['pcb_trace_id']:x for x in j if x['type']=='pcb_trace'};hid='saved_phase_null_62_2';vid='saved_phase_null_5_1'
objects=[o for o in objects if not(o['id'].startswith(hid+':') and ':via' not in o['id'] and int(o['id'].split(':')[-1])<10) and o['id']!=vid+':4']
objects.append({'kind':'wire','id':'C644_GND_return_guard','g':LineString([(31.479884,12.65),(30.,12.65)]).buffer(.1),'layers':{'top'},'net':'GND'})
base_plan=json.load(open(R/'evidence/controller/ctrl-3v3-local-paths.json'));paths=[];failed=[];signal_changes=[]
for src,dst in [(('U69',1),('C644',1))]:
 for width in [.25,.2,.15]:
  try:route=solve(objects,net,ports[src],ports[dst],['top'],0,width=width,bounds=(31,11.,35.,14.));break
  except RuntimeError:route=None
 if route is None:failed.append(list(src))
 else:paths.append({'connection':f'.{src[0]} > .pin{src[1]}','source':list(src),'route':route,'width_mm':width});emit(route,net,'u69-power')
for tid,startindex,endindex,bounds in [(vid,4,5,(31.,9.8,36.,14.)),(hid,0,10,(25.,5.,34.,15.))]:
 old=traces[tid];r=old['route'];n=trace_net(old);start=r[startindex];end=r[endindex];src=(start['x'],start['y'],'top');dst=(end['x'],end['y'],'top')
 try:
  try:route=solve(objects,n,src,dst,['top'],0,width=.1,bounds=bounds);tail=r[endindex:]
  except RuntimeError:
   if tid==hid:
    route=solve(objects,n,src,(*dst[:2],'inner2'),['top','inner2'],1,width=.1,bounds=bounds);tail=[{**r[endindex],'from_layer':'inner2'},*r[endindex+1:]]
   else:route=solve(objects,n,src,dst,['top','inner1','inner2'],2,width=.1,bounds=bounds);tail=r[endindex:]
  whole=r[:startindex]+route+tail;signal_changes.append({'trace_id':tid,'net':n,'start_index':startindex,'end_index':endindex,'route':whole});emit(route,n,'reworked-'+tid)
 except RuntimeError as e:print('SIGNAL FAILED',tid,str(e),flush=True);failed.append(['signal',tid])
report={'status':'JOINT_GEOMETRY_NATIVE_CHECKS_PENDING' if not failed else 'INCOMPLETE_NOT_ACCEPTED','trace_id_prefix':'haptic_ctrl_3v3','net':net,'net_source_trace_ids':base_plan['net_source_trace_ids'],'width_mm':.25,'baseline_sha256':hashlib.sha256((a.directory/'circuit.json').read_bytes()).hexdigest(),'paths':paths,'signal_changes':signal_changes,'pending_escape_ports':failed,'hardware_accepted':False};(R/'evidence/controller/ctrl-3v3-haptic-rework-paths.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps({k:v for k,v in report.items() if k not in ['paths','net_source_trace_ids','signal_changes']}),flush=True)
