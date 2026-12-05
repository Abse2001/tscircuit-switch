"""Prove additive USB power/control copper and every prior geometry/connectivity guard."""
import copy, hashlib, json, gzip
from pathlib import Path
from verify_display_relocation_scope import view, specs, board_spec
R=Path(__file__).resolve().parents[1];d=R/'dist/hub-control-escape'
oldraw=(R/'dist/usb-remaining-branches/circuit.json').read_bytes();old=json.loads(oldraw)
raw=(d/'circuit.json').read_bytes();new=json.loads(raw);sha=hashlib.sha256(raw).hexdigest()
p=json.load(open(R/'evidence/power/hub-control-escape/complete-paths.json'))
assert hashlib.sha256(oldraw).hexdigest()==p['baseline_sha256']=='44cb4d75469c1c6207504dbee2d826167122c82fd40b0c46caa7b6a6c51d5e60'
assert not p['unrouted_count'] and len(p['paths'])==10
A,B=view(old),view(new);assert A[:4]==B[:4] and A[6]==B[6] and specs(old)==specs(new) and board_spec(old)==board_spec(new)
assert [x for x in old if x['type']=='cad_component']==[x for x in new if x['type']=='cad_component']
ns={x['name']:x['source_net_id']for x in old if x['type']=='source_net'}
removed=set(p['removed_parent_tracks']); assert removed=={'saved_phase_null_0_1','saved_phase_null_0_0'}
expected=copy.deepcopy([x for x in old if not(x['type']=='pcb_trace' and x['pcb_trace_id'] in removed) and not(x['type']=='pcb_via' and x.get('pcb_trace_id') in removed)])
g=json.load(open(R/'evidence/power/hub-control-escape/restoration-paths.json'));assert len(g['paths'])==5
assert hashlib.sha256(gzip.decompress((R/'evidence/power/hub-control-escape/after-first-restoration.circuit.json.gz').read_bytes())).hexdigest()==g['secondary_feedback_input_sha256']=='5d4e214c52206b3f912a23a20ad8ac1748edb726c83763ff41dd912a50a71cde'
for i,path in enumerate(p['paths']+g['paths']):
 tid='expected-module3v3-'+str(i)
 expected.append({'type':'pcb_trace','pcb_trace_id':tid,'source_trace_id':ns[path.get('net','GND')],'route':path['route']})
 for k,v in enumerate(path['route']):
  if v['route_type']=='via':expected.append({'type':'pcb_via','pcb_via_id':tid+'-'+str(k),'pcb_trace_id':tid,'x':v['x'],'y':v['y'],'hole_diameter':v['via_hole_diameter'],'outer_diameter':v['via_diameter'],'layers':['top','inner1','inner2','bottom']})
assert view(expected)[4:6]==B[4:6],'Unexpected or lost copper'
for name in ['independent-checks','ground-islands','inner-via-clearance','power-plane-drill-clearance','cad-verification','reference-audit','display-connector-verification','dual-module-controls','clock-reference-audit']:
 assert json.load(open(d/(name+'.json')))['input_sha256']==sha,name
for name,count in [('ground-islands',346),('ctrl-3v3-islands',72),('controller-5v-islands',7),('haptic-supply-islands',18)]+[(n+'-islands',v) for n,v in {'MODULE_5V':6,'NVME_3V3':9,'HP_3V3':4,'USB_PORT1_VBUS':2,'USB_PORT2_VBUS':2,'HUB_BUCK_SW':2,'HUB_1V8_CORE':2,'HUB_1V8_PLL':2,'HUB_XTAL1':4,'HUB_XTAL2':4,'HUB_3V3':31,'CTRL_CORE_1V1':6,'CTRL_HAPTIC_ENABLE':4,'CTRL_ADC_RIGHT_X':3,'MODULE_3V3':9,'USB_PORT3_VBUS':6,'USB_PORT7_VBUS':3,'AUDIO_XTI':4,'AUDIO_XTO':4,'USB_PORT4_VBUS':2,'USB_PORT5_VBUS':2,'USB_PORT6_VBUS':2,'USB_PORT6_POWER_EN':3,'USB_PORT6_OVERCURRENT_N':3,'USB_PORT7_POWER_EN':3,'USB_PORT7_OVERCURRENT_N':3}.items()]:
 report=json.load(open(d/(name+'.json')));assert report['input_sha256']==sha and report['main_component_ports']==count and report.get('rail_ports',report.get('ground_ports'))==count,name
accept=json.load(open(d/'acceptance.json'));assert accept['phase_candidate_passes'] and accept['selected_nets']==184 and accept['selected_pcb_ports']==975
vias=sum(v['route_type']=='via'for x in p['paths']+g['paths']for v in x['route'])
assert accept['pcb_traces']==498 and accept['vias']==488+vias
assert json.load(open(d/'inner-via-clearance.json'))['below_requirement_pairs']==0
assert not json.load(open(d/'power-plane-drill-clearance.json'))['below_requirement']
cad=json.load(open(d/'cad-verification.json'));assert cad['actual_placed_meshes_loaded']==295 and cad['all_existing_CAD_records_exact']
reference=json.load(open(d/'reference-audit.json'));prior=json.load(open(R/'dist/usb-remaining-branches/reference-audit.json'))
for layer in ['top','bottom']:
 assert reference['by_layer'][layer]['without_adjacent_main_GND_mm']<=prior['by_layer'][layer]['without_adjacent_main_GND_mm']+1e-7,'Worsened USB reference'
clock=json.load(open(d/'clock-reference-audit.json')); previous_clock=json.load(open(R/'dist/usb-remaining-branches/clock-reference-audit.json'))
assert clock['eligible_ground_vias_attached_to_main_pours']>=previous_clock['eligible_ground_vias_attached_to_main_pours']
assert {k:v for k,v in clock.items()if k not in ['input_sha256','eligible_ground_vias_attached_to_main_pours']}=={k:v for k,v in previous_clock.items()if k not in ['input_sha256','eligible_ground_vias_attached_to_main_pours']},'Changed existing audio clock reference coverage'
report={'status':'PASS_BOUNDED_HUB_CONTROL_TWO_STRAP_REWORK','input_sha256':sha,'baseline_sha256':p['baseline_sha256'],'all_other_parts_pads_placements_pinout_CAD_tracks_vias_exact':True,'replaced_parent_tracks':sorted(removed),'new_tracks':15,'net_added_tracks':13,'added_fullstack_vias':vias,'net_added_fullstack_vias':vias-2,'tracks':accept['pcb_traces'],'vias':accept['vias'],'remaining_findings':accept['remaining_port_connectivity_findings'],'selected_nets':184,'selected_ports_connected':975,'new_control_ports_connected':12,'all_GND_ports_connected':346,'supplier_meshes_loaded':295,'missing_exact_CAD':['J30','U62'],'module_voltage_current_sequence_and_PDN_accepted':False,'manufacturing_ready':False}
(d/'bounded-verification.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
