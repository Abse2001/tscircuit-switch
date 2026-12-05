"""Search two bypass capacitor poses against immutable native copper and courtyards."""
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




from shapely.geometry import box,Polygon
from shapely.affinity import rotate,translate
from shapely.strtree import STRtree
pc={x['pcb_component_id']:cs.get(x['source_component_id']) for x in j if x['type']=='pcb_component'}
moving={'C107','C108'};padref={x.get('pcb_smtpad_id',x.get('pcb_plated_hole_id')):pc.get(x.get('pcb_component_id')) for x in j if x['type'] in ['pcb_smtpad','pcb_plated_hole']}
obs=[o for o in objects if not(o['kind']=='pad'and padref.get(o['id'])in moving)];tree=STRtree([o['g']for o in obs]);courts=[]
for x in j:
 if pc.get(x.get('pcb_component_id'))in moving or x.get('layer')!='top':continue
 if x['type']=='pcb_courtyard_rect':courts.append(box(x['center']['x']-x['width']/2,x['center']['y']-x['height']/2,x['center']['x']+x['width']/2,x['center']['y']+x['height']/2))
 if x['type']=='pcb_courtyard_outline':courts.append(Polygon([(p['x'],p['y'])for p in x['outline']]))
ctree=STRtree(courts);result=[]
for name,net,pin,bounds in [('C107','HUB_1V8_CORE',25,(2.5,10.8,5.4,12.4)),('C108','HUB_1V8_PLL',62,(-8.,22.6,-5.2,24.2))]:
 original=next(x for x in j if x['type']=='pcb_component'and pc[x['pcb_component_id']]==name);oldxy=(original['center']['x'],original['center']['y']);pads=[x for x in j if x['type']=='pcb_smtpad'and pc.get(x['pcb_component_id'])==name];choices=[]
 for angle in [0,180]:
  for ix in range(round(bounds[0]*20),round(bounds[2]*20)+1):
   for iy in range(round(bounds[1]*20),round(bounds[3]*20)+1):
    x,y=ix*.05,iy*.05;cg=box(x-1.48,y-.73,x+1.48,y+.73)
    if any(cg.distance(courts[int(z)])<.049999 for z in ctree.query(cg.buffer(.05))):continue
    okay=True;power=None
    for pad in pads:
     ident=sp[a.pp[pad['pcb_port_id']]['source_port_id']];n=net if ident[1]==1 else'GND';g=translate(rotate(a.pad_shape(pad),angle,origin=oldxy),x-oldxy[0],y-oldxy[1])
     if ident[1]==1:power=(g.centroid.x,g.centroid.y)
     for z in tree.query(g.buffer(.16)):
      o=obs[int(z)]
      if 'top'not in o['layers']:continue
      need=.05 if o['kind']=='via'and o['net']==n else 0 if o['net']==n else .15 if o['kind']in['pad','via']else .12
      if g.distance(o['g'])<need-1e-8:okay=False;break
     if not okay:break
    if okay:choices.append((math.dist(power,ports[('U10',pin)][:2]),x,y,angle))
 assert choices,name
 choices.sort();best=choices[0];result.append({'name':name,'old_xy':list(oldxy),'old_rotation':original.get('rotation',0),'new_xy':[best[1],best[2]],'new_rotation':best[3],'power_pad_to_hub_pin_straight_distance_mm':best[0],'valid_sampled_candidates':len(choices),'selected_from_grid_mm':.05,'nearest_candidates':choices[:10]})
report={'status':'PLACEMENT_GEOMETRY_REQUIRES_NATIVE_AND_RETURN_CHECKS','baseline_sha256':hashlib.sha256((a.directory/'circuit.json').read_bytes()).hexdigest(),'moves':result,'minimum_sampled_courtyard_gap_mm':.05,'all_other_copper_and_placements_immutable':True,'hardware_accepted':False};(R/'evidence/power/hub-local-power/placement-plan.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(result,indent=2))
