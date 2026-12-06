"""Prove four additive stitches preserve existing design and measure returns."""
from pathlib import Path
from collections import Counter
import json,hashlib,math
from shapely.geometry import Point,Polygon
from shapely.ops import unary_union
from local_routing_context import Context
R=Path(__file__).resolve().parents[1];B=R/'dist/audio-reference-margin';D=R/'dist/audio-transition-returns'
load=lambda p:json.loads(p.read_text());raw=(D/'circuit.json').read_bytes();sha=hashlib.sha256(raw).hexdigest();old,new=load(B/'circuit.json'),json.loads(raw);p=load(R/'evidence/controller/audio-transition-returns/plan.json')
assert hashlib.sha256((B/'circuit.json').read_bytes()).hexdigest()==p['baseline_sha256']
clean=lambda t:{**t,'route':[{k:v for k,v in q.items()if k not in ['is_inside_copper_pour','copper_pour_id']}for q in t['route']]}
a={t['pcb_trace_id']:clean(t)for t in old if t['type']=='pcb_trace'};b={t['pcb_trace_id']:clean(t)for t in new if t['type']=='pcb_trace'};assert a==b and len(b)==547
for typ in ['source_component','source_port','source_net','source_trace','pcb_component','pcb_port','pcb_smtpad','pcb_plated_hole','cad_component','pcb_board']:
 a={x[typ+'_id']:x for x in old if x['type']==typ};b={x[typ+'_id']:x for x in new if x['type']==typ};assert all(b[k]==v for k,v in a.items()),typ
 assert len(b)-len(a)=={'source_port':16,'pcb_port':16,'pcb_component':4}.get(typ,0),typ
key=lambda v:(v.get('pcb_trace_id'),round(v['x'],7),round(v['y'],7),v['hole_diameter'],v['outer_diameter'],tuple(v['layers']))
va=Counter(key(v)for v in old if v['type']=='pcb_via');vb=Counter(key(v)for v in new if v['type']=='pcb_via');assert not(va-vb)and sum(vb.values())==574 and sum((vb-va).values())==4
for name in ['native-build','independent-checks','ground-islands','ctrl-3v3-islands','reference-audit','clock-reference-audit','ground-reference-measurement','inner-via-clearance','power-plane-drill-clearance']:assert load(D/(name+'.json'))['input_sha256']==sha,name
n=load(D/'native-build.json');assert not n['hard_errors']and n['port_findings']==280
acc=load(D/'acceptance.json');assert acc['phase_candidate_passes']and acc['selected_nets']==188 and acc['selected_pcb_ports']==984
g=load(D/'ground-islands.json');ctrl=load(D/'ctrl-3v3-islands.json');assert g['main_component_ports']==346 and ctrl['main_component_ports']==72
partition=lambda g:sorted(sorted(x['label']for x in q['ports'])for q in g['groups']if q['ports'])
for net in ['SYS_5V','AON_3V3','HUB_3V3','USB_PORT4_OVERCURRENT_N','USB_PORT4_POWER_EN','HUB_STRAP_40','HUB_STRAP_17','HUB_STRAP_31']:
 q=load(D/(net+'-islands.json'));assert q['input_sha256']==sha and partition(q)==partition(load(B/(net+'-islands.json'))),net
for name in ['reference-audit','clock-reference-audit']:
 x,y=load(B/(name+'.json')),load(D/(name+'.json'));assert len(x['paths'])==len(y['paths'])
 for u,v in zip(x['paths'],y['paths']):
  assert u['net']==v['net']and len(u['segments'])==len(v['segments'])
  for s,t in zip(u['segments'],v['segments']):
   for k in ['centerline_without_connected_adjacent_GND_mm','without_adjacent_GND_outside_own_transition_disks_mm','copper_sweep_outside_adjacent_GND_mm2']:assert t[k]<=s[k]+1e-7,(name,k)
ref=load(D/'ground-reference-measurement.json');assert all(q[layer]['outside_all_signal_via_zones_without_GND_mm']<1e-7 and q[layer]['wire_plus_0p15mm_lateral_margin_missing_GND_mm2']<1e-7 for q in ref['legs']for layer in ['top','bottom'])
assert not load(D/'inner-via-clearance.json')['below_requirement_pairs']and not load(D/'power-plane-drill-clearance.json')['below_requirement']
c=Context(D/'circuit.json',sha);ids=set(g['groups'][0]['pour_ids']);planes={}
for layer in ['inner1','inner2']:
 ps=[]
 for q in new:
  if q['type']=='pcb_copper_pour'and q['layer']==layer and q['pcb_copper_pour_id']in ids:
   s=q['brep_shape'];ps.append(Polygon([(v['x'],v['y'])for v in s['outer_ring']['vertices']], [[(v['x'],v['y'])for v in h['vertices']]for h in s.get('inner_rings',[])]))
 planes[layer]=unary_union(ps)
ground=[]
for o in c.objects:
 if o['kind']=='via'and o['net']=='GND':
  q=o['g'].centroid;ring=q.buffer(.225).difference(q.buffer(.15))
  if all(ring.difference(v).area<1e-8 for v in planes.values()):ground.append((q.x,q.y))
returns=[]
for v in p['ground_vias']:
 assert any(math.dist((v['x'],v['y']),xy)<1e-7 for xy in ground),v
 ring=Point(v['x'],v['y']).buffer(.225).difference(Point(v['x'],v['y']).buffer(.15));returns.append({'xy_mm':[v['x'],v['y']],'annulus_main_GND_contact_mm2':{l:ring.intersection(q).area for l,q in planes.items()}})
signals=[]
for s in p['signals']:
 q=min(ground,key=lambda q:math.dist(s['xy_mm'],q));distance=math.dist(s['xy_mm'],q);assert distance<=s['before']['distance_mm']+1e-7 and abs(distance-s['planned_after']['distance_mm'])<1e-6
 signals.append({'track':s['track'],'node':s['node'],'signal_xy_mm':s['xy_mm'],'previous_nearest_return_mm':s['before']['distance_mm'],'actual_nearest_return_xy_mm':list(q),'actual_nearest_return_mm':distance})
out={'status':'PASS_ADDITIVE_RETURN_GEOMETRY_ONLY','input_sha256':sha,'tracks':547,'vias':574,'remaining_findings':280,'all_547_old_tracks_geometry_and_binding_exact':True,'all_570_old_barrels_retained':True,'all_original_parts_pads_logical_CAD_board_exact':True,'GND_pads_connected':346,'CTRL_supply_pads_connected':72,'selected_nets':188,'selected_pads':984,'new_return_annuli':returns,'signal_via_returns':signals,'old_reference_metrics_not_worse':True,'warnings':load(D/'independent-checks.json')['counts'],'return_inductance_impedance_eye_enumeration_hardware_accepted':False,'distance_is_SI_acceptance_criterion':False,'order_ready':False,'goal_status':'ACTIVE'}
(D/'milestone-verification.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
