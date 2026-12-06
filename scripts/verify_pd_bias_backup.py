"""Additive graph, conditional backup ceiling and nominal-simulation guards."""
from pathlib import Path
from itertools import product
import json,hashlib
R=Path(__file__).resolve().parents[1];D=R/'dist/pd-bias-backup';E=R/'evidence/usb-pd/bias-backup';load=lambda p:json.loads(p.read_text())
raw=(D/'pcb.circuit.json').read_bytes();sha=hashlib.sha256(raw).hexdigest();new=json.loads(raw);old=load(R/'dist/pd-independent-control/pcb.circuit.json')
assert not any(x['type'].endswith('_error')for x in new)
for typ in ['source_component','source_port','source_net','source_trace','pcb_component','pcb_port','pcb_smtpad','cad_component','pcb_board']:
 a={x[typ+'_id']:x for x in old if x['type']==typ};b={x[typ+'_id']:x for x in new if x['type']==typ}
 assert all(b.get(k)==v for k,v in a.items()),typ+' retained records changed'
def graph(j):
 cs={x['source_component_id']:x for x in j if x['type']=='source_component'};ns={x['source_net_id']:x['name']for x in j if x['type']=='source_net'};sp={x['source_port_id']:x for x in j if x['type']=='source_port'}
 return {c['name']:c for c in cs.values()},{(cs[p['source_component_id']]['name'],p['pin_number']):{ns[n]for t in j if t['type']=='source_trace'and pid in t.get('connected_source_port_ids',[])for n in t.get('connected_source_net_ids',[])}for pid,p in sp.items()}
parts,ports=graph(new);assert len(parts)==27 and sum(x['type']=='pcb_smtpad'for x in new)==67
for ref,pin,net in [('U201',1,'INPUT_BACKUP_REF_SENSE'),('U201',2,'INPUT_BIAS_1V41_REVIEW'),('U201',3,'GND'),('R2020',1,'INPUT_BIAS_1V41_REVIEW'),('R2020',2,'INPUT_BACKUP_REF_SENSE'),('R2021',1,'INPUT_BACKUP_REF_SENSE'),('R2021',2,'GND')]:assert ports[(ref,pin)]=={net}
assert parts['U201']['manufacturer_part_number']=='TLV431AIDBZR'and parts['R2020']['resistance']==parts['R2021']['resistance']==100000
t=.01+65*100e-6
values=[v*(1+rt/rb)+i*rt for v,rt,rb,i in product([1.215-.010,1.265+.010],[100000*(1-t),100000*(1+t)],[100000*(1-t),100000*(1+t)],[0,.9e-6])]
parent=load(R/'evidence/usb-pd/independent-control/dc-review.json');low,high=min(values),max(values);assert high<3.6 and low>max(parent['bias_V'])
extra_off_load=max(parent['bias_V'])/(2*100000*(1-t))+10e-6
normal_min_cathode=parent['ranges']['reference_cathode_A'][0]-extra_off_load
assert normal_min_cathode>.0001
sim=load(E/'spice-review.json');assert sim['input_sha256']==sha
cases={c['name']:c for c in sim['cases']};assert len(cases)==13
assert cases['primary_open_without_backup']['max_logic_VCC_V']>3.6
assert cases['primary_open_20V']['max_bias_V']<3.6 and cases['primary_open_20V']['max_logic_VCC_V']<3.6
for name,c in cases.items():
 if name=='primary_open_without_backup'or c.get('diagnostic_not_current_design'):continue
 assert c['max_logic_VCC_V']<3.6 and not c['simulation_log_has_convergence_warning'],name
for name in ['primary_short_20V','backup_short_20V','input_removed_20V']:assert cases[name]['last_logic_VCC_V']<.1,name
out={'status':'PASS_ADDITIVE_BACKUP_GRAPH_AND_LIMITED_NOMINAL_REFERENCE_SIMULATIONS','input_sha256':sha,'parts':27,'pads':67,'all_previous_24_part_records_pads_pin_graph_CAD_and_board_exact':True,'conditional_backup_steady_ceiling_V':[low,high],'conditional_normal_min_primary_cathode_A_with_10uA_extra_backup_leakage_hypothesis':normal_min_cathode,'nominal_fault_with_backup_max_logic_VCC_V':cases['primary_open_20V']['max_logic_VCC_V'],'negative_control_without_backup_max_logic_VCC_V':cases['primary_open_without_backup']['max_logic_VCC_V'],'simulation_scenarios_including_diagnostics':13,'nominal_cases_are_tolerance_or_hardware_proof':False,'extra_backup_off_leakage_hypothesis_qualified':False,'full_logic_eFuse_PD_transient_model_used':False,'all_single_fault_fail_closed_operation_accepted':False,'reference_temperature_stability_fault_and_hardware_accepted':False,'carrier_installed':False,'order_ready':False,'goal_status':'ACTIVE'}
(E/'verification.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
