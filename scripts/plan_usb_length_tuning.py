"""Unapplied bounded PCB length tuning; actual channel timing remains unqualified.

Only replaces one finite 0.25mm outer span on each shorter P leg. No barrel,
part, reference-plane or other-trace movement. Search rejects foreign copper,
outer drill clearance, and missing connected adjacent GND at 0.4mm margin.
"""
from pathlib import Path
import json,hashlib,math
from collections import Counter
from shapely.geometry import LineString,Polygon,Point
from shapely.ops import unary_union
from shapely.strtree import STRtree
from local_routing_context import Context
R=Path(__file__).resolve().parents[1];D=R/'dist/module-usb-fields-initial';raw=(D/'circuit.json').read_bytes();sha=hashlib.sha256(raw).hexdigest();assert sha=='6393981b03abde5536a3b7930b9b6f2b6a56fa5326d5603700104783acc31eaa';c=Context(D/'circuit.json',sha)
gr=json.loads((D/'ground-islands.json').read_text());assert gr['input_sha256']==sha;main=set(gr['groups'][0]['pour_ids']);gs={'inner1':[],'inner2':[]}
for p in c.j:
 if p['type']=='pcb_copper_pour'and p['layer']in gs and p['pcb_copper_pour_id']in main:
  b=p['brep_shape'];gs[p['layer']].append(Polygon([(v['x'],v['y'])for v in b['outer_ring']['vertices']], [[(v['x'],v['y'])for v in h['vertices']]for h in b.get('inner_rings',[])]))
grounds={l:unary_union(g)for l,g in gs.items()};traces={q['pcb_trace_id']:q for q in c.j if q['type']=='pcb_trace'}
length=lambda rr:sum(math.dist((a['x'],a['y']),(b['x'],b['y']))for a,b in zip(rr,rr[1:])if a['route_type']==b['route_type']=='wire'and a['layer']==b['layer'])
clean=lambda rr:[{k:v for k,v in q.items()if k not in ['start_pcb_port_id','end_pcb_port_id','copper_pour_id','is_inside_copper_pour']}for q in rr]
paths=[];failures=[];stats={}
for name,prefix in [('USB_HOST','module_usb_pair_'),('HUB_UPSTREAM','hub_upstream_pair_')]:
 nt=traces[prefix+name+'_N_0'];pt=traces[prefix+name+'_P_0'];r=clean(pt['route']);target=length(nt['route'])-length(r);assert target>0
 candidates=[];tested=0;rejections=Counter();own=unary_union([Point(v['x'],v['y']).buffer(.6)for v in r if v['route_type']=='via'])
 for i,(a,b)in enumerate(zip(r,r[1:])):
  if a['route_type']!=b['route_type']or a['route_type']!='wire'or a['layer']not in ['top','bottom']or b['layer']!=a['layer']or min(a['width'],b['width'])!=.25:continue
  layer=a['layer'];ground=grounds['inner1'if layer=='top'else'inner2'];obs=[o for o in c.objects if o['net']not in [name+'_P','GND_REFERENCE_RESERVATION']and layer in o['layers']];tree=STRtree([o['g']for o in obs]);A=(a['x'],a['y']);B=(b['x'],b['y']);d=math.dist(A,B);old_gap=LineString([A,B]).buffer(.275).difference(ground).difference(own).area
  if d<3:continue
  u=((B[0]-A[0])/d,(B[1]-A[1])/d)
  for chamfer in [.2,.25,.3,.35]:
   delta=target/2 if name=='USB_HOST'else target
   height=(delta+(8-4*math.sqrt(2))*chamfer)/2
   for run in [1.,1.2,1.6,2.,2.4,2.8]:
    if run<4*chamfer+.2:continue
    for sign in [-1,1]:
     n=(-u[1]*sign,u[0]*sign)
     for k in range(max(0,int((d-run-.8)/.1))+1):
      start=.4+.1*k;tested+=1
      local=[(0,0),(chamfer,chamfer),(chamfer,height-chamfer),(2*chamfer,height),(run-2*chamfer,height),(run-chamfer,height-chamfer),(run-chamfer,chamfer),(run,0)]
      xy=[(A[0]+(start+x)*u[0]+y*n[0],A[1]+(start+x)*u[1]+y*n[1])for x,y in local]
      if start+run>d-.4:continue
      line=LineString([A,*xy,B]);sweep=line.buffer(.125)
      if LineString(xy).buffer(.525).difference(ground).area>1e-8:rejections['bay_0p4_ground']+=1;continue
      if line.buffer(.275).difference(ground).difference(own).area>old_gap+1e-8:rejections['span_0p15_ground']+=1;continue
      close=[obs[int(z)]for z in tree.query(sweep.buffer(.14))]
      if any(sweep.distance(o['g'])<(.125 if o['kind']=='via'else .12)-1e-7 for o in close):rejections['foreign_copper_or_drill']+=1;continue
      # Keep the new tuning bay separate from all other spans of this same net.
      others=[LineString([(v['x'],v['y']),(w['x'],w['y'])]).buffer(max(v['width'],w['width'])/2)for z,(v,w)in enumerate(zip(r,r[1:]))if z!=i and v['route_type']==w['route_type']=='wire'and v['layer']==w['layer']==layer]
      # Bay interior must not collide or strongly self-couple with remote spans.
      bay=LineString(xy).buffer(.125)
      if any(bay.distance(o)<.25-1e-7 for o in others):rejections['same_net_remote_span']+=1;continue
      new=r[:i+1]+[{'route_type':'wire','x':x,'y':y,'width':.25,'layer':layer}for x,y in xy]+r[i+1:]
      assert abs(length(new)-length(r)-delta)<1e-7
      score=(height,run,start,chamfer,sign)
      candidates.append((score,{'net':name+'_P','replaces_track':pt['pcb_trace_id'],'layer':layer,'original_span_index':i,'original_span':[a,b],'route':new,'chamfer_mm':chamfer,'bay_height_mm':height,'bay_run_mm':run,'span_start_mm':start,'bay_xy':xy,'wire_length_before_mm':length(r),'wire_length_after_mm':length(new),'companion_N_wire_mm':length(nt['route']),'nominal_PCB_wire_mismatch_after_mm':length(nt['route'])-length(new),'added_length_mm':delta,'minimum_measured_reference_margin_mm':.4,'SI_accepted':False}))
  # Candidate bay inside main GND is the scope of the wider-margin check;
  # retained original path still has its historical diagnostic transition gaps.
 stats[name]={'tested':tested,'geometrically_viable':len(candidates),'rejections':dict(rejections)}
 if not candidates:failures.append(name);continue
 if name=='USB_HOST':
  pairs=[]
  for ia,(_,a)in enumerate(candidates):
   for _,b in candidates[ia+1:]:
    if a['original_span_index']==b['original_span_index'] and abs(a['span_start_mm']-b['span_start_mm'])<max(a['bay_run_mm'],b['bay_run_mm'])+.6:continue
    ga=LineString(a['bay_xy']);gb=LineString(b['bay_xy'])
    if a['layer']==b['layer']and ga.distance(gb)<.5:continue
    pairs.append((a['bay_height_mm']+b['bay_height_mm'],a,b))
  stats[name]['compatible_two_bay_combinations']=len(pairs)
  if not pairs:failures.append(name+'_two_bays');continue
  _,a,b=min(pairs,key=lambda x:x[0]);bays=[a,b];route=[]
  for i,q0 in enumerate(r):
   route.append(q0)
   for bay in sorted([x for x in bays if x['original_span_index']==i],key=lambda x:x['span_start_mm']):
    route += [{'route_type':'wire','x':x,'y':y,'width':.25,'layer':bay['layer']}for x,y in bay['bay_xy']]
  assert abs(length(route)-length(nt['route']))<1e-7
  q={'net':name+'_P','replaces_track':pt['pcb_trace_id'],'route':route,'bays':[{k:v for k,v in x.items()if k not in ['route','original_span']}for x in bays],'wire_length_before_mm':length(r),'wire_length_after_mm':length(route),'companion_N_wire_mm':length(nt['route']),'nominal_PCB_wire_mismatch_after_mm':length(nt['route'])-length(route),'added_length_mm':target,'SI_accepted':False}
 else:q=min(candidates,key=lambda x:x[0])[1]
 paths.append(q);c.objects=[o for o in c.objects if not o['id'].startswith(pt['pcb_trace_id']+':')];c.emit(q['route'],q['net'],'new-'+q['net'])
E=R/'evidence/controller/usb-length-tuning';E.mkdir(parents=True,exist_ok=True);out={'status':'UNAPPLIED_LENGTH_TUNING_REQUIRES_NATIVE_AND_FULL_GEOMETRY_REFERENCE_CHECKS','baseline_sha256':sha,'paths':paths,'search':stats,'failures':failures,'barrels_parts_pads_planes_CAD_logic_changed':False,'SI_and_hardware_accepted':False,'carrier_changed':False};(E/'routing-plan.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({'stats':stats,'failures':failures,'selected':[{k:v for k,v in p.items()if k not in ['route','original_span','bay_xy']}for p in paths]},indent=2))
