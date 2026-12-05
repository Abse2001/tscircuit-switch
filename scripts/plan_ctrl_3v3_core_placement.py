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


from shapely.affinity import translate,rotate
from shapely.geometry import Polygon
base_plan=json.load(open(R/'evidence/controller/ctrl-3v3-local-paths.json'));placement=json.load(open(R/'evidence/controller/ctrl-3v3-placement-paths.json'));pcs={cs.get(x['source_component_id']):x for x in j if x['type']=='pcb_component'};allpads={n:[o for o in objects if o['kind']=='pad' and any(x.get('pcb_smtpad_id')==o['id'] and x['pcb_component_id']==pcs[n]['pcb_component_id'] for x in j if x['type']=='pcb_smtpad')] for n in ['C602','C608','C604','C606']}
courts={x['pcb_component_id']:Polygon([(v['x'],v['y']) for v in x['outline']]) for x in j if x['type']=='pcb_courtyard_outline' and x['layer']=='top'}
def transform(g,n,center,rotation):
 pc=pcs[n];g=rotate(g,rotation-pc['rotation'],origin=(pc['center']['x'],pc['center']['y']));return translate(g,center[0]-pc['center']['x'],center[1]-pc['center']['y'])
def moved(n,center,rotation):return [{**o,'g':transform(o['g'],n,center,rotation)} for o in allpads[n]]
for n,c in placement['component_changes'].items():
 ids={o['id'] for o in allpads[n]};objects=[o for o in objects if o['id']not in ids]+moved(n,c['center'],pcs[n]['rotation']);courts[pcs[n]['pcb_component_id']]=transform(courts[pcs[n]['pcb_component_id']],n,c['center'],pcs[n]['rotation'])
for i,p in enumerate(placement['paths']):emit(p['route'],net,'previous-extra-'+str(i))
removed={'saved_phase_null_73_0','saved_phase_null_73_4'};ids={o['id'] for n in ['C602','C608'] for o in allpads[n]};objects=[o for o in objects if o['id']not in ids and not any(o['id'].startswith(t+':') for t in removed)]
center602=(.6,-23.);c602=moved('C602',center602,0);objects+=c602;courts.pop(pcs['C608']['pcb_component_id']);courts[pcs['C602']['pcb_component_id']]=transform(courts[pcs['C602']['pcb_component_id']],'C602',center602,0)
for label,start,end in [('C609',(3.420064,-23.325063),(5.5,-23.325063)),('C607',(.8,-12.279884),(.8,-10.6))]:objects.append({'kind':'wire','id':label+'_GND_guard','g':LineString([start,end]).buffer(.15),'layers':{'top'},'net':'GND'})
reserve=[{'kind':'wire','id':'3v3_reserved','g':LineString([(.199898,-21.425063),(.179884,-23.)]).buffer(.125),'layers':{'top'},'net':net},{'kind':'via','id':'3v3_reserved_via','g':Point(.15,-22.5).buffer(.225),'layers':{'top','inner1','inner2','bottom'},'net':net}]
choices=sorted([(x,y,rot) for x in [i/5 for i in range(6,26)] for y in [-i/5 for i in range(111,136)] for rot in [0,90]],key=lambda q:(math.hypot(q[0]-.6,q[1]+23),q))
success=None;rejected_courtyard=0;rejected_copper=0;tested=0
for x,y,rot in choices:
 court=transform(Polygon([(v['x'],v['y']) for v in next(t for t in j if t['type']=='pcb_courtyard_outline' and t['pcb_component_id']==pcs['C608']['pcb_component_id'])['outline']]),'C608',(x,y),rot)
 if any(court.intersection(g).area>1e-9 for g in courts.values()):rejected_courtyard+=1;continue
 pads=moved('C608',(x,y),rot);current=objects+pads
 if any(p['net']!=o['net'] and p['layers']&o['layers'] and p['g'].distance(o['g'])<(.15 if o['kind']in['pad','via']else .12001) for p in pads for o in objects):rejected_copper+=1;continue
 tested+=1
 power=next(o for o in pads if o['net']=='CTRL_CORE_1V1')['g'].centroid;goal=(power.x,power.y,'top');q=ports[('U60',23)]
 try:
  first=solve(current+reserve,'CTRL_CORE_1V1',q,goal,['top'],0,width=.15,bounds=(-.1,-28.,6.,-21.2))
  temp=objects;objects=current+reserve;emit(first,'CTRL_CORE_1V1','new-core-local');second=solve(objects,'CTRL_CORE_1V1',goal,(5.8,-23.75,'inner1'),['top','inner1'],1,width=.25,bounds=(-.1,-28.,6.5,-21.2));emit(second,'CTRL_CORE_1V1','new-core-plane');objects=[o for o in objects if not o['id'].startswith('3v3_reserved')]
  cap=(.179884,-23.,'top');supply=solve(objects,net,ports[('U60',22)],cap,['top'],0,width=.25,bounds=(-.1,-23.4,.6,-21.2));emit(supply,net,'new-supply-local');escape=solve(objects,net,cap,(*cap[:2],'inner2'),['top','inner2'],1,width=.25,bounds=(-1.5,-24.5,1.5,-21.6),goal_is_plane=True)
  success={'component_changes':{'C602':{'old_center':[-1.3,-23],'center':list(center602),'rotation':0},'C608':{'old_center':[.6,-23],'center':[x,y],'rotation':rot}},'core_signal_changes':[{'trace_id':'saved_phase_null_73_0','route':first},{'trace_id':'saved_phase_null_73_4','route':second}],'paths':[{'connection':'.U60 > .pin22','source':['U60',22],'route':supply,'width_mm':.25},{'connection':'.C602 > .pin1','source':['C602',1],'route':escape,'width_mm':.25}]};print('FOUND',success['component_changes'],flush=True);break
 except RuntimeError as e:
  if 'temp'in locals():objects=temp;del temp
  print('Candidate failed',x,y,rot,str(e),flush=True)
print('Search',rejected_courtyard,rejected_copper,tested,flush=True)
report={'status':'JOINT_CORE_GEOMETRY_NATIVE_CHECKS_PENDING' if success else 'NO_ACCEPTABLE_GEOMETRY','baseline_sha256':hashlib.sha256((a.directory/'circuit.json').read_bytes()).hexdigest(),'net':net,'net_source_trace_ids':base_plan['net_source_trace_ids'],'trace_id_prefix':'final_ctrl_3v3','width_mm':.25,**(success or {}),'hardware_accepted':False};(R/'evidence/controller/ctrl-3v3-core-placement-paths.json').write_text(json.dumps(report,indent=2)+'\n')
