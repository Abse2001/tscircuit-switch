"""Actual native paired copper, exact rework scope and honest reference diagnostics."""
from pathlib import Path
import sys,json,hashlib,math
from shapely.geometry import Polygon,LineString,Point
from shapely.ops import unary_union
from local_routing_context import Context,pad_shape
R=Path(__file__).resolve().parents[1];D=R/(sys.argv[1]if len(sys.argv)>1 else'dist/audio-upstream-pullup');raw=(D/'circuit.json').read_bytes();sha=hashlib.sha256(raw).hexdigest();j=json.loads(raw)
base=R/'dist/audio-usb-pair/circuit.json';old=json.loads(base.read_bytes());assert hashlib.sha256(base.read_bytes()).hexdigest()=='6087fb2334b9a8676f9646f2f052072fcf49bba213ceffc22bcb38a9f0edbd8b'
c=Context(D/'circuit.json',sha);before=Context(base,'6087fb2334b9a8676f9646f2f052072fcf49bba213ceffc22bcb38a9f0edbd8b')
branch='pullup'in D.name;cfg=json.loads((R/'evidence/controller/audio-upstream-channel'/('channel-with-pullup-plan.json'if branch else'channel-plan.json')).read_text());plan=cfg['candidate'];changed=set(plan['removed_tracks_for_candidate']);assert len(changed)==4
for typ in ['source_component','source_port','source_net','source_trace','pcb_component','pcb_port','pcb_smtpad','pcb_plated_hole','pcb_board','cad_component']:
 a=sorted([x for x in old if x['type']==typ],key=lambda x:json.dumps(x,sort_keys=True));b=sorted([x for x in j if x['type']==typ],key=lambda x:json.dumps(x,sort_keys=True));assert a==b,typ
A={x['pcb_trace_id']:x for x in old if x['type']=='pcb_trace'};B={x['pcb_trace_id']:x for x in j if x['type']=='pcb_trace'}
new=set(B)-set(A);assert new=={'upstream_pair_USB_PORT3_N_0','upstream_pair_USB_PORT3_P_0'}|({'upstream_pair_USB_PORT3_P_1'}if branch else set());assert set(A)<=set(B)
def essential(q):return{k:v for k,v in q.items()if k not in ['copper_pour_id','is_inside_copper_pour']}
def route(t):return[essential(q)for q in t['route']]
for k in A:
 if k not in changed:assert route(A[k])==route(B[k]),k
 assert {f:v for f,v in A[k].items()if f!='route'}=={f:v for f,v in B[k].items()if f!='route'},k+' trace binding'
for p in plan['restored_paths']:
 t=B[p['replaces_track']];assert c.trace_nets[t['pcb_trace_id']]==p['net'];assert min(q['width']for q in t['route']if q['route_type']=='wire')>=p['width_mm']
 assert(t['route'][0]['x'],t['route'][0]['y'])==(A[t['pcb_trace_id']]['route'][0]['x'],A[t['pcb_trace_id']]['route'][0]['y'])
 assert(t['route'][-1]['x'],t['route'][-1]['y'])==(A[t['pcb_trace_id']]['route'][-1]['x'],A[t['pcb_trace_id']]['route'][-1]['y'])
# Every manufactured via retains the economical full-stack target; no virtual
# 1.35mm corridor field can enter native copper.
vs=[x for x in j if x['type']=='pcb_via'];assert len(vs)==555
for v in vs:assert v['hole_diameter']==.3 and v['outer_diameter']==.45 and set(v['layers'])=={'top','inner1','inner2','bottom'}
checks=json.loads((D/'independent-checks.json').read_text());assert checks['input_sha256']==sha
hard=[x for x in checks['routing']+checks['placement']if x['type'].endswith('_error')and x['type']!='pcb_port_not_connected_error'];assert not hard
G=json.loads((D/'ground-islands.json').read_text());P=json.loads((D/'ctrl-3v3-islands.json').read_text());assert G['input_sha256']==P['input_sha256']==sha;assert G['main_component_ports']==G['ground_ports']==346 and P['main_component_ports']==P['rail_ports']==72
main=set(G['groups'][0]['pour_ids']);planes={}
for l in ['inner1','inner2']:
 ps=[]
 for x in j:
  if x['type']=='pcb_copper_pour'and x['layer']==l and x['pcb_copper_pour_id']in main:
   b=x['brep_shape'];ps.append(Polygon([(v['x'],v['y'])for v in b['outer_ring']['vertices']], [[(v['x'],v['y'])for v in h['vertices']]for h in b.get('inner_rings',[])]))
 planes[l]=unary_union(ps)
legs=[];coppers={}
for t in [B['upstream_pair_USB_PORT3_N_0'],B['upstream_pair_USB_PORT3_P_0']]:
 net=c.trace_nets[t['pcb_trace_id']];v=[q for q in t['route']if q['route_type']=='via'];assert len(v)==4;zones=unary_union([Point(q['x'],q['y']).buffer(.6)for q in v]);length=0.;segments={l:[]for l in ['top','bottom']};chains=[];chain=[];lastlayer=None
 for a,b in zip(t['route'],t['route'][1:]):
  if a['route_type']==b['route_type']=='wire'and a['layer']==b['layer']and(a['x'],a['y'])!=(b['x'],b['y']):
   line=LineString([(a['x'],a['y']),(b['x'],b['y'])]);length+=line.length;segments[a['layer']].append(line)
   if chain and(lastlayer!=a['layer']or chain[-1]!=(a['x'],a['y'])):chains.append(chain);chain=[]
   if not chain:chain.append((a['x'],a['y']))
   chain.append((b['x'],b['y']));lastlayer=a['layer']
 if chain:chains.append(chain)
 assert all(LineString(q).is_simple for q in chains),'Centreline self crossing'
 refs={};coppers[net]={}
 for layer,adj in [('top','inner1'),('bottom','inner2')]:
  g=unary_union(segments[layer]);coppers[net][layer]=g.buffer(.15)
  refs[layer]={'wire_mm':g.length,'without_actual_adjacent_main_GND_mm':g.difference(planes[adj]).length,'outside_0p6mm_diagnostic_via_zones_without_main_GND_mm':g.difference(zones).difference(planes[adj]).length}
 legs.append({'net':net,'wire_length_mm':length,'signal_vias':len(v),'reference_diagnostics':refs,'centreline_chains_simple':True})
gaps={l:coppers['USB_PORT3_N'][l].distance(coppers['USB_PORT3_P'][l])for l in ['top','bottom']}
newwidths=[q['width']for t in B.values()for q in t['route']if q['route_type']=='wire'];assert min(newwidths)>=.1-1e-9
out={'status':'PASS_NATIVE_SCOPE_AND_ROUTING_ONLY_REFERENCE_UNQUALIFIED','input_sha256':sha,'baseline_sha256':before.sha,'tracks':len(B),'vias':len(vs),'remaining_findings':len([x for x in checks['routing']if x['type']=='pcb_port_not_connected_error']),'reworked_old_tracks':sorted(changed),'unchanged_old_tracks_geometry_and_binding':len(A)-len(changed),'all_original_parts_pads_poses_pin_net_bindings_CAD_and_board_exact':True,'all_other_old_trace_geometry_exact_ignoring_only_pour_contact_annotations':True,'original_trace_bindings_exact':True,'minimum_all_wire_width_mm':min(newwidths),'all_vias_fullstack_0p45_0p30':True,'GND_ports_connected':346,'CTRL3V3_ports_connected':72,'legs':legs,'wire_centreline_skew_mm':abs(legs[0]['wire_length_mm']-legs[1]['wire_length_mm']),'pair_nominal_width_mm':.3,'pair_nominal_gap_mm':.15,'minimum_N_P_wire_copper_gap_by_layer_mm':gaps,'Dplus_pullup_branch_present':branch,'pullup_branch_wire_length_mm':sum(math.dist((a['x'],a['y']),(b['x'],b['y']))for a,b in zip(B['upstream_pair_USB_PORT3_P_1']['route'],B['upstream_pair_USB_PORT3_P_1']['route'][1:])if a['route_type']==b['route_type']=='wire'and a['layer']==b['layer'])if branch else None,'diagnostic_via_radius_is_USB_limit':False,'wire_skew_is_timing_or_USB_acceptance':False,'actual_GND_reference_return_inductance_impedance_eye_and_USB_accepted':False,'order_ready':False,'goal_status':'ACTIVE'}
(D/'bounded-verification.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items()if k!='legs'},indent=2))
