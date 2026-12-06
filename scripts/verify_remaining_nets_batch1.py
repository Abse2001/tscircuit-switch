"""Batch 1 gate (USB-C shield, USB-C VBUS sense, speakers). Connectivity/preservation only; not SI, power or hardware acceptance."""
from pathlib import Path
from collections import Counter
import json,hashlib
from shapely.geometry import Polygon,LineString,Point
from shapely.ops import unary_union
R=Path(__file__).resolve().parents[1];B=R/'dist/aon-short-trunk';D=R/'dist/remaining-nets-batch1';E=R/'evidence/routing/remaining-nets-batch1'
load=lambda p:json.loads(p.read_text());old=load(B/'circuit.json');raw=(D/'circuit.json').read_bytes();new=json.loads(raw);sha=hashlib.sha256(raw).hexdigest()
plan=load(E/'routing-plan.json');gplan=load(E/'ground-plan.json');assert plan['baseline_sha256']==hashlib.sha256((B/'circuit.json').read_bytes()).hexdigest()and not plan['incomplete']and not gplan['incomplete']
for typ in['source_component','source_port','source_net','source_trace','pcb_component','pcb_port','pcb_smtpad','pcb_plated_hole','pcb_hole','cad_component','pcb_board']:
 assert[q for q in old if q['type']==typ]==[q for q in new if q['type']==typ],typ
clean=lambda r:[{k:v for k,v in q.items()if k not in['start_pcb_port_id','end_pcb_port_id','copper_pour_id','is_inside_copper_pour']}for q in r]
a={q['pcb_trace_id']:q for q in old if q['type']=='pcb_trace'};b={q['pcb_trace_id']:q for q in new if q['type']=='pcb_trace'}
replaced={r['replaces_track']for r in plan['replacements']};added={f'batch1_{i}'for i in range(len(plan['paths']))}|{f'batch1_ground_{i}'for i in range(len(gplan['paths']))}
assert len(a)==553 and set(b)-set(a)==added and set(a)<=set(b),(set(b)^set(a))
for tid,t in a.items():
 if tid in replaced:continue
 assert clean(t['route'])==clean(b[tid]['route'])and t['source_trace_id']==b[tid]['source_trace_id'],tid
spans=lambda r:Counter((u['layer'],tuple(sorted([(round(u['x'],6),round(u['y'],6)),(round(v['x'],6),round(v['y'],6))])),round(max(u['width'],v['width']),6))for u,v in zip(r,r[1:])if u['route_type']==v['route_type']=='wire'and u['layer']==v['layer']and(u['x'],u['y'])!=(v['x'],v['y']))
for i,p in enumerate(plan['paths']):assert spans(b[f'batch1_{i}']['route'])==spans(p['route']),i
for i,p in enumerate(gplan['paths']):assert spans(b[f'batch1_ground_{i}']['route'])==spans(p['route']),i
for r in plan['replacements']:
 t=b[r['replaces_track']];assert spans(t['route'])==spans(r['route'])and t['source_trace_id']==a[r['replaces_track']]['source_trace_id']
 assert(t['route'][0]['x'],t['route'][0]['y'])==(a[r['replaces_track']]['route'][0]['x'],a[r['replaces_track']]['route'][0]['y'])and(t['route'][-1]['x'],t['route'][-1]['y'])==(a[r['replaces_track']]['route'][-1]['x'],a[r['replaces_track']]['route'][-1]['y'])
via=lambda v:json.dumps({k:x for k,x in v.items()if k!='pcb_via_id'},sort_keys=True)
ov=Counter(via(q)for q in old if q['type']=='pcb_via');nv=Counter(via(q)for q in new if q['type']=='pcb_via');assert not(ov-nv)
nb=load(D/'native-build.json');assert nb['input_sha256']==sha and not nb['hard_errors']and nb['tracks']==nb['expected_tracks']and nb['vias']==nb['expected_vias']and nb['port_findings']==234
for f in['independent-checks','acceptance','ground-islands','ctrl-3v3-islands','AON_3V3-islands','outer-via-drill-clearance','inner-via-clearance','power-plane-drill-clearance','module-usb-reference-audit','hub-upstream-reference-audit','reference-audit','clock-reference-audit','controller-clock-reference-audit','cad-verification']:
 assert load(D/(f+'.json'))['input_sha256']==sha,f
checks=load(D/'independent-checks.json');assert not[q for q in checks['routing']+checks['placement']if q['type'].endswith('_error')and q['type']!='pcb_port_not_connected_error']
assert load(D/'ground-islands.json')['main_component_ports']==346 and load(D/'ctrl-3v3-islands.json')['main_component_ports']==72 and load(D/'AON_3V3-islands.json')['rail_port_components']==1
partition=lambda q:sorted(sorted(p['label']for p in g['ports'])for g in q['groups']if g['ports'])
for net in['SYS_5V','HUB_3V3','MODULE_3V3','USB_MUX_OE_N','USB_MUX_SELECT_RECOVERY','PD_RESET','PD_SCL','HDMI_DDC_SCL','HDMI_HPD','AON_3V3','USB_HOST_N','USB_HOST_P']:
 assert partition(load(D/(net+'-islands.json')))==partition(load(B/(net+'-islands.json'))),net
newnets={}
for net in plan['nets']:
 q=load(D/(net+'-islands.json'));assert q['input_sha256']==sha and q['rail_port_components']==1 and q['main_component_ports']==q['rail_ports'],net;newnets[net]=q['rail_ports']
assert not load(D/'outer-via-drill-clearance.json')['findings']and not load(D/'inner-via-clearance.json')['below_requirement_pairs']and not load(D/'power-plane-drill-clearance.json')['below_requirement']
for name in['module-usb-reference-audit','hub-upstream-reference-audit','reference-audit','clock-reference-audit','controller-clock-reference-audit']:
 x,y=load(B/(name+'.json')),load(D/(name+'.json'));assert len(x['paths'])==len(y['paths'])
 for p,q in zip(x['paths'],y['paths']):
  for s,t in zip(p['segments'],q['segments']):
   for k in['centerline_without_connected_adjacent_GND_mm','copper_sweep_outside_adjacent_GND_mm2','without_adjacent_GND_outside_own_transition_disks_mm']:assert t[k]<=s[k]+1e-7,(name,k)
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
out={'status':'PASS_BATCH1_CONNECTIVITY_AND_PRESERVATION_NOT_SI_POWER_OR_HARDWARE_ACCEPTANCE','input_sha256':sha,'tracks':nb['tracks'],'vias':nb['vias'],'remaining_findings':nb['port_findings'],'previous_findings':264,'newly_connected_nets':newnets,'old_tracks_exact':len(a)-len(replaced),'rerouted_existing_tracks':sorted(replaced),'all_old_barrels_preserved':True,'ground_connected_pads':346,'CTRL_connected_pads':72,'inner_GND_difference_outside_new_copper_mm2':outside,'path_lengths_mm':{f"{p['net']} {p['source'][0]}.{p['source'][1]}->{p['destination'][0]}.{p['destination'][1]}":p['length_mm']for p in plan['paths']},'warnings':checks['counts'],'order_ready':False}
(D/'batch-verification.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
