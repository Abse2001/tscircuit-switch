"""Bound the exact alternative; its tiny protection margin is not acceptance."""
from pathlib import Path
import json,hashlib
R=Path(__file__).resolve().parents[1];d=R/'dist/precision-boost-5v';e=R/'evidence/power/precision-boost-5v';raw=(d/'pcb.circuit.json').read_bytes();sha=hashlib.sha256(raw).hexdigest();new=json.loads(raw);old=json.loads((R/'dist/boost-5v/pcb.circuit.json').read_bytes())
expected={'R1940':('RT0603BRB0768KL',68000,'C860482'),'R1941':('RT0603BRD075K23L',5230,'C861485'),'R1942':('RT0603BRB0710KL',10000,'C860067')}
def rows(j,t):return [x for x in j if x['type']==t]
def sources(j):return {x['name']:x for x in rows(j,'source_component')}
A,B=sources(old),sources(new);assert A.keys()==B.keys() and len(B)==23
for name in A:
 if name in expected:
  mpn,value,c=expected[name];assert B[name]['manufacturer_part_number']==mpn and B[name]['resistance']==value and B[name]['supplier_part_numbers']['jlcpcb']==[c]
 else:assert A[name]==B[name],name
for typ in ['source_port','source_trace','source_net','pcb_port','pcb_smtpad','pcb_board']:
 assert rows(old,typ)==rows(new,typ),typ
assert not rows(new,'pcb_trace') and not rows(new,'pcb_via') and not [x for x in new if x['type'].endswith('_error')]
for path in [d/'independent-placement.json',e/'placed-meshes.json',e/'electrical-screen.json']:
 assert json.load(open(path))['input_sha256']==sha
screen=json.load(open(e/'electrical-screen.json'));cad=json.load(open(e/'placed-meshes.json'));assert screen['loop_screen']['all_cases_pass_45deg_and_fc_limit'] and screen['loop_screen']['engineering_corner_cases']==512
assert cad['actual_placed_meshes_loaded']==21 and cad['missing_exact_models']==['U194','R1940']
lo=screen['feedback_screen']['output_low_V'];hi=screen['feedback_screen']['output_high_V'];normal=hi+.05
# 5.2V±0.7% is a mathematical benchmark; no exact supervisor option chosen.
earliest=5.2*.993;latest=5.2*1.007
result={'status':'PASS_SOURCE_PLACEMENT_AND_MODEL_SCREEN_ONLY_NOT_PROTECTION_ACCEPTANCE','input_sha256':sha,'changed_BOM_only':list(expected),'old_boost_parts_pads_pin_nets_board_and_copper_preserved_except_divider_BOM':True,'nominal_output_V':screen['nominal_output_V'],'conditional_static_output_V':[lo,hi],'assumed3A_total_path_ohm':.015,'module_low_with25mV_ripple50mV_droop_V':lo-.12,'assumed5_2V_OV_monitor_fractional_error':.007,'normal_peak_including_allocated_ripple_and_overshoot_V':normal,'earliest_OV_trip_V':earliest,'latest_OV_trip_V':latest,'earliest_trip_minus_normal_peak_V':earliest-normal,'remaining_fault_rise_after_latest_trip_to5_25V_V':5.25-latest,'decision':'REJECT_AS_ROBUST_PROTECTION_SOLUTION: about13uV nuisance margin is overwhelmed by unbounded drift, aging, bias, response and model uncertainty; improve regulation/divider or validated dynamic/path budget. No monitor/switch installed.','nominal_threshold_choice_accepted':False,'all_temperature_aging_bias_bounds_accepted':False,'hardware_accepted':False}
assert 0<result['earliest_trip_minus_normal_peak_V']<.00002
base=json.load(open(R/'evidence/power/boost-5v/checkpoint-manifest.json'))
assert hashlib.sha256((R/'dist/haptic-supply/circuit.json').read_bytes()).hexdigest()==base['carrier_native_unchanged_sha256']
assert hashlib.sha256((R/'dist/boost-5v/pcb.circuit.json').read_bytes()).hexdigest()==base['boost_native_sha256']
(d/'bounded-verification.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
