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






trials=[];removed={'saved_phase_null_12_6','saved_phase_null_11_4'};available=[o for o in objects if not any(o['id'].startswith(k+':')for k in removed)];newpaths=[]
for net,src,dst in [('CTRL_USB_P',('U60',47),('R601',1)),('CTRL_USB_N',('U60',46),('R600',1)),('CTRL_SWITCH_USB_N',('R600',2),('U113',7)),('CTRL_SWITCH_USB_P',('R601',2),('U113',8))]:
 assert all(a.pn.get(pid,set())=={net}for pid,label in sp.items()if label in [src,dst]),(net,src,dst)
 route=None
 for vias in [0,2]:
  try:route=solve(available,net,ports[src],ports[dst],['top','bottom'],vias,width=.1,bounds=(-2,-22,14,-10),step=.05);break
  except RuntimeError as exc:trials.append({'net':net,'max_vias':vias,'status':'NO_ROUTE','reason':str(exc)});print(net,vias,str(exc),flush=True)
 if route is None:break
 newpaths.append({'net':net,'source':src,'destination':dst,'route':route});begin=len(objects);emit(route,net,'new-usb-'+net);available+=objects[begin:]
 t=next(x for x in j if x['type']=='pcb_trace'and x['pcb_trace_id']=='saved_phase_null_12_6')
 print('USB successful nets',len(newpaths),flush=True)
if len(newpaths)==4:
 for key,net in [('saved_phase_null_11_4','CTRL_ADC_RIGHT_X'),('saved_phase_null_12_6','CTRL_HAPTIC_ENABLE')]:
  t=next(x for x in j if x['type']=='pcb_trace'and x['pcb_trace_id']==key);r=t['route'];u=r[0]
  if net=='CTRL_HAPTIC_ENABLE':idx,v=next((i,v)for i,v in enumerate(r)if v['route_type']=='wire'and v.get('layer')=='inner1'and v['x']>10);layers=['top','inner1','bottom'];vias=1
  else:idx=len(r)-1;v=r[-1];layers=['top','bottom'];vias=2
  try:
   route=solve(available,net,(u['x'],u['y'],u['layer']),(v['x'],v['y'],v['layer']),layers,vias,width=.1,bounds=(-3,-23,15,-6),step=.05)
   replacement=route+r[idx+1:];newpaths.append({'net':net,'replaces_trace':key,'source_xy':[u['x'],u['y']],'destination_xy':[v['x'],v['y']],'route':replacement,'retained_tail_from_vertex':idx});begin=len(objects);emit(replacement,net,'reworked-'+net);available+=objects[begin:]
  except RuntimeError as exc:trials.append({'net':net,'status':'NO_REPLACEMENT','reason':str(exc)})
out=R/'evidence/controller/usb-pair';(out/'bounded-rework-trial.json').write_text(json.dumps({'status':'REJECTED_COMBINED_REWORK_NO_COPPER_APPLIED' if len(newpaths)!=6 else 'PLAN_REQUIRES_NATIVE_PAIR_ELECTRICAL_REVIEW','baseline_sha256':hashlib.sha256((a.directory/'circuit.json').read_bytes()).hexdigest(),'removed_trace_candidates':sorted(removed),'trial_results':trials,'paths':newpaths,'hardware_accepted':False},indent=2)+'\n')
