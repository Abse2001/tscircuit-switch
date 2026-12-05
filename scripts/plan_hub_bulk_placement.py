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
pc={x['pcb_component_id']:cs.get(x['source_component_id'])for x in j if x['type']=='pcb_component'};obs=list(objects);tree=STRtree([o['g']for o in obs]);courts=[]
for x in j:
 if x.get('layer')!='top':continue
 if x['type']=='pcb_courtyard_rect':courts.append(rotate(box(x['center']['x']-x['width']/2,x['center']['y']-x['height']/2,x['center']['x']+x['width']/2,x['center']['y']+x['height']/2),x.get('ccw_rotation',0),origin=(x['center']['x'],x['center']['y'])))
 if x['type']=='pcb_courtyard_outline':courts.append(Polygon([(q['x'],q['y'])for q in x['outline']]))
courts.append(box(-4.85,13.15,4.85,22.85));template=next(x for x in j if x['type']=='pcb_component'and pc.get(x['pcb_component_id'])=='C610');oldxy=(template['center']['x'],template['center']['y']);pads=[x for x in j if x['type']=='pcb_smtpad'and pc.get(x['pcb_component_id'])=='C610'];out=[]
for name,target,bounds in [('C112',('U10',24),(-4,9.5,2,12.4)),('C113',('U10',5),(-11,17,-7.5,22))]:
 choices=[];ct=STRtree(courts)
 for angle in [0,90,180,270]:
  rotated=[rotate(a.pad_shape(p),angle-90,origin=oldxy)for p in pads];cw,ch=(2.8,1.5)if angle%180==0 else(1.5,2.8)
  for ix in range(round(bounds[0]*20),round(bounds[2]*20)+1):
   for iy in range(round(bounds[1]*20),round(bounds[3]*20)+1):
    x,y=ix*.05,iy*.05;cg=box(x-cw/2,y-ch/2,x+cw/2,y+ch/2)
    if any(cg.distance(courts[int(z)])<.049999 for z in ct.query(cg.buffer(.05))):continue
    power=None;okay=True
    for p,g0 in zip(pads,rotated):
     ident=sp[a.pp[p['pcb_port_id']]['source_port_id']];n='HUB_3V3'if ident[1]==1 else'GND';g=translate(g0,x-oldxy[0],y-oldxy[1])
     if ident[1]==1:power=(g.centroid.x,g.centroid.y)
     for z in tree.query(g.buffer(.16)):
      ob=obs[int(z)]
      if 'top'not in ob['layers']:continue
      need=.05 if ob['kind']=='via'and ob['net']==n else 0 if ob['net']==n else .15 if ob['kind']in ['pad','via']else .12
      if g.distance(ob['g'])<need-1e-8:okay=False;break
     if not okay:break
    if okay:choices.append((math.dist(power,ports[target][:2]),x,y,angle))
 assert choices,name;choices.sort();best=choices[0];x,y,angle=best[1:];cw,ch=(2.8,1.5)if angle%180==0 else(1.5,2.8);courts.append(box(x-cw/2,y-ch/2,x+cw/2,y+ch/2))
 for p in pads:
  ident=sp[a.pp[p['pcb_port_id']]['source_port_id']];n='HUB_3V3'if ident[1]==1 else'GND';g=translate(rotate(a.pad_shape(p),angle-90,origin=oldxy),x-oldxy[0],y-oldxy[1]);obs.append({'kind':'pad','id':'new-'+name+str(ident[1]),'g':g,'layers':{'top'},'net':n})
 tree=STRtree([o['g']for o in obs]);out.append({'name':name,'xy':[x,y],'rotation':angle,'target':list(target),'straight_power_pad_to_target_mm':best[0],'valid_sampled_candidates':len(choices),'closest_candidates':choices[:8]});print(out[-1],flush=True)
folder=R/'evidence/power/hub-local-bulk';folder.mkdir(exist_ok=True);(folder/'placement-plan.json').write_text(json.dumps({'status':'PLANNED_NEW_1UF_POSES_REQUIRE_NATIVE_ROUTE_AND_CAD_CHECKS','baseline_sha256':hashlib.sha256((a.directory/'circuit.json').read_bytes()).hexdigest(),'parts':out,'source_part':'C15849 CL10A105KB8NNNC 1uF50V X5R0603','assembly_courtyard_mm':[2.8,1.5],'hardware_accepted':False},indent=2)+'\n')
