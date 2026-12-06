"""Structural and geometric qualification of bounded P-only PCB length tuning.

Does not assert physical channel skew, impedance, SI, eye or hardware acceptance.
"""
from pathlib import Path
from collections import Counter
import hashlib,json,math
from shapely.geometry import Polygon,LineString,Point
from shapely.ops import unary_union
R=Path(__file__).resolve().parents[1];B=R/'dist/module-usb-fields-initial';D=R/'dist/usb-length-tuning';E=R/'evidence/controller/usb-length-tuning';load=lambda p:json.loads(p.read_text());raw=(D/'circuit.json').read_bytes();sha=hashlib.sha256(raw).hexdigest();old=load(B/'circuit.json');new=json.loads(raw);plan=load(E/'routing-plan.json');assert plan['baseline_sha256']==hashlib.sha256((B/'circuit.json').read_bytes()).hexdigest()and len(plan['paths'])==2 and not plan['failures']
for typ in ['source_component','source_port','source_net','source_trace','pcb_component','pcb_port','pcb_smtpad','pcb_plated_hole','cad_component','pcb_board']:
 assert [q for q in old if q['type']==typ]==[q for q in new if q['type']==typ],typ
clean=lambda r:[{k:v for k,v in q.items()if k not in ['start_pcb_port_id','end_pcb_port_id','copper_pour_id','is_inside_copper_pour']}for q in r]
def spans(r):return Counter((a['layer'],tuple(sorted([(round(a['x'],8),round(a['y'],8)),(round(b['x'],8),round(b['y'],8))])),round(max(a['width'],b['width']),8))for a,b in zip(r,r[1:])if a['route_type']==b['route_type']=='wire'and a['layer']==b['layer']and(a['x'],a['y'])!=(b['x'],b['y']))
a={q['pcb_trace_id']:q for q in old if q['type']=='pcb_trace'};b={q['pcb_trace_id']:q for q in new if q['type']=='pcb_trace'};changed={q['replaces_track']:q for q in plan['paths']};assert a.keys()==b.keys()and len(b)==551
for tid,t in a.items():
 assert t['source_trace_id']==b[tid]['source_trace_id']and t.get('connectsTo')==b[tid].get('connectsTo'),tid
 assert spans(b[tid]['route'])==spans(changed[tid]['route'])if tid in changed else clean(t['route'])==clean(b[tid]['route']),tid
# No barrel location, physical dimensions, layer or net binding may change.
def vk(v):return json.dumps({k:x for k,x in v.items()if k!='pcb_via_id'},sort_keys=True)
assert Counter(vk(v)for v in old if v['type']=='pcb_via')==Counter(vk(v)for v in new if v['type']=='pcb_via')
assert len([v for v in new if v['type']=='pcb_via'])==604
for f in ['native-build','independent-checks','acceptance','ground-islands','ctrl-3v3-islands','outer-via-drill-clearance','inner-via-clearance','power-plane-drill-clearance','module-usb-reference-audit','hub-upstream-reference-audit','reference-audit','clock-reference-audit','controller-clock-reference-audit','cad-verification']:
 q=load(D/(f+'.json'));assert q['input_sha256']==sha,f
n=load(D/'native-build.json');assert n['tracks']==551 and n['vias']==604 and n['port_findings']==264 and not n['hard_errors']
checks=load(D/'independent-checks.json');assert not[q for q in checks['routing']+checks['placement']if q['type'].endswith('_error')and q['type']!='pcb_port_not_connected_error']
q=load(D/'acceptance.json');assert q['phase_candidate_passes']and q['selected_nets']==192 and q['selected_pcb_ports']==992
assert load(D/'ground-islands.json')['main_component_ports']==346 and load(D/'ctrl-3v3-islands.json')['main_component_ports']==72
partition=lambda q:sorted(sorted(p['label']for p in g['ports'])for g in q['groups']if g['ports'])
for net in ['SYS_5V','AON_3V3','HUB_3V3','MODULE_3V3','USB_MUX_OE_N','USB_MUX_SELECT_RECOVERY','PD_RESET','PD_SCL','HDMI_DDC_SCL','HDMI_HPD']:
 q=load(D/(net+'-islands.json'));assert q['input_sha256']==sha and partition(q)==partition(load(B/(net+'-islands.json'))),net
for net in ['USB_HOST_N','USB_HOST_P']:
 q=load(D/(net+'-islands.json'));assert q['input_sha256']==sha and q['main_component_ports']==2 and q['rail_port_components']==1
assert not load(D/'outer-via-drill-clearance.json')['findings']and not load(D/'inner-via-clearance.json')['below_requirement_pairs']and not load(D/'power-plane-drill-clearance.json')['below_requirement']
def planes(rows,d):
 main=set(load(d/'ground-islands.json')['groups'][0]['pour_ids']);out={}
 for layer in ['inner1','inner2']:
  gs=[]
  for q in rows:
   if q['type']=='pcb_copper_pour'and q['layer']==layer and q['pcb_copper_pour_id']in main:
    s=q['brep_shape'];gs.append(Polygon([(v['x'],v['y'])for v in s['outer_ring']['vertices']], [[(v['x'],v['y'])for v in h['vertices']]for h in s.get('inner_rings',[])]))
  out[layer]=unary_union(gs)
 return out
pg=planes(new,D);og=planes(old,B);plane_changes={l:pg[l].symmetric_difference(og[l]).area for l in pg};assert all(v<1e-8 for v in plane_changes.values()),plane_changes
# Reference changes on the two P tracks are compared by aggregate missing area;
# all other RF tracks retain every segment and unchanged adjacent main planes.
rf={'USB_HOST_N','USB_HOST_P','HUB_UPSTREAM_N','HUB_UPSTREAM_P','CTRL_USB_N','CTRL_USB_P','CTRL_SWITCH_USB_N','CTRL_SWITCH_USB_P','AUDIO_USB_N','AUDIO_USB_P','USB_PORT3_N','USB_PORT3_P','AUDIO_XTI','AUDIO_XTO','HUB_XTAL1','HUB_XTAL2','CTRL_XIN','CTRL_XOUT','CTRL_XTAL_OUT'}
ns={q['source_net_id']:q['name']for q in new if q['type']=='source_net'};st={q['source_trace_id']:q for q in new if q['type']=='source_trace'}
def net(t):return ns[t['source_trace_id']]if t['source_trace_id']in ns else next(ns[n]for n in st[t['source_trace_id']]['connected_source_net_ids'])
def missing(t,planes,margin):
 own=unary_union([Point(v['x'],v['y']).buffer(.6)for v in t['route']if v['route_type']=='via']);area=0.
 for a,b in zip(t['route'],t['route'][1:]):
  if a['route_type']==b['route_type']=='wire'and a['layer']==b['layer']and a['layer']in ['top','bottom']:
   line=LineString([(a['x'],a['y']),(b['x'],b['y'])]);area+=line.buffer(max(a['width'],b['width'])/2+margin).difference(planes['inner1'if a['layer']=='top'else'inner2']).difference(own).area
 return area
reference={}
for tid,t in a.items():
 if net(t)not in rf:continue
 before=missing(t,og,.15);after=missing(b[tid],pg,.15);assert after<=before+1e-7,(tid,before,after);reference[tid]={'before_mm2':before,'after_mm2':after}
bays=[]
for q in plan['paths']:
 for bay in q.get('bays',[q]):
  line=LineString(bay['bay_xy']);assert line.is_simple
  plane=pg['inner1'if bay['layer']=='top'else'inner2'];area=line.buffer(.525).difference(plane).area;assert area<1e-8
  bays.append({'net':q['net'],'layer':bay['layer'],'0p4mm_reference_missing_area_mm2':area,'height_mm':bay['bay_height_mm'],'run_mm':bay['bay_run_mm'],'parallel_leg_edge_gap_mm':bay['bay_run_mm']-2*bay['chamfer_mm']-.25,'parallel_leg_overlap_length_mm':bay['bay_height_mm']-2*bay['chamfer_mm']})
for q in load(R/'evidence/controller/module-usb-return/ground-plan.json')['ground_vias']:
 ring=Point(q['x'],q['y']).buffer(.225).difference(Point(q['x'],q['y']).buffer(.15));assert all(ring.difference(g).area<1e-8 for g in pg.values())
cad=load(D/'cad-verification.json');assert cad['actual_placed_meshes_loaded']==295 and cad['failed_mesh_loads']==0 and set(cad['missing_exact_models'])=={'J30','U62'}
length=lambda t:sum(math.dist((a['x'],a['y']),(b['x'],b['y']))for a,b in zip(t['route'],t['route'][1:])if a['route_type']==b['route_type']=='wire'and a['layer']==b['layer'])
channel={}
for stem,prefix in [('USB_HOST','module_usb_pair_'),('HUB_UPSTREAM','hub_upstream_pair_')]:
 vals={p:length(b[prefix+stem+'_'+p+'_0'])for p in ['N','P']};vals['N_minus_P_mm']=vals['N']-vals['P'];assert abs(vals['N_minus_P_mm'])<1e-7;channel[stem]=vals
out={'status':'PASS_PCB_GEOMETRY_AND_WIRE_LENGTH_BALANCE_NOT_CHANNEL_TIMING_OR_SI_ACCEPTANCE','input_sha256':sha,'tracks':551,'vias':604,'remaining_findings':264,'unchanged_tracks':549,'only_reworked_tracks':sorted(changed),'all_604_barrel_geometries_and_bindings_exact':True,'parts_pads_poses_logic_CAD_exact':True,'connected_inner_GND_symmetric_difference_mm2':plane_changes,'selected_nets':192,'selected_ports':992,'ground_pads':346,'control_supply_pads':72,'outer_inner_plane_drill_findings':0,'RF_reference_comparison':reference,'new_bay_reference_checks':bays,'wire_length_mm':channel,'combined_wire_mismatch_N_minus_P_mm':sum(q['N_minus_P_mm']for q in channel.values()),'actual_meshes_loaded':295,'missing_exact_models':['J30','U62'],'warnings':checks['counts'],'impedance_full_channel_timing_tuning_self_coupling_eye_and_hardware_accepted':False,'order_ready':False,'goal_status':'ACTIVE'};(D/'tuning-verification.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
