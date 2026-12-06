"""Restore ground pads split by the short AON trunk; feedback is the frozen pre-stitch native candidate."""
from pathlib import Path
import json,gzip,hashlib,tempfile
from shapely.geometry import Polygon,Point
from shapely.ops import unary_union
from local_routing_context import Context
from local_copper_router import solve
R=Path(__file__).resolve().parents[1];E=R/'evidence/power/aon-short-trunk';raw=gzip.decompress((E/'before-ground-restoration.circuit.json.gz').read_bytes());sha=hashlib.sha256(raw).hexdigest()
ground=json.loads((E/'before-ground-islands.json').read_text());assert ground['input_sha256']==sha
with tempfile.TemporaryDirectory(prefix='aon-short-ground-')as td:
 p=Path(td)/'circuit.json';p.write_bytes(raw);c=Context(p,sha)
main=set(ground['groups'][0]['pour_ids']);gs=[]
for q in c.j:
 if q['type']=='pcb_copper_pour'and q['layer']=='inner1'and q['pcb_copper_pour_id']in main:
  b=q['brep_shape'];gs.append(Polygon([(v['x'],v['y'])for v in b['outer_ring']['vertices']],[[(v['x'],v['y'])for v in h['vertices']]for h in b.get('inner_rings',[])]))
plane=unary_union(gs)
for q in c.j:
 if q['type']=='pcb_hole':c.objects.append({'id':q['pcb_hole_id'],'kind':'wire','net':'NPTH_CLEARANCE','layers':{'top','inner1','inner2','bottom'},'g':Point(q['x'],q['y']).buffer(q['hole_diameter']/2+.08)})
for q in c.objects:
 if q['kind']=='via':q['g']=q['g'].buffer(.005)
# One stitch per stranded pad outside the main component.
sources=[]
for g in ground['groups'][1:]:
 for port in g['ports']:
  ref,pin=port['label'].split('.pin');sources.append((ref,int(pin)))
paths=[];attempts=[]
for src in sources:
 assert c.port_nets[src]=={'GND'};q=c.ports[src];route=None
 for width,radius in [(.25,3),(.2,4),(.15,5),(.15,8)]:
  try:route=solve(c.objects,'GND',q,(*q[:2],'inner1'),['top','inner1'],1,width=width,bounds=(q[0]-radius,q[1]-radius,q[0]+radius,min(47.5,q[1]+radius)),step=.05,goal_is_plane=True,plane_geometry=plane,via_obstacles=[{**o,'net':'VIA_PAD_KEEP_OUT'}if o['kind']=='pad'and o['net']=='GND'else o for o in c.objects]);break
  except RuntimeError as e:attempts.append({'source':src,'width_mm':width,'reason':str(e)})
 if route is None:break
 assert sum(v['route_type']=='via'for v in route)==1
 paths.append({'net':'GND','connection':f'.{src[0]} > .pin{src[1]}','source':src,'width_mm':width,'route':route});c.emit(route,'GND','new-short-ground-'+str(len(paths)))
out={'status':'UNAPPLIED_GROUND_RESTORATION_REQUIRES_NATIVE_AND_ALL_OLD_CHECKS','feedback_input_sha256':sha,'paths':paths,'connections':[q['connection']for q in paths],'attempts':attempts,'incomplete':len(paths)!=len(sources),'net':'GND','source_or_enable_added':False,'hardware_accepted':False}
(E/'ground-plan.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({'sources':sources,'paths':len(paths),'attempts':attempts}))
