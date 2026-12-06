"""Short AON trunk gate (replaces the 303 mm perimeter route); source power, startup and hardware remain separate."""
from pathlib import Path
from collections import Counter
import json,hashlib,math
from shapely.geometry import Polygon,LineString,Point
from shapely.ops import unary_union
from local_routing_context import pad_shape
R=Path(__file__).resolve().parents[1];B=R/'dist/usb-length-tuning';D=R/'dist/aon-short-trunk';E=R/'evidence/power/aon-short-trunk';load=lambda p:json.loads(p.read_text());old=load(B/'circuit.json');raw=(D/'circuit.json').read_bytes();new=json.loads(raw);sha=hashlib.sha256(raw).hexdigest();plan=load(E/'routing-plan.json');assert plan['baseline_sha256']==hashlib.sha256((B/'circuit.json').read_bytes()).hexdigest()and len(plan['paths'])==1 and not plan['unrouted'];path=plan['paths'][0]
for typ in ['source_component','source_port','source_net','source_trace','pcb_component','pcb_port','pcb_smtpad','pcb_plated_hole','pcb_hole','cad_component','pcb_board']:
 assert [q for q in old if q['type']==typ]==[q for q in new if q['type']==typ],typ
clean=lambda r:[{k:v for k,v in q.items()if k not in ['start_pcb_port_id','end_pcb_port_id','copper_pour_id','is_inside_copper_pour']}for q in r]
a={q['pcb_trace_id']:q for q in old if q['type']=='pcb_trace'};b={q['pcb_trace_id']:q for q in new if q['type']=='pcb_trace'};assert len(a)==551 and len(b)==553 and set(b)-set(a)=={'aon_short_trunk_0','aon_short_ground_0'}
for tid,t in a.items():assert clean(t['route'])==clean(b[tid]['route'])and t['source_trace_id']==b[tid]['source_trace_id']and t.get('connectsTo')==b[tid].get('connectsTo'),tid
gplan=load(E/'ground-plan.json');assert len(gplan['paths'])==1 and not gplan['incomplete']
added=b['aon_short_trunk_0']
def spans(r):return Counter((u['layer'],tuple(sorted([(round(u['x'],8),round(u['y'],8)),(round(v['x'],8),round(v['y'],8))])),round(max(u['width'],v['width']),8))for u,v in zip(r,r[1:])if u['route_type']==v['route_type']=='wire'and u['layer']==v['layer']and(u['x'],u['y'])!=(v['x'],v['y']))
for i,p in enumerate(gplan['paths']):assert spans(b['aon_short_ground_'+str(i)]['route'])==spans(p['route'])
assert spans(added['route'])==spans(path['route'])
via=lambda v:json.dumps({k:x for k,x in v.items()if k!='pcb_via_id'},sort_keys=True)
old_vias=Counter(via(q)for q in old if q['type']=='pcb_via');new_vias=Counter(via(q)for q in new if q['type']=='pcb_via');assert not(old_vias-new_vias)and sum(new_vias.values())==611;trunk_vias=[q for q in new if q['type']=='pcb_via'and q.get('pcb_trace_id','')=='aon_short_trunk_0'];assert len(trunk_vias)==6 and all(q['hole_diameter']==.3 and q['outer_diameter']==.45 for q in trunk_vias);stitches=[q for q in new if q['type']=='pcb_via'and q.get('pcb_trace_id','').startswith('aon_short_ground_')];assert len(stitches)==1 and all(q['hole_diameter']==.3 and q['outer_diameter']==.45 and set(q['layers'])=={'top','inner1','inner2','bottom'}for q in stitches)
for f in ['native-build','independent-checks','acceptance','ground-islands','ctrl-3v3-islands','AON_3V3-islands','outer-via-drill-clearance','inner-via-clearance','power-plane-drill-clearance','module-usb-reference-audit','hub-upstream-reference-audit','reference-audit','clock-reference-audit','controller-clock-reference-audit','cad-verification']:
 q=load(D/(f+'.json'));assert q['input_sha256']==sha,f
n=load(D/'native-build.json');assert n['tracks']==553 and n['vias']==611 and n['new_trunk_vias']==6 and n['new_ground_vias']==1 and not n['hard_errors']and n['port_findings']<=264
checks=load(D/'independent-checks.json');assert not[q for q in checks['routing']+checks['placement']if q['type'].endswith('_error')and q['type']!='pcb_port_not_connected_error']
acc=load(D/'acceptance.json');assert acc['phase_candidate_passes']and acc['selected_nets']==193 and acc['selected_pcb_ports']==1013
assert load(D/'ground-islands.json')['main_component_ports']==346 and load(D/'ctrl-3v3-islands.json')['main_component_ports']==72
partition=lambda q:sorted(sorted(p['label']for p in g['ports'])for g in q['groups']if g['ports'])
for net in ['SYS_5V','HUB_3V3','MODULE_3V3','USB_MUX_OE_N','USB_MUX_SELECT_RECOVERY','PD_RESET','PD_SCL','HDMI_DDC_SCL','HDMI_HPD']:
 q=load(D/(net+'-islands.json'));assert q['input_sha256']==sha and partition(q)==partition(load(B/(net+'-islands.json'))),net
old_aon=load(E/'baseline-islands.json');aon=load(D/'AON_3V3-islands.json');assert old_aon['input_sha256']==plan['baseline_sha256']and old_aon['rail_port_components']==2 and old_aon['rail_ports']==21
old_labels=sorted(p['label']for g in old_aon['groups']for p in g['ports']);assert aon['rail_port_components']==1 and aon['rail_ports']==21 and aon['main_component_ports']==21 and partition(aon)==[old_labels]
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
pg=planes(new,D);og=planes(old,B);difference={l:pg[l].symmetric_difference(og[l]).area for l in pg};stitch_regions=unary_union([Point(v['x'],v['y']).buffer(.43)for v in stitches]);outside_stitches={l:pg[l].symmetric_difference(og[l]).difference(stitch_regions).area for l in pg}
# Inner planes may change only where new copper is: stitch sites, trunk barrels (all layers) and the
# trunk's own inner2 span. Allowance = barrel/wire half-size plus the pour clearance (<=.43 mm as above).
segs=lambda r,l:[(u,v)for u,v in zip(r,r[1:])if u['route_type']==v['route_type']=='wire'and u['layer']==v['layer']==l and(u['x'],u['y'])!=(v['x'],v['y'])]
trunk_regions={l:unary_union([Point(v['x'],v['y']).buffer(.43)for v in trunk_vias+stitches]+[LineString([(u['x'],u['y']),(v['x'],v['y'])]).buffer(.2+.43)for u,v in segs(added['route'],l)])for l in pg}
outside_new_copper={l:pg[l].symmetric_difference(og[l]).difference(trunk_regions[l]).area for l in pg};assert all(v<1e-6 for v in outside_new_copper.values()),(difference,outside_new_copper)
for v in stitches:
 ring=Point(v['x'],v['y']).buffer(.225).difference(Point(v['x'],v['y']).buffer(.15));assert ring.difference(pg['inner1']).area<1e-8
for name in ['module-usb-reference-audit','hub-upstream-reference-audit','reference-audit','clock-reference-audit','controller-clock-reference-audit']:
 x,y=load(B/(name+'.json')),load(D/(name+'.json'));assert len(x['paths'])==len(y['paths'])
 for p,q in zip(x['paths'],y['paths']):
  assert p['net']==q['net']and len(p['segments'])==len(q['segments'])
  for s,t in zip(p['segments'],q['segments']):
   for k in ['centerline_without_connected_adjacent_GND_mm','copper_sweep_outside_adjacent_GND_mm2','without_adjacent_GND_outside_own_transition_disks_mm']:assert t[k]<=s[k]+1e-7,(name,k)
for q in load(R/'evidence/controller/module-usb-return/ground-plan.json')['ground_vias']:
 ring=Point(q['x'],q['y']).buffer(.225).difference(Point(q['x'],q['y']).buffer(.15));assert all(ring.difference(g).area<1e-8 for g in pg.values())
# All prior tracks and inner planes outside new stitch sites exact; compare earlier lateral
# strip and tuning-bay coverage is preserved without enlarging any masks.
board=next(q for q in new if q['type']=='pcb_board');outline=Polygon([(p['x'],p['y'])for p in board['outline']]);holes=[q for q in new if q['type']=='pcb_hole'];minimum_hole_gap=float('inf');width_changes=[];length=0.;R35=0.;R18=0.
for i,(u,v)in enumerate(zip(added['route'],added['route'][1:])):
 if u['route_type']!='wire'or v['route_type']!='wire'or u['layer']!=v['layer']or(u['x'],u['y'])==(v['x'],v['y']):continue
 lo=min(u['width'],v['width']);hi=max(u['width'],v['width']);line=LineString([(u['x'],u['y']),(v['x'],v['y'])]);shape=line.buffer(hi/2);assert outline.buffer(-.2).covers(shape)
 if lo!=hi:width_changes.append({'segment':i,'minimum_width_mm':lo,'maximum_width_mm':hi})
 for h in holes:
  assert h['hole_shape']=='circle';gap=shape.distance(Point(h['x'],h['y']))-h['hole_diameter']/2;minimum_hole_gap=min(minimum_hole_gap,gap);assert gap>=.2-1e-7
 length+=line.length;R35+=1.724e-5*line.length/(lo*.035);R18+=1.724e-5*line.length/(lo*.018)
assert all(min(u['width'],v['width'])>=.4-1e-8 for l in ['top','inner2','bottom']for u,v in segs(added['route'],l))
for v in trunk_vias:
 for h in holes:
  gap=Point(v['x'],v['y']).distance(Point(h['x'],h['y']))-h['hole_diameter']/2-.225;minimum_hole_gap=min(minimum_hole_gap,gap);assert gap>=.2-1e-7
 assert outline.buffer(-.2).covers(Point(v['x'],v['y']).buffer(.225))
pads=[pad_shape(q)for q in new if q['type']in ['pcb_smtpad','pcb_plated_hole']];stitch_pad_gap=min(Point(v['x'],v['y']).buffer(.225).distance(p)for v in stitches for p in pads);assert stitch_pad_gap>=.15-1e-7
ground_np_gap=float('inf')
for i in range(1):
 rr=b['aon_short_ground_'+str(i)]['route'];shapes=[LineString([(u['x'],u['y']),(v['x'],v['y'])]).buffer(max(u['width'],v['width'])/2)for u,v in zip(rr,rr[1:])if u['route_type']==v['route_type']=='wire'and u['layer']==v['layer']and(u['x'],u['y'])!=(v['x'],v['y'])]
 shapes += [Point(v['x'],v['y']).buffer(.225)for v in stitches if v['pcb_trace_id']=='aon_short_ground_'+str(i)]
 for shape in shapes:
  assert outline.buffer(-.2).covers(shape)
  for h in holes:
   gap=shape.distance(Point(h['x'],h['y']))-h['hole_diameter']/2;ground_np_gap=min(ground_np_gap,gap);assert gap>=.2-1e-7
cad=load(D/'cad-verification.json');assert cad['actual_placed_meshes_loaded']==295 and cad['failed_mesh_loads']==0 and set(cad['missing_exact_models'])=={'J30','U62'}
# Record same-layer spacing to old RF/SD/HDMI-control reservations separately.
ns={q['source_net_id']:q['name']for q in new if q['type']=='source_net'};st={q['source_trace_id']:q for q in new if q['type']=='source_trace'}
def net(t):return ns[t['source_trace_id']]if t['source_trace_id']in ns else next(ns[n]for n in st[t['source_trace_id']]['connected_source_net_ids'])
rf={'USB_HOST_N','USB_HOST_P','HUB_UPSTREAM_N','HUB_UPSTREAM_P','CTRL_USB_N','CTRL_USB_P','CTRL_SWITCH_USB_N','CTRL_SWITCH_USB_P','AUDIO_USB_N','AUDIO_USB_P','USB_PORT3_N','USB_PORT3_P','AUDIO_XTI','AUDIO_XTO','HUB_XTAL1','HUB_XTAL2','CTRL_XIN','CTRL_XOUT','CTRL_XTAL_OUT'}
newshape={l:unary_union([LineString([(u['x'],u['y']),(v['x'],v['y'])]).buffer(max(u['width'],v['width'])/2)for u,v in segs(added['route'],l)]+[Point(v['x'],v['y']).buffer(.225)for v in trunk_vias])for l in ['top','bottom','inner2']};spacing=[];inner2_reference=[]
for t in a.values():
 nnet=net(t)
 if nnet not in rf and not nnet.startswith(('MICROSD_','HDMI_','PCIE_','DSI_')):continue
 for u,v in zip(t['route'],t['route'][1:]):
  if u['route_type']==v['route_type']=='wire'and u['layer']==v['layer']and u['layer']in['top','bottom']and(u['x'],u['y'])!=(v['x'],v['y']):
   rfshape=LineString([(u['x'],u['y']),(v['x'],v['y'])]).buffer(max(u['width'],v['width'])/2);spacing.append(newshape[u['layer']].distance(rfshape))
   if u['layer']=='bottom':inner2_reference.append(newshape['inner2'].distance(rfshape))
assert min(spacing)>=1.25-1e-7 and min(inner2_reference)>=.4-1e-7
out={'status':'PASS_AON_CONNECTIVITY_AND_PRESERVATION_NOT_SOURCE_OR_POWER_ACCEPTANCE','input_sha256':sha,'tracks':553,'vias':611,'replaces_perimeter_trunk_mm':303.009754,'new_trunk_barrels':[{k:v[k]for k in ['x','y','outer_diameter','hole_diameter']}for v in trunk_vias],'inner_GND_difference_outside_new_copper_regions_mm2':outside_new_copper,'minimum_inner2_trunk_to_bottom_reserved_signal_gap_mm':min(inner2_reference),'remaining_findings':n['port_findings'],'old_tracks_preserved':551,'all_604_original_barrels_preserved':True,'new_GND_stitch_barrels':[{k:v[k]for k in ['x','y','outer_diameter','hole_diameter']}for v in stitches],'all_parts_pads_poses_logic_CAD_holes_and_board_settings_exact':True,'AON_connected_pads_before':[15,6],'AON_connected_pads_after':21,'selected_nets':193,'selected_ports':1013,'ground_connected_pads':346,'CTRL_connected_pads':72,'connected_inner_main_GND_symmetric_difference_mm2':difference,'inner_GND_difference_outside_new_stitch_regions_mm2':outside_stitches,'outer_inner_plane_drill_findings':0,'minimum_new_stitch_via_to_pad_edge_gap_mm':stitch_pad_gap,'all_ten_NPTH_checked_for_all_new_copper':True,'minimum_new_ground_copper_to_NPTH_gap_mm':ground_np_gap,'minimum_NPTH_copper_gap_mm':minimum_hole_gap,'minimum_same_layer_reserved_signal_edge_gap_mm_top_and_bottom':min(spacing),'trunk_wire_length_mm':length,'finite_width_changes':width_changes,'wire_only_resistance_scenarios_ohm':{'35um_20C':R35,'18um_20C':R18,'18um_85C':R18*(1+.00393*65),'18um_125C':R18*(1+.00393*105)},'wire_scenario_limits':'Conditional thickness/temperature scenarios, not fab minima or current/thermal ratings. Excludes six trunk via barrels, source, contacts, old branches, return, capacitor impedance and transients.','actual_meshes_loaded':295,'missing_exact_models':['J30','U62'],'warnings':checks['counts'],'source_regulator_enable_or_firmware_added':False,'AON_current_voltage_drop_startup_SI_mechanics_and_hardware_accepted':False,'order_ready':False,'goal_status':'ACTIVE'};(D/'trunk-verification.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
