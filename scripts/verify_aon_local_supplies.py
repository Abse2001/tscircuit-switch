"""Preserve accepted copper and physical trees; qualify local connectivity only."""
import copy,hashlib,json
from pathlib import Path
from verify_display_relocation_scope import view,specs,board_spec
R=Path(__file__).resolve().parents[1];D=R/'dist/aon-local-supplies';B=R/'dist/system-local-supplies'
oldraw=(B/'circuit.json').read_bytes();old=json.loads(oldraw)
raw=(D/'circuit.json').read_bytes();new=json.loads(raw);sha=hashlib.sha256(raw).hexdigest()
E=R/'evidence/power/aon-local-supplies';p=json.loads((E/'paths.json').read_text())
assert hashlib.sha256(oldraw).hexdigest()==p['baseline_sha256']=='abf6c2bd5aa15ed5be4c8a65a4a74dd99e7b92160c392a65050d1ca345e36865'
assert len(p['paths'])==19 and not p['unrouted']
g=json.loads((E/'ground-paths.json').read_text())if(E/'ground-paths.json').exists()else{'paths':[]}
A,C=view(old),view(new)
assert A[:4]==C[:4]and A[6]==C[6]and specs(old)==specs(new)and board_spec(old)==board_spec(new)
assert [x for x in old if x['type']=='cad_component']==[x for x in new if x['type']=='cad_component']
ns={x['name']:x['source_net_id']for x in old if x['type']=='source_net'}
expected=copy.deepcopy(old)
for i,path in enumerate(p['paths']+g['paths']):
    assert path['net']in ['AON_3V3','GND'];tid='expected-aon-local-'+str(i)
    expected.append({'type':'pcb_trace','pcb_trace_id':tid,'source_trace_id':ns[path['net']],'route':path['route']})
    for k,v in enumerate(path['route']):
        if v['route_type']=='via':expected.append({'type':'pcb_via','pcb_via_id':tid+'-'+str(k),'pcb_trace_id':tid,'x':v['x'],'y':v['y'],'hole_diameter':v['via_hole_diameter'],'outer_diameter':v['via_diameter'],'layers':['top','inner1','inner2','bottom']})
assert view(expected)[4:6]==C[4:6],'Lost or unplanned copper'
count=19+len(g['paths']);vias=sum(v['route_type']=='via'for x in p['paths']+g['paths']for v in x['route'])
accept=json.loads((D/'acceptance.json').read_text())
assert accept['phase_candidate_passes']and accept['selected_nets']==184 and accept['selected_pcb_ports']==975
assert accept['pcb_traces']==516+count and accept['vias']==530+vias
assert accept['remaining_port_connectivity_findings']<=334
for name in ['independent-checks','ground-islands','inner-via-clearance','power-plane-drill-clearance','cad-verification','reference-audit','display-connector-verification','dual-module-controls','clock-reference-audit']:
    assert json.loads((D/(name+'.json')).read_text())['input_sha256']==sha,name
def partition(report):
    return sorted(sorted(v['label']for v in group['ports'])for group in report['groups']if group['port_count'])
for path in B.glob('*islands.json'):
    prior=json.loads(path.read_text())
    if 'main_component_ports'not in prior:continue
    report=json.loads((D/path.name).read_text());assert report['input_sha256']==sha
    assert partition(report)==partition(prior),path.name
ground=json.loads((D/'ground-islands.json').read_text());assert ground['main_component_ports']==346
rail=json.loads((D/'AON_3V3-islands.json').read_text());assert rail['input_sha256']==sha and rail['rail_ports']==21
groups=[g for g in rail['groups']if g['port_count']];assert sorted(g['port_count']for g in groups)==[6,15]
membership={v['label']:i for i,g in enumerate(groups)for v in g['ports']}
for path in p['paths']:
    a,b=[f'{ref}.pin{pin}'for ref,pin in [path['source'],path['destination']]];assert membership[a]==membership[b]
assert json.loads((D/'inner-via-clearance.json').read_text())['below_requirement_pairs']==0
assert not json.loads((D/'power-plane-drill-clearance.json').read_text())['below_requirement']
cad=json.loads((D/'cad-verification.json').read_text());assert cad['actual_placed_meshes_loaded']==295 and cad['all_existing_CAD_records_exact']
reference=json.loads((D/'reference-audit.json').read_text());prior=json.loads((B/'reference-audit.json').read_text())
for layer in ['top','bottom']:assert reference['by_layer'][layer]['without_adjacent_main_GND_mm']<=prior['by_layer'][layer]['without_adjacent_main_GND_mm']+1e-7
clock=json.loads((D/'clock-reference-audit.json').read_text());previous=json.loads((B/'clock-reference-audit.json').read_text())
assert clock['eligible_ground_vias_attached_to_main_pours']>=previous['eligible_ground_vias_attached_to_main_pours']
assert {k:v for k,v in clock.items()if k not in ['input_sha256','eligible_ground_vias_attached_to_main_pours']}=={k:v for k,v in previous.items()if k not in ['input_sha256','eligible_ground_vias_attached_to_main_pours']}
report={'status':'PASS_ADDITIVE_AON_LOCAL_TREES_ONLY','input_sha256':sha,'baseline_sha256':p['baseline_sha256'],
 'added_tracks':count,'added_vias':vias,'tracks':516+count,'vias':530+vias,
 'all_old_parts_pads_pinout_values_placements_CAD_rules_tracks_vias_exact':True,
 'remaining_findings':accept['remaining_port_connectivity_findings'],'previous_selected_nets':184,
 'previous_selected_ports':975,'ground_ports_connected':346,'AON_local_tree_ports':21,
 'AON_separate_local_trees':2,'new_local_pairs_connected':19,'new_GND_stitches':len(g['paths']),
 'old_SYS5V_seven_tree_partition_exact':True,'global_AON_source_or_trunk_accepted':False,
 'power_PDN_sequence_thermal_or_hardware_accepted':False,'order_ready':False}
(D/'bounded-verification.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
