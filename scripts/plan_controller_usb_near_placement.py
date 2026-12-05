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






from shapely.affinity import rotate,translate
from shapely.geometry import box,Polygon
from shapely.strtree import STRtree
removed={'saved_phase_null_11_4','saved_phase_null_12_6','saved_phase_null_73_2','placed_ctrl_3v3_0'};moving={'C607','R600','R601'};pcs={x['pcb_component_id']:x for x in j if x['type']=='pcb_component'};pc={k:cs.get(v['source_component_id'])for k,v in pcs.items()};pads=[x for x in j if x['type']=='pcb_smtpad'and pc.get(x['pcb_component_id'])in moving];pid={x['pcb_smtpad_id']for x in pads};base=[o for o in objects if o['id']not in pid and not any(o['id'].startswith(k+':')for k in removed)];tree=STRtree([o['g']for o in base]);courts=[];original_courts={}
for x in j:
 if x.get('layer')!='top':continue
 if x['type']=='pcb_courtyard_rect':g=rotate(box(x['center']['x']-x['width']/2,x['center']['y']-x['height']/2,x['center']['x']+x['width']/2,x['center']['y']+x['height']/2),x.get('ccw_rotation',0),origin=(x['center']['x'],x['center']['y']))
 elif x['type']=='pcb_courtyard_outline':g=Polygon([(q['x'],q['y'])for q in x['outline']])
 else:continue
 name=pc.get(x.get('pcb_component_id'))
 if name in moving:original_courts[name]=g
 else:courts.append(g)
ct=STRtree(courts);poses={}
for name,pin in [('R600',46),('R601',47),('C607',48)]:
 pp=[p for p in pads if pc[p['pcb_component_id']]==name];comp=pcs[pp[0]['pcb_component_id']];ox,oy=comp['center']['x'],comp['center']['y'];oldrot=comp['rotation'];choices=[]
 for rot in ([90]if name!='C607'else[0,90,180,270]):
  for ix in range(-30,21):
   for iy in range(-132,-99):
    x,y=ix*.1,iy*.1;court=translate(rotate(original_courts[name],rot-oldrot,origin=(ox,oy)),x-ox,y-oy)
    if any(court.distance(courts[int(k)])<.05 for k in ct.query(court.buffer(.05))):continue
    okay=True;newpads=[];power=None
    for p in pp:
     label=sp[a.pp[p['pcb_port_id']]['source_port_id']];net=next(iter(a.pn[a.pp[p['pcb_port_id']]['source_port_id']]));g=translate(rotate(a.pad_shape(p),rot-oldrot,origin=(ox,oy)),x-ox,y-oy)
     for z in tree.query(g.buffer(.4)):
      o=base[int(z)];
      if 'top'not in o['layers']:continue
      gap=.15 if o['kind']=='pad'else .15001 if o['kind']=='via'else .12001
      if o['net']!=net and g.distance(o['g'])<gap:okay=False;break
     if not okay:break
     if label[1]==1:power=tuple(g.centroid.coords[0])
     newpads.append({'net':net,'g':g})
    if okay:choices.append({'name':name,'xy':[x,y],'rotation':rot,'score':math.dist(power,ports[('U60',pin)][:2]),'court':court,'pads':newpads})
 choices.sort(key=lambda p:p['score']);poses[name]=choices;print('valid',name,len(choices),'closest',[{k:q[k]for k in ['xy','rotation','score']}for q in choices[:3]],flush=True)
found=[]
for n in poses['R600']:
 for p in poses['R601']:
  if p['xy'][0]>=n['xy'][0]or abs(p['xy'][1]-n['xy'][1])>.21 or p['court'].distance(n['court'])<.05:continue
  for c in poses['C607']:
   if c['court'].distance(n['court'])<.05 or c['court'].distance(p['court'])<.05:continue
   parts=[{k:q[k]for k in ['name','xy','rotation','score']}for q in [n,p,c]];found.append({'score':sum(q['score']for q in[n,p,c]),'parts':parts});break
found.sort(key=lambda q:q['score']);out={'status':'PLANNED_REQUIRE_NATIVE_ROUTE_CAD_AND_RETURN_CHECKS'if found else'REJECTED_BOUNDED_PLACEMENT_SEARCH','baseline_sha256':hashlib.sha256((a.directory/'circuit.json').read_bytes()).hexdigest(),'part_pose_candidates':{n:[{k:q[k]for k in ['name','xy','rotation','score']}for q in ps]for n,ps in poses.items()},'candidate_count':len(found),'closest_candidates':found[:12],'replaced_trace_candidates':sorted(removed),'hardware_accepted':False};(R/'evidence/controller/usb-placement/placement-search.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out),flush=True)
