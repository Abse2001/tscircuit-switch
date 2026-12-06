"""Restore floating GND pads using real main-plane feedback, keeping all copper."""
from pathlib import Path
import sys,json,hashlib
from shapely.geometry import Polygon
from shapely.ops import unary_union
from local_routing_context import Context
from local_copper_router import solve
R=Path(__file__).resolve().parents[1];S=R/(sys.argv[1]if len(sys.argv)>1 else'dist/audio-ground-corridors-repaired');D=R/'evidence/controller/audio-ground-corridors';raw=(S/'circuit.json').read_bytes();sha=hashlib.sha256(raw).hexdigest();c=Context(S/'circuit.json',sha);g=json.loads((S/'ground-islands.json').read_text());assert g['input_sha256']==sha
ids=set(g['groups'][0]['pour_ids']);planes={}
for layer in ['inner1','inner2']:
 ps=[]
 for x in c.j:
  if x['type']=='pcb_copper_pour'and x['layer']==layer and x['pcb_copper_pour_id']in ids:
   b=x['brep_shape'];ps.append(Polygon([(v['x'],v['y'])for v in b['outer_ring']['vertices']], [[(v['x'],v['y'])for v in h['vertices']]for h in b.get('inner_rings',[])]))
 planes[layer]=unary_union(ps)
plane=planes['inner1'].intersection(planes['inner2']);c.objects=[o for o in c.objects if o['net']!='GND_REFERENCE_RESERVATION'];paths=[];trials=[]
for group in [q for q in g['groups'][1:]if q['ports']]:
 ports=sorted(group['ports'],key=lambda p:0 if p['label']=='C606.pin2'else 1 if p['label']=='C610.pin2'else 2);winner=None
 for p in ports:
  label=p['label'];ref,pin=label.split('.pin');key=(ref,int(pin));a=c.ports[key];assert c.port_nets[key]=={'GND'}
  for width in [.25,.2,.15]:
   try:r=solve(c.objects,'GND',a,(*a[:2],'inner1'),['top','inner1'],1,width=width,bounds=(a[0]-4,a[1]-4,a[0]+4,a[1]+4),step=.05,goal_is_plane=True,plane_geometry=plane)
   except RuntimeError as e:trials.append({'source':label,'width':width,'reason':str(e)});continue
   winner={'net':'GND','source':list(key),'connection':f'.{ref} > .pin{pin}','width_mm':width,'route':r,'floating_group_ports':[p['label']for p in group['ports']]};break
  if winner:break
 if not winner:break
 paths.append(winner);c.emit(winner['route'],'GND','corridor-ground-repair-'+str(len(paths)));print('GROUND_PLAN',winner['source'],winner['floating_group_ports'],flush=True)
count=len([q for q in g['groups'][1:]if q['ports']]);out={'status':'GROUND_REPAIRS_REQUIRE_NATIVE_ALL_PORTS_AND_REFERENCES'if len(paths)==count else'PARTIAL_NO_NEW_NATIVE_APPLIED','baseline_native_directory':str(S.relative_to(R)),'baseline_sha256':sha,'paths':paths,'trials':trials,'old_main_GND_ports':g['main_component_ports'],'all_GND_ports':g['ground_ports'],'order_ready':False,'hardware_accepted':False}
name='ground-repair-paths.json'if'-six'in S.name else'four-ground-repair-paths.json';(D/name).write_text(json.dumps(out,indent=2)+'\n');print(out['status'],flush=True)
