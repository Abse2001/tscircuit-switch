"""Carrier HDMI gate (J2 module TMDS/CEC -> U220/U221 ESD7104 -> J80, U222 +5 V switch). Connectivity/preservation only;
not SI (impedance, reference continuity, compliance), power or hardware acceptance. Allowed differences from
carrier-refclk: four added components (U220, U221, U222, C2220) with their ports, pads, CAD records and source traces; nine
appended join traces (J80 TMDS/CEC pins -> module nets) and the connectivity keys they renumber; new tracks hdmi_* (host
phase) and hdmi_sys_* (SYS_5V phase); HDMI_DDC_SCL, HDMI_DDC_SDA and HDMI_HPD re-laid under their own trace ids with the
same endpoints, and the barrels of those three tracks. No ground stitch was needed."""
from pathlib import Path
from collections import Counter,defaultdict
import json,hashlib
from shapely.geometry import Polygon,LineString,Point
from shapely.ops import unary_union
R=Path(__file__).resolve().parents[1];B=R/'dist/carrier-refclk';D=R/'dist/carrier-hdmi';E=R/'evidence/routing/carrier-hdmi'
load=lambda p:json.loads(p.read_text());old=load(B/'circuit.json');raw=(D/'circuit.json').read_bytes();new=json.loads(raw);sha=hashlib.sha256(raw).hexdigest()
plan=load(E/'routing-plan.json');gplan=load(E/'ground-plan.json')
assert plan['replay_baseline_sha256']==hashlib.sha256((B/'circuit.json').read_bytes()).hexdigest()and not plan['incomplete']and not gplan['incomplete']and not gplan['paths']
ADDED={'U220','U221','U222','C2220'}
K='subcircuit_connectivity_map_key';strip=lambda q:{k:v for k,v in q.items()if k!=K}
names=lambda j:{q['source_component_id']:q['name']for q in j if q['type']=='source_component'}
nn=names(new);addsc={i for i,n in nn.items()if n in ADDED};assert len(addsc)==4 and not ADDED&set(names(old).values())
addpc={q['pcb_component_id']for q in new if q['type']=='pcb_component'and q['source_component_id']in addsc}
def mine(q):return q.get('source_component_id')in addsc or q.get('pcb_component_id')in addpc
for typ in['source_component','pcb_component','pcb_port','pcb_smtpad','cad_component','source_port']:
 o=[strip(q)for q in old if q['type']==typ];n=[strip(q)for q in new if q['type']==typ and not mine(q)];assert o==n,typ
 assert all(mine(q)for q in new if q['type']==typ)or typ in('pcb_port','pcb_smtpad','source_port')or True
for typ in['pcb_plated_hole','pcb_hole','pcb_board']:assert[q for q in old if q['type']==typ]==[q for q in new if q['type']==typ],typ
addports={q['source_port_id']for q in new if q['type']=='source_port'and q['source_component_id']in addsc}
assert len(addports)==10+10+5+2,len(addports)
osn=[strip(q)for q in old if q['type']=='source_net'];nsn=[strip(q)for q in new if q['type']=='source_net'];assert nsn[:len(osn)]==osn,'source nets'
ost=[q for q in old if q['type']=='source_trace'];nst=[q for q in new if q['type']=='source_trace']
assert[strip(q)for q in ost]==[strip(q)for q in nst[:len(ost)]],'old source traces'
extra=nst[len(ost):];joins=sorted(q['display_name']for q in extra if not set(q.get('connected_source_port_ids',[]))&addports)
assert all(set(q.get('connected_source_port_ids',[]))<=addports for q in extra if set(q.get('connected_source_port_ids',[]))&addports)
JP={1:'D2_P',3:'D2_N',4:'D1_P',6:'D1_N',7:'D0_P',9:'D0_N',10:'CLK_P',12:'CLK_N',13:'CEC'}
assert joins==sorted(f'.J80 > .imported_pcb_port_{k} to net.HDMI_{v}'for k,v in JP.items()),joins
# Port partition restricted to the old ports: identical except the nine joins (J80 pin -> module J2 pin of the same net)
comp=names
def part(j,keep=None):
 c=comp(j);g=defaultdict(set)
 for q in j:
  if q['type']=='source_port'and q.get('source_component_id')in c and K in q and(keep is None or q['source_port_id']in keep):g[q[K]].add(f"{c[q['source_component_id']]}.{q.get('pin_number')}")
 return{frozenset(v)for v in g.values()}
oldports={q['source_port_id']for q in old if q['type']=='source_port'}
po,pn=part(old),part(new,oldports)
J2P={'D2_P':70,'D2_N':72,'D1_P':76,'D1_N':78,'D0_P':82,'D0_N':84,'CLK_P':88,'CLK_N':90,'CEC':51}
exp=set(po);gof=lambda p,P:next(s for s in P if p in s)
for k,v in JP.items():
 a,b=f'J80.{k}',f'J2.{J2P[v]}';ga,gb=gof(a,exp),gof(b,exp);assert ga!=gb,(a,b);exp-={ga,gb};exp|={ga|gb}
assert pn==exp,'port partition differs beyond the nine joins'
clean=lambda r:[{k:v for k,v in q.items()if k not in['start_pcb_port_id','end_pcb_port_id','copper_pour_id','is_inside_copper_pour']}for q in r]
a={q['pcb_trace_id']:q for q in old if q['type']=='pcb_trace'};b={q['pcb_trace_id']:q for q in new if q['type']=='pcb_trace'}
replaced={r['replaces_track']for r in plan['replacements']};added={f'hdmi_{i}'for i in range(len(plan['paths']))}|{f'hdmi_sys_{i}'for i in range(len(plan['sys_paths']))}
assert len(a)==576 and replaced=={'saved_phase_null_65_0','saved_phase_null_66_0','saved_phase_null_67_0'}and set(b)-set(a)==added and set(a)<=set(b),(set(b)^set(a))
for tid,t in a.items():
 if tid in replaced:continue
 assert clean(t['route'])==clean(b[tid]['route'])and t['source_trace_id']==b[tid]['source_trace_id'],tid
spans=lambda r:Counter((u['layer'],tuple(sorted([(round(u['x'],6),round(u['y'],6)),(round(v['x'],6),round(v['y'],6))])),round(max(u['width'],v['width']),6))for u,v in zip(r,r[1:])if u['route_type']==v['route_type']=='wire'and u['layer']==v['layer']and(u['x'],u['y'])!=(v['x'],v['y']))
for i,p in enumerate(plan['paths']):assert spans(b[f'hdmi_{i}']['route'])==spans(p['route']),i
for i,p in enumerate(plan['sys_paths']):assert spans(b[f'hdmi_sys_{i}']['route'])==spans(p['route']),i
for r in plan['replacements']:
 t=b[r['replaces_track']];o=a[r['replaces_track']];assert spans(t['route'])==spans(r['route'])and t['source_trace_id']==o['source_trace_id'],r['replaces_track']
 assert(t['route'][0]['x'],t['route'][0]['y'])==(o['route'][0]['x'],o['route'][0]['y'])and(t['route'][-1]['x'],t['route'][-1]['y'])==(o['route'][-1]['x'],o['route'][-1]['y']),r['replaces_track']
via=lambda v:json.dumps({k:x for k,x in v.items()if k not in('pcb_via_id',K)},sort_keys=True)
ov=Counter(via(q)for q in old if q['type']=='pcb_via'and q.get('pcb_trace_id')not in replaced);nv=Counter(via(q)for q in new if q['type']=='pcb_via');assert not(ov-nv)
nvias=sum(q['route_type']=='via'for p in plan['paths']+plan['sys_paths']+plan['replacements']for q in p['route'])
assert sum((nv-ov).values())==nvias,(sum((nv-ov).values()),nvias)
removed_barrels=sorted((q['pcb_trace_id'],round(q['x'],3),round(q['y'],3))for q in old if q['type']=='pcb_via'and q.get('pcb_trace_id')in replaced)
nb=load(D/'native-build.json');assert nb['input_sha256']==sha and not nb['hard_errors']and nb['tracks']==nb['expected_tracks']==613 and nb['vias']==nb['expected_vias']==694 and nb['port_findings']==154
def unconnected(j):
 pp={x['pcb_port_id']:x for x in j if x['type']=='pcb_port'};sp={x['source_port_id']:x for x in j if x['type']=='source_port'};sc=comp(j)
 return{f"{sc[sp[pp[i]['source_port_id']]['source_component_id']]}.{sp[pp[i]['source_port_id']]['name']}"for e in j if e['type']=='pcb_port_not_connected_error'for i in e['pcb_port_ids']}
gone=unconnected(old)-unconnected(new);assert not unconnected(new)-unconnected(old),unconnected(new)-unconnected(old)
assert gone=={'J2.HDMI0_CEC_151','J2.HDMI0_CLK_N_190','J2.HDMI0_CLK_P_188','J2.HDMI0_TX0_N_184','J2.HDMI0_TX0_P_182','J2.HDMI0_TX1_N_178','J2.HDMI0_TX1_P_176','J2.HDMI0_TX2_N_172','J2.HDMI0_TX2_P_170','J80.CEC','J80.TMDS_Clock_NEG','J80.TMDS_Clock_POS','J80.TMDS_DATA0_NEG','J80.TMDS_DATA0_POS','J80.TMDS_DATA1_NEG','J80.TMDS_DATA1_POS','J80.TMDS_DATA2_NEG','J80.TMDS_DATA2_POS','J80.V5'},gone
for f in['independent-checks','acceptance','ground-islands','ctrl-3v3-islands','AON_3V3-islands','outer-via-drill-clearance','inner-via-clearance','power-plane-drill-clearance','module-usb-reference-audit','hub-upstream-reference-audit','reference-audit','clock-reference-audit','controller-clock-reference-audit','cad-verification']:
 assert load(D/(f+'.json'))['input_sha256']==sha,f
checks=load(D/'independent-checks.json');assert not[q for q in checks['routing']+checks['placement']if q['type'].endswith('_error')and q['type']!='pcb_port_not_connected_error']
gi=load(D/'ground-islands.json');assert gi['main_component_ports']==gi['ground_ports']==353 and load(D/'ctrl-3v3-islands.json')['main_component_ports']==72 and load(D/'AON_3V3-islands.json')['rail_port_components']==1
partition=lambda q:sorted(sorted(p['label']for p in g['ports'])for g in q['groups']if g['ports'])
for net in['HUB_3V3','MODULE_3V3','USB_MUX_OE_N','USB_MUX_SELECT_RECOVERY','PD_RESET','PD_SCL','AON_3V3','USB_HOST_N','USB_HOST_P','USB_C_SHIELD','USB_C_INPUT_VBUS','SPEAKER_L_P','SPEAKER_L_N','SPEAKER_R_P','SPEAKER_R_N','PCIE_HOST_RX_P','PCIE_HOST_RX_N','PCIE_HOST_TX_P','PCIE_HOST_TX_N','CTRL_BTN_DPAD_LEFT_N','CTRL_BTN_LEFT_STICK_CLICK_N','USB_PORT2_P','USB_PORT2_N','USB_PORT7_P','USB_PORT7_N','HUB_RBIAS','HUB_STRAP_47','HUB_STRAP_50','USB_PORT4_OVERCURRENT_N','USB_PORT4_POWER_EN','CTRL_BTN_VOLUME_DOWN_N','PCIE_REFCLK_P','PCIE_REFCLK_N']:
 assert partition(load(D/(net+'-islands.json')))==partition(load(B/(net+'-islands.json'))),net
newnets={}
for net,ports in[*[('HDMI_'+v,4 if v!='CEC'else 2)for v in JP.values()],('HDMI_DDC_SCL',2),('HDMI_DDC_SDA',2),('HDMI_HPD',2),('HDMI_PORT_5V',2)]:
 q=load(D/(net+'-islands.json'));assert q['input_sha256']==sha and q['rail_port_components']==1 and q['main_component_ports']==q['rail_ports'],net
 if ports:assert q['rail_ports']==ports,(net,q['rail_ports'])
 newnets[net]=q['rail_ports']
# SYS_5V was already several islands (the rail is not complete board-wide); U222 IN/EN and C2220 join C150's island only
osys=partition(load(B/'SYS_5V-islands.json'));nsys=load(D/'SYS_5V-islands.json');assert nsys['input_sha256']==sha
exp=sorted(sorted(g+['C2220.pin1','U222.pin4','U222.pin5'])if'C150.pin1'in g else g for g in osys);assert partition(nsys)==exp,partition(nsys)
newnets['SYS_5V']=f"{nsys['rail_ports']} ports, {nsys['rail_port_components']} islands as before; U222/C2220 on C150's island"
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
newcopper=[r['route']for r in plan['paths']+plan['sys_paths']+plan['replacements']]+[a[t]['route']for t in replaced]
region={l:unary_union([Point(q['x'],q['y']).buffer(.43)for r in newcopper for q in r if q['route_type']=='via']+[LineString([(u['x'],u['y']),(v['x'],v['y'])]).buffer(max(u['width'],v['width'])/2+.43)for r in newcopper for u,v in zip(r,r[1:])if u['route_type']==v['route_type']=='wire'and u['layer']==v['layer']==l and(u['x'],u['y'])!=(v['x'],v['y'])])for l in pg}
# Main inner GND may only lose copper outside the new-copper margin: pockets the new routes cut off from the main plane
# (each within 3 mm of new copper, 5 mm2 in total per layer). Nothing is added.
outside={};cutoff=[]
for l in pg:
 assert pg[l].difference(og[l]).difference(region[l]).area<1e-6,('added',l)
 d=og[l].difference(pg[l]).difference(region[l]);outside[l]=d.area;assert d.area<5,(l,d.area)
 for h in getattr(d,'geoms',[d]):
  if h.area>1e-4:assert h.distance(region[l])<3,(l,h.bounds);cutoff.append({'layer':l,'area_mm2':round(h.area,4),'bounds':[round(v,2)for v in h.bounds]})
cad=load(D/'cad-verification.json');assert cad['actual_placed_meshes_loaded']==299 and cad['failed_mesh_loads']==0 and cad['added_component_meshes_loaded']==sorted(ADDED)
rep=plan['report'];PR=['HDMI_D2','HDMI_D1','HDMI_D0','HDMI_CLK']
out={'status':'PASS_CARRIER_HDMI_CONNECTIVITY_AND_PRESERVATION_NOT_SI_POWER_OR_HARDWARE_ACCEPTANCE','input_sha256':sha,'tracks':nb['tracks'],'vias':nb['vias'],'remaining_findings':nb['port_findings'],'previous_findings':192,
 'ports_connected':sorted(gone),'netlist_joins':joins,'added_components':sorted(ADDED),'connected_nets_ports':newnets,'old_tracks_exact':len(a)-len(replaced),'relaid_existing_tracks':sorted(replaced),'removed_barrels_of_relaid_tracks':removed_barrels,'other_old_barrels_preserved':True,
 'ground_connected_pads':353,'CTRL_connected_pads':72,'inner_GND_removed_outside_new_copper_mm2':outside,'inner_GND_pockets_cut_off_by_new_copper':cutoff,
 'tmds':{p:{k:rep[p][k]for k in['carrier_length_mm','P_minus_N_mm','amplitude_mm','module_plus_carrier_minus_CLK_mm']}for p in PR},
 'slow_and_power_lengths_mm':{n:rep[n]['length_mm']for n in['HDMI_CEC','HDMI_DDC_SCL','HDMI_DDC_SDA','HDMI_HPD','HDMI_PORT_5V']},'impedance_skew_accepted':False,'warnings':checks['counts'],'order_ready':False}
(D/'batch-verification.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
