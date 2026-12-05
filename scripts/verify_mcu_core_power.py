"""Accept only five authored core tracks; all earlier geometry/logic stays exact."""
import json,hashlib,collections,sys
from pathlib import Path
from verify_display_relocation_scope import view,equal,specs,board_spec
R=Path(__file__).resolve().parents[1];d=R/(sys.argv[1] if len(sys.argv)>1 else 'dist/mcu-core-power');bp=R/'dist/oscillator-cluster-rework/circuit.json';old=json.loads(bp.read_bytes());raw=(d/'circuit.json').read_bytes();new=json.loads(raw);plan=json.load(open(R/'evidence/controller/mcu-core-power-paths.json'));sha=hashlib.sha256(raw).hexdigest()
assert plan['status']=='ROUTED_NATIVE_CHECKS_PENDING' and plan['baseline_sha256']==hashlib.sha256(bp.read_bytes()).hexdigest();assert specs(old)==specs(new) and board_spec(old)==board_spec(new)
A,B=view(old),view(new);assert A[:4]==B[:4],'Changed pad/part/port or source pin/net graph';assert [(n,t['route']) for n,t in A[6]]==[(n,t['route']) for n,t in B[6]],'Changed display ties'
w=collections.Counter();v=collections.Counter()
for path in plan['paths']:
 route=path['route']
 for u,q in zip(route,route[1:]):
  if u['route_type']==q['route_type']=='wire' and u['layer']==q['layer'] and (u['x'],u['y'])!=(q['x'],q['y']):
   assert u['width']==q['width']==.25;w[((plan['net'],),u['layer'],u['width'],q['width'],*sorted(((u['x'],u['y']),(q['x'],q['y']))))]+=1
 for q in route:
  if q['route_type']=='via':assert q['via_diameter']==.45 and q['via_hole_diameter']==.3;v[((plan['net'],),q['x'],q['y'],.3,.45,('top','inner1','inner2','bottom'))]+=1
assert len(plan['paths'])==5 and sum(v.values())==3
assert A[4]+w==B[4] and A[5]+v==B[5],'Lost/changed/added copper outside authored scope'
oldcad=[x for x in old if x['type']=='cad_component'];newcad=[x for x in new if x['type']=='cad_component'];assert oldcad==newcad,'Unexpected CAD change';cad=json.load(open(bp.parent/'cad-verification.json'));assert cad['input_sha256']==hashlib.sha256(bp.read_bytes()).hexdigest() and cad['actual_placed_meshes_loaded']==293 and cad['failed_mesh_loads']==0
checks=json.load(open(d/'independent-checks.json'));ground=json.load(open(d/'ground-islands.json'));audit=json.load(open(d/'inner-via-clearance.json'));dc=json.load(open(d/'core-dc-screen.json'));accept=json.load(open(d/'acceptance.json'));assert all(x['input_sha256']==sha for x in [checks,ground,audit,dc]);assert accept['phase_candidate_passes'] and accept['selected_nets']==154 and accept['selected_pcb_ports']==755;assert ground['ground_ports']==343 and ground['disconnected_ground_ports']==0 and audit['below_requirement_pairs']==0 and dc['passes_allocated_DC_budget']
report={'status':'PASS','input_sha256':sha,'baseline_sha256':hashlib.sha256(bp.read_bytes()).hexdigest(),'added_net':plan['net'],'added_traces':5,'added_full_stack_vias':3,'track_width_mm':.25,'all_previous_wire_via_pad_part_geometry_exact':True,'source_pin_net_graph_part_values_unchanged':True,'all_343_ground_pads_connected':True,'CAD_records_exactly_unchanged':True,'inherited_verified_actual_mesh_count':293,'CAD_verification_baseline_sha256':cad['input_sha256'],'remaining_port_findings':accept['remaining_port_connectivity_findings'],'upstream_power_or_charging_enable_changed':False,'hardware_accepted':False};(d/'bounded-core-verification.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report))
