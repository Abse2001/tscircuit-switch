"""Carrier refclk gate (J2 PCIE_REFCLK -> J30 REFCLK, USB_HOST_ID -> GND). Connectivity/preservation only; not SI
(impedance, skew), clocking or hardware acceptance. Allowed differences from hub-usb-ports: three appended source traces
(J30 pin 55 -> PCIE_REFCLK_P, J30 pin 53 -> PCIE_REFCLK_N, J2 pin 101 -> GND), the connectivity keys they renumber (the
port partition changes only by those three merges), two new pair tracks. No existing copper changed; no ground stitch."""
from pathlib import Path
from collections import Counter,defaultdict
import json,hashlib
from shapely.geometry import Polygon,LineString,Point
from shapely.ops import unary_union
R=Path(__file__).resolve().parents[1];B=R/'dist/hub-usb-ports';D=R/'dist/carrier-refclk';E=R/'evidence/routing/carrier-refclk'
load=lambda p:json.loads(p.read_text());old=load(B/'circuit.json');raw=(D/'circuit.json').read_bytes();new=json.loads(raw);sha=hashlib.sha256(raw).hexdigest()
plan=load(E/'routing-plan.json');gplan=load(E/'ground-plan.json');assert plan['baseline_sha256']==hashlib.sha256((B/'circuit.json').read_bytes()).hexdigest()and not plan['incomplete']and not gplan['incomplete']and not gplan['paths']
K='subcircuit_connectivity_map_key';strip=lambda q:{k:v for k,v in q.items()if k!=K}
for typ in['source_component','pcb_component','pcb_port','pcb_smtpad','pcb_plated_hole','pcb_hole','cad_component','pcb_board']:
 assert[q for q in old if q['type']==typ]==[q for q in new if q['type']==typ],typ
for typ in['source_port','source_net']:assert[strip(q)for q in old if q['type']==typ]==[strip(q)for q in new if q['type']==typ],typ
ost=[q for q in old if q['type']=='source_trace'];nst=[q for q in new if q['type']=='source_trace']
assert[strip(q)for q in ost]==[strip(q)for q in nst[:len(ost)]]and len(nst)==len(ost)+3,len(nst)
joins=sorted(q['display_name']for q in nst[len(ost):])
assert joins==sorted(['.J30 > .imported_pcb_port_94 to net.PCIE_REFCLK_P','.J30 > .imported_pcb_port_92 to net.PCIE_REFCLK_N','.J2 > .imported_pcb_port_844 to net.GND']),joins
# Port partition by connectivity key: identical except the three merges.
comp=lambda j:{q['source_component_id']:q['name']for q in j if q['type']=='source_component'}
def part(j):
 c=comp(j);g=defaultdict(set)
 for q in j:
  if q['type']=='source_port'and q.get('source_component_id')in c and K in q:g[q[K]].add(f"{c[q['source_component_id']]}.{q.get('pin_number')}")
 return{frozenset(v)for v in g.values()}
po,pn=part(old),part(new)
def group_of(p,P):return next(s for s in P if p in s)
merges=[('J30.55','J2.10'),('J30.53','J2.12'),('J2.1','J80.2')]  # J80 pin 2 is GND
exp=set(po)
for a,b in merges:
 ga,gb=group_of(a,exp),group_of(b,exp);assert ga!=gb,(a,b);exp-={ga,gb};exp|={ga|gb}
assert pn==exp,'port partition differs beyond the three joins'
clean=lambda r:[{k:v for k,v in q.items()if k not in['start_pcb_port_id','end_pcb_port_id','copper_pour_id','is_inside_copper_pour']}for q in r]
a={q['pcb_trace_id']:q for q in old if q['type']=='pcb_trace'};b={q['pcb_trace_id']:q for q in new if q['type']=='pcb_trace'}
added={f'refclk_{i}'for i in range(len(plan['paths']))}
assert len(a)==574 and set(b)-set(a)==added and set(a)<=set(b),(set(b)^set(a))
for tid,t in a.items():assert clean(t['route'])==clean(b[tid]['route'])and t['source_trace_id']==b[tid]['source_trace_id'],tid
spans=lambda r:Counter((u['layer'],tuple(sorted([(round(u['x'],6),round(u['y'],6)),(round(v['x'],6),round(v['y'],6))])),round(max(u['width'],v['width']),6))for u,v in zip(r,r[1:])if u['route_type']==v['route_type']=='wire'and u['layer']==v['layer']and(u['x'],u['y'])!=(v['x'],v['y']))
for i,p in enumerate(plan['paths']):assert spans(b[f'refclk_{i}']['route'])==spans(p['route']),i
via=lambda v:json.dumps({k:x for k,x in v.items()if k not in('pcb_via_id',K)},sort_keys=True)  # GND's connectivity key is renumbered by the join
ov=Counter(via(q)for q in old if q['type']=='pcb_via');nv=Counter(via(q)for q in new if q['type']=='pcb_via');assert not(ov-nv)and sum((nv-ov).values())==6
nb=load(D/'native-build.json');assert nb['input_sha256']==sha and not nb['hard_errors']and nb['tracks']==nb['expected_tracks']==576 and nb['vias']==nb['expected_vias']==668 and nb['port_findings']==192
def unconnected(j):
 pp={x['pcb_port_id']:x for x in j if x['type']=='pcb_port'};sp={x['source_port_id']:x for x in j if x['type']=='source_port'};sc=comp(j)
 return{f"{sc[sp[pp[i]['source_port_id']]['source_component_id']]}.{sp[pp[i]['source_port_id']]['name']}"for e in j if e['type']=='pcb_port_not_connected_error'for i in e['pcb_port_ids']}
gone=unconnected(old)-unconnected(new);assert not unconnected(new)-unconnected(old)and gone=={'J2.PCIe_CLK_P_110','J2.PCIe_CLK_N_112','J2.USB_OTG_ID_101','J30.pin53','J30.pin55'},gone
for f in['independent-checks','acceptance','ground-islands','ctrl-3v3-islands','AON_3V3-islands','outer-via-drill-clearance','inner-via-clearance','power-plane-drill-clearance','module-usb-reference-audit','hub-upstream-reference-audit','reference-audit','clock-reference-audit','controller-clock-reference-audit','cad-verification']:
 assert load(D/(f+'.json'))['input_sha256']==sha,f
checks=load(D/'independent-checks.json');assert not[q for q in checks['routing']+checks['placement']if q['type'].endswith('_error')and q['type']!='pcb_port_not_connected_error']
assert load(D/'ground-islands.json')['main_component_ports']==347 and load(D/'ctrl-3v3-islands.json')['main_component_ports']==72 and load(D/'AON_3V3-islands.json')['rail_port_components']==1
partition=lambda q:sorted(sorted(p['label']for p in g['ports'])for g in q['groups']if g['ports'])
for net in['SYS_5V','HUB_3V3','MODULE_3V3','USB_MUX_OE_N','USB_MUX_SELECT_RECOVERY','PD_RESET','PD_SCL','HDMI_DDC_SCL','HDMI_HPD','AON_3V3','USB_HOST_N','USB_HOST_P','USB_C_SHIELD','USB_C_INPUT_VBUS','SPEAKER_L_P','SPEAKER_L_N','SPEAKER_R_P','SPEAKER_R_N','PCIE_HOST_RX_P','PCIE_HOST_RX_N','PCIE_HOST_TX_P','PCIE_HOST_TX_N','CTRL_BTN_DPAD_LEFT_N','CTRL_BTN_LEFT_STICK_CLICK_N','USB_PORT2_P','USB_PORT2_N','USB_PORT7_P','USB_PORT7_N','HUB_RBIAS','HUB_STRAP_47','HUB_STRAP_50','USB_PORT4_OVERCURRENT_N','USB_PORT4_POWER_EN','CTRL_BTN_VOLUME_DOWN_N']:
 assert partition(load(D/(net+'-islands.json')))==partition(load(B/(net+'-islands.json'))),net
newnets={}
for net in['PCIE_REFCLK_P','PCIE_REFCLK_N']:
 q=load(D/(net+'-islands.json'));assert q['input_sha256']==sha and q['rail_port_components']==1 and q['main_component_ports']==q['rail_ports']==2,net;newnets[net]=q['rail_ports']
assert not load(D/'outer-via-drill-clearance.json')['findings']and not load(D/'inner-via-clearance.json')['below_requirement_pairs']and not load(D/'power-plane-drill-clearance.json')['below_requirement']
assert not load(D/'via-sizes.json')['below_minimum']
for name in['module-usb-reference-audit','hub-upstream-reference-audit','reference-audit','clock-reference-audit','controller-clock-reference-audit']:
 x,y=load(B/(name+'.json')),load(D/(name+'.json'));assert len(x['paths'])==len(y['paths'])
 for p,q in zip(x['paths'],y['paths']):
  for s,t in zip(p['segments'],q['segments']):
   for k in['centerline_without_connected_adjacent_GND_mm','copper_sweep_outside_adjacent_GND_mm2','without_adjacent_GND_outside_own_transition_disks_mm']:assert t[k]<=s[k]+1e-7,(name,k,s[k],t[k])
def planes(rows,d):
 main=set(load(d/'ground-islands.json')['groups'][0]['pour_ids']);out={}
 for layer in['inner1','inner2']:
  out[layer]=unary_union([Polygon([(v['x'],v['y'])for v in q['brep_shape']['outer_ring']['vertices']],[[(v['x'],v['y'])for v in h['vertices']]for h in q['brep_shape'].get('inner_rings',[])])for q in rows if q['type']=='pcb_copper_pour'and q['layer']==layer and q['pcb_copper_pour_id']in main])
 return out
pg=planes(new,D);og=planes(old,B)
newcopper=[r['route']for r in plan['paths']]
region={l:unary_union([Point(q['x'],q['y']).buffer(.43)for r in newcopper for q in r if q['route_type']=='via']+[LineString([(u['x'],u['y']),(v['x'],v['y'])]).buffer(max(u['width'],v['width'])/2+.43)for r in newcopper for u,v in zip(r,r[1:])if u['route_type']==v['route_type']=='wire'and u['layer']==v['layer']==l and(u['x'],u['y'])!=(v['x'],v['y'])])for l in pg}
outside={l:pg[l].symmetric_difference(og[l]).difference(region[l]).area for l in pg};assert all(v<1e-6 for v in outside.values()),outside
cad=load(D/'cad-verification.json');assert cad['actual_placed_meshes_loaded']==295 and cad['failed_mesh_loads']==0
rep=plan['report']
out={'status':'PASS_CARRIER_REFCLK_CONNECTIVITY_AND_PRESERVATION_NOT_SI_OR_HARDWARE_ACCEPTANCE','input_sha256':sha,'tracks':nb['tracks'],'vias':nb['vias'],'remaining_findings':nb['port_findings'],'previous_findings':202,'ports_connected':sorted(gone),'netlist_joins':joins,'connected_nets_ports':newnets,'old_tracks_exact':len(a),'old_barrels_preserved':True,'ground_connected_pads':347,'CTRL_connected_pads':72,'inner_GND_difference_outside_new_copper_mm2':outside,'pair_lengths_mm':{n:rep[n]['length_mm']for n in['PCIE_REFCLK_P','PCIE_REFCLK_N']},'pair':{k:rep['PCIE_REFCLK'][k]for k in['center_length_mm','P_minus_N_mm','corridor_layer_changes','inner_layer_section','corridor_layers']},'impedance_skew_accepted':False,'warnings':checks['counts'],'order_ready':False}
(D/'batch-verification.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
