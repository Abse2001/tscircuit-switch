"""Check immutable baseline and candidate clearance only; no native acceptance."""
from pathlib import Path
import hashlib,json
from shapely.geometry import Point,LineString
from shapely.strtree import STRtree
from local_routing_context import Context
R=Path(__file__).resolve().parents[1];D=R/'evidence/controller/audio-upstream'
c=Context(R/'dist/audio-usb-pair/circuit.json','6087fb2334b9a8676f9646f2f052072fcf49bba213ceffc22bcb38a9f0edbd8b')
manifest=json.loads((R/'evidence/controller/audio-usb/checkpoint-manifest.json').read_text());changed=[]
for a in manifest['files']:
 p=R/a['path']
 if not p.is_file()or hashlib.sha256(p.read_bytes()).hexdigest()!=a['sha256']:changed.append(a['path'])
assert set(changed)<= {'HANDOFF.md'},changed
first=json.loads((D/'hub-breakout-probe.json').read_text());joint=json.loads((D/'joint-breakout-probe.json').read_text());wall=json.loads((D/'supply-wall-diagnostic.json').read_text());rp=json.loads((D/'supply-rework-probe.json').read_text())
for j in [first,joint,wall,rp]:assert j['baseline_sha256']==c.sha
assert len(first['trials'])==10 and all(len(t['paths'])<2 for t in first['trials'])
assert joint['candidate']is None and len(joint['rejected_trials'])==576
assert len(wall['trials'])==9
p=rp['candidate'];assert p and p['width_mm']==.2 and p['replaces_track']=='hub_3v3_18'
old=next(t for t in c.j if t['type']=='pcb_trace'and t['pcb_trace_id']==p['replaces_track'])
assert p['route'][:16]==old['route'][:16]
assert sum(v['route_type']=='via'for v in p['route'])==sum(v['route_type']=='via'for v in old['route'])==2
assert p['route'][0]==old['route'][0]
assert (p['route'][-1]['x'],p['route'][-1]['y'])==(old['route'][-1]['x'],old['route'][-1]['y'])
c.objects=[o for o in c.objects if not o['id'].startswith(p['replaces_track']+':')]
plans=[{'net':'HUB_3V3','route':p['route'],'prefix':'candidate-supply','check_from':15}]+[dict(q,prefix='candidate-'+q['net'],check_from=0)for q in p['reserved_USB_breakouts']]
for q in plans:c.emit(q['route'],q['net'],q['prefix'])
# Current routing rules, unchanged from the immutable planning context.
wire_checks=via_checks=0
for q in plans:
 net=q['net'];obs=[o for o in c.objects if o['net']!=net];tree=STRtree([o['g']for o in obs])
 for a,b in zip(q['route'][q['check_from']:],q['route'][q['check_from']+1:]):
  if a['route_type']!=b['route_type']or a['route_type']!='wire'or a['layer']!=b['layer']or(a['x'],a['y'])==(b['x'],b['y']):continue
  line=LineString([(a['x'],a['y']),(b['x'],b['y'])]);w=max(a['width'],b['width'])
  for k in tree.query(line.buffer(w/2+.14)):
   o=obs[int(k)]
   if a['layer']not in o['layers']:continue
   need=w/2+(.126 if o['kind']=='via'and a['layer']in ['inner1','inner2']else .121 if o['kind']=='via'else .12001)
   assert line.distance(o['g'])>=need-1e-8,(net,o['id'],line.distance(o['g']),need)
  wire_checks+=1
 tree=STRtree([o['g']for o in c.objects])
 for v in q['route'][q['check_from']+1:]:
  if v['route_type']!='via':continue
  xy=Point(v['x'],v['y'])
  for k in tree.query(xy.buffer(.62)):
   o=c.objects[int(k)]
   if o['kind']=='via'and o['net']==net and xy.distance(o['g'].centroid)<1e-8:continue
   if o['kind']=='pad':need=.22501 if o['net']==net else .37501
   elif o['kind']=='via':need=.376
   elif o['net']==net:continue
   else:need=.35001 if {'inner1','inner2'}&o['layers']else .34501
   assert xy.distance(o['g'])>=need-1e-8,(net,o['id'],xy.distance(o['g']),need)
  via_checks+=1
out={'status':'PASS_SAVED_BASELINE_AND_UNAPPLIED_CANDIDATE_GEOMETRY_ONLY','input_sha256':c.sha,'saved_native_tracks':541,'saved_native_vias':552,'saved_native_findings':290,'prior_manifest_paths_checked':len(manifest['files']),'prior_manifest_changed_paths':changed,'greedy_width_order_trials':10,'alternative_first_site_trials':576,'obstacle_removal_trials':9,'candidate_reworked_track':'hub_3v3_18','same_supply_width_mm':.2,'original_prefix_nodes_exact':16,'supply_via_count_before_and_candidate':2,'candidate_wire_segments_checked':wire_checks,'candidate_new_vias_checked':via_checks,'native_board_files_or_copper_changed':False,'candidate_native_pours_clearance_connectivity_and_GND_reference_accepted':False,'complete_USB_pair_or_impedance_accepted':False,'order_ready':False,'goal_status':'ACTIVE'}
(D/'probe-integrity.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
