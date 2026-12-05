"""Seven exact rigid moves, additive local copper, unchanged logical/electrical source."""
from pathlib import Path
import json,hashlib,copy
from shapely.affinity import rotate,translate
from analyze_ground_islands import pad_shape
from verify_display_relocation_scope import view,specs,board_spec,equal
R=Path(__file__).resolve().parents[1];d=R/'dist/hub-supply-bypass';oldraw=(R/'dist/hub-3v3/circuit.json').read_bytes();old=json.loads(oldraw);raw=(d/'circuit.json').read_bytes();new=json.loads(raw);sha=hashlib.sha256(raw).hexdigest();place=json.load(open(R/'evidence/power/hub-bypass-placement/placement-plan.json'));assert place['baseline_sha256']==hashlib.sha256(oldraw).hexdigest()=='4468ecec6b41d83eb88063c2ae3562116983f0a3a89a806c8bebdaa0bb8053e7'
moves={x['name']:x for x in place['moves']};assert set(moves)=={f'C{n}'for n in range(100,107)};A,B=view(old),view(new);assert A[2:4]==B[2:4]and specs(old)==specs(new)and board_spec(old)==board_spec(new)
for key,pad in A[0].items():
 if key[0]not in moves:assert equal(pad,B[0][key]),key
 else:
  m=moves[key[0]];angle=m['new_rotation']-m['old_rotation'];expected=translate(rotate(pad_shape(pad),angle,origin=tuple(m['old_xy'])),m['new_xy'][0]-m['old_xy'][0],m['new_xy'][1]-m['old_xy'][1]);assert expected.symmetric_difference(pad_shape(B[0][key])).area<1e-10,key
  ignored={'x','y','ccw_rotation','points','width','height'};assert {k:v for k,v in pad.items()if k not in ignored}=={k:v for k,v in B[0][key].items()if k not in ignored}
for name,pc in A[1].items():
 expected=copy.deepcopy(pc)
 if name in moves:
  m=moves[name]
  for k in ['center','footprint_origin']:expected[k]={'x':m['new_xy'][0],'y':m['new_xy'][1]}
  expected['rotation']=m['new_rotation']
  if(m['new_rotation']-m['old_rotation'])%180:expected['width'],expected['height']=expected['height'],expected['width']
 assert equal(expected,B[1][name]),name
cs={x['source_component_id']:x['name']for x in old if x['type']=='source_component'};ns={x['source_net_id']:x['name']for x in old if x['type']=='source_net'};sp={(cs.get(x['source_component_id']),x.get('pin_number')):x['source_port_id']for x in old if x['type']=='source_port'};expected=copy.deepcopy(old);paths=[]
for c in json.load(open(R/'evidence/power/hub-bypass-placement/paths.json'))['clusters']:
 for i,p in enumerate(c['paths']):
  paths.append(p);port=sp[tuple(p['source'])];t=next(t for t in old if t['type']=='source_trace'and port in t.get('connected_source_port_ids',[])and any(ns[n]==c['net']for n in t['connected_source_net_ids']));tid=c['net']+str(i);expected.append({'type':'pcb_trace','pcb_trace_id':tid,'source_trace_id':t['source_trace_id'],'route':p['route']})
  for k,v in enumerate(p['route']):
   if v['route_type']=='via':expected.append({'type':'pcb_via','pcb_via_id':tid+str(k),'pcb_trace_id':tid,'x':v['x'],'y':v['y'],'hole_diameter':v['via_hole_diameter'],'outer_diameter':v['via_diameter'],'layers':['top','inner1','inner2','bottom']})
E=view(expected);assert E[4:6]==B[4:6]and A[6]==B[6];assert len(paths)==14
for f in ['independent-checks','ground-islands','inner-via-clearance','power-plane-drill-clearance','cad-verification','bypass-electrical-screen','display-connector-verification']:assert json.load(open(d/(f+'.json')))['input_sha256']==sha,f
for f,k,n in [('ground-islands','ground_ports',344),('ctrl-3v3-islands','rail_ports',72),('controller-5v-islands','rail_ports',7),('haptic-supply-islands','rail_ports',18),('MODULE_5V-islands','rail_ports',6),('NVME_3V3-islands','rail_ports',9),('HP_3V3-islands','rail_ports',4),('USB_PORT1_VBUS-islands','rail_ports',2),('USB_PORT2_VBUS-islands','rail_ports',2),('HUB_BUCK_SW-islands','rail_ports',2),('HUB_1V8_CORE-islands','rail_ports',2),('HUB_1V8_PLL-islands','rail_ports',2),('HUB_XTAL1-islands','rail_ports',4),('HUB_XTAL2-islands','rail_ports',4),('HUB_3V3-islands','rail_ports',29)]:
 r=json.load(open(d/(f+'.json')));assert r['input_sha256']==sha and r[k]==r['main_component_ports']==n,f
accept=json.load(open(d/'acceptance.json'));assert accept['phase_candidate_passes']and accept['selected_nets']==168 and accept['selected_pcb_ports']==919
assert json.load(open(d/'inner-via-clearance.json'))['below_requirement_pairs']==0 and not json.load(open(d/'power-plane-drill-clearance.json'))['below_requirement']
cad=json.load(open(d/'cad-verification.json'));assert cad['actual_placed_meshes_loaded']==293 and len(cad['moved_meshes'])==7
out={'status':'PASS_BOUNDED_SEVEN_BYPASS_RELOCATION_GEOMETRY','input_sha256':sha,'baseline_sha256':place['baseline_sha256'],'moved_existing_parts_only':sorted(moves),'changed_pad_poses':14,'added_tracks':14,'added_fullstack_vias':sum(v['route_type']=='via'for p in paths for v in p['route']),'source_pinout_BOM_other_placements_and_all_prior_tracks_vias_exact':True,'selected_ports_connected':919,'ground_ports_connected':344,'tracks':accept['pcb_traces'],'vias':accept['vias'],'remaining_port_findings':accept['remaining_port_connectivity_findings'],'actual_supplier_meshes_loaded':293,'all_seven_moved_mesh_vertex_transforms_and_indices_checked':True,'missing_exact_models':['J30','U62'],'native_checks_waived':False,'local_core_1uF_requirement_closed':False,'HF_PDN_effective_capacitance_and_startup_accepted':False,'hardware_accepted':False};(d/'bounded-verification.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
