"""Exact additive copper proof and all previous selected net/ground/CAD gates."""
from pathlib import Path
import json,hashlib,copy
from verify_display_relocation_scope import view,specs,board_spec
R=Path(__file__).resolve().parents[1];d=R/'dist/hub-3v3';oldraw=(R/'dist/hub-clock/circuit.json').read_bytes();old=json.loads(oldraw);raw=(d/'circuit.json').read_bytes();new=json.loads(raw);sha=hashlib.sha256(raw).hexdigest();assert hashlib.sha256(oldraw).hexdigest()=='cc57e45f29d3d7e42adbe0f99870ad6b324b68b404861b1308bd1eaf08eb450b'
A,B=view(old),view(new);assert A[:4]==B[:4]and specs(old)==specs(new)and board_spec(old)==board_spec(new);assert [x for x in old if x['type']=='cad_component']==[x for x in new if x['type']=='cad_component']
csn={x['source_component_id']:x['name']for x in new if x['type']=='source_component'};nsn={x['source_net_id']:x['name']for x in new if x['type']=='source_net'};spn={x['source_port_id']:(csn.get(x['source_component_id']),x.get('pin_number'))for x in new if x['type']=='source_port'};pnn={}
for t in new:
 if t['type']=='source_trace':
  for p in t['connected_source_port_ids']:pnn.setdefault(spn[p],set()).update(nsn[n]for n in t['connected_source_net_ids'])
for pin in [5,10,24,46,52,57,64]:assert pnn[('U10',pin)]=={'HUB_3V3'}
for pin,net in {19:'GND',65:'GND',25:'HUB_1V8_CORE',62:'HUB_1V8_PLL',60:'HUB_XTAL2',61:'HUB_XTAL1'}.items():assert pnn[('U10',pin)]=={net}
plan=json.load(open(R/'evidence/power/hub-3v3/paths.json'));assert plan['baseline_sha256']==hashlib.sha256(oldraw).hexdigest()and not plan['unrouted']and len(plan['paths'])==28
cs={x['source_component_id']:x['name']for x in old if x['type']=='source_component'};ns={x['source_net_id']:x['name']for x in old if x['type']=='source_net'};sp={(cs.get(x['source_component_id']),x.get('pin_number')):x['source_port_id']for x in old if x['type']=='source_port'};expected=copy.deepcopy(old)
ground=json.load(open(R/'evidence/power/hub-3v3/ground-paths.json'));assert len(ground['paths'])==5
allpaths=plan['paths']+ground['paths']
for i,p in enumerate(allpaths):
 net='HUB_3V3'if i<28 else'GND'
 port=sp[tuple(p['source'])];t=next(t for t in old if t['type']=='source_trace'and port in t.get('connected_source_port_ids',[])and any(ns[n]==net for n in t['connected_source_net_ids']));tid='expected_hub_3v3_'+str(i);expected.append({'type':'pcb_trace','pcb_trace_id':tid,'source_trace_id':t['source_trace_id'],'route':p['route']})
 for k,v in enumerate(p['route']):
  if v['route_type']=='via':expected.append({'type':'pcb_via','pcb_via_id':tid+'_'+str(k),'pcb_trace_id':tid,'x':v['x'],'y':v['y'],'hole_diameter':v['via_hole_diameter'],'outer_diameter':v['via_diameter'],'layers':['top','inner1','inner2','bottom']})
E=view(expected);assert E[4:6]==B[4:6]and A[6]==B[6]
for f in ['independent-checks','ground-islands','inner-via-clearance','power-plane-drill-clearance','cad-verification','hub-dc-screen','display-connector-verification']:assert json.load(open(d/(f+'.json')))['input_sha256']==sha,f
for f,k,n in [('ground-islands','ground_ports',344),('ctrl-3v3-islands','rail_ports',72),('controller-5v-islands','rail_ports',7),('haptic-supply-islands','rail_ports',18),('MODULE_5V-islands','rail_ports',6),('NVME_3V3-islands','rail_ports',9),('HP_3V3-islands','rail_ports',4),('USB_PORT1_VBUS-islands','rail_ports',2),('USB_PORT2_VBUS-islands','rail_ports',2),('HUB_BUCK_SW-islands','rail_ports',2),('HUB_1V8_CORE-islands','rail_ports',2),('HUB_1V8_PLL-islands','rail_ports',2),('HUB_XTAL1-islands','rail_ports',4),('HUB_XTAL2-islands','rail_ports',4),('HUB_3V3-islands','rail_ports',29)]:
 r=json.load(open(d/(f+'.json')));assert r['input_sha256']==sha and r[k]==r['main_component_ports']==n,f
accept=json.load(open(d/'acceptance.json'));assert accept['phase_candidate_passes']and accept['selected_nets']==168 and accept['selected_pcb_ports']==919
assert json.load(open(d/'inner-via-clearance.json'))['below_requirement_pairs']==0 and not json.load(open(d/'power-plane-drill-clearance.json'))['below_requirement']
cad=json.load(open(d/'cad-verification.json'));assert cad['actual_placed_meshes_loaded']==293 and not cad['moved_meshes']
out={'status':'PASS_BOUNDED_HUB_SUPPLY_GEOMETRY_ONLY','input_sha256':sha,'baseline_sha256':plan['baseline_sha256'],'added_tracks':33,'added_fullstack_vias':sum(q['route_type']=='via'for p in allpaths for q in p['route']),'source_pinout_BOM_pads_components_CAD_and_all_prior_tracks_vias_exact':True,'all_selected_ports_connected':919,'all_GND_ports_connected':344,'tracks':accept['pcb_traces'],'vias':accept['vias'],'remaining_port_findings':accept['remaining_port_connectivity_findings'],'actual_meshes_loaded':293,'missing_exact_CAD':['J30','U62'],'SYS5V_source_integrated':False,'bypass_effective_capacitance_HF_return_and_regulator_stability_accepted':False,'hardware_accepted':False};(d/'bounded-verification.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
