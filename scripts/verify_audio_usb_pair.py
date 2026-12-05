"""Exact routed-copper scope plus bounded pour/reference/connectivity proof."""
from pathlib import Path
import copy,hashlib,json
from shapely.geometry import Polygon,box
from shapely.ops import unary_union
from verify_display_relocation_scope import view,specs,board_spec
R=Path(__file__).resolve().parents[1];B=R/'dist/aon-local-supplies';D=R/'dist/audio-usb-pair'
oldraw=(B/'circuit.json').read_bytes();old=json.loads(oldraw)
raw=(D/'circuit.json').read_bytes();new=json.loads(raw);sha=hashlib.sha256(raw).hexdigest()
cfg=json.loads((R/'evidence/controller/audio-usb/pair-plan.json').read_text());p=cfg['candidate']
assert hashlib.sha256(oldraw).hexdigest()==cfg['baseline_sha256']=='5ac86f0aaf0bb6359606f9d15ecfeac743eb0eac6d4b883ab9d1d13662540aec'
assert p and len(p['paths'])==2 and len(p['ground_vias'])==2
A,C=view(old),view(new)
assert specs(old)==specs(new)and board_spec(old)==board_spec(new)and A[0]==C[0]and A[3]==C[3]and A[6]==C[6]
assert all(C[1].get(k)==v for k,v in A[1].items())and all(C[2].get(k)==v for k,v in A[2].items())
extra_pc=set(C[1])-set(A[1]);extra_ports=set(C[2])-set(A[2])
assert len(extra_pc)==2 and all(k.startswith('source_manually_placed_via_')for k in extra_pc)
assert len(extra_ports)==8 and all(k[0]in extra_pc for k in extra_ports)
assert [x for x in old if x['type']=='cad_component']==[x for x in new if x['type']=='cad_component']
ns={x['name']:x['source_net_id']for x in old if x['type']=='source_net'}
prior_ids={x['source_manually_placed_via_id']for x in old if x['type']=='source_manually_placed_via'}
added=[x for x in new if x['type']=='source_manually_placed_via'and x['source_manually_placed_via_id']not in prior_ids]
assert len(added)==2 and all(x['source_net_id']==ns['GND']for x in added)
expected=copy.deepcopy(old)
for i,path in enumerate(p['paths']):
    tid='expected-audio-pair-'+str(i)
    expected.append({'type':'pcb_trace','pcb_trace_id':tid,'source_trace_id':ns[path['net']],'route':path['route']})
    for k,v in enumerate(path['route']):
        if v['route_type']=='via':expected.append({'type':'pcb_via','pcb_via_id':tid+'-'+str(k),'pcb_trace_id':tid,'x':v['x'],'y':v['y'],'hole_diameter':.3,'outer_diameter':.45,'layers':['top','inner1','inner2','bottom']})
for i,v in enumerate(p['ground_vias']):expected.append({'type':'pcb_via','pcb_via_id':'expected-audio-GND-'+str(i),'source_net_id':ns['GND'],'x':v['x'],'y':v['y'],'hole_diameter':.3,'outer_diameter':.45,'layers':['top','inner1','inner2','bottom']})
assert view(expected)[4:6]==C[4:6],'Lost or unexpected routed copper'
def pour_union(rows,net):
    names={x['source_net_id']:x['name']for x in rows if x['type']=='source_net'};shapes=[]
    for x in rows:
        if x['type']!='pcb_copper_pour'or x['layer']!='inner2'or names[x['source_net_id']]!=net:continue
        b=x['brep_shape'];shapes.append(Polygon([(v['x'],v['y'])for v in b['outer_ring']['vertices']],
            [[(v['x'],v['y'])for v in h['vertices']]for h in b.get('inner_rings',[])]))
    return unary_union(shapes)
x0,y0,x1,y1=p['proposed_GND_patch_bounds_mm'];allowed=box(x0-.51,y0-.51,x1+.51,y1+.51);pour_changes={}
for net in ['CTRL_3V3','GND']:
    a=pour_union(old,net);b=pour_union(new,net)
    loss=a.difference(b);gain=b.difference(a)
    outside_loss=loss.difference(allowed).area;outside_gain=gain.difference(allowed).area
    pour_changes[net]={'removed_mm2':loss.area,'added_mm2':gain.area,'outside_scope_removed_mm2':outside_loss,'outside_scope_added_mm2':outside_gain}
    assert outside_loss<1e-5 and outside_gain<1e-5,('Pour changes outside audio reference scope',net,pour_changes[net])
accept=json.loads((D/'acceptance.json').read_text());assert accept['phase_candidate_passes']and accept['selected_nets']==186 and accept['selected_pcb_ports']==979
assert accept['pcb_traces']==541 and accept['vias']==552 and accept['remaining_port_connectivity_findings']<=298
for name in ['independent-checks','ground-islands','inner-via-clearance','power-plane-drill-clearance','cad-verification','reference-audit','display-connector-verification','dual-module-controls','clock-reference-audit','pair-reference-review']:
    assert json.loads((D/(name+'.json')).read_text())['input_sha256']==sha,name
def partition(report):return sorted(sorted(v['label']for v in g['ports'])for g in report['groups']if g['port_count'])
for path in B.glob('*islands.json'):
    before=json.loads(path.read_text())
    if 'main_component_ports'not in before:continue
    after=json.loads((D/path.name).read_text());assert after['input_sha256']==sha and partition(after)==partition(before),path.name
for net in ['AUDIO_USB_N','AUDIO_USB_P']:
    j=json.loads((D/(net+'-islands.json')).read_text());assert j['input_sha256']==sha and j['main_component_ports']==j['rail_ports']==2
assert json.loads((D/'ground-islands.json').read_text())['main_component_ports']==346
assert json.loads((D/'ctrl-3v3-islands.json').read_text())['main_component_ports']==72
assert json.loads((D/'inner-via-clearance.json').read_text())['below_requirement_pairs']==0
assert not json.loads((D/'power-plane-drill-clearance.json').read_text())['below_requirement']
cad=json.loads((D/'cad-verification.json').read_text());assert cad['actual_placed_meshes_loaded']==295 and cad['all_existing_CAD_records_exact']
ref=json.loads((D/'reference-audit.json').read_text());before=json.loads((B/'reference-audit.json').read_text())
for layer in ['top','bottom']:assert ref['by_layer'][layer]['without_adjacent_main_GND_mm']<=before['by_layer'][layer]['without_adjacent_main_GND_mm']+1e-7
clock=json.loads((D/'clock-reference-audit.json').read_text());prior=json.loads((B/'clock-reference-audit.json').read_text())
assert clock['eligible_ground_vias_attached_to_main_pours']>=prior['eligible_ground_vias_attached_to_main_pours']
assert {k:v for k,v in clock.items()if k not in ['input_sha256','eligible_ground_vias_attached_to_main_pours']}=={k:v for k,v in prior.items()if k not in ['input_sha256','eligible_ground_vias_attached_to_main_pours']}
pair=json.loads((D/'pair-reference-review.json').read_text());assert pair['coupled_strip_missing_main_GND_area_mm2']<1e-7
assert pair['prior_routing_reference_reservations_preserved']and pair['new_audio_reference_reservations_present']
out={'status':'PASS_LOCAL_CODEC_USB_AND_BOUNDED_GND_REFERENCE_GEOMETRY','input_sha256':sha,
 'baseline_sha256':cfg['baseline_sha256'],'tracks':541,'vias':552,'added_signal_tracks':2,'added_signal_vias':4,
 'added_GND_reference_vias':2,'all_old_parts_pads_positions_pinout_CAD_routed_tracks_and_vias_exact':True,
 'intentional_pour_changes':pour_changes,'pour_scope_bounds_mm':list(allowed.bounds),
 'remaining_findings':accept['remaining_port_connectivity_findings'],'selected_nets':186,'selected_ports_connected':979,
 'GND_ports_connected':346,'CTRL3V3_ports_connected':72,'all_prior_physical_tree_partitions_exact':True,
 'wire_skew_mm':pair['wire_skew_mm'],'outside_pad_wire_skew_mm':pair['outside_pad_wire_skew_mm'],
 'controlled_impedance_complete_port3_USB_or_hardware_accepted':False,'order_ready':False}
(D/'bounded-verification.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
