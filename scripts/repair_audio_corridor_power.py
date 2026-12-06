"""Feedback-driven restoration of two CTRL supply islands; retain all old copper."""
from pathlib import Path
import json,gzip,hashlib,sys
from shapely.geometry import Polygon,LineString
from shapely.ops import unary_union
from local_routing_context import Context
from local_copper_router import solve
R=Path(__file__).resolve().parents[1];D=R/'evidence/controller/audio-ground-corridors';S=R/(sys.argv[1]if len(sys.argv)>1 else'dist/audio-ground-corridors-six');raw=(S/'circuit.json').read_bytes();sha=hashlib.sha256(raw).hexdigest();c=Context(S/'circuit.json',sha);report=json.loads((S/'ctrl-3v3-islands.json').read_text());assert report['input_sha256']==sha
(D/('power-repair-feedback-'+sha[:12]+'.circuit.json.gz')).write_bytes(gzip.compress(raw));(D/'power-repair-feedback-CTRL.json').write_text(json.dumps(report,indent=2)+'\n')
ids=set(report['groups'][0]['pour_ids']);ps=[]
for p in c.j:
 if p['type']=='pcb_copper_pour'and p['layer']=='inner2'and p['pcb_copper_pour_id']in ids:
  b=p['brep_shape'];ps.append(Polygon([(v['x'],v['y'])for v in b['outer_ring']['vertices']], [[(v['x'],v['y'])for v in h['vertices']]for h in b.get('inner_rings',[])]))
plane=unary_union(ps)
for t in c.j:
 if t['type']!='pcb_trace'or not t['pcb_trace_id'].startswith('upstream_pair_'):continue
 for a,b in zip(t['route'],t['route'][1:]):
  if a['route_type']==b['route_type']=='wire'and a['layer']==b['layer']and(a['x'],a['y'])!=(b['x'],b['y']):c.objects.append({'kind':'wire','id':'new-pair-reference-reservation','g':LineString([(a['x'],a['y']),(b['x'],b['y'])]).buffer(max(a['width'],b['width'])/2+.23),'layers':{'inner1'if a['layer']=='top'else'inner2'},'net':'GND_REFERENCE_RESERVATION'})
p=json.loads((D/'plan.json').read_text());assert len(p['power_paths'])==1;trials=[];new=[]
labels={p['label']for g in report['groups'][1:]for p in g['ports']};tasks=[]
if'C603.pin1'in labels:tasks.append('local_ctrl_3v3_13')
if labels&{'C604.pin1','C606.pin1','C610.pin1','C1104.pin1','U113.pin10'}:tasks.append('placed_ctrl_3v3_1'if'U113.pin10'in labels else'C610-pad')
for key in tasks:
 if key=='C610-pad':
  xy=c.ports['C610',1];t=next(t for t in c.j if t['type']=='pcb_trace'and c.trace_nets[t['pcb_trace_id']]=='CTRL_3V3'and abs(t['route'][0]['x']-xy[0])<1e-7 and abs(t['route'][0]['y']-xy[1])<1e-7);v={'x':xy[0],'y':xy[1]}
 else:t=next(t for t in c.j if t['type']=='pcb_trace'and t['pcb_trace_id']==key);v=next(v for v in t['route']if v['route_type']=='via')
 winner=None
 for source_layer,layers,maxvia in ([('top',['top','inner2'],1),('top',['top','bottom','inner2'],3)]if key=='C610-pad'else[('inner2',['inner2'],0),('top',['top','inner2'],1),('bottom',['bottom','inner2'],1),('bottom',['bottom','top','inner2'],3)]):
  for width in [.25,.2,.15]:
   try:r=solve(c.objects,'CTRL_3V3',(v['x'],v['y'],source_layer),(v['x'],v['y'],'inner2'),layers,maxvia,width=width,bounds=(v['x']-8,v['y']-8,v['x']+8,v['y']+8),step=.1 if maxvia else .05,goal_is_plane=True,plane_geometry=plane)
   except RuntimeError as e:trials.append({'source_parent_track':key,'source_layer':source_layer,'width':width,'reason':str(e)});continue
   winner={'net':'CTRL_3V3','source_parent_track':t['pcb_trace_id'],'source_trace_id':t['source_trace_id'],'connectsTo':t['connectsTo'],'width_mm':width,'route':r,'join_existing_fullstack_barrel_layer':source_layer};break
  if winner:break

 if not winner:break
 new.append(winner);c.emit(r,'CTRL_3V3','repair-feed-'+key);print('RESTORED_PLAN',key,flush=True)
p['feedback_sha256']=c.sha;p['power_repair_trials']=trials;p['power_paths']+=new
p['status']='GND_CORRIDOR_PLAN_REQUIRES_NATIVE_CTRL_GND_AND_REFERENCE_PROOF'if len(new)==len(tasks)else'PARTIAL_POWER_REPAIR_NO_NATIVE_APPLIED'
(D/'repaired-plan.json').write_text(json.dumps(p,indent=2)+'\n');print(p['status'],flush=True)
