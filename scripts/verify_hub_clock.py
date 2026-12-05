"""Bound clock edits: one required resistor, three rigid moves, additive copper."""
from pathlib import Path
import json,hashlib,copy,collections
from shapely.affinity import rotate,translate
from analyze_ground_islands import pad_shape
from verify_display_relocation_scope import view,specs,board_spec,equal
R=Path(__file__).resolve().parents[1];d=R/'dist/hub-clock';oldraw=(R/'dist/hub-local-power/circuit.json').read_bytes();old=json.loads(oldraw);raw=(d/'circuit.json').read_bytes();new=json.loads(raw);sha=hashlib.sha256(raw).hexdigest()
assert hashlib.sha256(oldraw).hexdigest()=='de0807187e09f8d8bc66b487c02526366aa0280f6a8bb9225284d52e700078b3'
moves={'Y10':([0,10],[-2,28.3],0,0),'C110':([-4,10],[-3.65, 26.1],0,180),'C111':([4,10],[1.25,29.2],0,0)}
A,B=view(old),view(new);sa,sb=specs(old),specs(new);assert set(sb)-set(sa)=={'R125'};assert all(equal(v,sb[k])for k,v in sa.items());assert board_spec(old)==board_spec(new)
assert set(B[0])-set(A[0])=={('R125','1'),('R125','2')};assert all(equal(v,B[2][k])for k,v in A[2].items())
# Remove only the new resistor endpoints before comparing exact source netlist.
normalized=collections.Counter()
for (ports,nets),count in B[3].items():
 ports=tuple(p for p in ports if p[0]!='R125')
 if ports:normalized[(ports,nets)]+=count
assert normalized==A[3],'Unexpected original pin/net change'
for key,pad in A[0].items():
 if key[0]not in moves:assert equal(pad,B[0][key]),key
 else:
  xy,dst,angle,newangle=moves[key[0]];expected=translate(rotate(pad_shape(pad),newangle-angle,origin=tuple(xy)),dst[0]-xy[0],dst[1]-xy[1]);assert expected.symmetric_difference(pad_shape(B[0][key])).area<1e-10,key
  ignore={'x','y','ccw_rotation','points'};assert {k:v for k,v in pad.items()if k not in ignore}=={k:v for k,v in B[0][key].items()if k not in ignore}
for name,pc in A[1].items():
 expected=copy.deepcopy(pc)
 if name in moves:
  xy,dst,angle,newangle=moves[name]
  for key in ['center','footprint_origin']:expected[key]={'x':dst[0],'y':dst[1]}
  expected['rotation']=newangle
 assert equal(expected,B[1][name]),name
cs={x['source_component_id']:x['name']for x in new if x['type']=='source_component'};ns={x['source_net_id']:x['name']for x in new if x['type']=='source_net'};sp={(cs.get(x['source_component_id']),x.get('pin_number')):x['source_port_id']for x in new if x['type']=='source_port'};pn={}
for t in new:
 if t['type']=='source_trace':
  for p in t['connected_source_port_ids']:pn.setdefault(p,set()).update(ns[n]for n in t['connected_source_net_ids'])
for net,expected in [('HUB_XTAL1',{('U10',61),('R125',1),('Y10',1),('C110',1)}),('HUB_XTAL2',{('U10',60),('R125',2),('Y10',3),('C111',1)})]:assert {label for label,p in sp.items()if net in pn.get(p,set())}==expected
for part,pin in [('Y10',2),('Y10',4),('C110',2),('C111',2)]:assert pn[sp[(part,pin)]]=={'GND'}
assert sb['R125']['supplier_part_numbers']['jlcpcb']==['C26083']
clusters=json.load(open(R/'evidence/clock/hub/paths.json'))['clusters'];expected=copy.deepcopy(old);paths=[]
# Compare copper by net/geometry, independent of regenerated IDs.
for c in clusters:
 for i,p in enumerate(c['paths']):
  paths.append(p);port=sp[tuple(p['source'])];t=next(t for t in new if t['type']=='source_trace'and port in t.get('connected_source_port_ids',[])and any(ns[n]==c['net']for n in t['connected_source_net_ids']));tid=c['net']+'_'+str(i)
  expected.append({'type':'pcb_trace','pcb_trace_id':tid,'source_trace_id':t['source_trace_id'],'route':p['route']})
  for k,v in enumerate(p['route']):
   if v['route_type']=='via':expected.append({'type':'pcb_via','pcb_via_id':tid+'_'+str(k),'pcb_trace_id':tid,'x':v['x'],'y':v['y'],'hole_diameter':v['via_hole_diameter'],'outer_diameter':v['via_diameter'],'layers':['top','inner1','inner2','bottom']})
# Existing source IDs are stable; verify explicitly before synthesizing counter.
oldnets={x['source_net_id']:x['name']for x in old if x['type']=='source_net'};assert all(ns[k]==v for k,v in oldnets.items())
expected += [x for x in new if x['type']=='source_trace'and x['source_trace_id']not in {t.get('source_trace_id')for t in old if t['type']=='source_trace'}]
expected += [x for x in new if x['type'] in ['source_component','source_port'] and x.get('source_component_id') not in {q.get('source_component_id') for q in old if q['type']=='source_component'}]
E=view(expected);assert E[4:6]==B[4:6]and A[6]==B[6];assert len(paths)==10
for f in ['independent-checks','ground-islands','inner-via-clearance','power-plane-drill-clearance','cad-verification']:
 assert json.load(open(d/(f+'.json')))['input_sha256']==sha,f
for f,k,n in [('ground-islands','ground_ports',344),('ctrl-3v3-islands','rail_ports',72),('controller-5v-islands','rail_ports',7),('haptic-supply-islands','rail_ports',18),('MODULE_5V-islands','rail_ports',6),('NVME_3V3-islands','rail_ports',9),('HP_3V3-islands','rail_ports',4),('USB_PORT1_VBUS-islands','rail_ports',2),('USB_PORT2_VBUS-islands','rail_ports',2),('HUB_BUCK_SW-islands','rail_ports',2),('HUB_1V8_CORE-islands','rail_ports',2),('HUB_1V8_PLL-islands','rail_ports',2),('HUB_XTAL1-islands','rail_ports',4),('HUB_XTAL2-islands','rail_ports',4)]:
 r=json.load(open(d/(f+'.json')));assert r['input_sha256']==sha and r[k]==r['main_component_ports']==n,f
accept=json.load(open(d/'acceptance.json'));assert accept['phase_candidate_passes']and accept['selected_nets']==167 and accept['selected_pcb_ports']==890
assert json.load(open(d/'inner-via-clearance.json'))['below_requirement_pairs']==0 and not json.load(open(d/'power-plane-drill-clearance.json'))['below_requirement']
cad=json.load(open(d/'cad-verification.json'));assert cad['actual_placed_meshes_loaded']==293 and len(cad['moved_meshes'])==3
out={'status':'PASS_BOUNDED_CLOCK_GEOMETRY_ONLY','input_sha256':sha,'baseline_sha256':hashlib.sha256(oldraw).hexdigest(),'added_tracks':10,'added_fullstack_vias':4,'moved_parts_only':list(moves),'new_part':'R125 C26083 1Mohm across HUB_XTAL1/HUB_XTAL2','original_pinout_BOM_other_pads_components_and_prior_copper_exact':True,'all_selected_ports_connected':890,'all_GND_ports_connected':344,'tracks':accept['pcb_traces'],'vias':accept['vias'],'remaining_port_findings':accept['remaining_port_connectivity_findings'],'actual_meshes_loaded':293,'three_moved_actual_meshes_vertex_transforms_checked':True,'missing_exact_CAD':['J30','U62'],'clock_load_startup_drive_frequency_accepted':False,'capacitor_supplier_explicit_alias_documented':True,'exact_capacitor_manufacturer_PCN_retrieved':False,'SYS5V_source_integrated':False,'folded_panel_and_bottom_cavity_fit_accepted':False,'hardware_accepted':False};(d/'bounded-verification.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
