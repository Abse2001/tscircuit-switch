"""Plan USB audio supply and crystal clusters."""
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







sha=hashlib.sha256((a.directory/'circuit.json').read_bytes()).hexdigest();assert sha=='44cb4d75469c1c6207504dbee2d826167122c82fd40b0c46caa7b6a6c51d5e60'
# Remove only the identified wall trace from geometric obstacles. Native scope must
# prove its full replacement and preserve every other track/via exactly.
removed=['saved_phase_null_0_1','saved_phase_null_0_0','saved_phase_null_0_16'];assert [tn[t]for t in removed]==['HUB_STRAP_40','HUB_STRAP_45','HUB_RBIAS']
objects[:]=[o for o in objects if not any(o['id'].startswith(t+':')for t in removed)]
for t in j:
 if t['type']=='pcb_trace' and tn[t['pcb_trace_id']] in ['CTRL_USB_N','CTRL_USB_P','CTRL_SWITCH_USB_N','CTRL_SWITCH_USB_P','AUDIO_XTI','AUDIO_XTO']:
  for u,v in zip(t['route'],t['route'][1:]):
   if u['route_type']==v['route_type']=='wire' and u['layer']==v['layer'] and u['layer'] in ['top','bottom']:
    objects.append({'kind':'wire','id':'known-reference-reservation','g':LineString([(u['x'],u['y']),(v['x'],v['y'])]).buffer(max(u['width'],v['width'])/2+.15),'layers':{'inner1' if u['layer']=='top' else 'inner2'},'net':'GND_REFERENCE_RESERVATION'})
folder=R/'evidence/power/hub-control-escape';folder.mkdir(parents=True,exist_ok=True)
original=list(objects)
netmap={36:('USB_PORT7_POWER_EN',.15),37:('USB_PORT7_OVERCURRENT_N',.15),38:('USB_PORT6_OVERCURRENT_N',.15),39:('USB_PORT6_POWER_EN',.15),40:('HUB_STRAP_40',.1),45:('HUB_STRAP_45',.1)}
catalog={};failures=[]
for pin,(net,width) in netmap.items():
 candidates=[];objects[:]=original;q=ports[('U10',pin)]
 for k in range(14):
  try:
   route=solve(objects,net,q,(*q[:2],'bottom'),['top','bottom'],1,width=width,bounds=(q[0]-6,q[1]-6,q[0]+6,q[1]+6),step=.05,goal_is_plane=True)
  except RuntimeError as exc:failures.append({'pin':pin,'candidate':k,'reason':str(exc)});break
  vias=[v for v in route if v['route_type']=='via'];assert len(vias)==1
  v=vias[0];candidates.append({'pin':pin,'net':net,'width_mm':width,'route':route})
  # Exclude a previously tested via centre while retaining its route only in the catalog.
  objects.append({'kind':'via','id':'candidate-exclusion-'+str(k),'g':Point(v['x'],v['y']).buffer(.01),'layers':{'top','inner1','inner2','bottom'},'net':'CANDIDATE_EXCLUSION'})
 catalog[pin]=candidates;print('CATALOG',pin,len(candidates),flush=True)
def geometry(p):
 wires=[];vias=[]
 for u,v in zip(p['route'],p['route'][1:]):
  if u['route_type']==v['route_type']=='wire'and u['layer']==v['layer']and(u['x'],u['y'])!=(v['x'],v['y']):wires.append((u['layer'],LineString([(u['x'],u['y']),(v['x'],v['y'])]).buffer(max(u['width'],v['width'])/2)))
 for v in p['route']:
  if v['route_type']=='via':vias.append(Point(v['x'],v['y']))
 return wires,vias
geoms={id(p):geometry(p)for c in catalog.values()for p in c}
def compatible(a,b):
 aw,av=geoms[id(a)];bw,bv=geoms[id(b)]
 if any(l==k and x.distance(y)<.12001 for l,x in aw for k,y in bw):return False
 if any(x.distance(y)<.601 for x in av for y in bv):return False
 for wires,vias in [(aw,bv),(bw,av)]:
  if any(v.distance(w)<(.35001 if l in ['inner1','inner2']else .34501)for l,w in wires for v in vias):return False
 return True
order=sorted(catalog,key=lambda pin:len(catalog[pin]));winner=None;nodes=0
cache={}
def backtrack(chosen):
 global winner,nodes
 nodes+=1
 if len(chosen)==len(order):winner=chosen;return True
 for p in catalog[order[len(chosen)]]:
  good=True
  for q in chosen:
   key=(id(p),id(q))
   if key not in cache:cache[key]=compatible(p,q)
   if not cache[key]:good=False;break
  if good and backtrack(chosen+[p]):return True
 return False
backtrack([])
out={'baseline_sha256':sha,'removed_parent_tracks':removed,'winner':{'escapes':winner}if winner else None,'catalog':catalog,'catalog_failures':failures,'search_nodes':nodes,'pairwise_clearance_mm':.12001,'via_center_spacing_mm':.601,'status':'LOCAL_ONLY_REQUIRES_FULL_ROUTES_AND_NATIVE_CHECKS'if winner else'INCOMPLETE_NO_COPPER_APPLIED','hardware_accepted':False}
(folder/'catalog-three-track-escapes.json').write_text(json.dumps(out,indent=2)+'\n');print(out['status'],'BACKTRACK_NODES',nodes,flush=True)
