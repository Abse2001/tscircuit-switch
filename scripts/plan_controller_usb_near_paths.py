"""Plan USB plus two required control replacements; reject incomplete combined rework."""
import sys,contextlib,io,json,hashlib,math,os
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






from shapely.geometry import Polygon
from shapely.ops import unary_union
assert sum(x['type']=='pcb_trace'for x in j)==437 and sum(x['type']=='pcb_via'for x in j)==438,'Incomplete or unexpected staged copper'
plane={}
for layer,net in [('inner1','GND'),('top','GND'),('inner2','CTRL_3V3')]:
 polys=[]
 for p in j:
  if p['type']=='pcb_copper_pour'and p['layer']==layer and ns.get(p.get('source_net_id'))==net and(net!='GND'or p['pcb_copper_pour_id']in a.out['groups'][0]['pour_ids']):
   b=p['brep_shape'];polys.append(Polygon([(q['x'],q['y'])for q in b['outer_ring']['vertices']], [[(q['x'],q['y'])for q in h['vertices']]for h in b.get('inner_rings',[])]))
 plane[(net,layer)]=unary_union(polys)
trials=[];original=list(objects);success=None;parent=json.load(open(R/'dist/hub-local-bulk/circuit.json'))
# Retain the untouched remote tails as obstacles before planning any new escape.
hr=next(t['route']for t in parent if t['type']=='pcb_trace'and t['pcb_trace_id']=='saved_phase_null_12_6');hi=next(i for i,v in enumerate(hr)if v['route_type']=='wire'and v.get('layer')=='inner1'and v['x']>10);emit(hr[hi:],'CTRL_HAPTIC_ENABLE','retained-haptic-tail')
br=next(t['route']for t in parent if t['type']=='pcb_trace'and t['pcb_trace_id']=='saved_phase_null_4_15');bt=[{'route_type':'wire','x':4.,'y':-15.855,'width':.1,'layer':'inner1'},*br[37:]];emit(bt,'CTRL_BTN_R_N','retained-button-tail');original=list(objects)
for order in os.environ.get('USB_NEAR_ORDERS','N,P').split(','):
 available=list(original);paths=[];fail=None
 def add(p):
  paths.append(p);start=len(objects);emit(p['route'],p['net'],'new-'+p['net']+str(len(paths)));available.extend(objects[start:])
 try:
  # QSPI SD3 first exits inward under the north pad row, freeing the USB fanout.
  qspi=None;fanout_failures=[]
  for buried in ['bottom','inner2']:
   for ax,ay in [(-.6,-15.4),(-1.,-15.4),(-.2,-15.4),(-.6,-15.6)]:
    temp=list(available)
    try:
     leg1=solve(temp,'CTRL_QSPI_SD3',ports[('U60',51)],(ax,ay,buried),['top',buried],1,width=.1,bounds=(-2,-16.5,1,-14.1),step=.025);at=len(objects);emit(leg1,'CTRL_QSPI_SD3','trial-qspi-inward');temp+=objects[at:]
     leg2=solve(temp,'CTRL_QSPI_SD3',(ax,ay,buried),(-5.,-9.6,buried),[buried],0,width=.1,bounds=(-9,-17,2,-7),step=.05);at=len(objects);emit(leg2,'CTRL_QSPI_SD3','trial-qspi-buried');temp+=objects[at:]
     leg3=solve(temp,'CTRL_QSPI_SD3',(-5.,-9.6,buried),ports[('R607',2)],[buried,'top'],1,width=.1,bounds=(-7,-12,-3,-7),step=.05)
     qspi=leg1+leg2[1:]+leg3[1:];break
    except RuntimeError as exc:fanout_failures.append(str(exc))
   if qspi:break
  if qspi is None:raise RuntimeError('No QSPI inward escape '+str(fanout_failures))
  add({'net':'CTRL_QSPI_SD3','replaces_trace':'saved_phase_null_26_1','route':qspi,'width_mm':.1,'inward_north_pad_row_escape':True})
  # Reuse a feasible under-body site freed by the low-speed button escape.
  cv=next(q for q in br if q['route_type']=='via');core_start=ports[('U60',50)];core_anchor=(cv['x'],cv['y'],'inner2')
  c1=solve(available,'CTRL_CORE_1V1',core_start,core_anchor,['top','inner2'],1,width=.25,bounds=(-1.5,-16.3,1,-14.1),step=.025);tmp=list(available);at=len(objects);emit(c1,'CTRL_CORE_1V1','trial-core-inward');tmp+=objects[at:]
  c2=solve(tmp,'CTRL_CORE_1V1',core_anchor,(3.4,-14.75,'inner2'),['inner2'],0,width=.25,bounds=(-2,-20,6,-12),step=.05)
  add({'net':'CTRL_CORE_1V1','replaces_trace':'saved_phase_null_73_2','width_mm':.25,'route':c1+c2[1:],'joins_existing_CORE_via_xy':[3.4,-14.75],'inward_escape':True})
  for pin,n,layer,wd in [(2,'GND','inner1',.2),(1,'CTRL_3V3','inner2',.25)]:
   q=ports[('C607',pin)];r=None
   options=[('inner1',.2,1),('top',.15,0)]if pin==2 else[('inner2',.25,1)]
   for layer,wd,mv in options:
    try:r=solve(available,n,q,(q[0],q[1],layer),['top']if layer=='top'else['top',layer],mv,width=wd,bounds=(q[0]-4,q[1]-4,q[0]+4,q[1]+4),step=.05,goal_is_plane=True,plane_geometry=plane[(n,layer)]);break
    except RuntimeError:pass
   if r is None:raise RuntimeError('No qualified-net geometric capacitor return '+n)
   p={'net':n,'connection':'.C607 > .pin'+str(pin),'connections':['.C607 > .pin'+str(pin)],'route':r,'width_mm':wd}
   if pin==1:p['replaces_trace']='placed_ctrl_3v3_0'
   add(p)
  jobs=[('CTRL_USB_P',('U60',47),('R601',1)),('CTRL_USB_N',('U60',46),('R600',1))]
  if order=='N':jobs.reverse()
  jobs += ([('CTRL_SWITCH_USB_N',('R600',2),('U113',7)),('CTRL_SWITCH_USB_P',('R601',2),('U113',8))]if order=='N'else[('CTRL_SWITCH_USB_P',('R601',2),('U113',8)),('CTRL_SWITCH_USB_N',('R600',2),('U113',7))])
  for n,src,dst in jobs:
   route=None
   options=[(0,.25),(0,.2),(0,.15),(2,.25),(2,.2),(2,.15),(2,.1)]if src[0]=='U60'else[(0,.25),(int(os.environ.get('USB_NEAR_MAIN_VIAS','4')),.25),(int(os.environ.get('USB_NEAR_MAIN_VIAS','4')),.2),(int(os.environ.get('USB_NEAR_MAIN_VIAS','4')),.15),(int(os.environ.get('USB_NEAR_MAIN_VIAS','4')),.1)]
   for mv,wd in options:
    try:route=solve(available,n,ports[src],ports[dst],['top','bottom'],mv,width=wd,bounds=(-3,-17,3,-10)if src[0]=='U60'else(-4,-20,15,-8),step=.05);break
    except RuntimeError:pass
   if route is None:raise RuntimeError('No USB-cluster member '+n)
   add({'net':n,'source':list(src),'destination':list(dst),'connection':'.'+src[0]+' > .pin'+str(src[1]),'connections':['.'+ref+' > .pin'+str(pin)for ref,pin in [src,dst]],'route':route,'width_mm':wd})
  for key,n,wd in [('saved_phase_null_4_15','CTRL_BTN_R_N',.1),('saved_phase_null_11_4','CTRL_ADC_RIGHT_X',.1),('saved_phase_null_12_6','CTRL_HAPTIC_ENABLE',.1)]:
   rr=next(t['route']for t in parent if t['type']=='pcb_trace'and t['pcb_trace_id']==key);u,v=rr[0],rr[-1];idx=None
   if n=='CTRL_BTN_R_N':idx=36;v=bt[0]
   if n=='CTRL_HAPTIC_ENABLE':idx,v=next((i,v)for i,v in enumerate(rr)if v['route_type']=='wire'and v.get('layer')=='inner1'and v['x']>10)
   route=solve(available,n,(u['x'],u['y'],u['layer']),(v['x'],v['y'],v['layer']),['top','inner1','inner2','bottom'],2,width=wd,bounds=(-5,-24,16,-6),step=.05)
   if n=='CTRL_BTN_R_N':route+=bt[1:]
   elif idx is not None:route+=rr[idx+1:]
   add({'net':n,'replaces_trace':key,'route':route,'width_mm':wd})
 except RuntimeError as exc:fail=str(exc)
 trials.append({'order':order,'paths':paths,'failure':fail});print(json.dumps({'order':order,'path_count':len(paths),'failure':fail}),flush=True)
 if len(paths)==11:success=paths;break
out={'status':'PLAN_REQUIRES_NATIVE_ALL_RAIL_CAD_PAIR_AND_RETURN_REVIEW'if success else'REJECTED_INCOMPLETE_NO_COPPER_APPLIED','input_sha256':hashlib.sha256((a.directory/'circuit.json').read_bytes()).hexdigest(),'baseline_sha256':json.load(open(R/'evidence/controller/usb-placement/placement.json'))['baseline_sha256'],'trials':trials,'paths':success or[],'hardware_accepted':False};(R/'evidence/controller/usb-placement/paths.json').write_text(json.dumps(out,indent=2)+'\n')
