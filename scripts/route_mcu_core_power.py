"""Add only the RP2040 core rail; never enable or change charger/power logic."""
import sys,contextlib,io,json,hashlib,math
from pathlib import Path
with contextlib.redirect_stdout(io.StringIO()):import analyze_ground_islands as a
from shapely.geometry import Point,LineString
from local_copper_router import solve
j=a.j;R=a.r;ns=a.ns;st={x['source_trace_id']:x for x in j if x['type']=='source_trace'};net='CTRL_CORE_1V1';objects=[]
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
assert not any(n==net for n in tn.values()),'Core power already routed: do not duplicate copper'
objects.append({'kind':'wire','id':'C609_GND_return_guard','g':LineString([(3.420064,-23.325063),(5.5,-23.325063)]).buffer(.15),'layers':{'top'},'net':'GND'})
jobs=[(('U60',23),('C608',1),3.,True),(('U60',45),('C611',1),6.,True),(('U60',50),('C611',1),8.,False),(('C609',1),('C611',1),20.,False),(('C608',1),('C609',1),8.,False)];paths=[];fail=None
for src,dst,maxlen,local in jobs:
 try:
  shared=None
  if src==('C608',1):
   shared=next(v for v in paths[-1]['route'] if v['route_type']=='via')
   try:route=solve(objects,net,ports[src],(shared['x'],shared['y'],'inner2'),['top','inner2'],1,width=.25)
   except RuntimeError:route=solve(objects,net,ports[src],(shared['x'],shared['y'],'inner1'),['top','inner1'],1,width=.25)
  else:
   try:route=solve(objects,net,ports[src],ports[dst],['top'],0,width=.25)
   except RuntimeError:
    if src==('U60',23):raise
    route=solve(objects,net,ports[src],ports[dst],['top','inner1','inner2'],2,width=.25)
  length=sum(math.hypot(u['x']-v['x'],u['y']-v['y']) for u,v in zip(route,route[1:]) if u['route_type']==v['route_type']=='wire' and u['layer']==v['layer']);assert length<=maxlen,(src,dst,length,maxlen)
  entry={'connection':f'.{src[0]} > .pin{src[1]}','source':list(src),'target':list(dst),'route':route,'wire_length_mm':length,'width_mm':.25,'joins_existing_via':None if shared is None else [shared['x'],shared['y'],route[-1]['layer']]};paths.append(entry);emit(route,net,'core-new-'+str(len(paths)))
 except (RuntimeError,AssertionError) as e:fail=str(e);print('Rejected/incomplete:',fail,flush=True);break
report={'status':'ROUTED_NATIVE_CHECKS_PENDING' if fail is None else 'INCOMPLETE_NOT_ACCEPTED','baseline_sha256':hashlib.sha256((a.directory/'circuit.json').read_bytes()).hexdigest(),'net':net,'paths':paths,'error':fail,'width_mm':.25,'ground_return_guard':{'from':[3.420064,-23.325063],'to':[5.5,-23.325063],'width_mm':.3,'purpose':'Reserve the existing ground exit beside C609; no new source/net connection'},'current_rating_basis_A':.1,'source':'https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf','source_section':'2.10.7, Table193','charger_or_power_enable_changed':False,'hardware_accepted':False};(R/'evidence/controller/mcu-core-power-paths.json').write_text(json.dumps(report,indent=2)+'\n')
