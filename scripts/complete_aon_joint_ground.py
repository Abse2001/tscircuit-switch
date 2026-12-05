"""Reserve blocked GND escape, then replan only new candidate AON paths.

Every 4b0770b trace/via stays immutable. Frozen native feedback is diagnostic,
not an accepted parent. Final native/graph verification remains mandatory.
"""
from pathlib import Path
import gzip,hashlib,json,tempfile
from shapely.geometry import Polygon
from shapely.ops import unary_union
from local_routing_context import Context
from local_copper_router import solve
R=Path(__file__).resolve().parents[1];D=R/'evidence/power/aon-local-supplies'
seed=json.loads((D/'initial-paths.json').read_text());assert len(seed['paths'])==19
raw=gzip.decompress((D/'before-restoration.circuit.json.gz').read_bytes());sha=hashlib.sha256(raw).hexdigest()
assert sha=='a62c56631739f4f9a750e68af5efdca3bd79a20f4d0f31fe2037e5f9774702ee'
with tempfile.TemporaryDirectory(prefix='switch-aon-joint-')as td:
    f=Path(td)/'circuit.json';f.write_bytes(raw);c=Context(f,sha)
fixed=json.loads((D/'partial-ground-paths.json').read_text());assert fixed['feedback_input_sha256']==sha and len(fixed['paths'])==3
ground=json.loads((D/'before-ground-islands.json').read_text());assert ground['input_sha256']==sha
ids=set(ground['groups'][0]['pour_ids']);polys=[]
for p in c.j:
    if p['type']!='pcb_copper_pour'or p['layer']!='inner1'or p['pcb_copper_pour_id']not in ids:continue
    b=p['brep_shape'];polys.append(Polygon([(v['x'],v['y'])for v in b['outer_ring']['vertices']],
        [[(v['x'],v['y'])for v in h['vertices']]for h in b.get('inner_rings',[])]))
plane=unary_union(polys);base_objects=list(c.objects);attempts=[];winner=None
for removed in [(12,),(6,12),(6,7,12),tuple(range(19))]:
    prefixes=tuple('aon_local_3v3_'+str(i)+':'for i in removed)
    c.objects=[o for o in base_objects if not o['id'].startswith(prefixes)]
    for i,path in enumerate(fixed['paths']):c.emit(path['route'],'GND','reserved-aon-ground-'+str(i))
    src=('U97',23);q=c.ports[src];escape=None
    for width in [.25,.2,.15]:
        try:
            escape=solve(c.objects,'GND',q,(*q[:2],'inner1'),['top','inner1'],1,width=width,
                bounds=(q[0]-5,q[1]-5,q[0]+5,q[1]+5),step=.05,goal_is_plane=True,plane_geometry=plane)
            break
        except RuntimeError as e:attempts.append({'removed_new_indices':removed,'ground_width_mm':width,'reason':str(e)})
    if escape is None:continue
    g4={'net':'GND','source':src,'connection':'.U97 > .pin23','width_mm':width,'route':escape}
    c.emit(escape,'GND','reserved-aon-ground-3')
    paths=[dict(x)for x in seed['paths']];ok=True
    for i in removed:
        path=paths[i];a=c.ports[tuple(path['source'])];b=c.ports[tuple(path['destination'])];route=None
        for layers,via_count in [(['top'],0),(['top','bottom'],2),(['top','inner1','inner2','bottom'],2)]:
            try:
                route=solve(c.objects,'AON_3V3',a,b,layers,via_count,width=path['width_mm'],
                    bounds=(min(a[0],b[0])-4,min(a[1],b[1])-4,max(a[0],b[0])+4,max(a[1],b[1])+4),step=.05)
                break
            except RuntimeError as e:attempts.append({'removed_new_indices':removed,'replan_index':i,'layers':layers,'reason':str(e)})
        if route is None:ok=False;break
        paths[i]={**path,'route':route};c.emit(route,'AON_3V3','replanned-aon-'+str(i))
    if ok:
        winner={'paths':paths,'ground_paths':fixed['paths']+[g4],'replanned_new_indices':removed};break
if winner is None:
    (D/'joint-search.json').write_text(json.dumps({'status':'INCOMPLETE_NO_COPPER_APPLIED','attempts':attempts},indent=2)+'\n')
    raise RuntimeError('No bounded joint ground/AON plan')
assert len(winner['ground_paths'])==4 and len(winner['paths'])==19
(D/'paths.json').write_text(json.dumps({**seed,'paths':winner['paths'],'joint_ground_reserved':True},indent=2)+'\n')
g={'status':'PLAN_ONLY_REQUIRES_NATIVE_AND_INDEPENDENT_CHECKS','feedback_input_sha256':sha,'net':'GND',
   'paths':winner['ground_paths'],'connections':[p['connection']for p in winner['ground_paths']],
   'all_accepted_parent_copper_preserved':True,'hardware_accepted':False}
(D/'ground-paths.json').write_text(json.dumps(g,indent=2)+'\n')
(D/'joint-search.json').write_text(json.dumps({'status':'JOINT_PLAN_REQUIRES_NATIVE_CHECKS','replanned_new_indices':winner['replanned_new_indices'],
   'ground_widths_mm':[p['width_mm']for p in winner['ground_paths']],'attempts':attempts},indent=2)+'\n')
print('JOINT PLAN',winner['replanned_new_indices'],'AON vias',sum(v['route_type']=='via'for p in winner['paths']for v in p['route']),flush=True)
