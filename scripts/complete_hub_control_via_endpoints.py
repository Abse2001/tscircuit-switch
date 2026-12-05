"""Plan USB audio supply and crystal clusters."""
import sys,contextlib,io,json,hashlib,math
from pathlib import Path
with contextlib.redirect_stdout(io.StringIO()):import analyze_ground_islands as a
from shapely.geometry import Point,LineString
from local_copper_router import solve
from local_copper_router_via_endpoints import solve as solve_via_endpoints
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







sha=hashlib.sha256((a.directory/'circuit.json').read_bytes()).hexdigest();assert sha=='44cb4d75469c1c6207504dbee2d826167122c82fd40b0c46caa7b6a6c51d5e60'
# Remove only the identified wall trace from geometric obstacles. Native scope must
# prove its full replacement and preserve every other track/via exactly.
removed=['saved_phase_null_0_1','saved_phase_null_0_0'];assert [tn[t]for t in removed]==['HUB_STRAP_40','HUB_STRAP_45']
objects[:]=[o for o in objects if not any(o['id'].startswith(t+':')for t in removed)]
for t in j:
 if t['type']=='pcb_trace' and tn[t['pcb_trace_id']] in ['CTRL_USB_N','CTRL_USB_P','CTRL_SWITCH_USB_N','CTRL_SWITCH_USB_P','AUDIO_XTI','AUDIO_XTO']:
  for u,v in zip(t['route'],t['route'][1:]):
   if u['route_type']==v['route_type']=='wire' and u['layer']==v['layer'] and u['layer'] in ['top','bottom']:
    objects.append({'kind':'wire','id':'known-reference-reservation','g':LineString([(u['x'],u['y']),(v['x'],v['y'])]).buffer(max(u['width'],v['width'])/2+.15),'layers':{'inner1' if u['layer']=='top' else 'inner2'},'net':'GND_REFERENCE_RESERVATION'})
folder=R/'evidence/power/hub-control-escape';folder.mkdir(parents=True,exist_ok=True)
escape_raw=(folder/'catalog-narrow-escapes.json').read_bytes();seed=json.loads(escape_raw);assert seed['baseline_sha256']==sha and seed['winner'] and seed['removed_parent_tracks']==removed
escapes=seed['winner']['escapes'];assert len(escapes)==6
for x in escapes:emit(x['route'],x['net'],'reserved-local-'+str(x['pin']))
dest={36:('R206',1),37:('R216',1),38:('R215',1),39:('R205',1),40:('R123',1),45:('R124',1)}
endesc={};paths=[];failures=[]
def save():
 out={'status':'PLAN_REQUIRES_NATIVE_CHECKS'if len(paths)==10 else'INCOMPLETE_NO_COPPER_APPLIED','baseline_sha256':sha,'removed_parent_tracks':removed,'paths':paths,'unrouted_count':10-len(paths),'escape_catalog_sha256':hashlib.sha256(escape_raw).hexdigest(),'destination_escapes':endesc,'failures':failures,'hardware_accepted':False}
 (folder/'complete-layer-choice-paths.json').write_text(json.dumps(out,indent=2)+'\n');print('COMPLETE_PATHS',len(paths),'OF10',flush=True)
def add(net,src,dst,route):
 paths.append({'net':net,'connection':f'.{src[0]} > .pin{src[1]}','source':list(src),'destination':list(dst),'route':route,'width_mm':.1});emit(route,net,'complete-'+str(len(paths)));save()
for pin in [38,37,36,39,40,45]:
 x=next(x for x in escapes if x['pin']==pin);q=ports[dest[pin]]
 try:
  route=solve(objects,x['net'],q,(*q[:2],'bottom'),['top','bottom'],1,width=.1,bounds=(q[0]-4,q[1]-4,q[0]+4,q[1]+4),step=.05,goal_is_plane=True)
 except RuntimeError as exc:failures.append({'pin':pin,'destination_escape':True,'reason':str(exc)});break
 endesc[pin]=route;emit(route,x['net'],'destination-escape-'+str(pin))
def reverse(route):
 out=[]
 for u in route[::-1]:
  v=dict(u)
  if u['route_type']=='via':v['from_layer'],v['to_layer']=u['to_layer'],u['from_layer']
  out.append(v)
 return out
if len(endesc)==6:
 for pin in [38,37,36,39,40,45]:
  x=next(x for x in escapes if x['pin']==pin);net=x['net'];src=('U10',pin);dst=dest[pin];u=x['route'][-1];v=endesc[pin][-1];q=(u['x'],u['y'],'bottom');z=(v['x'],v['y'],'bottom');route=None
  for maxvias in [0,2]:
   q=(u['x'],u['y'],'bottom');z=(v['x'],v['y'],'bottom')
   try:
    route=solve_via_endpoints(objects,net,q,z,['top','inner1','inner2','bottom'],maxvias,width=.1,bounds=(min(q[0],z[0])-4,min(q[1],z[1])-4,max(q[0],z[0])+4,max(q[1],z[1])+4),step=.1,start_layers=['inner1','inner2','bottom'],goal_layers=['inner1','inner2','bottom']);break
   except RuntimeError as exc:failures.append({'net':net,'source':src,'destination':dst,'max_new_vias':maxvias,'reason':str(exc)});print(failures[-1],flush=True)
  if route is None:break
  def retarget(local,layer):
   return [{**w,**({'layer':layer}if w['route_type']=='wire'and w.get('layer')=='bottom' else {'to_layer':layer}if w['route_type']=='via'and w['to_layer']=='bottom'else{})}for w in local]
  add(net,src,dst,retarget(x['route'],route[0]['layer'])+route[1:]+reverse(retarget(endesc[pin],route[-1]['layer']))[1:])
if len(paths)==6:
 for pin,src in [(38,('U21',13)),(37,('U21',12)),(36,('U21',7)),(39,('U21',4))]:
  net=next(x['net']for x in escapes if x['pin']==pin);dst=dest[pin];q=ports[src];z=ports[dst];route=None
  for layers,vias in [(['top'],0),(['top','bottom'],2),(['top','inner1','inner2','bottom'],2)]:
   try:
    route=solve(objects,net,q,z,layers,vias,width=.1,bounds=(min(q[0],z[0])-4,min(q[1],z[1])-4,max(q[0],z[0])+4,max(q[1],z[1])+4),step=.05);break
   except RuntimeError as exc:failures.append({'net':net,'source':src,'destination':dst,'layers':layers,'reason':str(exc)});print(failures[-1],flush=True)
  if route is None:break
  add(net,src,dst,route)
save()
