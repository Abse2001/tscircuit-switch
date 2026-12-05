"""Restore the four GND regions stranded by native local-supply pour regeneration."""
from pathlib import Path
import gzip,hashlib,json,tempfile
from shapely.geometry import Polygon
from shapely.ops import unary_union
from local_routing_context import Context
from local_copper_router import solve
R=Path(__file__).resolve().parents[1];D=R/'evidence/power/system-local-supplies'
raw=gzip.decompress((D/'before-restoration.circuit.json.gz').read_bytes())
sha=hashlib.sha256(raw).hexdigest();assert sha=='391f01987f5aacca53d0ca2c2c059a604268901062cfb07cdceba6644093da41'
with tempfile.TemporaryDirectory(prefix='switch-local-ground-')as td:
    f=Path(td)/'circuit.json';f.write_bytes(raw);c=Context(f,sha)
ground=json.loads((D/'before-ground-islands.json').read_text());assert ground['input_sha256']==sha
assert ground['ground_ports']==346 and ground['main_component_ports']==341
main=set(ground['groups'][0]['pour_ids']);ns={x['source_net_id']:x['name']for x in c.j if x['type']=='source_net'}
geometries=[]
for p in c.j:
    if p['type']!='pcb_copper_pour'or p['layer']!='inner1'or p['pcb_copper_pour_id']not in main:continue
    assert ns[p['source_net_id']]=='GND';b=p['brep_shape']
    geometries.append(Polygon([(v['x'],v['y'])for v in b['outer_ring']['vertices']],
                        [[(v['x'],v['y'])for v in h['vertices']]for h in b.get('inner_rings',[])]))
plane=unary_union(geometries);paths=[]
for src in [('C201',2),('R740',2),('U71',4),('U71',12)]:
    assert c.port_nets[src]=={'GND'};q=c.ports[src]
    route=solve(c.objects,'GND',q,(*q[:2],'inner1'),['top','inner1'],1,width=.25,
        bounds=(q[0]-3,q[1]-3,q[0]+3,q[1]+3),step=.05,goal_is_plane=True,plane_geometry=plane)
    assert sum(v['route_type']=='via'for v in route)==1
    path={'net':'GND','connection':f'.{src[0]} > .pin{src[1]}','source':src,'width_mm':.25,'route':route}
    paths.append(path);c.emit(route,'GND','system-local-ground-'+str(len(paths)))
out={'status':'PLAN_ONLY_REQUIRES_NATIVE_AND_PHYSICAL_GRAPH_CHECKS','feedback_input_sha256':sha,
     'net':'GND','paths':paths,'connections':[x['connection']for x in paths],
     'all_old_copper_to_be_preserved':True,'hardware_accepted':False}
(D/'ground-paths.json').write_text(json.dumps(out,indent=2)+'\n')
print('Planned',len(paths),'GND stitches')
