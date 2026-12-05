"""Bounded routing milestone guards; does not accept the USB reference/channel."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[1];D=R/'dist/audio-upstream-pullup';B=R/'dist/audio-usb-pair';raw=(D/'circuit.json').read_bytes();sha=hashlib.sha256(raw).hexdigest();v=json.loads((D/'bounded-verification.json').read_text());assert v['input_sha256']==sha and v['tracks']==544 and v['vias']==555 and v['remaining_findings']==280
for name in ['independent-checks','cad-verification','dual-module-controls','display-connector-verification','inner-via-clearance','power-plane-drill-clearance','reference-audit','clock-reference-audit']:
 p=json.loads((D/(name+'.json')).read_text());assert p['input_sha256']==sha,name
p=json.loads((D/'acceptance.json').read_text());assert p['phase_candidate_passes']and p['selected_nets']==188 and p['selected_pcb_ports']==984 and not p['selected_unconnected_ports']
def partition(j):return sorted(sorted(p['label']for p in g['ports'])for g in j['groups']if g['ports'])
for net,count in [('HUB_3V3',31),('USB_PORT4_OVERCURRENT_N',3),('HUB_STRAP_48',2),('USB_PORT3_N',2),('USB_PORT3_P',3)]:
 p=json.loads((D/(net+'-islands.json')).read_text());assert p['input_sha256']==sha and p['main_component_ports']==p['rail_ports']==count
 if(B/(net+'-islands.json')).exists():assert partition(p)==partition(json.loads((B/(net+'-islands.json')).read_text())),net
for net,groups in [('SYS_5V',7),('AON_3V3',2)]:
 p=json.loads((D/(net+'-islands.json')).read_text());assert p['input_sha256']==sha and p['rail_port_components']==groups
 assert partition(p)==partition(json.loads((B/(net+'-islands.json')).read_text())),net+' old physical trees changed'
for name in ['reference-audit.json','clock-reference-audit.json']:
 a=json.loads((B/name).read_text());b=json.loads((D/name).read_text())
 assert{f:x for f,x in a.items()if f!='input_sha256'}=={f:x for f,x in b.items()if f!='input_sha256'},name+' original checked reference changed'
cad=json.loads((D/'cad-verification.json').read_text());assert cad['actual_placed_meshes_loaded']==295 and cad['failed_mesh_loads']==0 and cad['missing_exact_models']==['J30','U62']and cad['all_existing_CAD_records_exact']
drill=json.loads((D/'inner-via-clearance.json').read_text());pour=json.loads((D/'power-plane-drill-clearance.json').read_text());assert not drill['below_requirement_pairs']and not pour['below_requirement'];assert drill['minimum_nearby_clearance_mm']>=.2-1e-8 and pour['minimum_mm']>=.2-1e-8
floating={}
for name in ['ground-islands.json','ctrl-3v3-islands.json']:
 floating[name]={}
 for label,d in [('before',B),('after',D)]:floating[name][label]=len([g for g in json.loads((d/name).read_text())['groups']if not g['ports']])
out={**v,'status':'PASS_BOUNDED_ROUTING_WITH_EXPLICIT_REFERENCE_DEFICIENCIES','selected_nets':188,'selected_ports_connected':984,'old_power_and_reworked_control_physical_partitions_preserved':True,'old_SYS5V_local_trees':7,'old_AON_local_trees':2,'old_USB_and_audio_clock_reference_audits_exact_except_input_hash':True,'actual_supplier_meshes_loaded':295,'missing_exact_models':['J30','U62'],'inner_drill_to_foreign_wire_min_mm':drill['minimum_nearby_clearance_mm'],'inner_drill_to_foreign_pour_min_mm':pour['minimum_mm'],'floating_copper_physical_groups':floating,'warnings':json.loads((D/'independent-checks.json').read_text())['counts'],'complete_wrapper_repeated':False,'order_ready':False,'goal_status':'ACTIVE'}
(D/'milestone-verification.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items()if k not in ['legs','floating_copper_physical_groups','warnings']},indent=2))
