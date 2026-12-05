from pathlib import Path
import json,math,collections
from controller_placement_allowances import expected_geometry,moves
ROOT=Path(__file__).resolve().parents[1]
a=json.loads((ROOT/'dist/reconstructed.circuit.json').read_text());b=json.loads((ROOT/'dist/native-roundtrip.circuit.json').read_text())
def canonical(rows):
 sc={r['source_component_id']:r for r in rows if r['type']=='source_component'};pc={r['pcb_component_id']:r for r in rows if r['type']=='pcb_component'};sp={r['source_port_id']:r for r in rows if r['type']=='source_port'};pp={r['pcb_port_id']:r for r in rows if r['type']=='pcb_port'}
 out={}
 def rnd(v):return round(v,7)
 def polygon(points):
  vs=[(rnd(p['x']),rnd(p['y'])) for p in points];clean=[]
  for v in vs:
   if not clean or clean[-1]!=v:clean.append(v)
  if len(clean)>1 and clean[0]==clean[-1]:clean.pop()
  return min(tuple(v[i:]+v[:i]) for v in [clean,list(reversed(clean))] for i in range(len(v)))
 for r in rows:
  typ=r['type']
  if typ not in ['pcb_smtpad','pcb_plated_hole','pcb_hole']:continue
  ref='@board' if typ=='pcb_hole' else sc[pc[r['pcb_component_id']]['source_component_id']]['name']
  if 'pcb_port_id' in r:key=(typ,ref,sp[pp[r['pcb_port_id']]['source_port_id']]['pin_number'])
  else:key=(typ,ref,rnd(r['x']),rnd(r['y']))
  assert key not in out,key
  shape=r.get('shape',r.get('hole_shape'));g={'shape':shape}
  if shape=='rotated_pill_hole_with_rect_pad':
   assert r.get('hole_ccw_rotation',0)%180==0 and r.get('rect_ccw_rotation',0)%180==0
   g['shape']='pill_hole_with_rect_pad'
  if shape=='polygon':g['points']=polygon(r['points'])
  else:
   for k in ['x','y','width','height','radius','hole_diameter','outer_diameter','hole_width','hole_height','rect_pad_width','rect_pad_height']:
    if k in r:g[k]=rnd(r[k])
   if 'rect_pad_width' not in r:
    for k in ['outer_width','outer_height']:
     if k in r:g[k]=rnd(r[k])
   if typ=='pcb_smtpad':g['corner_radius']=rnd(r.get('corner_radius',0));g['rotation']=rnd(r.get('ccw_rotation',0)%180)
   if typ=='pcb_plated_hole' and 'rect_pad_width' not in r:g['rotation']=rnd(r.get('ccw_rotation',0)%180)
  g['layers']=tuple(sorted(r.get('layers',[r.get('layer','top')])))
  g['mask']=r.get('is_covered_with_solder_mask',False);out[key]=g
 return out
x,y=canonical(a),canonical(b)
x={k:expected_geometry(k,g) for k,g in x.items()}
additions_path=ROOT/'evidence/carrier-additions.json'
additions=json.loads(additions_path.read_text())['components'] if additions_path.exists() else []
expected_new={('pcb_smtpad',c['name'],i) for c in additions for i in (1,2)}
display_path=ROOT/'evidence/display/connector-placement.json'
if display_path.exists():
 expected_new.update({('pcb_smtpad',c['name'],pad['pin']) for c in json.loads(display_path.read_text())['components'] for pad in c['pads']})
sd=json.loads((ROOT/'evidence/sd/carrier-additions.json').read_text())
expected_new.update(('pcb_smtpad',c['name'],pin) for c in sd['components'] for pin in c['pins'])
pd=json.loads((ROOT/'evidence/usb-pd/carrier-additions.json').read_text())
expected_new.update(('pcb_smtpad',ref,pin) for ref,pin in pd['pad_keys'])
assert not x.keys()-y.keys() and y.keys()-x.keys()==expected_new,('Unexpected geometry identifiers',x.keys()-y.keys(),y.keys()-x.keys())
diff=[(k,x[k],y[k]) for k in x if x[k]!=y[k]]
assert not diff,json.dumps(diff[:3])
bsc={r['name']:r for r in b if r['type']=='source_component'};passives=[];metadata=0
for r in a:
 if r['type']!='source_component':continue
 n=bsc[r['name']]
 if r['ftype'] in ['simple_resistor','simple_capacitor','simple_inductor']:
  assert n['ftype']==r['ftype']
  for k in ['resistance','capacitance','inductance']:
   if k in r:assert math.isclose(n[k],r[k],rel_tol=1e-12,abs_tol=0)
  passives.append(r['name'])
 for k in ['manufacturer_part_number','supplier_part_numbers']:
  if k in r:assert n.get(k)==r[k],(r['name'],k);metadata+=1
report={'result':'PASS','explicitly_moved_components':sorted(moves),'scope':'native rebuild geometry and passive semantics compared to reconstructed data','geometry_counts':dict(collections.Counter(k[0] for k in x)),'geometry_tolerance_mm':1e-7,'passive_components':len(passives),'passive_refs':passives,'mpn_and_supplier_fields_checked':metadata,'limitations':['Comparison validates conversion fidelity, not correctness of manufacturer dimensions','Added courtyards remain provisional; CAD and complete schematic regeneration open','Unrouted connections remain; no signal integrity, electrical, thermal or manufacturing qualification']}
(ROOT/'dist/geometry-values-verification.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps({k:v for k,v in report.items() if k!='passive_refs'},indent=2))
