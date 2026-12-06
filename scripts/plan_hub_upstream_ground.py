"""Plan two bounded GND windows and return stitches; no native copper mutation."""
from pathlib import Path
import json,hashlib,math,gzip,subprocess,sys
from shapely.geometry import Point,Polygon,LineString
from shapely.ops import unary_union
from shapely.strtree import STRtree
from local_routing_context import Context
R=Path(__file__).resolve().parents[1];E=R/'evidence/controller/hub-upstream-pair';private=Path('/workspace/task-private/hub-upstream-unrepaired');private.mkdir(parents=True,exist_ok=True)
raw=gzip.decompress((E/'unrepaired-03b56198dcc3.circuit.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()=='03b56198dcc34acc2bdd19da8162f9a9b3c348099dbd02fcff51d867f821dc4b';(private/'circuit.json').write_bytes(raw)
c=Context(private/'circuit.json','03b56198dcc34acc2bdd19da8162f9a9b3c348099dbd02fcff51d867f821dc4b')
if not(private/'ground-islands.json').exists()or json.loads((private/'ground-islands.json').read_text())['input_sha256']!=c.sha:subprocess.run([sys.executable,str(R/'scripts/analyze_ground_islands.py'),str(private)],capture_output=True,text=True,check=True,timeout=60)
g=json.loads((private/'ground-islands.json').read_text());assert g['input_sha256']==c.sha;ids=set(g['groups'][0]['pour_ids']);polys=[]
for p in c.j:
 if p['type']=='pcb_copper_pour'and p['layer']=='inner1'and p['pcb_copper_pour_id']in ids:
  b=p['brep_shape'];polys.append(Polygon([(v['x'],v['y'])for v in b['outer_ring']['vertices']], [[(v['x'],v['y'])for v in h['vertices']]for h in b.get('inner_rings',[])]))
plane=unary_union(polys)
for t in c.j:
 if t['type']=='pcb_trace'and c.trace_nets[t['pcb_trace_id']]in ['HUB_XTAL1','HUB_XTAL2']:
  for a,b in zip(t['route'],t['route'][1:]):
   if a['route_type']==b['route_type']=='wire'and a['layer']==b['layer']:
    c.objects.append({'kind':'wire','id':'hub-clock-reference-reservation','net':'GND_REFERENCE_RESERVATION','layers':{'inner1'if a['layer']=='top'else'inner2'},'g':LineString([(a['x'],a['y']),(b['x'],b['y'])]).buffer(max(a['width'],b['width'])/2+.15)})
tree=STRtree([o['g']for o in c.objects]);vias=[]
for label,wanted,patch in [('hub',(0.2,22.9),[-14,11,1,25.6]),('mux',(-18.3,11.2),[-19.5,8,-14,13.3])]:
 candidates=sorted([(wanted[0]+i*.1,wanted[1]+k*.1)for i in range(-30,31)for k in range(-30,31)],key=lambda q:math.dist(q,wanted))
 for xy in candidates:
  q=Point(xy)
  if not plane.covers(q.buffer(.225)):continue
  if not(patch[0]+.3<xy[0]<patch[2]-.3 and patch[1]+.3<xy[1]<patch[3]-.3):continue
  ok=True
  for idx in tree.query(q.buffer(.62)):
   o=c.objects[int(idx)]
   if o['kind']=='via':need=.376
   elif o['kind']=='pad':need=.22501 if o['net']=='GND'else .37501
   elif o['net']=='GND':continue
   else:need=.35001 if {'inner1','inner2'}&o['layers']else .34501
   if q.distance(o['g'])<need:ok=False;break
  if ok:vias.append({'label':label,'x':xy[0],'y':xy[1]});break
 else:raise RuntimeError('No legal ground stitch '+label)
out={'status':'GND_WINDOWS_AND_STITCHES_REQUIRE_NATIVE_AND_ALL_OLD_CHECKS','unrepaired_candidate_sha256':c.sha,'patch_bounds_mm':[[-14,11,1,25.6],[-19.5,8,-14,13.3]],'CTRL_cutout_gap_mm':.27295,'ground_vias':vias,'global_CTRL_supply_preservation_accepted':False,'SI_and_hardware_accepted':False};(E/'ground-repair-plan.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out))
