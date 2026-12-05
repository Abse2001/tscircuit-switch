from pathlib import Path
import json,math,collections
from controller_placement_allowances import expected_center,moves
ROOT=Path(__file__).resolve().parents[1]
a=json.loads((ROOT/'dist/reconstructed.circuit.json').read_text());b=json.loads((ROOT/'dist/native-roundtrip.circuit.json').read_text())
def pads(a):
 sc={r['source_component_id']:r for r in a if r['type']=='source_component'};pc={r['pcb_component_id']:r for r in a if r['type']=='pcb_component'};sp={r['source_port_id']:r for r in a if r['type']=='source_port'};pp={r['pcb_port_id']:r for r in a if r['type']=='pcb_port'};nets={r['source_net_id']:r['name'] for r in a if r['type']=='source_net'};pn=collections.defaultdict(set)
 for r in a:
  if r['type']=='source_trace':
   for pid in r.get('connected_source_port_ids',[]):pn[pid].update(nets[n] for n in r.get('connected_source_net_ids',[]))
 out={}
 for r in a:
  if r['type'] in ['pcb_smtpad','pcb_plated_hole']:
   port=sp[pp[r['pcb_port_id']]['source_port_id']];ref=sc[pc[r['pcb_component_id']]['source_component_id']]['name'];pts=r.get('points');xy=(r.get('x'),r.get('y')) if not pts else ((min(v['x'] for v in pts)+max(v['x'] for v in pts))/2,(min(v['y'] for v in pts)+max(v['y'] for v in pts))/2)
   key=(ref,port.get('pin_number'));assert key not in out
   out[key]=(xy,pn[port['source_port_id']])
 return out
x,y=pads(a),pads(b)
additions_path=ROOT/'evidence/carrier-additions.json'
additions=json.loads(additions_path.read_text())['components'] if additions_path.exists() else []
expected_new={(c['name'],i) for c in additions for i in (1,2)}
display_path=ROOT/'evidence/display/connector-placement.json'
if display_path.exists():
 expected_new.update({(c['name'],pad['pin']) for c in json.loads(display_path.read_text())['components'] for pad in c['pads']})
sd=json.loads((ROOT/'evidence/sd/carrier-additions.json').read_text())
expected_new.update((c['name'],pin) for c in sd['components'] for pin in c['pins'])
pd=json.loads((ROOT/'evidence/usb-pd/carrier-additions.json').read_text())
expected_new.update((ref,pin) for ref,pin in pd['pad_keys'])
pcie=json.loads((ROOT/'evidence/pcie/control-net-changes.json').read_text())['changes']
net_changes={(c['component'],c['pin']):c for c in sd['host_net_changes']+pcie}
assert not x.keys()-y.keys() and y.keys()-x.keys()==expected_new
maxdiff=max(math.dist(expected_center(k,x[k][0]),y[k][0]) for k in x)
assert maxdiff<1e-6
for k in x:
 change=net_changes.get(k)
 if change:
  assert x[k][1]==set(change['old_nets']) and y[k][1]==set(change['new_nets']),k
 else:assert x[k][1]==y[k][1],k
boardA=next(r for r in a if r['type']=='pcb_board');boardB=next(r for r in b if r['type']=='pcb_board');assert boardA['outline']==boardB['outline'];assert boardB['num_layers']==4
report={'scope':'SMT and plated-hole pin identity, center, named nets, outline and layer count','result':'PASS','conductive_pads':len(y),'preserved_conductive_pads':len(x),'added_conductive_pads':len(expected_new),'smt_pads':sum(r['type']=='pcb_smtpad' for r in a),'plated_holes':sum(r['type']=='pcb_plated_hole' for r in a),'maximum_unplanned_center_difference_mm':maxdiff,'explicitly_moved_components':sorted(moves),'unplanned_pin_net_differences':0,'planned_sd_pin_net_changes':len(sd['host_net_changes']),'planned_pcie_pin_net_changes':len(pcie),'layers':4,'native_error_counts':dict(collections.Counter(r['type'] for r in b if r['type'].endswith('_error'))),'native_warning_counts':dict(collections.Counter(r['type'] for r in b if r['type'].endswith('_warning'))),'limitations':['Unrouted connections and preflight autorouting errors remain; not a DRC pass','Native source includes an extra graphics container, not an added electrical component','Exact CAD absent only for J30 and L15; mating and display assembly remain unqualified','Shape and passive value checks are in geometry-values-verification.json; physical package numbering, assembly and operation remain unqualified']}
(ROOT/'dist/roundtrip-verification.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
