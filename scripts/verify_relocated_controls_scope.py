"""Verify exactly two authored control routes and one GND stitch were added."""
import collections,hashlib,json,sys
from pathlib import Path
from verify_display_relocation_scope import view,equal,specs,board_spec
R=Path(__file__).resolve().parents[1];d=R/(sys.argv[1] if len(sys.argv)>1 else 'dist/control-relocated-ground-repair');base=R/'dist/display-connector-relocation/circuit.json';raw=(d/'circuit.json').read_bytes();old=json.loads(base.read_bytes());new=json.loads(raw);paths=json.load(open(R/'evidence/control-escapes/relocated-stick-paths.json'));expected_nets=['CTRL_BTN_LEFT_STICK_CLICK_N','CTRL_BTN_RIGHT_STICK_CLICK_N'];A,B=view(old),view(new)
assert specs(old)==specs(new) and board_spec(old)==board_spec(new),'Changed real part specifications or board'
# Manual via primitives create virtual ports/components; every real part stays exact.
assert A[0]==B[0];oldnames=set(A[1]);assert set(B[1])-oldnames=={'source_manually_placed_via_16'};assert all(equal(A[1][n],B[1][n]) for n in oldnames)
extra_virtual={'source_manually_placed_via_16'}
assert A[2]=={k:v for k,v in B[2].items() if k[0] not in extra_virtual}
def prune(counter):
 out=collections.Counter()
 for (ports,nets),n in counter.items():
  ports=tuple(p for p in ports if p[0] not in extra_virtual)
  if ports:out[(ports,nets)]+=n
 return out
assert prune(A[3])==prune(B[3]),'Changed source pin/net identities'
w=collections.Counter();v=collections.Counter()
for net,path in zip(expected_nets,paths):
 route=path['route']
 for a,b in zip(route,route[1:]):
  if a['route_type']==b['route_type']=='wire' and a['layer']==b['layer'] and (a['x'],a['y'])!=(b['x'],b['y']):w[((net,),a['layer'],a['width'],b['width'],*sorted(((a['x'],a['y']),(b['x'],b['y']))))]+=1
 for a in route:
  if a['route_type']=='via':v[((net,),a['x'],a['y'],a['via_hole_diameter'],a['via_diameter'],('top','inner1','inner2','bottom'))]+=1
v[(('GND',),-5.7201,-19.7,.3,.45,('top','inner1','inner2','bottom'))]+=1
assert A[4]+w==B[4],'Unexpected changed/lost/added wire';assert A[5]+v==B[5],'Unexpected changed/lost/added via'
# Excluded display ties must also remain byte-for-byte geometrically identical.
assert [(n,t['route']) for n,t in A[6]]==[(n,t['route']) for n,t in B[6]]
sha=hashlib.sha256(raw).hexdigest();checks=json.load(open(d/'independent-checks.json'));ground=json.load(open(d/'ground-islands.json'));audit=json.load(open(d/'inner-via-clearance.json'));accept=json.load(open(d/'acceptance.json'));assert all(x['input_sha256']==sha for x in [checks,ground,audit]);assert accept['phase_candidate_passes'] and accept['selected_nets']==151 and accept['selected_pcb_ports']==744;assert ground['disconnected_ground_ports']==0 and ground['ground_ports']==343 and audit['below_requirement_pairs']==0
out={'status':'PASS','input_sha256':sha,'baseline_sha256':hashlib.sha256(base.read_bytes()).hexdigest(),'added_nets':expected_nets,'added_signal_vias':sum(v.values())-1,'added_ground_vias':1,'all_previous_copper_preserved':True,'all_real_pads_components_pin_nets_preserved':True,'ground_ports_connected':343,'remaining_port_findings':accept['remaining_port_connectivity_findings'],'hardware_accepted':False}
(d/'bounded-controls-verification.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out))
