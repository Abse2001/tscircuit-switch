"""Accept only authored 3.3 V escape tracks; all earlier geometry/logic stays exact."""
import json,hashlib,collections,sys
from pathlib import Path
from verify_display_relocation_scope import view,equal,specs,board_spec
R=Path(__file__).resolve().parents[1];d=R/(sys.argv[1] if len(sys.argv)>1 else 'dist/ctrl-3v3-local');bp=R/'dist/mcu-core-power/circuit.json';old=json.loads(bp.read_bytes());raw=(d/'circuit.json').read_bytes();new=json.loads(raw);plan=json.load(open(R/'evidence/controller/ctrl-3v3-local-paths.json'));sha=hashlib.sha256(raw).hexdigest()
assert plan['status']=='GEOMETRY_ONLY_NATIVE_CHECKS_PENDING' and plan['baseline_sha256']==hashlib.sha256(bp.read_bytes()).hexdigest();assert specs(old)==specs(new) and board_spec(old)==board_spec(new)
A,B=view(old),view(new);assert A[:4]==B[:4],'Changed pad/part/port or source pin/net graph';assert [(n,t['route']) for n,t in A[6]]==[(n,t['route']) for n,t in B[6]],'Changed display ties'
w=collections.Counter();v=collections.Counter()
for path in plan['paths']:
 route=path['route']
 for u,q in zip(route,route[1:]):
  if u['route_type']==q['route_type']=='wire' and u['layer']==q['layer'] and (u['x'],u['y'])!=(q['x'],q['y']):
   assert u['width']==q['width']==path['width_mm'] and path['width_mm'] in [.15,.2,.25];w[((plan['net'],),u['layer'],u['width'],q['width'],*sorted(((u['x'],u['y']),(q['x'],q['y']))))]+=1
 for q in route:
  if q['route_type']=='via':assert q['via_diameter']==.45 and q['via_hole_diameter']==.3;v[((plan['net'],),q['x'],q['y'],.3,.45,('top','inner1','inner2','bottom'))]+=1
assert len(plan['paths'])>=60 and sum(v.values())>=30
assert A[4]+w==B[4] and A[5]+v==B[5],'Lost/changed/added copper outside authored scope'
oldcad=[x for x in old if x['type']=='cad_component'];newcad=[x for x in new if x['type']=='cad_component'];assert oldcad==newcad,'Unexpected CAD change';cad=json.load(open(R/'dist/oscillator-cluster-rework/cad-verification.json')); inherited=json.load(open(bp.parent/'bounded-core-verification.json'));assert inherited['input_sha256']==hashlib.sha256(bp.read_bytes()).hexdigest() and inherited['CAD_records_exactly_unchanged'] and cad['actual_placed_meshes_loaded']==293 and cad['failed_mesh_loads']==0

checks=json.load(open(d/'independent-checks.json'));ground=json.load(open(d/'ground-islands.json'));audit=json.load(open(d/'inner-via-clearance.json'));accept=json.load(open(d/'acceptance.json'));assert all(x['input_sha256']==sha for x in [checks,ground,audit]);assert accept['phase_candidate_passes'] and accept['selected_nets']==154 and accept['selected_pcb_ports']==755;assert ground['ground_ports']==343 and ground['disconnected_ground_ports']==0 and audit['below_requirement_pairs']==0
oldports={p for e in json.load(open(bp.parent/'independent-checks.json'))['routing'] if e['type']=='pcb_port_not_connected_error' for p in e['pcb_port_ids']};newports={p for e in checks['routing'] if e['type']=='pcb_port_not_connected_error' for p in e['pcb_port_ids']}
assert not newports-oldports,'Regressed previously connected ports'
plane=json.load(open(d/'power-plane-drill-clearance.json'));rail=json.load(open(d/'ctrl-3v3-islands.json'));dc=json.load(open(d/'local-escape-dc.json'));assert all(x['input_sha256']==sha for x in [plane,rail,dc]) and not plane['below_requirement'] and dc['passes_local_budget'];assert rail['rail_ports']==72 and rail['main_component_ports']==64 and rail['disconnected_rail_ports']==8
report={'status':'PASS_BOUNDED_PARTIAL_RAIL_ONLY','input_sha256':sha,'baseline_sha256':hashlib.sha256(bp.read_bytes()).hexdigest(),'added_net':plan['net'],'added_traces':len(plan['paths']),'added_full_stack_vias':sum(v.values()),'track_widths_mm':sorted(set(p['width_mm'] for p in plan['paths'])),'all_previous_wire_via_pad_part_geometry_exact':True,'source_pin_net_graph_part_values_unchanged':True,'all_343_ground_pads_connected':True,'CAD_records_exactly_unchanged':True,'inherited_verified_actual_mesh_count':293,'CAD_verification_baseline_sha256':cad['input_sha256'],'remaining_port_findings':accept['remaining_port_connectivity_findings'],'formerly_unconnected_ports_now_connected':len(oldports-newports),'pending_escape_ports':plan['pending_escape_ports'],'upstream_power_or_charging_enable_changed':False,'main_3v3_component_ports':rail['main_component_ports'],'supply_ports_outside_main_component':rail['disconnected_rail_ports'],'full_3v3_rail_accepted':False,'hardware_accepted':False};(d/'bounded-3v3-verification.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report))
