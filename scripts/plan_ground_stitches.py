"""Restore ground pads split by new copper; usage: plan_ground_stitches.py <evidence dir>. Feedback is that dir's frozen pre-stitch candidate."""
from pathlib import Path
import json,gzip,hashlib,tempfile
from shapely.geometry import Polygon,Point
from shapely.ops import unary_union
from local_routing_context import Context
from local_copper_router import solve
R=Path(__file__).resolve().parents[1];import sys;E=R/sys.argv[1];raw=gzip.decompress((E/'before-ground-restoration.circuit.json.gz').read_bytes());sha=hashlib.sha256(raw).hexdigest()
ground=json.loads((E/'before-ground-islands.json').read_text());assert ground['input_sha256']==sha
with tempfile.TemporaryDirectory(prefix='ground-stitch-')as td:
 p=Path(td)/'circuit.json';p.write_bytes(raw);c=Context(p,sha)
main=set(ground['groups'][0]['pour_ids'])
def plane_of(layer):
 gs=[]
 for q in c.j:
  if q['type']=='pcb_copper_pour'and q['layer']==layer and q['pcb_copper_pour_id']in main:
   b=q['brep_shape'];gs.append(Polygon([(v['x'],v['y'])for v in b['outer_ring']['vertices']],[[(v['x'],v['y'])for v in h['vertices']]for h in b.get('inner_rings',[])]))
 return unary_union(gs)
planes={l:plane_of(l)for l in['inner1','inner2']}
for q in c.j:
 if q['type']=='pcb_hole':c.objects.append({'id':q['pcb_hole_id'],'kind':'wire','net':'NPTH_CLEARANCE','layers':{'top','inner1','inner2','bottom'},'g':Point(q['x'],q['y']).buffer(q['hole_diameter']/2+.08)})
for q in c.objects:
 if q['kind']=='via':q['g']=q['g'].buffer(.005)
# One stitch per stranded island: try each of its pads, inner1 then inner2 main GND, growing radius.
islands=[[tuple((p['label'].split('.pin')[0],int(p['label'].split('.pin')[1])))for p in g['ports']]for g in ground['groups'][1:]if g['ports']]
paths=[];attempts=[];sources=[]
for isl in islands:
 route=None
 for plane in['inner1','inner2']:
  for width,radius in[(.25,3),(.2,4),(.15,6),(.15,10)]:
   for src in isl:
    assert c.port_nets[src]=={'GND'};q=c.ports[src]
    try:route=solve(c.objects,'GND',q,(*q[:2],plane),[q[2],plane],1,width=width,bounds=(q[0]-radius,q[1]-radius,q[0]+radius,min(47.5,q[1]+radius)),step=.05,goal_is_plane=True,plane_geometry=planes[plane],via_obstacles=[{**o,'net':'VIA_PAD_KEEP_OUT'}if o['kind']=='pad'and o['net']=='GND'else o for o in c.objects]);break
    except RuntimeError as e:attempts.append({'source':src,'plane':plane,'width_mm':width,'reason':str(e)})
   if route:break
  if route:break
 if route is None:continue
 assert sum(v['route_type']=='via'for v in route)==1;sources.append(src)
 paths.append({'net':'GND','connection':f'.{src[0]} > .pin{src[1]}','source':src,'island':isl,'plane':plane,'width_mm':width,'route':route});c.emit(route,'GND','new-ground-'+str(len(paths)))
out={'status':'UNAPPLIED_GROUND_RESTORATION_REQUIRES_NATIVE_AND_ALL_OLD_CHECKS','feedback_input_sha256':sha,'paths':paths,'connections':[q['connection']for q in paths],'attempts':attempts,'incomplete':len(paths)!=len(islands),'net':'GND','source_or_enable_added':False,'hardware_accepted':False}
(E/'ground-plan.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({'islands':islands,'paths':len(paths),'failed_islands':[i for i in islands if not any(p['island']==i for p in paths)]}))
