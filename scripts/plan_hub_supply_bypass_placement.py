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
pc={x['pcb_component_id']:cs.get(x['source_component_id'])for x in j if x['type']=='pcb_component'};moving={f'C{n}'for n in range(100,107)};padref={x.get('pcb_smtpad_id',x.get('pcb_plated_hole_id')):pc.get(x.get('pcb_component_id'))for x in j if x['type']in ['pcb_smtpad','pcb_plated_hole']};obs=[o for o in objects if not(o['kind']=='pad'and padref.get(o['id'])in moving)];tree=STRtree([o['g']for o in obs]);courts=[]
for x in j:
 if pc.get(x.get('pcb_component_id'))in moving or x.get('layer')!='top':continue
 if x['type']=='pcb_courtyard_rect':courts.append(rotate(box(x['center']['x']-x['width']/2,x['center']['y']-x['height']/2,x['center']['x']+x['width']/2,x['center']['y']+x['height']/2),x.get('ccw_rotation',0),origin=(x['center']['x'],x['center']['y'])))
 if x['type']=='pcb_courtyard_outline':courts.append(Polygon([(q['x'],q['y'])for q in x['outline']]))
# Conservative placement-only body/courtyard envelope; not a manufactured CAD model.
courts.append(box(-4.85,13.15,4.85,22.85));result=[]
for name,pin in [('C100',5),('C101',10),('C102',24),('C103',46),('C104',52),('C105',57),('C106',64)]:
 original=next(x for x in j if x['type']=='pcb_component'and pc.get(x['pcb_component_id'])==name);oldxy=(original['center']['x'],original['center']['y']);pads=[x for x in j if x['type']=='pcb_smtpad'and pc.get(x['pcb_component_id'])==name];target=ports[('U10',pin)];choices=[];ctree=STRtree(courts)
 for angle in [0,90,180,270]:
  shapes=[rotate(a.pad_shape(p),angle,origin=oldxy)for p in pads];cx,cy=oldxy;cw,ch=(1.86,.94)if angle%180==0 else(.94,1.86)
  for ix in range(round((target[0]-3)*20),round((target[0]+3)*20)+1):
   for iy in range(round((target[1]-3)*20),round((target[1]+3)*20)+1):
    x,y=ix*.05,iy*.05;cg=box(x-cw/2,y-ch/2,x+cw/2,y+ch/2)
    if any(cg.distance(courts[int(z)])<.049999 for z in ctree.query(cg.buffer(.05))):continue
    okay=True;power=None;placed=[]
    for pad,g0 in zip(pads,shapes):
     ident=sp[a.pp[pad['pcb_port_id']]['source_port_id']];n='HUB_3V3'if ident[1]==1 else'GND';g=translate(g0,x-cx,y-cy);placed.append((n,g))
     if ident[1]==1:power=(g.centroid.x,g.centroid.y)
     for z in tree.query(g.buffer(.16)):
      o=obs[int(z)]
      if 'top'not in o['layers']:continue
      need=.05 if o['kind']=='via'and o['net']==n else 0 if o['net']==n else .15 if o['kind']in ['pad','via']else .12
      if g.distance(o['g'])<need-1e-8:okay=False;break
     if not okay:break
    if okay:choices.append((math.dist(power,target[:2]),x,y,angle))
 assert choices,name;choices.sort();best=choices[0];x,y,angle=best[1:];cw,ch=(1.86,.94)if angle%180==0 else(.94,1.86);courts.append(box(x-cw/2,y-ch/2,x+cw/2,y+ch/2))
 for pad in pads:
  ident=sp[a.pp[pad['pcb_port_id']]['source_port_id']];n='HUB_3V3'if ident[1]==1 else'GND';g=translate(rotate(a.pad_shape(pad),angle,origin=oldxy),x-oldxy[0],y-oldxy[1]);obs.append({'kind':'pad','id':'moved-'+name+str(ident[1]),'g':g,'layers':{'top'},'net':n})
 tree=STRtree([o['g']for o in obs]);result.append({'name':name,'pin':pin,'old_xy':list(oldxy),'new_xy':[x,y],'old_rotation':original.get('rotation',0),'new_rotation':angle,'old_power_pad_pin_straight_mm':math.dist(ports[(name,1)][:2],target[:2]),'new_power_pad_pin_straight_mm':best[0],'valid_candidates':len(choices),'nearest_candidates':choices[:8]});print(result[-1],flush=True)
out={'status':'PLACEMENT_SEARCH_REQUIRES_NATIVE_ROUTE_AND_RETURN_CHECKS','baseline_sha256':hashlib.sha256((a.directory/'circuit.json').read_bytes()).hexdigest(),'moves':result,'minimum_courtyard_gap_mm':.05,'U10_conservative_placement_envelope_mm':[-4.85,13.15,4.85,22.85],'envelope_is_not_a_substitute_for_supplier_CAD':True,'original_tracks_vias_and_other_placements_immutable':True,'hardware_accepted':False};folder=R/'evidence/power/hub-bypass-placement';folder.mkdir(exist_ok=True);(folder/'placement-plan.json').write_text(json.dumps(out,indent=2)+'\n')
