"""Before planning, prove all staged copper except the four declared removals is intact."""
import json,hashlib,copy,math,gzip
from pathlib import Path
from verify_display_relocation_scope import view,specs,board_spec,equal
R=Path(__file__).resolve().parents[1];d=R/'dist/controller-usb-placement';raw=(d/'circuit.json').read_bytes();old=json.load(open(R/'dist/hub-local-bulk/circuit.json'));new=json.loads(raw);plan=json.load(open(R/'evidence/controller/usb-placement/placement.json'));moves={p['name']:p for p in plan['parts']};removed=set(plan['replaced_trace_candidates']);A,B=view(old),view(new)
assert specs(old)==specs(new)and board_spec(old)==board_spec(new)and A[2:4]==B[2:4]and A[6]==B[6]
expected=copy.deepcopy([x for x in old if not(x['type']=='pcb_trace'and x['pcb_trace_id']in removed or x['type']=='pcb_via'and x.get('pcb_trace_id')in removed)])
paths=json.load(open(R/'evidence/controller/usb-placement/paths.json'));assert paths['status']=='PLAN_REQUIRES_NATIVE_ALL_RAIL_CAD_PAIR_AND_RETURN_REVIEW'and len(paths['paths'])==11
ns={x['name']:x['source_net_id']for x in old if x['type']=='source_net'}
for i,p in enumerate(paths['paths']):
 tid='expected-'+str(i);expected.append({'type':'pcb_trace','pcb_trace_id':tid,'source_trace_id':ns[p['net']],'route':p['route']})
 for k,q in enumerate(p['route']):
  if q['route_type']=='via':expected.append({'type':'pcb_via','pcb_via_id':tid+'-'+str(k),'pcb_trace_id':tid,'x':q['x'],'y':q['y'],'hole_diameter':q['via_hole_diameter'],'outer_diameter':q['via_diameter'],'layers':['top','inner1','inner2','bottom']})
E=view(expected);assert E[4:6]==B[4:6],'Lost or unexpected copper'
changed=0
for k,p in A[0].items():
 q=copy.deepcopy(p)
 if k[0]in moves:
  m=moves[k[0]];o=A[1][k[0]];x,y=o['center']['x'],o['center']['y'];a=math.radians(m['rotation']-o['rotation']);co,si=math.cos(a),math.sin(a);px,py=p['x']-x,p['y']-y;q['x']=m['xy'][0]+co*px-si*py;q['y']=m['xy'][1]+si*px+co*py
  if abs(si)>.5:q['width'],q['height']=p['height'],p['width']
  changed+=1
 assert equal(q,B[0][k]),k
assert changed==6
for name,c in A[1].items():
 q=copy.deepcopy(c)
 if name in moves:
  m=moves[name];q['center']=dict(zip(['x','y'],m['xy']));q['footprint_origin']=q['center'].copy()
  if (m['rotation']-c['rotation'])%180:q['width'],q['height']=c['height'],c['width']
  q['rotation']=m['rotation']
 assert equal(q,B[1][name]),name
assert sum(x['type']=='pcb_trace'for x in new)==448
sha=hashlib.sha256(raw).hexdigest()
for f in ['independent-checks','ground-islands','inner-via-clearance','power-plane-drill-clearance','cad-verification','route-tradeoffs','reference-audit','display-connector-verification']:assert json.load(open(d/(f+'.json')))['input_sha256']==sha,f
for f,k,n in [('ground-islands','ground_ports',346),('ctrl-3v3-islands','rail_ports',72),('controller-5v-islands','rail_ports',7),('haptic-supply-islands','rail_ports',18),('MODULE_5V-islands','rail_ports',6),('NVME_3V3-islands','rail_ports',9),('HP_3V3-islands','rail_ports',4),('USB_PORT1_VBUS-islands','rail_ports',2),('USB_PORT2_VBUS-islands','rail_ports',2),('HUB_BUCK_SW-islands','rail_ports',2),('HUB_1V8_CORE-islands','rail_ports',2),('HUB_1V8_PLL-islands','rail_ports',2),('HUB_XTAL1-islands','rail_ports',4),('HUB_XTAL2-islands','rail_ports',4),('HUB_3V3-islands','rail_ports',31),('CTRL_CORE_1V1-islands','rail_ports',6),('CTRL_HAPTIC_ENABLE-islands','rail_ports',4),('CTRL_ADC_RIGHT_X-islands','rail_ports',3),('CTRL_QSPI_SD3-islands','rail_ports',3),('CTRL_BTN_R_N-islands','rail_ports',4)]:
 v=json.load(open(d/(f+'.json')));assert v['input_sha256']==sha and v[k]==v['main_component_ports']==n,f
accept=json.load(open(d/'acceptance.json'));assert accept['phase_candidate_passes']and accept['selected_nets']==172 and accept['selected_pcb_ports']==931
assert json.load(open(d/'inner-via-clearance.json'))['below_requirement_pairs']==0 and not json.load(open(d/'power-plane-drill-clearance.json'))['below_requirement'];cad=json.load(open(d/'cad-verification.json'));assert cad['actual_placed_meshes_loaded']==295 and len(cad['moved_meshes'])==3 and not cad['moved_actual_mesh_AABB_overlaps_above_20um']
out={'status':'PASS_BOUNDED_THREE_PART_USB_PLACEMENT_AND_SIX_ESCAPE_REPLACEMENTS','input_sha256':sha,'baseline_sha256':plan['baseline_sha256'],'replaced_trace_ids':sorted(removed),'all_other_copper_exact':True,'logical_design_values_pinout_and_parts_unchanged':True,'moved_parts':list(moves),'rigid_transformed_pads':6,'tracks':448,'vias':accept['vias'],'remaining_findings':accept['remaining_port_connectivity_findings'],'selected_nets':172,'selected_ports_connected':931,'ground_ports_connected':346,'actual_supplier_meshes_loaded':295,'moved_meshes':3,'missing_exact_CAD':['J30','U62'],'USB_SI_bypass_QSPI_and_power_operation_accepted':False,'hardware_accepted':False};(d/'bounded-verification.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
