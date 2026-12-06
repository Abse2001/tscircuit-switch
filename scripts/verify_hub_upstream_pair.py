"""Scope, connectivity, reference, drill and retained-copper milestone guards."""
from pathlib import Path
from collections import Counter
import json,hashlib,math
R=Path(__file__).resolve().parents[1];B=R/'dist/audio-transition-returns';D=R/'dist/hub-upstream-pair';E=R/'evidence/controller/hub-upstream-pair';load=lambda p:json.loads(p.read_text())
p=load(E/'reference-aware-plan.json');old=load(B/'circuit.json');raw=(D/'circuit.json').read_bytes();new=json.loads(raw);sha=hashlib.sha256(raw).hexdigest();assert hashlib.sha256((B/'circuit.json').read_bytes()).hexdigest()==p['baseline_sha256']
clean=lambda t:{**t,'route':[{k:v for k,v in q.items()if k not in ['is_inside_copper_pour','copper_pour_id']}for q in t['route']]}
a={t['pcb_trace_id']:clean(t)for t in old if t['type']=='pcb_trace'};b={t['pcb_trace_id']:clean(t)for t in new if t['type']=='pcb_trace'};replaced=set(p['old_tracks_replaced']);assert len(a)==547 and len(b)==549 and len(replaced)==8
assert all(b[k]==v for k,v in a.items()if k not in replaced),'Unlisted old track changed'
oldcs={c['source_component_id']:c['name']for c in old if c['type']=='source_component'};oldsp={q['source_port_id']:(oldcs[q['source_component_id']],q['pin_number'])for q in old if q['type']=='source_port'and q['source_component_id']in oldcs};oldports={oldsp[q['source_port_id']]:q for q in old if q['type']=='pcb_port'and q['source_port_id']in oldsp}
for t in p['restored_paths']:
 route=b[t['replaces_track']]['route'];expected=t['route'];strip=lambda r:[{k:v for k,v in q.items()if k not in ['start_pcb_port_id','end_pcb_port_id']}for q in r]
 assert strip(route)==strip(expected),(t['replaces_track'],'Replacement differs from plan')
 for end in [0,-1]:
  u,v=a[t['replaces_track']]['route'][end],route[end]
  if end==-1 and t.get('destination_retarget'):
   assert t['replaces_track']=='hub_3v3_18'and t['destination_retarget']==['C101',1];q=oldports['C101',1];u={'x':q['x'],'y':q['y'],'layer':q['layers'][0]}
  assert math.dist((u['x'],u['y']),(v['x'],v['y']))<1e-7 and u['layer']==v['layer']
for typ in ['source_component','source_port','source_net','source_trace','pcb_component','pcb_port','pcb_smtpad','pcb_plated_hole','cad_component','pcb_board']:
 a0={x[typ+'_id']:x for x in old if x['type']==typ};b0={x[typ+'_id']:x for x in new if x['type']==typ};assert all(b0.get(k)==v for k,v in a0.items()),typ
 if typ!='source_trace':assert len(b0)-len(a0)=={'source_port':8,'pcb_port':8,'pcb_component':2}.get(typ,0),typ
key=lambda v:(v.get('pcb_trace_id'),round(v['x'],7),round(v['y'],7),v['hole_diameter'],v['outer_diameter'],tuple(v['layers']))
va=Counter(key(v)for v in old if v['type']=='pcb_via');vb=Counter(key(v)for v in new if v['type']=='pcb_via');assert all(k[0]in replaced for k in va-vb),'Unlisted old barrel moved'
for name in ['native-build','independent-checks','ground-islands','ctrl-3v3-islands','reference-audit','clock-reference-audit','ground-reference-measurement','inner-via-clearance','power-plane-drill-clearance','hub-upstream-reference-audit','outer-via-drill-clearance']:
 assert load(D/(name+'.json'))['input_sha256']==sha,name
native=load(D/'native-build.json');assert not native['hard_errors']and native['port_findings']==272 and native['tracks']==549 and native['vias']==native['expected_vias']
acc=load(D/'acceptance.json');assert acc['phase_candidate_passes']and acc['selected_nets']==190 and acc['selected_pcb_ports']==988
assert load(D/'ground-islands.json')['main_component_ports']==346 and load(D/'ctrl-3v3-islands.json')['main_component_ports']==72
partition=lambda g:sorted(sorted(x['label']for x in q['ports'])for q in g['groups']if q['ports'])
for net in ['SYS_5V','AON_3V3','HUB_3V3','USB_PORT4_OVERCURRENT_N','USB_PORT4_POWER_EN','HUB_STRAP_40','HUB_STRAP_17','HUB_STRAP_31','MODULE_3V3','PD_SCL','HUB_RBIAS']:
 base=(E/('baseline-'+net+'-islands.json'))if net in ['MODULE_3V3','PD_SCL','HUB_RBIAS']else B/(net+'-islands.json');q=load(D/(net+'-islands.json'));assert q['input_sha256']==sha and partition(q)==partition(load(base)),net
for net in ['HUB_UPSTREAM_N','HUB_UPSTREAM_P']:
 q=load(D/(net+'-islands.json'));assert q['input_sha256']==sha and len([g for g in q['groups']if g['ports']])==1 and q['rail_ports']==2,(net,q)
for name in ['reference-audit','clock-reference-audit']:
 x,y=load(B/(name+'.json')),load(D/(name+'.json'));assert len(x['paths'])==len(y['paths'])
 for u,v in zip(x['paths'],y['paths']):
  assert u['net']==v['net']and len(u['segments'])==len(v['segments'])
  for s,t in zip(u['segments'],v['segments']):
   for k in ['centerline_without_connected_adjacent_GND_mm','without_adjacent_GND_outside_own_transition_disks_mm','copper_sweep_outside_adjacent_GND_mm2']:assert t[k]<=s[k]+1e-7,(name,k)
ref=load(D/'ground-reference-measurement.json');assert all(q[layer]['outside_all_signal_via_zones_without_GND_mm']<1e-7 and q[layer]['wire_plus_0p15mm_lateral_margin_missing_GND_mm2']<1e-7 for q in ref['legs']for layer in ['top','bottom'])
hubref=load(D/'hub-upstream-reference-audit.json');hubbase=load(E/'baseline-reference-audit.json');oldclock=[q for q in hubbase['paths']if q['net']in ['HUB_XTAL1','HUB_XTAL2']];newclock=[q for q in hubref['paths']if q['net']in ['HUB_XTAL1','HUB_XTAL2']];assert len(oldclock)==len(newclock)
for base,t in zip(oldclock,newclock):
 assert base['net']==t['net']and len(t['segments'])==len(base['segments'])
 for s,u in zip(base['segments'],t['segments']):
  for k in ['centerline_without_connected_adjacent_GND_mm','without_adjacent_GND_outside_own_transition_disks_mm','copper_sweep_outside_adjacent_GND_mm2']:assert u[k]<=s[k]+1e-7,('hub clock',k)
for t in hubref['paths']:
 if t['net']in ['HUB_UPSTREAM_N','HUB_UPSTREAM_P']:assert all(s['without_adjacent_GND_outside_own_transition_disks_mm']<1e-7 for s in t['segments']),('New reference gap',t['net'])
from shapely.geometry import Point,Polygon,LineString
from shapely.ops import unary_union
ids=set(load(D/'ground-islands.json')['groups'][0]['pour_ids']);planes={}
for layer in ['inner1','inner2']:
 shapes=[]
 for t in new:
  if t['type']=='pcb_copper_pour'and t['layer']==layer and t['pcb_copper_pour_id']in ids:
   z=t['brep_shape'];shapes.append(Polygon([(v['x'],v['y'])for v in z['outer_ring']['vertices']], [[(v['x'],v['y'])for v in h['vertices']]for h in z.get('inner_rings',[])]))
 planes[layer]=unary_union(shapes)
groundplan=load(E/'ground-repair-plan.json');annuli=[]
for v in groundplan['ground_vias']:
 ring=Point(v['x'],v['y']).buffer(.225).difference(Point(v['x'],v['y']).buffer(.15));missing={l:ring.difference(g).area for l,g in planes.items()};assert all(a<1e-8 for a in missing.values()),('GND stitch disconnected',v,missing);annuli.append({'xy_mm':[v['x'],v['y']],'annulus_missing_main_GND_mm2':missing})
newpair=[t for t in new if t['type']=='pcb_trace'and t['pcb_trace_id'].startswith('hub_upstream_pair_')];zones=unary_union([Point(q['x'],q['y']).buffer(.6)for t in newpair for q in t['route']if q['route_type']=='via']);margin=[]
for t in newpair:
 missing=0
 for a,b in zip(t['route'],t['route'][1:]):
  if a['route_type']==b['route_type']=='wire'and a['layer']==b['layer']and(a['x'],a['y'])!=(b['x'],b['y']):
   g=LineString([(a['x'],a['y']),(b['x'],b['y'])]).buffer(max(a['width'],b['width'])/2+.15);missing+=g.difference(planes['inner1'if a['layer']=='top'else'inner2']).difference(zones).area
 assert missing<1e-7,('New lateral reference gap',t['pcb_trace_id'],missing);margin.append({'track':t['pcb_trace_id'],'wire_plus_0p15mm_margin_missing_main_GND_outside_0p6mm_via_zones_mm2':missing})
assert not load(D/'inner-via-clearance.json')['below_requirement_pairs']and not load(D/'power-plane-drill-clearance.json')['below_requirement']
outer=load(D/'outer-via-drill-clearance.json');assert outer['new_or_changed_findings']==0 and len(outer['findings'])==42
out={'status':'PASS_BOUNDED_ROUTING_AND_REFERENCE_GEOMETRY_ONLY','input_sha256':sha,'tracks':549,'vias':native['vias'],'remaining_findings':272,'new_return_annuli':annuli,'new_pair_lateral_reference':margin,'old_tracks_retained_exact':539,'explicit_old_tracks_replaced':sorted(replaced),'unlisted_old_barrels_retained':True,'all_original_parts_pads_logical_CAD_board_exact':True,'selected_nets':190,'selected_pads':988,'GND_pads_connected':346,'CTRL_supply_pads_connected':72,'pair_length_mm':p['lengths_mm'],'pair_length_difference_mm':p['length_difference_mm'],'warnings':load(D/'independent-checks.json')['counts'],'impedance_skew_budget_return_inductance_enumeration_hardware_accepted':False,'unchanged_outer_drill_to_track_findings_below_0p2mm':len(outer['findings']),'new_outer_drill_findings':outer['new_or_changed_findings'],'CAD_meshes_reloaded':False,'order_ready':False,'goal_status':'ACTIVE'}
(D/'milestone-verification.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
