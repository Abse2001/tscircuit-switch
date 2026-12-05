"""Restore the four GND regions stranded by native local-supply pour regeneration."""
from pathlib import Path
import gzip,hashlib,json,tempfile
from shapely.geometry import Polygon
from shapely.ops import unary_union
from local_routing_context import Context
from local_copper_router import solve
R=Path(__file__).resolve().parents[1];D=R/'evidence/power/aon-local-supplies'
raw=gzip.decompress((D/'before-restoration.circuit.json.gz').read_bytes())
sha=hashlib.sha256(raw).hexdigest();assert sha=='a62c56631739f4f9a750e68af5efdca3bd79a20f4d0f31fe2037e5f9774702ee'
with tempfile.TemporaryDirectory(prefix='switch-local-ground-')as td:
    f=Path(td)/'circuit.json';f.write_bytes(raw);c=Context(f,sha)
ground=json.loads((D/'before-ground-islands.json').read_text());assert ground['input_sha256']==sha
assert ground['ground_ports']==346 and ground['main_component_ports']==335
main=set(ground['groups'][0]['pour_ids']);ns={x['source_net_id']:x['name']for x in c.j if x['type']=='source_net'}
geometries=[]
for p in c.j:
    if p['type']!='pcb_copper_pour'or p['layer']!='inner1'or p['pcb_copper_pour_id']not in main:continue
    assert ns[p['source_net_id']]=='GND';b=p['brep_shape']
    geometries.append(Polygon([(v['x'],v['y'])for v in b['outer_ring']['vertices']],
                        [[(v['x'],v['y'])for v in h['vertices']]for h in b.get('inner_rings',[])]))
plane=unary_union(geometries);paths=[]
failures=[]
for src in [('C932',2),('U90',10),('U97',8),('U97',23)]:
    assert c.port_nets[src]=={'GND'};q=c.ports[src]
    route=None
    for width,radius in [( .25,3),(.25,5),(.2,5),(.15,5),(.15,8)]:
        try:
            route=solve(c.objects,'GND',q,(*q[:2],'inner1'),['top','inner1'],1,width=width,
                bounds=(q[0]-radius,q[1]-radius,q[0]+radius,q[1]+radius),step=.05,goal_is_plane=True,plane_geometry=plane)
            break
        except RuntimeError as exc:
            failures.append({'source':src,'width_mm':width,'radius_mm':radius,'reason':str(exc)})
            print('REJECT',failures[-1],flush=True)
    if route is None:
        (D/'partial-ground-paths.json').write_text(json.dumps({'status':'PARTIAL_REQUIRES_JOINT_NEW_AON_REPLAN',
            'feedback_input_sha256':sha,'paths':paths,'failures':failures,'blocked_source':src},indent=2)+'\n')
        print('PARTIAL: reserve ground and replan new AON paths for',src,flush=True)
        raise SystemExit(0)
    assert sum(v['route_type']=='via'for v in route)==1
    path={'net':'GND','connection':f'.{src[0]} > .pin{src[1]}','source':src,'width_mm':width,'route':route}
    paths.append(path);c.emit(route,'GND','aon-local-ground-'+str(len(paths)))
    (D/'partial-ground-paths.json').write_text(json.dumps({'feedback_input_sha256':sha,'paths':paths,'failures':failures},indent=2)+'\n')
out={'status':'PLAN_ONLY_REQUIRES_NATIVE_AND_PHYSICAL_GRAPH_CHECKS','feedback_input_sha256':sha,
     'net':'GND','paths':paths,'connections':[x['connection']for x in paths],
     'failures':failures,'all_old_copper_to_be_preserved':True,'hardware_accepted':False}
(D/'ground-paths.json').write_text(json.dumps(out,indent=2)+'\n')
print('Planned',len(paths),'GND stitches')
