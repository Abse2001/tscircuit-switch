"""Restore the moved pull resistor's isolated GND pad; not USB return acceptance."""
from pathlib import Path
import json,hashlib,gzip,math
from shapely.geometry import Point,Polygon
from shapely.ops import unary_union
from shapely.strtree import STRtree
from local_routing_context import Context
from local_copper_router import solve
R=Path(__file__).resolve().parents[1];E=R/'evidence/controller/module-usb-pair';D=R/'dist/module-usb-pair-initial';raw=gzip.decompress((E/'unrepaired-d85c4d6a4480.circuit.json.gz').read_bytes());sha=hashlib.sha256(raw).hexdigest();assert sha=='d85c4d6a4480481a4aa1c36899908784c5908ec423ddb080f3ffcaded3c518cf'
private=Path('/workspace/task-private/module-usb-gnd-unrepaired');private.mkdir(parents=True,exist_ok=True);(private/'circuit.json').write_bytes(raw)
c=Context(private/'circuit.json',sha);g=json.loads((E/'unrepaired-d85c4d6a4480-ground.json').read_text());assert g['input_sha256']==sha and g['main_component_ports']==345
island=next(q for q in g['groups']if any(p['label']=='R501.pin2'for p in q['ports']));main=set(g['groups'][0]['pour_ids']);ids=set(island['pour_ids']);top=[];inner=[]
for q in c.j:
 if q['type']!='pcb_copper_pour':continue
 s=q['brep_shape'];p=Polygon([(v['x'],v['y'])for v in s['outer_ring']['vertices']], [[(v['x'],v['y'])for v in h['vertices']]for h in s.get('inner_rings',[])])
 if q['layer']=='top'and q['pcb_copper_pour_id']in ids:top.append(p)
 if q['layer']=='inner1'and q['pcb_copper_pour_id']in main:inner.append(p)
top=unary_union(top);inner=unary_union(inner);tree=STRtree([o['g']for o in c.objects]);wanted=(-14,11.9);answer=None
for xy in sorted([(wanted[0]+i*.05,wanted[1]+k*.05)for i in range(-40,41)for k in range(-40,41)],key=lambda q:math.dist(q,wanted)):
 q=Point(xy);a=q.buffer(.225)
 if a.intersection(inner).area<.02 or a.intersection(top).area<1e-5:continue
 ok=True
 for idx in tree.query(q.buffer(.65)):
  o=c.objects[int(idx)]
  if o['kind']=='via':need=.376
  elif o['kind']=='pad':need=.32501 if o['net']=='GND'else .37501
  elif o['net']=='GND':continue
  else:need=.35001
  if q.distance(o['g'])<need:ok=False;break
 if ok:answer={'x':xy[0],'y':xy[1]};break
paths=[]
if answer is None:
 r=solve(c.objects,'GND',c.ports[('R501',2)],c.ports[('C500',2)],['top'],0,width=.1,bounds=(-17,9,-12,14),step=.025)
 paths=[{'net':'GND','source':['R501',2],'destination':['C500',2],'route':r}]
frozen='unrepaired-'+sha[:12]+'.circuit.json.gz';
if not(E/frozen).exists():(E/frozen).write_bytes(gzip.compress(raw))
assert hashlib.sha256(gzip.decompress((E/frozen).read_bytes())).hexdigest()==sha
out={'status':'R501_GND_STITCH_REQUIRES_NATIVE_CONNECTIVITY_AND_REFERENCE_CHECKS','unrepaired_sha256':sha,'frozen_candidate':frozen,'via':answer,'paths':paths,'pad_drill_mm':[.45,.3],'main_GND_attachment':'existing inner1 main pour through the new DC ground via'if answer else'C500.pin2 through top bridge','new_via_count':int(answer is not None),'main_inner1_full_annulus_required_for_this_low_current_DC_connection':False,'USB_return_stitch_accepted':False,'USB_return_or_hardware_accepted':False};(E/'ground-stitch-plan.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
