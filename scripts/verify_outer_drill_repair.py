"""Exact scope, physical nets, outer/inner drills and retained RF coverage."""
from pathlib import Path
from collections import Counter
import json,hashlib,math
from shapely.geometry import Point,Polygon,LineString
from shapely.ops import unary_union
R=Path(__file__).resolve().parents[1];B=R/'dist/hub-upstream-pair';D=R/'dist/outer-drill-repair';E=R/'evidence/routing/outer-drill-repair';load=lambda p:json.loads(p.read_text())
p=load(E/'plan.json');old=load(B/'circuit.json');raw=(D/'circuit.json').read_bytes();new=json.loads(raw);sha=hashlib.sha256(raw).hexdigest();assert hashlib.sha256((B/'circuit.json').read_bytes()).hexdigest()==p['baseline_sha256']
paths={t['replaces_track']:t for t in p['paths']};assert len(paths)==34 and len(p['moves'])==32 and len(p['stationary_via_wire_reliefs'])==2 and not p['failed']
strip=lambda r:[{k:v for k,v in q.items()if k not in ['start_pcb_port_id','end_pcb_port_id','is_inside_copper_pour','copper_pour_id']}for q in r]
a={t['pcb_trace_id']:t for t in old if t['type']=='pcb_trace'};b={t['pcb_trace_id']:t for t in new if t['type']=='pcb_trace'};assert a.keys()==b.keys()and len(b)==549
for tid,t in a.items():
 assert t.get('source_trace_id')==b[tid].get('source_trace_id')and t.get('connectsTo')==b[tid].get('connectsTo'),('Binding changed',tid)
 assert strip(b[tid]['route'])==strip(paths[tid]['route']if tid in paths else t['route']),('Unexpected copper',tid)
manual=[m for m in p['moves']if m['unbound_manual_via']];assert len(manual)==1;mv=manual[0]
oldvia=next(v for v in old if v['type']=='pcb_via'and math.dist((v['x'],v['y']),mv['from_xy_mm'])<1e-7);ports=set(oldvia['pcb_port_ids']);delta=[v-u for u,v in zip(mv['from_xy_mm'],mv['to_xy_mm'])]
for typ in ['source_component','source_port','source_net','source_trace','pcb_component','pcb_port','pcb_smtpad','pcb_plated_hole','cad_component','pcb_board']:
 aa={q[typ+'_id']:q for q in old if q['type']==typ};bb={q[typ+'_id']:q for q in new if q['type']==typ};assert aa.keys()==bb.keys(),typ
 for key,q in aa.items():
  expected=q
  if typ=='pcb_component'and math.dist((q['center']['x'],q['center']['y']),mv['from_xy_mm'])<1e-7:
   assert q['source_component_id'].startswith('source_manually_placed_via_');expected={**q,'center':{'x':mv['to_xy_mm'][0],'y':mv['to_xy_mm'][1]}}
  if typ=='pcb_port'and key in ports:expected={**q,'x':q['x']+delta[0],'y':q['y']+delta[1]}
  if typ=='pcb_port'and key in ports:
   assert all(abs(bb[key][k]-expected[k])<1e-7 for k in ['x','y']);assert {k:v for k,v in bb[key].items()if k not in ['x','y']}=={k:v for k,v in expected.items()if k not in ['x','y']}
  else:assert bb[key]==expected,(typ,key)
ns={q['source_net_id']:q['name']for q in old if q['type']=='source_net'};st={q['source_trace_id']:q for q in old if q['type']=='source_trace'}
def net(t):
 sid=t.get('source_trace_id');return ns[sid]if sid in ns else next(iter({ns[n]for n in st.get(sid,{}).get('connected_source_net_ids',[])}))
tn={k:net(v)for k,v in a.items()}
def vk(v,transform=False):
 xy=[v['x'],v['y']];n=tn.get(v.get('pcb_trace_id'),ns.get(v.get('source_net_id')))
 if transform:
  m=next((m for m in p['moves']if m['net']==n and math.dist(xy,m['from_xy_mm'])<1e-7),None)
  if m:xy=m['to_xy_mm']
 return(v.get('pcb_trace_id'),n,*(round(q,7)for q in xy),v['hole_diameter'],v['outer_diameter'],tuple(v['layers']),v.get('from_layer'),v.get('to_layer'),v.get('tented_on_top'),v.get('tented_on_bottom'))
assert Counter(vk(v,True)for v in old if v['type']=='pcb_via')==Counter(vk(v)for v in new if v['type']=='pcb_via')
for name in ['native-build','independent-checks','ground-islands','ctrl-3v3-islands','reference-audit','clock-reference-audit','hub-upstream-reference-audit','controller-clock-reference-audit','ground-reference-measurement','inner-via-clearance','outer-via-drill-clearance','power-plane-drill-clearance']:assert load(D/(name+'.json'))['input_sha256']==sha,name
native=load(D/'native-build.json');assert not native['hard_errors']and native['replacement_routes_applied']==34 and native['tracks']==549 and native['vias']==591 and native['port_findings']==272
acc=load(D/'acceptance.json');assert acc['phase_candidate_passes']and acc['selected_nets']==190 and acc['selected_pcb_ports']==988
assert load(D/'ground-islands.json')['main_component_ports']==346 and load(D/'ctrl-3v3-islands.json')['main_component_ports']==72
partition=lambda g:sorted(sorted(q['label']for q in group['ports'])for group in g['groups']if group['ports'])
for n in ['SYS_5V','AON_3V3','HUB_3V3','USB_PORT4_OVERCURRENT_N','USB_PORT4_POWER_EN','HUB_STRAP_40','HUB_STRAP_17','HUB_STRAP_31','MODULE_3V3','PD_SCL','HUB_RBIAS','HUB_UPSTREAM_N','HUB_UPSTREAM_P']:
 q=load(D/(n+'-islands.json'));assert q['input_sha256']==sha and partition(q)==partition(load(B/(n+'-islands.json'))),n
outer=load(D/'outer-via-drill-clearance.json');assert outer['baseline_sha256']==p['baseline_sha256']and outer['baseline_findings']==42 and not outer['findings']and not outer['unresolved_via_nets']
assert not load(D/'inner-via-clearance.json')['below_requirement_pairs']and not load(D/'power-plane-drill-clearance.json')['below_requirement']
# Moving a signal via changes its intentional own-hole projection. Preserve
# outside the unchanged0.45mm convention; report full own-zone totals explicitly.
def planes(j,ground):
 ids=set(ground['groups'][0]['pour_ids']);out={}
 for layer in ['inner1','inner2']:
  ps=[]
  for q in j:
   if q['type']=='pcb_copper_pour'and q['layer']==layer and q['pcb_copper_pour_id']in ids:
    s=q['brep_shape'];ps.append(Polygon([(v['x'],v['y'])for v in s['outer_ring']['vertices']], [[(v['x'],v['y'])for v in h['vertices']]for h in s.get('inner_rings',[])]))
  out[layer]=unary_union(ps)
 return out
pg0=planes(old,load(B/'ground-islands.json'));pg1=planes(new,load(D/'ground-islands.json'));own_projection_changes=[]
for name,base in [('reference-audit',B/'reference-audit.json'),('clock-reference-audit',B/'clock-reference-audit.json'),('hub-upstream-reference-audit',B/'hub-upstream-reference-audit.json'),('controller-clock-reference-audit',E/'baseline-controller-clock-reference.json')]:
 x,y=load(base),load(D/(name+'.json'));assert len(x['paths'])==len(y['paths']);nets={q['net']for q in x['paths']};tr=[t for t in old if t['type']=='pcb_trace'and tn[t['pcb_trace_id']]in nets];assert len(tr)==len(x['paths'])
 for t,u,v in zip(tr,x['paths'],y['paths']):
  tid=t['pcb_trace_id'];assert u['net']==v['net']==tn[tid]and len(u['segments'])==len(v['segments'])
  for s,z in zip(u['segments'],v['segments']):
   assert z['without_adjacent_GND_outside_own_transition_disks_mm']<=s['without_adjacent_GND_outside_own_transition_disks_mm']+1e-7,(name,tid,'outside own zones')
   for k in ['centerline_without_connected_adjacent_GND_mm','copper_sweep_outside_adjacent_GND_mm2']:
    if tid not in paths:assert z[k]<=s[k]+1e-7,(name,tid,k)
    elif z[k]>s[k]+1e-7:own_projection_changes.append({'trace':tid,'segment':s['index'],'metric':k,'before':s[k],'after':z[k]})
  if tid in paths:
   r0=t['route'];r1=b[tid]['route'];zones0=unary_union([Point(q['x'],q['y']).buffer(.45)for q in r0 if q['route_type']=='via']);zones1=unary_union([Point(q['x'],q['y']).buffer(.45)for q in r1 if q['route_type']=='via'])
   for i,(aa,bb)in enumerate(zip(r1,r1[1:])):
    if aa['route_type']==bb['route_type']=='wire'and aa['layer']==bb['layer']and aa['layer']in ['top','bottom']:
     layer='inner1'if aa['layer']=='top'else'inner2';width=max(aa['width'],bb['width'])/2
     before=LineString([(r0[i]['x'],r0[i]['y']),(r0[i+1]['x'],r0[i+1]['y'])]).buffer(width).difference(pg0[layer]);after=LineString([(aa['x'],aa['y']),(bb['x'],bb['y'])]).buffer(width).difference(pg1[layer])
     assert after.difference(zones1).area<=before.difference(zones0).area+1e-7,(tid,i,'copper sweep outside own holes')
     assert after.difference(before).difference(zones0.union(zones1)).area<1e-7,(tid,i,'new missing GND outside transition')
ref=load(D/'ground-reference-measurement.json');assert all(q[layer]['outside_all_signal_via_zones_without_GND_mm']<1e-7 and q[layer]['wire_plus_0p15mm_lateral_margin_missing_GND_mm2']<1e-7 for q in ref['legs']for layer in ['top','bottom'])
# Preserve the newer hub pair's lateral margin too.
hub=[t for t in new if t['type']=='pcb_trace'and t['pcb_trace_id'].startswith('hub_upstream_pair_')];zones=unary_union([Point(q['x'],q['y']).buffer(.6)for t in hub for q in t['route']if q['route_type']=='via'])
for t in hub:
 for aa,bb in zip(t['route'],t['route'][1:]):
  if aa['route_type']==bb['route_type']=='wire'and aa['layer']==bb['layer']:
   g=LineString([(aa['x'],aa['y']),(bb['x'],bb['y'])]).buffer(max(aa['width'],bb['width'])/2+.15);assert g.difference(pg1['inner1'if aa['layer']=='top'else'inner2']).difference(zones).area<1e-7
out={'status':'PASS_BOUNDED_OUTER_DRILL_REPAIR_GEOMETRY_NOT_FULL_DFM','input_sha256':sha,'tracks':549,'vias':591,'remaining_findings':272,'outer_drill_findings_before':42,'outer_drill_findings_after':0,'outer_drill_requirement_mm':.2,'outer_minimum_nearby_mm':outer['minimum_nearby_drill_to_track_mm'],'via_sites_moved':32,'largest_via_displacement_mm':max(m['displacement_mm']for m in p['moves']),'stationary_via_wire_reliefs':p['stationary_via_wire_reliefs'],'changed_tracks':34,'other_515_tracks_copper_and_bindings_exact':True,'supplier_parts_pads_and_CAD_exact':True,'one_manual_GND_primitive_and_four_ports_follow_its_move':True,'all_via_counts_sizes_layers_tenting_preserved':True,'selected_nets':190,'selected_ports':988,'GND_connected_pads':346,'CTRL_connected_pads':72,'own_signal_transition_projection_changes':own_projection_changes,'outside_original_0p45mm_transition_convention_reference_not_worse':True,'warnings':load(D/'independent-checks.json')['counts'],'full_manufacturing_gerber_stackup_SI_and_hardware_accepted':False,'CAD_meshes_reloaded':False,'order_ready':False,'goal_status':'ACTIVE'}
(D/'milestone-verification.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
