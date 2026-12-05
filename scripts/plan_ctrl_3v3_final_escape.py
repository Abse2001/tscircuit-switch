"""Complete the final supply escapes with bounded core/capture changes and fixed MCU/clock geometry."""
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
from shapely.affinity import scale
scn={x['source_component_id']:x['name'] for x in j if x['type']=='source_component'};cap=next(x for x in j if x['type']=='pcb_component' and scn.get(x['source_component_id'])=='C602')
for p in j:
 if p['type']=='pcb_port' and p['pcb_component_id']==cap['pcb_component_id']:p['x']=2*cap['center']['x']-p['x'];p['layers']=['bottom']
tn={x['pcb_trace_id']:trace_net(x) for x in j if x['type']=='pcb_trace'}
for x in j:
 if x['type'] in ['pcb_smtpad','pcb_plated_hole']:
  sp=a.pp.get(x.get('pcb_port_id'),{}).get('source_port_id');nets=a.pn.get(sp,set());g=a.pad_shape(x);layers=set(x.get('layers',[x.get('layer')]))
  if x['pcb_component_id']==cap['pcb_component_id']:g=scale(g,xfact=-1,yfact=1,origin=(cap['center']['x'],cap['center']['y']));layers={'bottom'}
  objects.append({'kind':'pad','id':x.get('pcb_smtpad_id',x.get('pcb_plated_hole_id')),'g':g,'layers':layers,'net':next(iter(nets)) if len(nets)==1 else None})
 elif x['type']=='pcb_trace':emit(x['route'],tn[x['pcb_trace_id']],x['pcb_trace_id'])
 elif x['type']=='pcb_via' and x.get('pcb_trace_id') not in tn:objects.append({'kind':'via','id':x['pcb_via_id'],'g':Point(x['x'],x['y']).buffer(x['outer_diameter']/2),'layers':set(x['layers']),'net':ns.get(x.get('source_net_id'))})
cs={x['source_component_id']:x['name'] for x in j if x['type']=='source_component'};sp={x['source_port_id']:(cs.get(x['source_component_id']),x.get('pin_number')) for x in j if x['type']=='source_port'};ports={sp[x['source_port_id']]:(x['x'],x['y'],x['layers'][0]) for x in j if x['type']=='pcb_port'}



coreids={'saved_phase_null_73_0','saved_phase_null_73_4'};captureid='saved_phase_null_3_12';objects=[o for o in objects if not any(o['id'].startswith(t+':') for t in coreids) and o['id'] not in [captureid+':'+str(i) for i in range(8,12)]]
q=ports[('U60',22)];v=(.18,-22.12);line=LineString([q[:2],v]);fail=[]
for o in objects:
 if o['net']==net:continue
 d=Point(*v).distance(o['g']);need=.37501 if o['kind']=='pad' else .376 if o['kind']=='via' else .35001 if {'inner1','inner2'}&o['layers'] else .34501
 if d<need:fail.append((o['id'],'via',d,need))
 if 'top'in o['layers'] and line.distance(o['g'])<.19501:fail.append((o['id'],'wire',line.distance(o['g']),.19501))
assert not fail,fail
supply=[{'route_type':'wire','x':q[0],'y':q[1],'width':.15,'layer':'top'},{'route_type':'wire','x':v[0],'y':v[1],'width':.15,'layer':'top'},{'route_type':'via','x':v[0],'y':v[1],'via_diameter':.45,'via_hole_diameter':.3,'from_layer':'top','to_layer':'inner2'},{'route_type':'wire','x':v[0],'y':v[1],'width':.15,'layer':'inner2'}];emit(supply,net,'new-vdd22')
core=solve(objects,'CTRL_CORE_1V1',ports[('U60',23)],ports[('C608',1)],['top'],0,width=.15,bounds=(-.3,-23.5,1.5,-21.2));emit(core,'CTRL_CORE_1V1','new-core-local')
objects.append({'kind':'wire','id':'C609_GND_guard','g':LineString([(3.420064,-23.325063),(5.5,-23.325063)]).buffer(.15),'layers':{'top'},'net':'GND'})
neck=solve(objects,'CTRL_CORE_1V1',ports[('C608',1)],(*ports[('C608',1)][:2],'inner1'),['top','inner1'],1,width=.15,bounds=(-2.5,-25.5,3.2,-21.2),goal_is_plane=True);emit(neck,'CTRL_CORE_1V1','new-core-neck');end=neck[-1];trunk=solve(objects,'CTRL_CORE_1V1',(end['x'],end['y'],'inner1'),(5.8,-23.75,'inner1'),['inner1'],0,width=.25,bounds=(-2.5,-25.5,6.5,-20.5));emit(trunk,'CTRL_CORE_1V1','new-core-trunk');core_branch=[{**q,'width':.25} if q['route_type']=='wire' and q['layer']=='inner1' else q for q in neck]+trunk
capture=next(t for t in j if t.get('pcb_trace_id')==captureid and t['type']=='pcb_trace');r=capture['route'];local=solve(objects,'CTRL_BTN_CAPTURE_N',(r[8]['x'],r[8]['y'],'bottom'),(r[12]['x'],r[12]['y'],'inner2'),['bottom','inner2'],1,width=.1,bounds=(-8.,-26.,4.,-18.));caproute=r[:6]+[{**r[6],'to_layer':'bottom'}]+local+r[12:];emit(local,'CTRL_BTN_CAPTURE_N','new-capture-local')
cap_supply=solve(objects,net,ports[('C602',1)],(*v,'bottom'),['bottom'],0,width=.25,bounds=(-2.5,-24.,1.,-21.2))
report={'status':'GEOMETRY_NATIVE_CHECKS_PENDING','baseline_sha256':hashlib.sha256((a.directory/'circuit.json').read_bytes()).hexdigest(),'net':net,'net_source_trace_ids':sorted(t['source_trace_id'] for t in j if t['type']=='source_trace' and any(ns.get(n)==net for n in t.get('connected_source_net_ids',[]))),'trace_id_prefix':'completed_ctrl_3v3','width_mm':.15,'mcu_delta':[0,0],'capacitor_layer':'bottom','paths':[{'connection':'.U60 > .pin22','source':['U60',22],'route':supply,'width_mm':.15},{'connection':'.C602 > .pin1','source':['C602',1],'route':cap_supply,'width_mm':.25}],'signal_changes':[{'trace_id':'saved_phase_null_73_0','route':core},{'trace_id':'saved_phase_null_73_4','route':core_branch},{'trace_id':captureid,'route':caproute}],'hardware_accepted':False};(R/'evidence/controller/ctrl-3v3-final-escape.json').write_text(json.dumps(report,indent=2)+'\n');print('FOUND unchanged-MCU candidate',flush=True)
