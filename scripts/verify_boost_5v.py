"""Static net/pin/value/isolation proof; deliberately does not qualify power operation."""
from pathlib import Path
import json,hashlib,collections
R=Path(__file__).resolve().parents[1];d=R/'dist/boost-5v';raw=(d/'pcb.circuit.json').read_bytes();j=json.loads(raw);sha=hashlib.sha256(raw).hexdigest();cs={x['source_component_id']:x for x in j if x['type']=='source_component'};assert len(cs)==23
names={x['name']:x for x in cs.values()};ns={x['source_net_id']:x['name'] for x in j if x['type']=='source_net'};pn=collections.defaultdict(set)
for t in j:
 if t['type']=='source_trace':
  for p in t['connected_source_port_ids']:pn[p].update(ns[n] for n in t['connected_source_net_ids'])
ports={(cs[p['source_component_id']]['name'],p.get('pin_number')):pn[p['source_port_id']] for p in j if p['type']=='source_port'}
expected={1:'B5_FB',2:'B5_COMP',3:'GND',4:'B5_SW',5:'B5_RAW_OUTPUT_REVIEW',6:'B5_START_PERMIT_REVIEW',7:'B5_SYS_1S_BOUNDARY',8:'B5_BST',9:'B5_SW',10:'GND',11:'B5_VCC'}
for pin,net in expected.items():assert ports[('U194',pin)]=={net},(pin,ports[('U194',pin)])
assert names['U194']['manufacturer_part_number']=='TPS61288LRQQR'
assert names['L194']['manufacturer_part_number']=='104CDMCCDS-2R2MC' and abs(names['L194']['inductance']-2.2e-6)<1e-12
assert ports[('L194',1)]=={'B5_SYS_1S_BOUNDARY'} and ports[('L194',2)]=={'B5_SW'}
for ref,value,a,b in [('C1940',10e-6,'B5_SYS_1S_BOUNDARY','GND'),('C1941',.1e-6,'B5_SYS_1S_BOUNDARY','GND'),('C1942',2.2e-6,'B5_VCC','GND'),('C1943',.1e-6,'B5_BST','B5_SW'),('C1960',10e-9,'B5_COMP_SERIES','GND'),('C1961',10e-9,'B5_COMP_SERIES','GND')]+[(f'C{i}',22e-6,'B5_RAW_OUTPUT_REVIEW','GND') for i in range(1944,1954)]:
 assert abs(names[ref]['capacitance']-value)<1e-12 and ports[(ref,1)]=={a} and ports[(ref,2)]=={b},ref
for ref,value,a,b in [('R1940',68000,'B5_RAW_OUTPUT_REVIEW','B5_FB_TOP_MID'),('R1941',6200,'B5_FB_TOP_MID','B5_FB'),('R1942',10000,'B5_FB','GND'),('R1943',10000,'B5_COMP','B5_COMP_SERIES'),('R1944',100000,'B5_START_PERMIT_REVIEW','GND')]:
 assert names[ref]['resistance']==value and ports[(ref,1)]=={a} and ports[(ref,2)]=={b},ref
assert not {'SYS_5V','MODULE_5V','AON_3V3','VBAT','VBUS'}.intersection(ns.values()),'Connected unqualified study to carrier/raw boundary'
assert not [x for x in j if x['type']=='pcb_trace'] and not [x for x in j if x['type']=='pcb_via']
assert not [x for x in j if x['type'].endswith('_error')]
board=next(x for x in j if x['type']=='pcb_board')
carrier_board=next(x for x in json.loads((R/'dist/haptic-supply/circuit.json').read_text()) if x['type']=='pcb_board')
for key in ['thickness','num_layers','material','allow_blind_and_buried_vias','min_trace_width','min_via_hole_diameter','min_via_pad_diameter','min_via_hole_edge_to_via_hole_edge_clearance','min_via_edge_to_pad_edge_clearance','min_trace_to_hole_edge_clearance','min_trace_to_pad_edge_clearance','min_pad_edge_to_pad_edge_clearance','min_plated_hole_drill_edge_to_drill_edge_clearance','min_board_edge_clearance']:
 assert board[key]==carrier_board[key],(key,board[key],carrier_board[key])

for f in ['independent-placement.json']:
 r=json.load(open(d/f));assert r['input_sha256']==sha and not r['errors']
r=json.load(open(R/'evidence/power/boost-5v/electrical-screen.json'));assert r['input_sha256']==sha and r['loop_screen']['RC_ohm']==10000 and r['loop_screen']['Cc_F']==20e-9 and r['loop_screen']['all_cases_pass_45deg_and_fc_limit']
cad=json.load(open(R/'evidence/power/boost-5v/placed-meshes.json'));assert cad['input_sha256']==sha and cad['actual_placed_meshes_loaded']==22 and cad['missing_exact_models']==['U194']
carrier=R/'dist/haptic-supply/circuit.json';assert hashlib.sha256(carrier.read_bytes()).hexdigest()=='3adfe47d2b0e3f5d88edbfe27642e8a8943f9f43ad0a418e738764c608dd79f0'
out={'status':'PASS_STATIC_PIN_VALUE_PLACEMENT_AND_ISOLATION_ONLY','pcb_input_sha256':sha,'schematic_input_sha256':hashlib.sha256((d/'schematic.circuit.json').read_bytes()).hexdigest(),'components':23,'TPS61288_manufacturer_pin_functions_checked':True,'bootstrap_capacitor_BST_to_SW_not_GND':True,'VCC_is_regulator_output_with_2_2uF':True,'feedback_nominal_V':r['nominal_output_V'],'compensation_R_ohm':10000,'compensation_C_F':20e-9,'start_input_default_100k_to_GND':True,'carrier_native_unchanged':True,'actual_fixture_meshes_loaded':22,'missing_exact_models':['U194/TPS61288LRQQR'],'routes':0,'fabrication_rule_baseline_matches_carrier':True,'full_supplier_land_and_assembly_qualification_accepted':False,'power_layout_accepted':False,'SYS5V_source_integrated':False,'output_disconnect_accepted':False,'battery_and_input_path_accepted':False,'dynamic_voltage_gain_margin_and_thermal_accepted':False,'whole_board_load_budget_accepted':False,'hardware_accepted':False};(d/'static-verification.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
