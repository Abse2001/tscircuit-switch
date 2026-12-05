"""Prove additive contact copper, prior connectivity and unchanged hardware intent."""
from pathlib import Path
import json,hashlib,copy
from verify_display_relocation_scope import view,board_spec,specs
R=Path(__file__).resolve().parents[1];d=R/'dist/contact-rails';raw=(d/'circuit.json').read_bytes();new=json.loads(raw);oldraw=(R/'dist/haptic-supply/circuit.json').read_bytes();old=json.loads(oldraw);sha=hashlib.sha256(raw).hexdigest();plan=json.load(open(R/'evidence/power/contact-rails/paths.json'));assert plan['baseline_sha256']==hashlib.sha256(oldraw).hexdigest()=='3adfe47d2b0e3f5d88edbfe27642e8a8943f9f43ad0a418e738764c608dd79f0'
A,B=view(old),view(new);assert A[:4]==B[:4] and specs(old)==specs(new) and board_spec(old)==board_spec(new)
assert [x for x in old if x['type']=='cad_component']==[x for x in new if x['type']=='cad_component']
expected=copy.deepcopy(old);cs={x['source_component_id']:x['name'] for x in old if x['type']=='source_component'};sp={(cs.get(x['source_component_id']),x.get('pin_number')):x['source_port_id'] for x in old if x['type']=='source_port'};ns={x['source_net_id']:x['name'] for x in old if x['type']=='source_net'};paths=[]
for c in plan['clusters']:
 if c['pending']:continue
 for i,p in enumerate(c['paths']):
  paths.append(p);port=sp[tuple(p['source'])];t=next(t for t in old if t['type']=='source_trace' and port in t.get('connected_source_port_ids',[]) and any(ns[n]==c['net'] for n in t['connected_source_net_ids']));tid=c['net']+'_'+str(i);expected.append({'type':'pcb_trace','pcb_trace_id':tid,'source_trace_id':t['source_trace_id'],'route':p['route']})
  for k,v in enumerate(p['route']):
   if v['route_type']=='via':expected.append({'type':'pcb_via','pcb_via_id':tid+'_'+str(k),'pcb_trace_id':tid,'x':v['x'],'y':v['y'],'hole_diameter':v['via_hole_diameter'],'outer_diameter':v['via_diameter'],'layers':['top','inner1','inner2','bottom']})
E=view(expected);assert E[4:6]==B[4:6] and A[6]==B[6];assert len(paths)==17
reports=['independent-checks','ground-islands','ctrl-3v3-islands','controller-5v-islands','haptic-supply-islands','power-plane-drill-clearance','inner-via-clearance','cad-verification','contact-rail-dc-screen']
for f in reports:assert json.load(open(d/(f+'.json')))['input_sha256']==sha,f
for f,key,count in [('ground-islands','ground_ports',344),('ctrl-3v3-islands','rail_ports',72),('controller-5v-islands','rail_ports',7),('haptic-supply-islands','rail_ports',18),('MODULE_5V-islands','rail_ports',6),('NVME_3V3-islands','rail_ports',9),('HP_3V3-islands','rail_ports',4),('USB_PORT1_VBUS-islands','rail_ports',2)]:
 r=json.load(open(d/(f+'.json')));assert r['input_sha256']==sha and r[key]==r['main_component_ports']==count
accept=json.load(open(d/'acceptance.json'));assert accept['phase_candidate_passes'] and accept['selected_nets']==161 and accept['selected_pcb_ports']==874
assert json.load(open(d/'inner-via-clearance.json'))['below_requirement_pairs']==0 and not json.load(open(d/'power-plane-drill-clearance.json'))['below_requirement']
cad=json.load(open(d/'cad-verification.json'));assert cad['actual_placed_meshes_loaded']==292 and cad['failed_mesh_loads']==0
out={'status':'PASS_ADDITIVE_CONTACT_AND_BYPASS_ROUTING_GEOMETRY_ONLY','input_sha256':sha,'baseline_sha256':plan['baseline_sha256'],'new_tracks':17,'new_fullstack_vias':4,'all_prior_parts_pads_source_ports_pin_nets_CAD_and_tracks_vias_exact':True,'USB_haptic_escape_trials_applied':False,'prior344_GND_72_CTRL3V3_7_CTRL5V_18_HAPTIC3V3_pads_connected':True,'new_contact_and_bypass_ports_connected':21,'selected_nets':161,'selected_ports':874,'tracks':accept['pcb_traces'],'vias':accept['vias'],'remaining_port_findings':accept['remaining_port_connectivity_findings'],'actual_carrier_meshes_loaded':292,'missing_exact_CAD':['J30','U62'],'new_upstream_power_sources_added':False,'MODULE5V_NVME3V3_and_HP3V3_regulation_and_load_qualification_accepted':False,'USB_PORT2_VBUS_bypass_routed':False,'hardware_accepted':False};(d/'bounded-verification.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
