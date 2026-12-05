"""Two explicit bulk capacitors and additive copper; original design remains exact."""
from pathlib import Path
import json,hashlib,copy,collections
from verify_display_relocation_scope import view,specs,board_spec
R=Path(__file__).resolve().parents[1];d=R/'dist/hub-local-bulk';oldraw=(R/'dist/hub-supply-bypass/circuit.json').read_bytes();old=json.loads(oldraw);raw=(d/'circuit.json').read_bytes();new=json.loads(raw);sha=hashlib.sha256(raw).hexdigest();assert hashlib.sha256(oldraw).hexdigest()=='6eef226c08840b6eb66c1d05a82c055c7e6f9563771932472b06ea1509d954c1'
A,B=view(old),view(new);sa,sb=specs(old),specs(new);assert set(sb)-set(sa)=={'C112','C113'}and all(v==sb[k]for k,v in sa.items());assert board_spec(old)==board_spec(new);assert all(v==B[0][k]for k,v in A[0].items())and all(v==B[1][k]for k,v in A[1].items())and all(v==B[2][k]for k,v in A[2].items())
normalized=collections.Counter()
for (ports,nets),count in B[3].items():
 ports=tuple(p for p in ports if p[0]not in ['C112','C113'])
 if ports:normalized[(ports,nets)]+=count
assert normalized==A[3]
for name in ['C112','C113']:assert sb[name]['capacitance']==1e-6 and sb[name]['manufacturer_part_number']=='CL10A105KB8NNNC'and sb[name]['supplier_part_numbers']=={'jlcpcb':['C15849']}
cs={x['source_component_id']:x['name']for x in new if x['type']=='source_component'};ns={x['source_net_id']:x['name']for x in new if x['type']=='source_net'};sp={(cs.get(x['source_component_id']),x.get('pin_number')):x['source_port_id']for x in new if x['type']=='source_port'};pn={}
for t in new:
 if t['type']=='source_trace':
  for p in t['connected_source_port_ids']:pn.setdefault(p,set()).update(ns[n]for n in t['connected_source_net_ids'])
for name in ['C112','C113']:
 assert pn[sp[(name,1)]]=={'HUB_3V3'}and pn[sp[(name,2)]]=={'GND'}
expected=copy.deepcopy(old);paths=[]
for c in json.load(open(R/'evidence/power/hub-local-bulk/paths.json'))['clusters']:
 for i,p in enumerate(c['paths']):
  paths.append(p);nid=next(k for k,v in ns.items()if v==c['net']);tid=c['net']+str(i);expected.append({'type':'pcb_trace','pcb_trace_id':tid,'source_trace_id':nid,'route':p['route']})
  for k,q in enumerate(p['route']):
   if q['route_type']=='via':expected.append({'type':'pcb_via','pcb_via_id':tid+str(k),'pcb_trace_id':tid,'x':q['x'],'y':q['y'],'hole_diameter':q['via_hole_diameter'],'outer_diameter':q['via_diameter'],'layers':['top','inner1','inner2','bottom']})
E=view(expected);assert E[4:6]==B[4:6]and A[6]==B[6]and len(paths)==4
for f in ['independent-checks','ground-islands','inner-via-clearance','power-plane-drill-clearance','cad-verification','bulk-electrical-screen','display-connector-verification']:assert json.load(open(d/(f+'.json')))['input_sha256']==sha,f
for f,k,n in [('ground-islands','ground_ports',346),('ctrl-3v3-islands','rail_ports',72),('controller-5v-islands','rail_ports',7),('haptic-supply-islands','rail_ports',18),('MODULE_5V-islands','rail_ports',6),('NVME_3V3-islands','rail_ports',9),('HP_3V3-islands','rail_ports',4),('USB_PORT1_VBUS-islands','rail_ports',2),('USB_PORT2_VBUS-islands','rail_ports',2),('HUB_BUCK_SW-islands','rail_ports',2),('HUB_1V8_CORE-islands','rail_ports',2),('HUB_1V8_PLL-islands','rail_ports',2),('HUB_XTAL1-islands','rail_ports',4),('HUB_XTAL2-islands','rail_ports',4),('HUB_3V3-islands','rail_ports',31)]:
 v=json.load(open(d/(f+'.json')));assert v['input_sha256']==sha and v[k]==v['main_component_ports']==n,f
accept=json.load(open(d/'acceptance.json'));assert accept['phase_candidate_passes']and accept['selected_nets']==168 and accept['selected_pcb_ports']==923
assert json.load(open(d/'inner-via-clearance.json'))['below_requirement_pairs']==0 and not json.load(open(d/'power-plane-drill-clearance.json'))['below_requirement']
cad=json.load(open(d/'cad-verification.json'));assert cad['actual_placed_meshes_loaded']==295 and len(cad['new_exact_supplier_meshes'])==2
out={'status':'PASS_BOUNDED_TWO_NOMINAL_BULK_CAPACITORS','input_sha256':sha,'baseline_sha256':hashlib.sha256(oldraw).hexdigest(),'new_parts':['C112','C113'],'added_tracks':4,'added_fullstack_vias':sum(v['route_type']=='via'for p in paths for v in p['route']),'all_original_parts_pads_positions_pinout_tracks_vias_and_CAD_preserved':True,'new_pin_nets_only_HUB3V3_and_GND':True,'tracks':accept['pcb_traces'],'vias':accept['vias'],'remaining_port_findings':accept['remaining_port_connectivity_findings'],'selected_ports_connected':923,'ground_ports_connected':346,'actual_meshes_loaded':295,'missing_exact_CAD':['J30','U62'],'nominal_core_1uF_and_analog_shared_bulk_added':True,'effective_C_PDN_startup_stability_and_assembly_fit_accepted':False,'hardware_accepted':False};(d/'bounded-verification.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
