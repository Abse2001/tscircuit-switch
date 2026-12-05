"""Plan USB plus two required control replacements; reject incomplete combined rework."""
import sys,contextlib,io,json,hashlib,math,os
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






# Trial only: reserve the north-edge USB escape while controls are rerouted first.
from shapely.geometry import box
original=list(objects);removed={'saved_phase_null_12_6','saved_phase_null_11_4'}
base=[o for o in original if not any(o['id'].startswith(k+':')for k in removed)]
trials=[]
order=os.environ.get('USB_CONTROL_ORDER','haptic-first')
controls=[('saved_phase_null_12_6','CTRL_HAPTIC_ENABLE'),('saved_phase_null_11_4','CTRL_ADC_RIGHT_X')]
if order=='adc-first':controls.reverse()
for reserve in [(-.1,-15.1,2.1,-13.8),(-.1,-15.35,1.9,-13.8),(.9,-15.0,1.55,-14.0)]:
 available=list(base);newpaths=[];result={'reserved_top_rect':reserve,'failures':[]}
 reservation={'kind':'wire','id':'trial-reserved-usb-escape','g':box(*reserve),'layers':{'top'},'net':'USB_RESERVED'}
 for key,net in controls:
  t=next(x for x in j if x['type']=='pcb_trace'and x['pcb_trace_id']==key);r=t['route'];u=r[0]
  if net=='CTRL_HAPTIC_ENABLE':idx,v=next((i,v)for i,v in enumerate(r)if v['route_type']=='wire'and v.get('layer')=='inner1'and v['x']>10);layers=['top','inner1','inner2'];vias=2
  else:idx=len(r)-1;v=r[-1];layers=['top','inner2'];vias=2
  try:
   route=solve(available+[reservation],net,(u['x'],u['y'],u['layer']),(v['x'],v['y'],v['layer']),layers,vias,width=.1,bounds=(-4,-25,16,-6),step=.05)
   replacement=route+r[idx+1:];newpaths.append({'net':net,'replaces_trace':key,'route':replacement,'retained_tail_from_vertex':idx});begin=len(objects);emit(replacement,net,'reworked-'+net);available+=objects[begin:]
  except RuntimeError as exc:result['failures'].append({'net':net,'reason':str(exc)});break
 if len(newpaths)==2:
  for net,src,dst in [('CTRL_USB_P',('U60',47),('R601',1)),('CTRL_USB_N',('U60',46),('R600',1)),('CTRL_SWITCH_USB_P',('R601',2),('U113',8)),('CTRL_SWITCH_USB_N',('R600',2),('U113',7))]:
   try:
    route=solve(available,net,ports[src],ports[dst],['top','bottom'],2,width=.1,bounds=(-4,-25,16,-6),step=.05)
    newpaths.append({'net':net,'source':src,'destination':dst,'route':route});begin=len(objects);emit(route,net,'new-usb-'+net);available+=objects[begin:]
   except RuntimeError as exc:result['failures'].append({'net':net,'reason':str(exc)});break
 result['paths']=newpaths;trials.append(result)
 print(json.dumps({'reserved':reserve,'successful_paths':len(newpaths),'failures':result['failures']}),flush=True)
 if len(newpaths)==6:break
out=R/('evidence/controller/usb-pair/controls-first-multilayer-'+order+'-trial.json');out.write_text(json.dumps({'status':'PLAN_REQUIRES_NATIVE_PAIR_ELECTRICAL_REVIEW'if len(trials[-1]['paths'])==6 else'REJECTED_NO_COPPER_APPLIED','baseline_sha256':hashlib.sha256((a.directory/'circuit.json').read_bytes()).hexdigest(),'trials':trials,'hardware_accepted':False},indent=2)+'\n')
