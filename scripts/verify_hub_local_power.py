"""Prove two rigid cap moves, additive copper, exact logical intent and connectivity."""
from pathlib import Path
import json,hashlib,copy,math
from shapely.affinity import rotate,translate
from analyze_ground_islands import pad_shape
from verify_display_relocation_scope import view,specs,board_spec,equal
R=Path(__file__).resolve().parents[1];d=R/'dist/hub-local-power';oldraw=(R/'dist/contact-rails/circuit.json').read_bytes();old=json.loads(oldraw);raw=(d/'circuit.json').read_bytes();new=json.loads(raw);sha=hashlib.sha256(raw).hexdigest();placement=json.load(open(R/'evidence/power/hub-local-power/placement-plan.json'));assert placement['baseline_sha256']==hashlib.sha256(oldraw).hexdigest()=='a4dacaec71bc99c8880cb5c3dc24b2eb45093b78909e023d18f252b8652544f8'
moves={x['name']:x for x in placement['moves']};assert set(moves)=={'C107','C108'};A,B=view(old),view(new);assert A[2:4]==B[2:4]and specs(old)==specs(new)and board_spec(old)==board_spec(new)
for key,pad in A[0].items():
 if key[0]not in moves:assert equal(pad,B[0][key]),key
 else:
  m=moves[key[0]];expected=translate(rotate(pad_shape(pad),m['new_rotation']-m['old_rotation'],origin=tuple(m['old_xy'])),m['new_xy'][0]-m['old_xy'][0],m['new_xy'][1]-m['old_xy'][1]);assert expected.symmetric_difference(pad_shape(B[0][key])).area<1e-10,key
  ignore={'x','y','ccw_rotation','points'};assert {k:v for k,v in pad.items()if k not in ignore}=={k:v for k,v in B[0][key].items()if k not in ignore}
for name,pc in A[1].items():
 expected=copy.deepcopy(pc)
 if name in moves:
  m=moves[name]
  for key in ['center','footprint_origin']:expected[key]={'x':m['new_xy'][0],'y':m['new_xy'][1]}
  expected['rotation']=m['new_rotation']
 assert equal(expected,B[1][name]),name
# Independent source pin/net audit against the TPS62162 fixed3.3V functions.
cs={x['source_component_id']:x['name']for x in new if x['type']=='source_component'};ns={x['source_net_id']:x['name']for x in new if x['type']=='source_net'};sp={(cs.get(x['source_component_id']),x.get('pin_number')):x['source_port_id']for x in new if x['type']=='source_port'};pn={}
for t in new:
 if t['type']=='source_trace':
  for p in t['connected_source_port_ids']:pn.setdefault(p,set()).update(ns[n]for n in t['connected_source_net_ids'])
for pin,net in {1:'GND',2:'SYS_5V',3:'HUB_SUPPLY_EN',4:'GND',5:'GND',6:'HUB_3V3',7:'HUB_BUCK_SW',8:'HUB_POWER_GOOD',9:'GND'}.items():assert pn[sp[('U15',pin)]]=={net}
for cap,net,pin in [('C107','HUB_1V8_CORE',25),('C108','HUB_1V8_PLL',62)]:
 assert {label for label,p in sp.items()if net in pn.get(p,set())}=={('U10',pin),(cap,1)}
 assert pn[sp[(cap,2)]]=={'GND'}
plans=[json.load(open(R/f))for f in ['evidence/power/usb-port2/paths.json','evidence/power/usb-port2/hub-switch-path.json']];local=json.load(open(R/'evidence/power/hub-local-power/local-paths.json'));clusters=[{'net':'USB_PORT2_VBUS','paths':plans[0]['paths']},{'net':'HUB_BUCK_SW','paths':plans[1]['paths']}]+local['clusters'];expected=copy.deepcopy(old);oldns={x['source_net_id']:x['name']for x in old if x['type']=='source_net'};oldcs={x['source_component_id']:x['name']for x in old if x['type']=='source_component'};oldsp={(oldcs.get(x['source_component_id']),x.get('pin_number')):x['source_port_id']for x in old if x['type']=='source_port'};paths=[]
for c in clusters:
 for i,p in enumerate(c['paths']):
  paths.append(p);port=oldsp[tuple(p['source'])];t=next(t for t in old if t['type']=='source_trace'and port in t.get('connected_source_port_ids',[])and any(oldns[n]==c['net']for n in t['connected_source_net_ids']));tid=c['net']+'_'+str(i);expected.append({'type':'pcb_trace','pcb_trace_id':tid,'source_trace_id':t['source_trace_id'],'route':p['route']})
  for k,v in enumerate(p['route']):
   if v['route_type']=='via':expected.append({'type':'pcb_via','pcb_via_id':tid+'_'+str(k),'pcb_trace_id':tid,'x':v['x'],'y':v['y'],'hole_diameter':v['via_hole_diameter'],'outer_diameter':v['via_diameter'],'layers':['top','inner1','inner2','bottom']})
E=view(expected);assert E[4:6]==B[4:6]and A[6]==B[6];assert len(paths)==6
for f in ['independent-checks','ground-islands','inner-via-clearance','power-plane-drill-clearance','cad-verification','local-dc-screen']:
 assert json.load(open(d/(f+'.json')))['input_sha256']==sha,f
for f,k,n in [('ground-islands','ground_ports',344),('ctrl-3v3-islands','rail_ports',72),('controller-5v-islands','rail_ports',7),('haptic-supply-islands','rail_ports',18),('MODULE_5V-islands','rail_ports',6),('NVME_3V3-islands','rail_ports',9),('HP_3V3-islands','rail_ports',4),('USB_PORT1_VBUS-islands','rail_ports',2),('USB_PORT2_VBUS-islands','rail_ports',2),('HUB_BUCK_SW-islands','rail_ports',2),('HUB_1V8_CORE-islands','rail_ports',2),('HUB_1V8_PLL-islands','rail_ports',2)]:
 r=json.load(open(d/(f+'.json')));assert r['input_sha256']==sha and r[k]==r['main_component_ports']==n,f
accept=json.load(open(d/'acceptance.json'));assert accept['phase_candidate_passes']and accept['selected_nets']==165 and accept['selected_pcb_ports']==882
assert json.load(open(d/'inner-via-clearance.json'))['below_requirement_pairs']==0 and not json.load(open(d/'power-plane-drill-clearance.json'))['below_requirement']
cad=json.load(open(d/'cad-verification.json'));assert cad['actual_placed_meshes_loaded']==292 and len(cad['moved_meshes'])==2
out={'status':'PASS_BOUNDED_LOCAL_POWER_GEOMETRY_ONLY','input_sha256':sha,'baseline_sha256':placement['baseline_sha256'],'added_tracks':6,'added_fullstack_vias':sum(q['route_type']=='via'for p in paths for q in p['route']),'moved_parts_only':['C107','C108'],'logical_source_and_all_other_pads_components_and_prior_copper_exact':True,'all_selected_ports_connected':882,'all_GND_ports_connected':344,'tracks':accept['pcb_traces'],'vias':accept['vias'],'remaining_port_findings':accept['remaining_port_connectivity_findings'],'actual_meshes_loaded':292,'two_moved_actual_meshes_vertex_transforms_checked':True,'missing_exact_CAD':['J30','U62'],'fixed_TPS62162_pin_function_net_audit_passes':True,'internal1V8_domains_have_no_external_loads_added':True,'effective_bypass_C_and_ESR_accepted':False,'regulator_switch_loop_transient_thermal_accepted':False,'SYS5V_source_integrated':False,'folded_panel_and_bottom_cavity_fit_accepted':False,'hardware_accepted':False};(d/'bounded-verification.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
