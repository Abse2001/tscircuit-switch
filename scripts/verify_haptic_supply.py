"""Verify additive haptic supply routing, one ground repair, and unchanged controls."""
from pathlib import Path
import json,hashlib,copy
from verify_display_relocation_scope import view,board_spec,specs
R=Path(__file__).resolve().parents[1];d=R/'dist/haptic-supply';raw=(d/'circuit.json').read_bytes();new=json.loads(raw);bp=R/'dist/controller-5v/circuit.json';old=json.loads(bp.read_bytes());sha=hashlib.sha256(raw).hexdigest();A,B=view(old),view(new)
assert A[:4]==B[:4] and specs(old)==specs(new) and board_spec(old)==board_spec(new),'Changed prior parts/pads/pin nets'
assert [x for x in old if x['type']=='cad_component']==[x for x in new if x['type']=='cad_component']
plan=json.load(open(R/'evidence/controller/haptic-supply/paths.json'));assert plan['baseline_sha256']==hashlib.sha256(bp.read_bytes()).hexdigest() and not plan['pending'] and len(plan['paths'])==17
ground=json.load(open(R/'evidence/controller/haptic-supply/ground-return.json'));assert len(ground['paths'])==1
expected=copy.deepcopy(old);cs={x['source_component_id']:x['name'] for x in old if x['type']=='source_component'};sp={(cs.get(x['source_component_id']),x.get('pin_number')):x['source_port_id'] for x in old if x['type']=='source_port'};ns={x['source_net_id']:x['name'] for x in old if x['type']=='source_net'}
for net,paths in [('HAPTIC_3V3',plan['paths']),('GND',ground['paths'])]:
 for i,p in enumerate(paths):
  port=sp[tuple(p['source'])];t=next(t for t in old if t['type']=='source_trace' and port in t.get('connected_source_port_ids',[]) and any(ns[n]==net for n in t['connected_source_net_ids']));tid='expected_'+net+'_'+str(i);expected.append({'type':'pcb_trace','pcb_trace_id':tid,'source_trace_id':t['source_trace_id'],'route':p['route']})
  for k,v in enumerate(p['route']):
   if v['route_type']=='via':expected.append({'type':'pcb_via','pcb_via_id':tid+'_'+str(k),'pcb_trace_id':tid,'x':v['x'],'y':v['y'],'hole_diameter':v['via_hole_diameter'],'outer_diameter':v['via_diameter'],'layers':['top','inner1','inner2','bottom']})
E=view(expected);assert E[4:6]==B[4:6],'Changed copper outside authored additions';assert A[6]==B[6]
for f in ['independent-checks','ground-islands','ctrl-3v3-islands','controller-5v-islands','haptic-supply-islands','power-plane-drill-clearance','inner-via-clearance','cad-verification','core-dc-screen','haptic-dc-screen']:
 assert json.load(open(d/(f+'.json')))['input_sha256']==sha,f
accept=json.load(open(d/'acceptance.json'));assert accept['phase_candidate_passes'] and accept['selected_nets']==157 and accept['selected_pcb_ports']==853
for f,k,n in [('ground-islands','ground_ports',344),('ctrl-3v3-islands','rail_ports',72),('controller-5v-islands','rail_ports',7),('haptic-supply-islands','rail_ports',18)]:
 r=json.load(open(d/(f+'.json')));assert r[k]==r['main_component_ports']==n
assert json.load(open(d/'inner-via-clearance.json'))['below_requirement_pairs']==0 and not json.load(open(d/'power-plane-drill-clearance.json'))['below_requirement']
c=json.load(open(d/'cad-verification.json'));assert c['actual_placed_meshes_loaded']==292 and c['failed_mesh_loads']==0
out={'status':'PASS_ADDITIVE_LOCAL_GEOMETRY_ONLY','input_sha256':sha,'baseline_sha256':plan['baseline_sha256'],'added_haptic_supply_tracks':17,'added_GND_return_tracks':1,'added_fullstack_vias':13,'all_existing_copper_preserved':True,'all_parts_pads_CAD_and_source_pin_net_behavior_preserved':True,'MCU_clock_controls_and_existing_REG_bypass_unchanged':True,'GND_pads_connected':344,'CTRL_3V3_pads_connected':72,'CTRL_SYS_5V_pads_connected':7,'HAPTIC_3V3_pads_connected':18,'selected_nets':157,'selected_ports':853,'traces':accept['pcb_traces'],'vias':accept['vias'],'remaining_port_findings':accept['remaining_port_connectivity_findings'],'actual_placed_CAD_meshes':292,'missing_exact_CAD':['J30','U62'],'actuators_and_connectors_qualified':False,'startup_and_combined_load_qualified':False,'hardware_accepted':False};(d/'bounded-verification.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
