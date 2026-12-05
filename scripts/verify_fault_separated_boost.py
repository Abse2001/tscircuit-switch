"""Verify isolated retune and unchanged real carrier; no fault/power acceptance."""
from pathlib import Path
import json,hashlib
R=Path(__file__).resolve().parents[1];d=R/'dist/fault-separated-boost';e=R/'evidence/power/fault-separated-boost';raw=(d/'pcb.circuit.json').read_bytes();sha=hashlib.sha256(raw).hexdigest();new=json.loads(raw);oldraw=(R/'dist/precision-boost-5v/pcb.circuit.json').read_bytes();old=json.loads(oldraw)
def rows(j,t):return [x for x in j if x['type']==t]
A={x['name']:x for x in rows(old,'source_component')};B={x['name']:x for x in rows(new,'source_component')};assert A.keys()==B.keys()and len(B)==23
for n in A:
 if n=='R1941':assert B[n]['resistance']==5760 and B[n]['manufacturer_part_number']=='RT0603BRD075K76L'and B[n]['supplier_part_numbers']['jlcpcb']==['C861489']
 else:assert A[n]==B[n],n
for t in ['source_port','source_trace','source_net','pcb_port','pcb_smtpad','pcb_board']:assert rows(old,t)==rows(new,t),t
assert not rows(new,'pcb_trace')and not rows(new,'pcb_via')and not [x for x in new if x['type'].endswith('_error')]
for path in [d/'independent-placement.json',e/'placed-meshes.json',e/'electrical-screen.json',e/'separated-limits.json']:assert json.load(open(path))['input_sha256']==sha,path
cad=json.load(open(e/'placed-meshes.json'));assert cad['actual_placed_meshes_loaded']==21 and cad['missing_exact_models']==['U194','R1940']and cad['failed_mesh_loads']==0
screen=json.load(open(e/'electrical-screen.json'));assert screen['loop_screen']['engineering_corner_cases']==512 and screen['loop_screen']['all_cases_pass_45deg_and_fc_limit']
limits=json.load(open(e/'separated-limits.json'));assert limits['normal_operation_requirement_V']==[4.75,5.25]and limits['power_good_and_fault_trip_thresholds_must_not_be_conflated']and not limits['protection_installed']
assert hashlib.sha256((R/'dist/usb-audio-supply-clock/circuit.json').read_bytes()).hexdigest()=='ce519b6fb57a7d844fc315e541d5659c3950225c8a68b8992f36a57876ab766e'
assert hashlib.sha256(oldraw).hexdigest()=='25c3ef07d0bdedfb8a1234ebb35f42bf2eb930edcf60718352a67946de1c9a00'
ledger=json.load(open(R/'evidence/power/carrier-ledger/topology.json'));assert ledger['input_sha256']=='ce519b6fb57a7d844fc315e541d5659c3950225c8a68b8992f36a57876ab766e'and not ledger['load_budget_complete']and not ledger['unknown_loads_treated_as_zero']
normal=next(x for x in limits['normal_operation_cases']if x['assumed_load_A']==3 and x['assumed_total_series_path_ohm']==.015)
assert normal['arithmetic_inside4p75_to5p25_V']
out={'status':'PASS_ISOLATED_RETUNE_SCOPE_CAD_AND_CONDITIONAL_SCREEN_ONLY','input_sha256':sha,'parent_precision_fixture_sha256':hashlib.sha256(oldraw).hexdigest(),'carrier_native_unchanged_sha256':ledger['input_sha256'],'changed_BOM_only':['R1941'],'other_parts_ports_pad_geometry_pin_nets_board_and_zero_copper_exact':True,'components':23,'tracks':0,'vias':0,'actual_meshes_loaded':21,'missing_exact_models':['U194','R1940'],'nominal_output_V':screen['nominal_output_V'],'conditional_static_output_V':[limits['conditional_static_regulation_V'][0],limits['conditional_static_regulation_V'][1]],'conditional3A15mOhm_normal_output_window_V':[normal['minimum_V_with_allocated_ripple_and_droop'],normal['maximum_V_with_allocated_ripple_and_overshoot']],'loop_model_corners_passed':512,'capacitor_bias_drift_aging_dynamic_and_all_corner_bounds_accepted':False,'protection_installed_or_accepted':False,'whole_carrier_load_budget_accepted':False,'manufacturing_ready':False,'hardware_accepted':False}
(d/'bounded-verification.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
