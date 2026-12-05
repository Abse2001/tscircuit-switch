"""Plan USB plus two required control replacements; reject incomplete combined rework."""
import sys,contextlib,io,json,hashlib,math
from pathlib import Path
with contextlib.redirect_stdout(io.StringIO()):import analyze_ground_islands as a
from shapely.geometry import Point,LineString
from local_copper_router import solve
assert hashlib.sha256((a.directory/'circuit.json').read_bytes()).hexdigest()=='2e0fb978371ec4b5036c7ad42bed61c22e3eb9df1b1bcb3a8dc2cb2da6dd2374','Unverified predecessor'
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






trials=[];original=list(objects);success=None
for keys in [['saved_phase_null_73_2'],['saved_phase_null_73_1','saved_phase_null_73_2']]:
 for order in ['N','P']:
  available=[o for o in original if not any(o['id'].startswith(k+':')for k in keys)];paths=[];errors=[]
  jobs=[('CTRL_USB_N',('U60',46),('R600',1)),('CTRL_USB_P',('U60',47),('R601',1))]
  if order=='P':jobs.reverse()
  jobs += [('CTRL_SWITCH_USB_N',('R600',2),('U113',7)),('CTRL_SWITCH_USB_P',('R601',2),('U113',8))]
  for net,src,dst in jobs:
   try:
    route=solve(available,net,ports[src],ports[dst],['top','bottom'],2,width=.1,bounds=(-4,-24,16,-8),step=.05);paths.append({'net':net,'source':list(src),'destination':list(dst),'width_mm':.1,'route':route});begin=len(objects);emit(route,net,'usb-'+net);available+=objects[begin:]
   except RuntimeError as exc:errors.append({'net':net,'reason':str(exc)});break
  if len(paths)==4:
   for key in keys:
    r=next(x['route']for x in j if x['type']=='pcb_trace'and x['pcb_trace_id']==key);u,v=r[0],r[-1];route=None
    for layers,mv in [(['top'],0),(['top','bottom'],2),(['top','inner1','inner2','bottom'],2)]:
     try:route=solve(available,'CTRL_CORE_1V1',(u['x'],u['y'],'top'),(v['x'],v['y'],'top'),layers,mv,width=.25,bounds=(-4,-24,16,-8),step=.05);break
     except RuntimeError as exc:errors.append({'net':'CTRL_CORE_1V1','trace':key,'layers':layers,'reason':str(exc)})
    if route is None:break
    paths.append({'net':'CTRL_CORE_1V1','replaces_trace':key,'width_mm':.25,'route':route});begin=len(objects);emit(route,'CTRL_CORE_1V1','core-repair-'+key);available+=objects[begin:]
  result={'removed_candidates':keys,'first_USB_leg':order,'paths':paths,'errors':errors};trials.append(result);print(json.dumps({'keys':keys,'order':order,'paths':len(paths),'errors':errors}),flush=True)
  if len(paths)==4+len(keys):success=result;break
 if success:break
(R/'evidence/controller/usb-pair/core-escape-trial.json').write_text(json.dumps({'status':'PLAN_REQUIRES_NATIVE_ALL_RAIL_CAD_PAIR_REVIEW'if success else'REJECTED_NO_COPPER_APPLIED','baseline_sha256':hashlib.sha256((a.directory/'circuit.json').read_bytes()).hexdigest(),'all_haptic_ADC_routes_immutable':True,'trials':trials,'candidate':success,'hardware_accepted':False},indent=2)+'\n')
