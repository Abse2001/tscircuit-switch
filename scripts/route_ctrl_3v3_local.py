"""Add only the RP2040 core rail; never enable or change charger/power logic."""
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

# Unique physical ports, not the 124 duplicate logical source-trace records.
from shapely.strtree import STRtree
plan=json.loads((R/'evidence/controller/ctrl-3v3-endpoints.json').read_text())
paths=[]; failures=[]
def clear_wire(start,end):
 g=LineString([start,end]);return all(g.distance(o['g'])>=(.251 if o['kind']=='via' else .24501) for z in tree.query(g.buffer(.27)) for o in [objects[int(z)]] if o['net']!=net and 'top' in o['layers'])
def clear_via(q):
 g=Point(*q)
 for z in tree.query(g.buffer(.62)):
  o=objects[int(z)]
  if o['kind']=='pad':need=.22501 if o['net']==net else .37501
  elif o['kind']=='via':need=.376
  elif o['net']==net:continue
  else:need=.35001 if {'inner1','inner2'}&o['layers'] else .34501
  if g.distance(o['g'])<need:return False
 return True
def save(src,dst,route):
 global tree
 entry={'connection':f'.{src[0]} > .pin{src[1]}','source':list(src),'target':dst,'route':route,'width_mm':route[0]['width']};paths.append(entry);emit(route,net,'3v3-new-'+str(len(paths)));tree=STRtree([o['g'] for o in objects])
def w(q):return {'route_type':'wire','x':q[0],'y':q[1],'width':.25,'layer':'top'}
# Reserve the accepted core-routing ground-return corridor.
objects.append({'kind':'wire','id':'C609_GND_return_guard','g':LineString([(3.420064,-23.325063),(5.5,-23.325063)]).buffer(.15),'layers':{'top'},'net':'GND'})
for label,start,end in [('C607',(.8,-12.279884),(.8,-10.6)),('U69',(33.9,12.),(35.5,12.))]:
 objects.append({'kind':'wire','id':label+'_GND_return_guard','g':LineString([start,end]).buffer(.15),'layers':{'top'},'net':'GND'})
tree=STRtree([o['g'] for o in objects])
# Keep each bypass connection local before plane escapes are added.
pairs=[(('U62',5),('C616',1)),(('U60',1),('C600',1)),(('U60',10),('C601',1)),(('U60',22),('C602',1)),(('U60',33),('C603',1)),(('U60',42),('C604',1)),(('U60',43),('C606',1)),(('U60',44),('C610',1)),(('U60',48),('C607',1)),(('U60',49),('C607',1)),(('U61',8),('C612',1)),(('U112',5),('C1103',1)),(('U113',10),('C1104',1)),(('U63',5),('C624',1)),(('U63',8),('C625',1)),(('U67',1),('C636',1)),(('U68',1),('C640',1)),(('U69',1),('C644',1))]
local=set()
for src,dst in pairs:
 a,b=ports[src],ports[dst]
 if clear_wire(a[:2],b[:2]):save(src,list(dst),[w(a),w(b)]);local.add(src)
 else:
  bounds=(min(a[0],b[0])-1,min(a[1],b[1])-1,max(a[0],b[0])+1,max(a[1],b[1])+1)
  try:
   route=solve(objects,net,a,b,['top'],0,width=.25,bounds=bounds)
   save(src,list(dst),route);local.add(src)
  except RuntimeError as e:print('Local bypass pending',src,str(e),flush=True)
# Each remaining pad gets a short escape to a through via or a previously escaped pad.
escaped=set();remaining=[(p['component'],p['pin']) for p in plan['ports'] if (p['component'],p['pin']) not in local]
for src in remaining:
 q=ports[src][:2]; choices=[]
 for old in sorted(escaped):
  t=ports[old][:2];d=math.dist(q,t)
  if d<3.01 and clear_wire(q,t):choices.append((d,t,'pad',old))
 for radius in [.65,.8,1.,1.2,1.5,1.8,2.2,2.7,3.2]:
  for angle in range(0,360,15):
   t=(round(q[0]+radius*math.cos(math.radians(angle)),5),round(q[1]+radius*math.sin(math.radians(angle)),5))
   if not(-111.9<t[0]<111.9 and -39.5<t[1]<42.5):continue
   if clear_wire(q,t) and clear_via(t):choices.append((radius+.2,t,'via',None))
  if choices:break
 if not choices:
  candidates=[]
  for radius in [.8,1.2,1.6,2.,2.5,3.]:
   for angle in range(0,360,30):
    t=(round(q[0]+radius*math.cos(math.radians(angle)),5),round(q[1]+radius*math.sin(math.radians(angle)),5))
    if clear_via(t):candidates.append((radius,t))
  for _,t in sorted(candidates)[:12]:
   bounds=(min(q[0],t[0])-1.,min(q[1],t[1])-1.,max(q[0],t[0])+1.,max(q[1],t[1])+1.)
   try:
    route=solve(objects,net,(*q,'top'),(*t,'top'),['top'],0,width=.25,bounds=bounds)
    length=sum(math.dist((u['x'],u['y']),(v['x'],v['y'])) for u,v in zip(route,route[1:]))
    if length>6:continue
    route += [{'route_type':'via','x':t[0],'y':t[1],'from_layer':'top','to_layer':'inner2','via_diameter':.45,'via_hole_diameter':.3},{'route_type':'wire','x':t[0],'y':t[1],'width':.25,'layer':'inner2'}]
    save(src,{'kind':'via','xy':list(t),'port':None},route);escaped.add(src);break
   except RuntimeError:pass
  if src not in escaped:
   for neck_width in [.2,.15]:
    for _,t in sorted(candidates)[:16]:
     bounds=(min(q[0],t[0])-1.,min(q[1],t[1])-1.,max(q[0],t[0])+1.,max(q[1],t[1])+1.)
     try:
      route=solve(objects,net,(*q,'top'),(*t,'top'),['top'],0,width=neck_width,bounds=bounds)
      length=sum(math.dist((u['x'],u['y']),(v['x'],v['y'])) for u,v in zip(route,route[1:]))
      if length>4:continue
      route += [{'route_type':'via','x':t[0],'y':t[1],'from_layer':'top','to_layer':'inner2','via_diameter':.45,'via_hole_diameter':.3},{'route_type':'wire','x':t[0],'y':t[1],'width':neck_width,'layer':'inner2'}]
      save(src,{'kind':'via','xy':list(t),'port':None},route);escaped.add(src);break
     except RuntimeError:pass
    if src in escaped:break
  if src in escaped:continue
 if not choices:failures.append(list(src));print('Escape pending',src,flush=True);continue
 _,t,kind,target=min(choices,key=lambda x:x[0]);route=[w(q),w(t)]
 if kind=='via':route += [{'route_type':'via','x':t[0],'y':t[1],'from_layer':'top','to_layer':'inner2','via_diameter':.45,'via_hole_diameter':.3},{'route_type':'wire','x':t[0],'y':t[1],'width':.25,'layer':'inner2'}]
 save(src,{'kind':kind,'xy':list(t),'port':list(target) if target else None},route);escaped.add(src)
report={'status':'GEOMETRY_ONLY_NATIVE_CHECKS_PENDING','baseline_sha256':plan['baseline_sha256'],'net':net,'net_source_trace_ids':sorted(t['source_trace_id'] for t in j if t['type']=='source_trace' and any(ns.get(n)==net for n in t.get('connected_source_net_ids',[]))),'width_mm':.25,'local_bypass_links':len(local),'escaped_ports':len(escaped),'pending_escape_ports':failures,'paths':paths,'hardware_accepted':False,'plane_outline':plan['plane_outline'],'notes':['Source graph and every existing conductor retained','Thermal/load/antenna qualification incomplete','Local bypass pairs not yet escaped remain disconnected']}
(R/'evidence/controller/ctrl-3v3-local-paths.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({k:v for k,v in report.items() if k not in ['paths','plane_outline']}),flush=True)
