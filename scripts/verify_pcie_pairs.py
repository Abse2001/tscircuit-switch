"""PCIe pair gate (J2 -> J30 RX/TX). Connectivity/preservation only; not SI (impedance, skew), power or hardware acceptance.
Allowed differences from remaining-nets-batch1: the documented J30 P/N selector swap (4 source traces), the four new
pair tracks plus ground stitches, and two re-laid slow-signal tracks (same ids, endpoints and source traces)."""
from pathlib import Path
from collections import Counter
import json,hashlib
from shapely.geometry import Polygon,LineString,Point
from shapely.ops import unary_union
R=Path(__file__).resolve().parents[1];B=R/'dist/remaining-nets-batch1';D=R/'dist/pcie-pairs';E=R/'evidence/routing/pcie-pairs'
load=lambda p:json.loads(p.read_text());old=load(B/'circuit.json');raw=(D/'circuit.json').read_bytes();new=json.loads(raw);sha=hashlib.sha256(raw).hexdigest()
plan=load(E/'routing-plan.json');gplan=load(E/'ground-plan.json');assert plan['baseline_sha256']==hashlib.sha256((B/'circuit.json').read_bytes()).hexdigest()and not plan['incomplete']and not gplan['incomplete']
# J30 swap: exactly the four PCIe source traces at J30 (each recorded twice) change their port (41<->43, 47<->49), and those four
# ports trade connectivity keys; every other preserved record is identical.
comp={q['source_component_id']:q['name']for q in old if q['type']=='source_component'}
port={(comp[q['source_component_id']],q.get('pin_number')):q['source_port_id']for q in old if q['type']=='source_port'and q.get('source_component_id')in comp}
sw={port[('J30',a)]:port[('J30',b)]for a,b in[(41,43),(43,41),(47,49),(49,47)]}
okey={q['source_port_id']:q.get('subcircuit_connectivity_map_key')for q in old if q['type']=='source_port'}
pcb2src={q['pcb_port_id']:q['source_port_id']for q in old if q['type']=='pcb_port'}
keyswaps=0
def swapped(q):
 global keyswaps
 sid=q.get('source_port_id')or pcb2src.get(q.get('pcb_port_id'))
 if q['type']in('source_port','pcb_port')and sid in sw and'subcircuit_connectivity_map_key'in q:
  keyswaps+=1;return{**q,'subcircuit_connectivity_map_key':okey[sw[sid]]}
 return q
for typ in['source_component','source_port','source_net','pcb_component','pcb_port','pcb_smtpad','pcb_plated_hole','pcb_hole','cad_component','pcb_board']:
 assert[swapped(q)for q in old if q['type']==typ]==[q for q in new if q['type']==typ],typ
assert keyswaps in(4,8),keyswaps
ost=[q for q in old if q['type']=='source_trace'];nst=[q for q in new if q['type']=='source_trace'];assert len(ost)==len(nst)
changed=0
for a,b in zip(ost,nst):
 if a==b:continue
 want={**a,'connected_source_port_ids':[sw.get(x,x)for x in a['connected_source_port_ids']]}
 drop=lambda q:{k:v for k,v in q.items()if k not in('display_name','max_length')}
 assert drop(want)==drop(b),(a,b);changed+=1
assert changed==8,changed  # the baseline carries each J30 PCIe source trace twice
clean=lambda r:[{k:v for k,v in q.items()if k not in['start_pcb_port_id','end_pcb_port_id','copper_pour_id','is_inside_copper_pour']}for q in r]
a={q['pcb_trace_id']:q for q in old if q['type']=='pcb_trace'};b={q['pcb_trace_id']:q for q in new if q['type']=='pcb_trace'}
replaced={r['replaces_track']for r in plan['replacements']};added={f'pcie_{i}'for i in range(len(plan['paths']))}|{f'pcie_ground_{i}'for i in range(len(gplan['paths']))}
assert len(a)==565 and set(b)-set(a)==added and set(a)<=set(b),(set(b)^set(a))
for tid,t in a.items():
 if tid in replaced:continue
 assert clean(t['route'])==clean(b[tid]['route'])and t['source_trace_id']==b[tid]['source_trace_id'],tid
spans=lambda r:Counter((u['layer'],tuple(sorted([(round(u['x'],6),round(u['y'],6)),(round(v['x'],6),round(v['y'],6))])),round(max(u['width'],v['width']),6))for u,v in zip(r,r[1:])if u['route_type']==v['route_type']=='wire'and u['layer']==v['layer']and(u['x'],u['y'])!=(v['x'],v['y']))
for i,p in enumerate(plan['paths']):assert spans(b[f'pcie_{i}']['route'])==spans(p['route']),i
for i,p in enumerate(gplan['paths']):assert spans(b[f'pcie_ground_{i}']['route'])==spans(p['route']),i
for r in plan['replacements']:
 t=b[r['replaces_track']];o=a[r['replaces_track']];assert spans(t['route'])==spans(r['route'])and t['source_trace_id']==o['source_trace_id']
 assert(t['route'][0]['x'],t['route'][0]['y'])==(o['route'][0]['x'],o['route'][0]['y'])and(t['route'][-1]['x'],t['route'][-1]['y'])==(o['route'][-1]['x'],o['route'][-1]['y'])
via=lambda v:json.dumps({k:x for k,x in v.items()if k!='pcb_via_id'},sort_keys=True)
ov=Counter(via(q)for q in old if q['type']=='pcb_via'and q.get('pcb_trace_id')not in replaced);nv=Counter(via(q)for q in new if q['type']=='pcb_via');assert not(ov-nv)
nxy={(round(q['x'],3),round(q['y'],3))for q in new if q['type']=='pcb_via'}
removed_barrels=sorted((q['pcb_trace_id'],round(q['x'],3),round(q['y'],3))for q in old if q['type']=='pcb_via'and q.get('pcb_trace_id')in replaced and(round(q['x'],3),round(q['y'],3))not in nxy)
nb=load(D/'native-build.json');assert nb['input_sha256']==sha and not nb['hard_errors']and nb['tracks']==nb['expected_tracks']and nb['vias']==nb['expected_vias']and nb['port_findings']==218
# Exactly the eight PCIe ports leave the unconnected list.
def unconnected(j):
 pp={x['pcb_port_id']:x for x in j if x['type']=='pcb_port'};sp={x['source_port_id']:x for x in j if x['type']=='source_port'};sc={x['source_component_id']:x['name']for x in j if x['type']=='source_component'}
 return{f"{sc[sp[pp[i]['source_port_id']]['source_component_id']]}.{sp[pp[i]['source_port_id']]['name']}"for e in j if e['type']=='pcb_port_not_connected_error'for i in e['pcb_port_ids']}
gone=unconnected(old)-unconnected(new);assert not unconnected(new)-unconnected(old)and gone=={'J2.PCIe_RX_N_118','J2.PCIe_RX_P_116','J2.PCIe_TX_N_124','J2.PCIe_TX_P_122','J30.pin41','J30.pin43','J30.pin47','J30.pin49'},gone
for f in['independent-checks','acceptance','ground-islands','ctrl-3v3-islands','AON_3V3-islands','outer-via-drill-clearance','inner-via-clearance','power-plane-drill-clearance','module-usb-reference-audit','hub-upstream-reference-audit','reference-audit','clock-reference-audit','controller-clock-reference-audit','cad-verification']:
 assert load(D/(f+'.json'))['input_sha256']==sha,f
checks=load(D/'independent-checks.json');assert not[q for q in checks['routing']+checks['placement']if q['type'].endswith('_error')and q['type']!='pcb_port_not_connected_error']
assert load(D/'ground-islands.json')['main_component_ports']==346 and load(D/'ctrl-3v3-islands.json')['main_component_ports']==72 and load(D/'AON_3V3-islands.json')['rail_port_components']==1
partition=lambda q:sorted(sorted(p['label']for p in g['ports'])for g in q['groups']if g['ports'])
for net in['SYS_5V','HUB_3V3','MODULE_3V3','USB_MUX_OE_N','USB_MUX_SELECT_RECOVERY','PD_RESET','PD_SCL','HDMI_DDC_SCL','HDMI_HPD','AON_3V3','USB_HOST_N','USB_HOST_P']+['USB_C_SHIELD','USB_C_INPUT_VBUS','SPEAKER_L_P','SPEAKER_L_N','SPEAKER_R_P','SPEAKER_R_N']:
 assert partition(load(D/(net+'-islands.json')))==partition(load(B/(net+'-islands.json'))),net
newnets={}
for net in['PCIE_HOST_RX_P','PCIE_HOST_RX_N','PCIE_HOST_TX_P','PCIE_HOST_TX_N','CTRL_BTN_DPAD_LEFT_N','CTRL_BTN_LEFT_STICK_CLICK_N']:
 q=load(D/(net+'-islands.json'));assert q['input_sha256']==sha and q['rail_port_components']==1 and q['main_component_ports']==q['rail_ports'],net;newnets[net]=q['rail_ports']
assert not load(D/'outer-via-drill-clearance.json')['findings']and not load(D/'inner-via-clearance.json')['below_requirement_pairs']and not load(D/'power-plane-drill-clearance.json')['below_requirement']
refdelta={}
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
newcopper=[r['route']for r in plan['paths']+plan['replacements']+gplan['paths']]+[a[t]['route']for t in replaced]
region={l:unary_union([Point(q['x'],q['y']).buffer(.43)for r in newcopper for q in r if q['route_type']=='via']+[LineString([(u['x'],u['y']),(v['x'],v['y'])]).buffer(max(u['width'],v['width'])/2+.43)for r in newcopper for u,v in zip(r,r[1:])if u['route_type']==v['route_type']=='wire'and u['layer']==v['layer']==l and(u['x'],u['y'])!=(v['x'],v['y'])])for l in pg}
outside={l:pg[l].symmetric_difference(og[l]).difference(region[l]).area for l in pg};assert all(v<1e-6 for v in outside.values()),outside
cad=load(D/'cad-verification.json');assert cad['actual_placed_meshes_loaded']==295 and cad['failed_mesh_loads']==0
rep=plan['report']
out={'status':'PASS_PCIE_PAIRS_CONNECTIVITY_AND_PRESERVATION_NOT_SI_POWER_OR_HARDWARE_ACCEPTANCE','input_sha256':sha,'tracks':nb['tracks'],'vias':nb['vias'],'remaining_findings':nb['port_findings'],'previous_findings':234,'ports_connected':sorted(gone),'newly_connected_nets':newnets,'j30_polarity_swap':plan['j30_polarity_swap'],'source_traces_changed_by_swap':changed,'port_connectivity_keys_swapped':keyswaps,'old_tracks_exact':len(a)-len(replaced),'rerouted_existing_tracks':sorted(replaced),'removed_barrels_of_rerouted_tracks':removed_barrels,'other_old_barrels_preserved':True,'ground_connected_pads':346,'CTRL_connected_pads':72,'inner_GND_difference_outside_new_copper_mm2':outside,'pair_lengths_mm':{n:rep[n]['length_mm']for n in['PCIE_HOST_TX_P','PCIE_HOST_TX_N','PCIE_HOST_RX_P','PCIE_HOST_RX_N']},'intra_pair_P_minus_N_mm':{l:rep[l]['P_minus_N_mm']for l in['TX','RX']},'impedance_skew_refclk_accepted':False,'warnings':checks['counts'],'order_ready':False}
(D/'batch-verification.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
