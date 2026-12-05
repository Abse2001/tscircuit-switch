"""Protect all checked copper and pin/net behavior while adding the input cluster."""
import json,hashlib,copy
from pathlib import Path
from verify_display_relocation_scope import view,board_spec,specs
R=Path(__file__).resolve().parents[1];d=R/'dist/controller-5v';raw=(d/'circuit.json').read_bytes();new=json.loads(raw);p=R/'dist/controller-thermal-ldo/circuit.json';old=json.loads(p.read_bytes());sha=hashlib.sha256(raw).hexdigest();A,B=view(old),view(new)
assert A[:4]==B[:4] and specs(old)==specs(new) and board_spec(old)==board_spec(new),'Changed pads, parts or pin/net behavior'
assert [x for x in old if x['type']=='cad_component']==[x for x in new if x['type']=='cad_component']
newtraces=[t for t in new if t['type']=='pcb_trace' and (t['pcb_trace_id'].startswith('ctrl_sys_5v_') or t['pcb_trace_id'].startswith('ldo_ground_return_'))];assert len(newtraces)==7
newvias=[t for t in new if t['type']=='pcb_via' and (t.get('pcb_trace_id','').startswith('ctrl_sys_5v_') or t.get('pcb_trace_id','').startswith('ldo_ground_return_'))];assert len(newvias)==7
G=view([r for r in new if r['type'] not in ['pcb_trace','pcb_via'] or (r in newtraces or r in newvias)])
assert B[4]==A[4]+G[4] and B[5]==A[5]+G[5],'Changed earlier copper'
assert A[6]==B[6]
for f in ['independent-checks','ground-islands','ctrl-3v3-islands','controller-5v-islands','power-plane-drill-clearance','inner-via-clearance','cad-verification']:
 assert json.load(open(d/(f+'.json')))['input_sha256']==sha,f
accept=json.load(open(d/'acceptance.json'));assert accept['phase_candidate_passes'] and accept['selected_pcb_ports']==835
for f,key,count in [('ground-islands','ground_ports',344),('ctrl-3v3-islands','rail_ports',72),('controller-5v-islands','rail_ports',7)]:
 r=json.load(open(d/(f+'.json')));assert r[key]==r['main_component_ports']==count,f
assert not json.load(open(d/'power-plane-drill-clearance.json'))['below_requirement'];assert json.load(open(d/'inner-via-clearance.json'))['below_requirement_pairs']==0
out={'status':'PASS_LOCAL_GEOMETRY_AND_CONNECTIVITY_ONLY','input_sha256':sha,'baseline_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'added_5V_tracks':6,'added_explicit_GND_return_tracks':1,'added_fullstack_vias':7,'all_existing_copper_preserved':True,'all_parts_pads_and_source_pin_net_behavior_preserved':True,'CTRL_SYS_5V_pads_connected':7,'CTRL_3V3_pads_connected':72,'GND_pads_connected':344,'selected_nets':156,'selected_ports':835,'traces':accept['pcb_traces'],'vias':accept['vias'],'remaining_port_findings':accept['remaining_port_connectivity_findings'],'U110_shared_controller_haptic_current_budget_accepted':False,'startup_accepted':False,'thermal_accepted':False,'hardware_accepted':False}
(d/'bounded-verification.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
