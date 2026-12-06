"""Connectivity/geometry checkpoint; explicitly blocks USB reference/SI acceptance."""
from pathlib import Path
import json,hashlib,math
R=Path(__file__).resolve().parents[1];D=R/'dist/module-usb-pair-initial';B=R/'dist/outer-drill-repair';E=R/'evidence/controller/module-usb-pair';load=lambda p:json.loads(p.read_text());raw=(D/'circuit.json').read_bytes();sha=hashlib.sha256(raw).hexdigest()
for name in ['scope-verification','native-build','independent-checks','ground-islands','ctrl-3v3-islands','module-usb-reference-audit','reference-audit','clock-reference-audit','hub-upstream-reference-audit','controller-clock-reference-audit','cad-verification','outer-via-drill-clearance','inner-via-clearance','power-plane-drill-clearance']:
 assert load(D/(name+'.json'))['input_sha256']==sha,name
scope=load(D/'scope-verification.json');native=load(D/'native-build.json');assert native['tracks']==551 and native['vias']==596 and native['port_findings']==264 and not native['hard_errors'];assert scope['preserved_tracks']==548
checks=load(D/'independent-checks.json');hard=[q for q in checks['routing']+checks['placement']if q['type'].endswith('_error')and q['type']!='pcb_port_not_connected_error'];assert not hard
acc=load(D/'acceptance.json');assert acc['phase_candidate_passes']and acc['selected_nets']==192 and acc['selected_pcb_ports']==992 and not acc['selected_unconnected_ports'];assert acc['remaining_port_connectivity_findings']==264
assert load(D/'ground-islands.json')['main_component_ports']==346 and load(D/'ctrl-3v3-islands.json')['main_component_ports']==72
partition=lambda q:sorted(sorted(p['label']for p in g['ports'])for g in q['groups']if g['ports'])
for n in ['SYS_5V','AON_3V3','HUB_3V3','MODULE_3V3','USB_MUX_OE_N','USB_MUX_SELECT_RECOVERY']:
 q=load(D/(n+'-islands.json'));assert q['input_sha256']==sha;old=load((E/('baseline-'+n+'-islands.json'))if n.startswith('USB_MUX_')else B/(n+'-islands.json'));assert partition(q)==partition(old),n
for n in ['USB_HOST_N','USB_HOST_P']:
 q=load(D/(n+'-islands.json'));assert q['input_sha256']==sha and q['main_component_ports']==2 and q['rail_port_components']==1,n
outer=load(D/'outer-via-drill-clearance.json');assert not outer['findings']and not outer['unresolved_via_nets']and outer['baseline_findings']==0
assert not load(D/'inner-via-clearance.json')['below_requirement_pairs']and not load(D/'power-plane-drill-clearance.json')['below_requirement']
for name in ['reference-audit','clock-reference-audit','hub-upstream-reference-audit','controller-clock-reference-audit']:
 a=load(B/(name+'.json'));b=load(D/(name+'.json'));assert len(a['paths'])==len(b['paths']),name
 for u,v in zip(a['paths'],b['paths']):
  assert u['net']==v['net']and len(u['segments'])==len(v['segments'])
  for s,t in zip(u['segments'],v['segments']):
   for metric in ['centerline_without_connected_adjacent_GND_mm','copper_sweep_outside_adjacent_GND_mm2','without_adjacent_GND_outside_own_transition_disks_mm']:
    assert t[metric]<=s[metric]+1e-7,(name,u['net'],metric,s[metric],t[metric])
cad=load(D/'cad-verification.json');assert cad['actual_placed_meshes_loaded']==295 and cad['failed_mesh_loads']==0 and set(cad['missing_exact_models'])=={'J30','U62'}and not cad['moved_R501_model_AABB_overlaps']
ref=load(D/'module-usb-reference-audit.json');assert ref['by_layer']['bottom']['without_adjacent_main_GND_outside_own_transition_disks_mm']>1
j=json.loads(raw);lengths={}
for t in j:
 if t['type']=='pcb_trace'and t['pcb_trace_id'].startswith('module_usb_pair_'):
  lengths[t['pcb_trace_id']]=sum(math.dist((a['x'],a['y']),(b['x'],b['y']))for a,b in zip(t['route'],t['route'][1:])if a['route_type']==b['route_type']=='wire'and a['layer']==b['layer'])
out={'status':'PASS_CONNECTIVITY_GEOMETRY_CAD_USB_REFERENCE_REPAIR_REQUIRED','input_sha256':sha,'tracks':551,'vias':596,'remaining_findings':264,'selected_nets':192,'selected_ports':992,'GND_connected_pads':346,'CTRL_supply_connected_pads':72,'preserved_tracks':548,'replaced_select_tracks':1,'new_signal_tracks':2,'old_via_geometry_preserved':591,'new_signal_vias':4,'new_DC_GND_vias':1,'actual_meshes_loaded':295,'missing_exact_CAD':cad['missing_exact_models'],'old_supply_control_partitions_preserved':True,'old_USB_audio_and_clock_reference_geometry_not_worse':True,'outer_inner_plane_drill_findings':0,'new_pair_length_mm':lengths,'new_pair_unreferenced_centerline_outside_own_0p45mm_zones_mm':{l:q['without_adjacent_main_GND_outside_own_transition_disks_mm']for l,q in ref['by_layer'].items()},'warnings':checks['counts'],'USB_reference_SI_full_DFM_and_hardware_accepted':False,'order_ready':False,'goal_status':'ACTIVE'};(D/'candidate-verification.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
